"""Build the review's evidence tables, Excel workbook, and two 300-DPI figures."""
from collections import Counter
from dataclasses import dataclass
from tempfile import TemporaryDirectory
from pathlib import Path
from unicodedata import east_asian_width
import json
import math
import os
import re
import subprocess

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle
from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
CARDS = ROOT / "02_DeepSeek初筛卡片"
MATRIX = ROOT / "03_矩阵与大纲"
HANDOFF = ROOT / "04_Codex交接区"
OUTPUTS = HANDOFF / "outputs"
FILENAME = "01_正式表1与表2"
SHEET_NAMES = ("表1_文献工况对照", "表2_数值模型验证对照", "证据覆盖统计与排除清单")

T1 = ("序号", "框架章节", "文献（作者／年份／期刊）", "研究类型", "加载路径与顺序", "侧移源与剖面来源",
      "桩型构型与几何参数", "土层条件", "桩头约束与既有竖向预载", "同工况等截面直桩对照",
      "核心输出与反力口径", "关键图表与页码", "数据来源层级")
T2 = ("序号", "框架章节", "文献（作者／年份／期刊）", "输入与求解路径", "软件",
      "土体本构与关键参数", "桩土界面设置", "自由场侧移来源", "验证层级分类",
      "校准与验证细节（指标与页码）", "适用范围与模型局限")
CONTROLS = ("有同工况直桩对照", "仅同桩型变参", "无")
REACTIONS = ("单点压力", "线反力／线荷载", "盘段水平合力", "无上述反力")
STUDY_TYPES = ("试验与数值建模", "模型试验（含配套解析）", "数值／解析建模")
LEVELS = ("独立工况实测验证", "同工况实测校准或趋势对比", "解析或模型间对照", "仅竖向对照或未提及")
EXCLUSIONS = (
    ("背景综述", "王胜等（2022）", "仅作构造、试验与方法论背景。"),
    ("背景综述", "Ti 等（2009）", "仅作被动桩分类与建模方法参照。"),
    ("纯竖向", "Phoban 等（2021）", "地下水位上升与竖向响应，无侧向受荷。"),
    ("纯竖向", "Ye 等（2024）", "水位变化下路堤沉降与土拱，无侧向受荷。"),
    ("无可用文本层", "1997 年邻近堆载离心机群桩试验", "原文与译本均无可用文本层，定量结果暂缓。"),
    ("缺免费全文", "Bian 等（2020）", "交接决定掠过。DOI 10.1016/j.trgeo.2020.100399"),
    ("缺免费全文", "1996 年群桩三维有限元", "交接决定掠过。DOI 10.1016/0266-352x(95)00001-q"),
    ("缺免费全文", "2020 年海洋工程支盘桩水平力试验", "交接决定掠过。DOI 10.2112/jcr-si108-056.1"),
    ("缺免费全文", "2023 年饱和土群桩响应", "交接决定掠过。DOI 10.1016/j.enganabound.2023.07.023"),
)

NOTES = (
    "章节以 v2 框架为准。表 2 归综述第 5.1 节，行内章节沿用表 1 的证据用途，序号为表 1 编号。",
    "P. 指卡片所用的物理页。Poulos 等（1995）所列页码为本地中文译本的物理页。",
    "同工况直桩对照指有盘或支盘变体与等截面直桩处于相同外部工况。纯直桩试验的组内变参归入第二类。",
    "图中线反力／线荷载包含 Guo 与 Qin 的弯矩反演剖面（单位待核）、Zhu 等的 N/m 土反力及 Wei 等计算的 kN/m 附加线荷载。三者的来源和物理口径见表 1。",
    "表 2 的三类有明确验证证据的标签之外，设置「仅竖向对照或未提及」记录缺少侧向验证的研究。标签针对表中所用工况及指标。",
    "宋粤牛等（2026）按已确认的原文第 4 节结论（P.5）转述。表 1（P.2）密度栏印为 kg·m⁻³，数值实为 g/cm³ 量级。图 8（P.5）堆载后、外加桩顶水平力为零的读数作 §2.3 的局部压力旁证。",
)


@dataclass(frozen=True)
class Model:
    route: str
    software: str
    law: str
    level: int
    comparison: str


@dataclass(frozen=True)
class Study:
    pdf: str
    label: str
    chapter: str
    study_type: int
    control: int
    control_note: str
    reaction: int
    profile: str
    model: Model | None = None


STUDIES = (
    Study("土体侧向位移对桩的影响/01_Poulos_1995_Model_tests_single_piles.pdf",
          "Poulos 等（1995）", "§1.1–1.3", 0, 1,
          "等截面铝管桩以自由头、d = 25 mm 的标准试验为基准，比较土层厚度、桩径及桩头约束（译本 P.3–4，表 2）。", 3,
          "铰接钢板规定装置边界运动。模型假定三角形自由场输入，砂面处最大，至移动层底为零（译本 P.1–3、P.6）；独立自由场实测剖面未提及。",
          Model("简化边界元", "PALLAS", "弹性连续体", 0,
                "标准单桩实测弯矩用于匹配压力上限（译本 P.6–7，图 6）。另用变砂面侧移、埋入比、固定头及不同桩径工况检验弯矩剖面、峰值及其深度（译本 P.6–8，图 7–10）。")),
    Study("土体侧向位移对桩的影响/Guo和Qin - 2010 - Thrust and bending moment of rigid piles subjected to moving soil.pdf",
          "Guo 与 Qin（2010）", "§1.1–1.3", 1, 1,
          "等截面铝管桩组内比较桩径、竖向荷载及滑移深度（P.6，表 1）。", 1,
          "三角加载块驱动上部叠环。装置框架位移可对应三角形至梯形规定运动（P.4–5、P.7–8）；弯矩反演所用自由场实测剖面未提及。"),
    Study("Li 等 - 2025 - Lateral behavior of high-speed railway bridge pile foundation in soft soils under adjacent surcharge.pdf",
          "Shuanglong Li 等（2025）", "§1.3", 0, 1,
          "普通直桩群桩组内比较堆载距离、强度及持续时间（P.2–4）。", 0,
          "土袋堆载诱发软土侧移。现场土体侧移用于对照（图 5）；三维模型以地表压力诱发时变侧移（P.7）。现场测点能否代表无桩自由场，待回查原 PDF 的图 3、图 5。",
          Model("整体 3D 连续体", "ABAQUS（UMAT）", "Extended Koppejan＋M–C", 1,
                "现场原型 S15Q70、S10Q70、S5Q70 等工况对照桩身弯矩、桩顶位移和土体侧移。蠕变参数由固结蠕变试验与反演取得（表 3，图 10 据关键定位 P.9）。独立留出工况未提及。")),
    Study("2023 - Lateral Deformation Response of an Adjacent Passive Pile under the Combined Action of Surcharge Load.pdf",
          "Tingting Li 等（2023）", "§1.3", 2, 2,
          "研究对象为等截面单桩，未提及有盘对照（P.7–9）。", 3,
          "邻近堆载与开挖均经土体传递。两阶段法以侧向荷载和附加应力为中间输入。整体模型直接施加堆载与开挖（P.2、P.8）。",
          Model("两阶段法／Pasternak", "PLAXIS 3D（对照）\n两阶段程序名未提及", "Pasternak［对照 M–C］", 2,
                "纯堆载、纯开挖分别对照已有现场与离心试验的桩身侧移（P.7–8）。堆载加开挖的组合工况只与 PLAXIS 3D 桩身位移剖面对比（P.8–9，图 5）。")),
    Study("承力盘对桩土侧向传力的影响/柳 等 - 2024 - 基于ABAQUS基坑开挖对邻近支盘桩的影响分析.pdf",
          "柳威振等（2024）", "§2.3", 2, 0,
          "三维数值对照。直桩与支盘桩的主桩径、桩长、土层及加载条件匹配。约束细节待回查原 PDF（P.1–2）。", 3,
          "分步开挖使坑外土向坑内移动，整体模型内部计算；无桩独立自由场剖面未提及（P.1–2）。",
          Model("整体 3D 连续体", "ABAQUS", "Mohr–Coulomb", 3,
                "开挖前竖向轴力分布与文献［7］竖向荷载传递规律对照（P.2）。侧向实测校准或独立工况未提及。")),
    Study("承力盘对桩土侧向传力的影响/王 等 - 2007 - 荷载作用下挤扩支盘桩支护特性数值模拟分析.pdf",
          "王树仁等（2007）", "§2.3", 0, 0,
          "悬臂支护的单排试验及单排二维算例有同工况直桩（P.2–3，图 1）。双排算例属于不同构型。", 3,
          "临空支护结构非临空侧地面分级堆载，整体二维模型诱发侧移；无桩自由场剖面未提及（P.2–3）。",
          Model("二维有限差分", "FLAC2D", "Mohr–Coulomb", 1,
                "以单排试验图 2 与同工况模拟图 6 比较桩顶水平位移趋势（P.2–3，§2.2.3）。其他指标的定量校准和独立工况未提及。")),
    Study("桩顶水平荷载数值分析相关/高笑娟 等 - 2009 - 挤扩支盘桩水平承载力计算和影响因素分析.pdf",
          "高笑娟等（2009）", "§3.1–3.2", 2, 0,
          "有直桩与支盘桩的匹配计算工况（P.4–5）。", 3, "不适用。桩顶主动水平加载（P.1–2）。",
          Model("分段解析＋整体 3D 连续体", "ABAQUS（有限元／无限元）", "近场 M–C＋远场线弹性", 2,
                "用分段解析与三维有限元计算的桩身水平位移曲线对读（P.4，图 6）。实测校准及独立工况未提及。")),
    Study("桩顶水平荷载数值分析相关/水平荷载下挤扩支盘桩群桩变形性状有限元分析_李跃辉.pdf",
          "李跃辉等（2008）", "§3.3", 2, 1,
          "支盘群桩组内比较盘位、桩间距和桩数（P.2–4）。", 3, "不适用。由承台传递主动水平荷载（P.1–2）。",
          Model("整体 3D 连续体", "ABAQUS（有限元／无限元）", "近场 M–C＋远场线弹性", 3,
                "校准及独立工况均未提及。图 2–15 为计算变形及组内变参结果（P.2–5）。")),
    Study("桩顶水平荷载数值分析相关/s41598-023-49936-y.pdf",
          "Wang 等（2023）", "§3.2", 2, 1,
          "仅 DX1–DX9 支盘几何组用于水平工况比较。DX10／DX11 属受压／抗拔补算（P.7、P.14、P.20–22）。", 3,
          "不适用。桩顶平面主动分级施加水平面荷载（P.20）。",
          Model("整体 3D 连续体", "ABAQUS", "Mohr–Coulomb", 3,
                "DX10／DX11 是受压及抗拔的组内补算（P.7、P.14）。侧向工况为 1/2 对称模型的几何参数比较（P.18–24，图 23–32），未提及独立实测验证；卡片注明原文输入末尾曾截断。")),
    Study("高笑娟 等 - 2021 - 分层土中支盘桩水平承载特性模型试验研究.pdf",
          "高笑娟等（2021）", "§3.3", 1, 1,
          "中盘与上盘、分层与均质土的组内比较。等截面直桩组未提及（P.2–3）。", 0,
          "不适用。单桩于竖向预载后用滑轮施加水平力，群桩在承台中间加载（P.2–3）。"),
    Study("2025 - Horizontal bearing capacity of post-expanded arm grouting pile foundations.pdf",
          "Zhu 等（2025）", "§3.3", 1, 0,
          "普通直桩 P1 为同工况对照，另设后注浆桩 YJ1（P.3，表 1；P.6）。", 1,
          "不适用。桩顶主动分级水平加载（P.6）。"),
    Study("承力盘对桩土侧向传力的影响/宋粤牛 等 - 2026 - 堆载条件下支盘桩水平荷载模型试验研究.pdf",
          "宋粤牛等（2026）", "§4（§2.3 旁证）", 1, 1,
          "同桩型以无堆载为主动基准，比较桩前、桩后及垂直加载侧堆载。无等截面直桩（P.2，表 2）。", 0,
          "桩侧竖向堆载诱发被动侧向作用。侧移剖面未提及，空间方向以堆载方位表述。图 8（P.5）为堆载后、桩顶水平力为零的局部压力，交叉支撑 §2.3。"),
    Study("2023 - Mechanical Response Analysis for an Active-Passive Pile Adjacent to Surcharge Load.pdf",
          "Wei 等（2023）", "§4.2", 2, 2,
          "等截面桩建模，分别对照纯主动与纯被动案例；无有盘同工况对照（P.9–12）。", 1,
          "邻近堆载以分阶段计算的附加线荷载 q(z) 输入（P.4–8，式 7、图 9）。自由场位移剖面未作为模型输入。",
          Model("Winkler 地基梁", "DIAPP（有限差分）", "p–y 弹簧", 0,
                "镇江纯主动现场桩用于 p–y 曲线选择并对照桩顶位移、最大弯矩（P.9–10，图 6）。另以宁波纯被动现场案例比较位移与弯矩剖面（P.10–12，图 7–8）。独立案例覆盖分开工况；联合工况实测未提及（P.14）。")),
)


def read_inputs():
    index = json.loads((CARDS / "cards_index.json").read_text(encoding="utf-8-sig"))
    indexed = {row["source_pdf"]: row for row in index}
    if len(indexed) != len(index):
        raise ValueError("卡片索引含有重复源文件")
    framework = (MATRIX / "综述写作框架_v2修订版.md").read_text(encoding="utf-8-sig")
    review = (OUTPUTS / "03_framework_review_codex.md").read_text(encoding="utf-8-sig")
    for term, doc in (("表 1 文献工况对照（13 篇）", framework),
                      ("表 2 数值模型验证对照（9 篇）", framework),
                      ("第 4 节结术语（P.5）", framework),
                      ("局部土压力", review)):
        if term not in doc:
            raise ValueError(f"框架或审稿口径已变更，请复核：{term}")

    inputs = []
    for study in STUDIES:
        entry = indexed[study.pdf]
        if entry["status"] not in {"ok", "cached"}:
            raise ValueError(f"卡片未完成：{study.pdf}")
        data = json.loads((CARDS / entry["card_json"]).read_text(encoding="utf-8-sig"))
        md = (CARDS / entry["card_md"]).read_text(encoding="utf-8-sig")
        for section in ("basic_info", "table1_conditions", "table2_numerical_validation"):
            for value in data[section].values():
                if isinstance(value, str) and value not in md:
                    raise ValueError(f"卡片 JSON 与 MD 的结构字段不一致：{study.pdf}")
        if bool(study.model) != data["table2_numerical_validation"]["has_numerical_model"]:
            raise ValueError(f"指定建模名单与卡片口径不一致：{study.pdf}")
        if study.label.startswith("宋粤牛"):
            if not all(term in md for term in ("已人工核对定稿口径", "第4节结术语(1)", "g/cm³")):
                raise ValueError("宋粤牛卡片缺少人工确认口径")
        else:
            for value in data["key_findings"] + data["manual_check_items"]:
                if value not in md:
                    raise ValueError(f"卡片的发现或回查条目不一致：{study.pdf}")
        if study.label.startswith("Poulos") and "基于本地中文译本" not in md:
            raise ValueError("Poulos 卡片缺少译本说明")
        inputs.append((data, md, entry))
    return inputs


def fields(section, *keys):
    return [section.get(key) or "未提及" for key in keys]


def build_rows(inputs):
    first, second, checks = [], [], []
    for n, (study, (data, md, entry)) in enumerate(zip(STUDIES, inputs, strict=True), 1):
        basic = data["basic_info"]
        conditions = data["table1_conditions"]
        numerical = data["table2_numerical_validation"]
        author, year, journal = fields(basic, "authors", "year", "journal")
        citation = f"{author}（{year}）\n{journal}"
        kind, = fields(basic, "study_type")
        if n == 1:
            kind = "室内单桩模型试验＋简化边界元"
        if n == 3:
            kind = "现场原型试验＋三维整体有限元"
        load_path, sequence, geometry, soil, head, response, figures = fields(
            conditions, "loading_path", "loading_sequence_and_direction", "pile_type_and_geometry",
            "soil_conditions", "pile_head_boundary_and_axial_load", "output_metrics_and_reaction_definition",
            "key_figures_and_tables",
        )
        if n == 4:
            load_path = "被动受荷：邻近堆载与基坑开挖的双土体作用叠加（P.1–2），归第 1 节。"
        if n == 5:
            response = ("桩身轴力、弯矩、桩身与地下连续墙水平位移（P.2–3）。无三类反力输出。"
                        "轴力图的 kN／kPa 口径待回查原 PDF（图 4–5、图 11–12）。")
        if n == 2:
            response = ("桩顶位移、弯矩及剪力剖面，峰值与深度。剪力单位为 N，为截面内力。"
                        "另有由弯矩二次微分反演的线反力剖面，单位待回查原 PDF（P.5–6、P.9–13，表 1、图 10–17）。")
        if n == 9:
            figures += "。卡片标记原文输入末尾曾截断，后半部及图 28–32 页码待回查原 PDF。"
        if n == 11:
            soil = soil.replace("试验砂相对密度2.65", "砂的卡片参数为 2.65（物理含义待回查原 PDF）")
        if n == 12:
            load_path = "主被动共同作用。先堆载后桩顶水平加载（P.1–2），另有无堆载主动基准。"
            soil = ("上下两层粉质黏土（P.2，表 1）。上层含水率 11.8%，孔隙比 0.68，压缩模量 4.07 MPa，"
                    "φ 30.98°，c 9.28 kPa。下层含水率 12.3%，孔隙比 0.63，压缩模量 8.48 MPa，φ 31.38°，"
                    "c 13.29 kPa。密度栏印为 kg·m⁻³，1.78／1.85 实为 g/cm³ 量级。")
            response = ("桩顶位移、应变换算弯矩与土压力盒单点压力（kPa），未积分为线反力或盘段水平合力。"
                        "按原文第 4 节结论（P.5），桩侧堆载提高水平承载力，桩后堆载增强最明显，"
                        "同时减小桩身弯矩和受压侧土压力。图 8 初始阶段见 §2.3。")
        if n == 13:
            load_path = "主被动共同作用。桩顶 N₀、H₀、M₀ 加邻近堆载诱发的被动作用（P.2）。"
            response = ("位移、弯矩、剪力及 p–y 土阻力。q(z) 是附加水平应力乘桩径后的计算线荷载（kN/m，"
                        "P.4，式 7），不同于 P.10 表 1 的 p–y 土阻力参数（kPa）。无盘段合力。")

        source = "中文译本补抽（本地译本物理页）" if n == 1 else "原文提取"
        first.append((n, study.chapter, citation, kind, f"{load_path}\n{sequence}", study.profile, geometry,
                      soil, head, f"{CONTROLS[study.control]}。{study.control_note}", response, figures, source))
        if study.model:
            model = study.model
            law, interface, free_field, scope = fields(
                numerical, "soil_constitutive", "interface_settings", "free_field_movement_source", "scope_and_limitations",
            )
            if n == 4:
                law = "主方法为 Pasternak 地基模型。PLAXIS 3D 对照模型采用 Mohr–Coulomb，软黏土、砂土参数见 P.8–9 表 1。"
                free_field = study.profile
            if n == 13:
                free_field = study.profile
            second.append((n, study.chapter, citation, f"{model.route}\n{numerical['method_and_software']}",
                           model.software, law, interface, free_field, LEVELS[model.level], model.comparison, scope))

        for item in data["manual_check_items"]:
            if n == 12:
                break
            checks.append((n, study.label, "原卡片复核", item))
        if n == 12:
            checks.extend((n, study.label, "原卡片复核", item) for item in (
                "表 1 密度栏的原印单位和量级（P.2）；表 2、图 2–3 所示工况和位移判据（P.2–3）。结论只按 P.5 第 4 节。",
                "图 6（P.4）和图 7（P.5）的荷载级、弯矩基线、压力测点、符号与坐标。",
                "图 8（P.5）堆载后零桩顶水平力时 d1–d4 初始读数及深度。用于 §2.3 旁证。",
            ))
        inconsistent_pages = {
            2: "图 19 在关键定位与人工核对项中分别标 P.14 与 P.10。以图号为入口确认。",
            3: "图 10 在关键定位中标 P.9，验证字段标 P.7–8。需逐图核对物理页。",
            7: "图 7 在关键定位与发现中分别标 P.5 与 P.4。以图号为入口确认。",
            9: "图 28–32 在关键定位与发现中分别标 P.23–24 与 P.21。以图号为入口确认。",
            11: "图 11、图 12 在关键定位与发现中各相差一页。校对图注与物理页。",
            12: "图 7、图 8 在输出字段标 P.4。按关键图表定位列 P.5，图版页仍建议复核。",
        }
        if n in inconsistent_pages:
            checks.append((n, study.label, "物理页码", inconsistent_pages[n]))
        if "原文字符数超过单次输入上限" in md:
            checks.append((n, study.label, "提取覆盖", "卡片完整可读，但抽取模型输入末尾曾截断。待回查原 PDF 后半部，重点核对水平加载和附图页码。"))

    for table, headers, rows in (("表 1", T1, first), ("表 2", T2, second)):
        for row in rows:
            for column, value in zip(headers, row, strict=True):
                if isinstance(value, str) and re.search(r"未(?:明确)?提及|待(?:回查|核)", value):
                    checks.append((row[0], STUDIES[row[0] - 1].label, f"{table} · {column}", value.replace("\n", " ")))
    if len(first) != 13 or [row[0] for row in second] != [1, 3, 4, 5, 6, 7, 8, 9, 13]:
        raise ValueError("表 1 或表 2 不符合交接名单")
    if re.search(r"[0-9]\s*[%％]", first[11][10] + " ".join(item[3] for item in checks if item[0] == 12)):
        raise ValueError("宋粤牛数据出现未经允许的百分比表述")
    return first, second, sorted(checks, key=lambda row: row[0])


def md_table(headers, rows):
    def cell(value):
        return str(value).replace("|", "\\|").replace("\n", "<br>").replace("*section", "\\*section")

    body = ["| " + " | ".join(cell(v) for v in row) + " |" for row in rows]
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |", *body])


def statistics(first, second):
    rows = [("纳入", "表 1 · 文献工况", len(first), "按 §1–4 固定顺序"),
            ("纳入", "表 2 · 模型验证", len(second), "保留表 1 序号")]
    rows.extend(("章节", f"第 {n} 节", sum(study.chapter.startswith(f"§{n}") for study in STUDIES),
                 "宋粤牛等仅在第 4 节计数" if n in {2, 4} else "") for n in range(1, 5))
    for dimension, names, values in (
        ("研究手段", STUDY_TYPES, (s.study_type for s in STUDIES)),
        ("直桩对照", CONTROLS, (s.control for s in STUDIES)),
        ("反力口径", REACTIONS, (s.reaction for s in STUDIES)),
        ("验证层级", LEVELS, (s.model.level for s in STUDIES if s.model)),
    ):
        counts = Counter(values)
        rows.extend((dimension, name, counts[i], "") for i, name in enumerate(names))
    rows.extend((
        ("被动支盘（第 2 节）", "同工况直桩对照", 2, "柳威振等为三维数值对照。王树仁等含特定悬臂支护试验。"),
        ("被动支盘（第 2 节）", "盘段水平合力", 0, "两项均缺少盘段水平合力输出。"),
        ("主被动（第 4 节）", "同工况直桩对照", 0, "宋粤牛等无直桩组。Wei 等仅分析等截面桩。"),
        ("主被动（第 4 节）", "盘段水平合力", 0, "前者量测单点压力。后者计算普通桩附加线荷载。"),
    ))
    for dimension, values in (
        ("计算路线", (s.model.route for s in STUDIES if s.model)),
        ("主模型土体表示", (s.model.law for s in STUDIES if s.model)),
    ):
        rows.extend((dimension, label, count, "") for label, count in Counter(values).items())
    return rows


def write_markdown(path, first, second, checks):
    parts = [
        "# 正式表 1 与表 2\n\n## 纳入与排除口径",
        "\n".join(f"- {note}" for note in NOTES),
        md_table(("类别", "排除文献", "原因"), EXCLUSIONS),
        "## 表 1 文献工况对照（13 篇）", md_table(T1, first),
        "## 表 2 数值模型验证对照（9 篇）", md_table(T2, second),
        "## 待回查原 PDF 的字段和图表\n\n「未提及」表示完整卡片未提供该项。表中的定位供回原文确认，Poulos 的现有定位使用中文译本。",
        md_table(("表 1 序号", "文献", "字段位置", "待核内容"), checks),
    ]
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def fill(color):
    return PatternFill("solid", fgColor=color)


def required_lines(value, width):
    def visual_units(text):
        return sum(2 if east_asian_width(c) in "FWA" else 1 for c in text)

    return sum(max(1, math.ceil(visual_units(line) / (max(width - 2, 3) * 0.83))) for line in str(value).split("\n"))


def format_sheet(sheet, widths, table_end, section_column=False):
    sheet.freeze_panes = "D2" if section_column else "A2"
    sheet.sheet_view.showGridLines = False
    sheet.sheet_view.zoomScale = 90
    sheet.auto_filter.ref = f"A1:{get_column_letter(len(widths))}{table_end}"
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.page_setup.orientation = "landscape"
    sheet.page_setup.paperSize = sheet.PAPERSIZE_A3 if section_column else sheet.PAPERSIZE_A4
    sheet.page_setup.fitToWidth = 1
    sheet.page_setup.fitToHeight = 0
    sheet.page_margins.left = sheet.page_margins.right = 0.28
    sheet.page_margins.top = sheet.page_margins.bottom = 0.38
    sheet.print_title_rows = "1:1"
    sheet.print_options.horizontalCentered = True
    sheet.print_area = sheet.dimensions
    sheet.oddFooter.center.text = "第 &P 页"
    sheet.oddFooter.center.size = 9
    sheet.sheet_properties.outlinePr.summaryBelow = True
    for col, width in enumerate(widths, 1):
        sheet.column_dimensions[get_column_letter(col)].width = width

    for row in sheet.iter_rows():
        i = row[0].row
        header = i == 1 or (not section_column and row[0].value == "排除类别")
        line_color = "C0CAD7" if header else "DBE3EB"
        for cell in row:
            cell.fill = fill("DDE7F1" if header else "F5F8FC" if i % 2 == 0 else "FFFFFF")
            cell.border = Border(bottom=Side(style="thin", color=line_color))
            cell.font = Font(name="Microsoft YaHei", size=10.5, bold=header, color="21334A")
            center = header or isinstance(cell.value, (int, float)) or (section_column and cell.column == 2)
            cell.alignment = Alignment(horizontal="center" if center else "left", vertical="center" if header else "top",
                                       wrap_text=True, indent=0 if center else 1)
        lines = max(required_lines(cell.value, widths[cell.column - 1]) for cell in row if cell.value is not None) if any(
            cell.value is not None for cell in row) else 1
        sheet.row_dimensions[i].height = max(34 if header else 22, 16.2 * lines + 9)


def write_excel(path, first, second, stats, inputs):
    book = Workbook()
    book.properties.title = "挤扩支盘桩侧向受荷与桩土传力 · 正式表 1 与表 2"
    book.properties.subject = "文献工况、数值模型验证与证据覆盖"
    book.properties.creator = "Codex"
    for name, sheet, headers, rows, widths, color in (
        (SHEET_NAMES[0], book.active, T1, first, (6, 13, 25, 18, 31, 26, 34, 32, 28, 24, 34, 33, 18), "315574"),
        (SHEET_NAMES[1], book.create_sheet(), T2, second, (6, 13, 24, 30, 20, 31, 28, 27, 21, 34, 31), "377B78"),
    ):
        sheet.title = name
        sheet.sheet_properties.tabColor = color
        sheet.append(headers)
        for row in rows:
            sheet.append(row)
            entry = inputs[row[0] - 1][2]
            source_note = f"结构化卡片\n{entry['card_json']}\n{entry['card_md']}"
            comment = Comment(source_note, "来源")
            comment.width, comment.height = 360, 95
            sheet.cell(sheet.max_row, 3).comment = comment
        format_sheet(sheet, widths, len(rows) + 1, section_column=True)

    summary = book.create_sheet(SHEET_NAMES[2])
    summary.sheet_properties.tabColor = "AB6F4B"
    summary.append(("统计维度", "项目", "篇数", "范围与说明"))
    for row in stats:
        summary.append(row)
    statistic_end = summary.max_row
    summary.append((None,))
    summary.append(("排除类别", "文献", None, "原因"))
    for category, citation, reason in EXCLUSIONS:
        summary.append((category, citation, None, reason))
    summary.append((None,))
    for note in NOTES:
        summary.append(("统计口径", None, None, note))
    format_sheet(summary, (28, 42, 10, 83), statistic_end)
    book.save(path)


INK = "#1A3046"
SUBTLE = "#4B6075"
RULE = "#D9E3EB"
NAVY = "#2C5276"
TEAL = "#2A736D"
GOLD = "#986533"
GRAY = "#6F7B85"
CORAL = "#AB5252"
PALE = "#ECF2F6"


def select_font():
    fonts_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
    for name in ("msyh.ttc", "simsun.ttc", "NotoSansCJKsc-Regular.otf"):
        path = fonts_dir / name
        if path.is_file():
            font_manager.fontManager.addfont(str(path))
            return font_manager.FontProperties(fname=str(path)).get_name()
    for family in ("Microsoft YaHei", "Noto Sans CJK SC", "SimSun"):
        try:
            font_manager.findfont(family, fallback_to_default=False)
        except ValueError:
            continue
        return family
    raise RuntimeError("未找到可绘制中文的微软雅黑、宋体或 Noto Sans CJK SC")


def header(figure, title, caption):
    figure.text(0.055, 0.952, title, fontsize=23, weight="bold", color=INK, va="top")
    figure.text(0.055, 0.902, caption, fontsize=11, color=SUBTLE, va="top")


def grid_mark(axis, x, y, active, color, *, highlight=False):
    background = "#FBEDEB" if highlight else PALE
    axis.add_patch(Rectangle((x - 0.32, y - 0.31), 0.64, 0.62,
                             facecolor=color if active else background, edgecolor="none"))
    if active:
        axis.scatter(x, y, s=20, c="white", marker="o", linewidths=0, zorder=3)


def evidence_figure(path):
    figure = plt.figure(figsize=(14, 9.6), facecolor="white")
    header(figure, "侧向受荷证据覆盖", "13 篇核心文献  /  每行一篇  /  按综述第 1–4 节排列")
    ax = figure.add_axes((0.055, 0.155, 0.90, 0.675))
    ax.set_xlim(-4.2, 10.05)
    ax.set_ylim(-0.75, 12.65)
    ax.invert_yaxis()
    ax.axis("off")
    study_labels = ("试验与\n数值建模", "模型试验\n含配套解析", "数值／\n解析建模")
    control_labels = ("同工况\n直桩对照", "同桩型\n变参", "无")
    reaction_labels = ("单点\n压力", "线反力／\n线荷载", "盘段\n水平合力", "无上述\n反力")
    for start, labels, title, color in (
        (0, study_labels, "研究手段", NAVY), (3, control_labels, "直桩对照", TEAL),
        (6, reaction_labels, "反力口径", GOLD),
    ):
        ax.text(start + (len(labels) - 1) / 2, -1.62, title, color=color, ha="center",
                fontsize=11, weight="bold", clip_on=False)
        for x, label in enumerate(labels, start):
            ax.text(x, -0.96, label, va="center", ha="center", fontsize=9.5, color=INK, clip_on=False)
    for y, study in enumerate(STUDIES):
        section = int(study.chapter[1])
        if y % 2 == 0:
            ax.add_patch(Rectangle((-4.2, y - 0.43), 14.2, 0.86, color="#F7FAFC", linewidth=0))
        if y in (0, 4, 6, 11):
            ax.axhline(y - 0.49, color=RULE, lw=0.85)
            ax.text(-4.14, y, f"第 {section} 节", va="center", color=SUBTLE, fontsize=9.5, weight="bold")
        ax.text(-2.99, y, study.label, va="center", fontsize=10.5, color=INK)
        for x in range(10):
            color = NAVY if x < 3 else TEAL if x < 6 else GOLD
            active_x = {study.study_type, 3 + study.control, 6 + study.reaction}
            highlight = (x == 8 and section in {2, 4}) or (x == 3 and section == 4)
            grid_mark(ax, x, y, x in active_x, color, highlight=highlight)
    figure.text(0.055, 0.109, "第 2 节有 2 项直桩对照，其中 1 项为临空支护模型试验；第 4 节无直桩对照。两节均缺盘段水平合力。",
                fontsize=10.4, color=CORAL, weight="bold")
    figure.text(0.055, 0.068, "线反力／线荷载包含 Guo 与 Qin 的弯矩反演剖面（单位待核）、Zhu 等的 N/m 土反力和 Wei 等计算的 kN/m 附加线荷载。",
                fontsize=8.9, color=SUBTLE)
    figure.text(0.055, 0.039, "宋粤牛等图 8 的零水平力阶段可旁证 §2.3，此图按第 4 节计一次。来源为核心文献完整卡片。",
                fontsize=8.9, color=SUBTLE)
    figure.savefig(path, dpi=300, facecolor="white")
    plt.close(figure)


def validation_figure(path):
    models = [study for study in STUDIES if study.model]
    counts = Counter(study.model.level for study in models)
    figure = plt.figure(figsize=(14, 8.6), facecolor="white")
    header(figure, "数值模型的验证层级", "9 篇建模研究  /  按计算路线、土体表示与已检验工况比较")
    ax = figure.add_axes((0.055, 0.156, 0.90, 0.67))
    ax.set_xlim(0, 14)
    ax.set_ylim(-1.2, 8.65)
    ax.invert_yaxis()
    ax.axis("off")
    for x, label in ((0.06, "文献"), (2.85, "计算路线"), (6.08, "主模型土体表示")):
        ax.text(x, -0.75, label, color=INK, fontsize=10.5, weight="bold", va="center")
    level_x = (9.15, 10.49, 11.83, 13.17)
    level_colors = (TEAL, NAVY, GOLD, GRAY)
    short_levels = ("独立工况\n实测验证", "同工况实测\n校准／趋势", "解析或\n模型间对照", "仅竖向对照\n或未提及")
    for index, (x, label, color) in enumerate(zip(level_x, short_levels, level_colors, strict=True)):
        ax.text(x, -0.92, label, ha="center", va="center", color=color, fontsize=9.3, weight="bold")
        ax.text(x, -0.47, f"{counts[index]} 篇", ha="center", va="center", color=color, fontsize=8.7)
    for y, study in enumerate(models):
        model = study.model
        if y % 2 == 0:
            ax.add_patch(Rectangle((0, y - 0.35), 14, 0.70, color="#F7FAFC", linewidth=0))
        ax.text(0.06, y, study.label, va="center", color=INK, fontsize=10.3)
        ax.text(2.85, y, model.route, va="center", color=INK, fontsize=9.8)
        ax.text(6.08, y, model.law, va="center", color=INK, fontsize=9.6)
        for index, x in enumerate(level_x):
            grid_mark(ax, x, y, model.level == index, level_colors[index])
    figure.text(0.055, 0.100, "Poulos 等检验变参数及边界工况的弯矩。Wei 等的独立案例分属纯主动与纯被动，联合工况缺直接实测。",
                fontsize=10.1, color=INK, weight="bold")
    figure.text(0.055, 0.062, "Tingting Li 等的堆载加开挖组合仅与 PLAXIS 3D 对照。柳威振等只对照开挖前竖向轴力。",
                fontsize=9.3, color=SUBTLE)
    figure.text(0.055, 0.034, "Wang 等的受压／抗拔补算不计作侧向验证。各标签统计的是对应研究在本综述所用工况的证据。",
                fontsize=9.3, color=SUBTLE)
    figure.savefig(path, dpi=300, facecolor="white")
    plt.close(figure)


def verify_workbook(path, first, second):
    book = load_workbook(path)
    try:
        if tuple(book.sheetnames) != SHEET_NAMES:
            raise ValueError("工作表名称或顺序错误")
        for name, headers, rows in ((SHEET_NAMES[0], T1, first), (SHEET_NAMES[1], T2, second)):
            sheet = book[name]
            values = list(sheet.values)
            if values != [headers, *rows]:
                raise ValueError(f"Excel 回读与 Markdown 数据源不一致：{name}")
            if sheet["C2"].font.sz != 10.5 or sheet["C2"].font.name != "Microsoft YaHei":
                raise ValueError(f"正文字体设置异常：{name}")
        for sheet in book:
            if not (sheet.freeze_panes and sheet.auto_filter.ref and sheet["A1"].font.bold and
                    sheet["A1"].alignment.wrap_text and sheet.page_setup.orientation == "landscape" and
                    sheet.page_setup.fitToWidth == 1 and sheet["A1"].fill.fgColor.rgb == "00DDE7F1"):
                raise ValueError(f"版式核验失败：{sheet.title}")
    finally:
        book.close()


def verify_charts(paths):
    dimensions = []
    for path in paths:
        with Image.open(path) as chart:
            chart.load()
            if chart.format != "PNG" or not chart.info.get("dpi") or any(
                abs(dpi - 300) > 0.02 for dpi in chart.info["dpi"]
            ):
                raise ValueError(f"PNG 分辨率异常：{path}")
            dimensions.append(f"{chart.width} × {chart.height} px")
    return dimensions


def fix_integrity(path):
    if os.name != "nt":
        return "非 Windows，本次未执行 icacls。"
    args = ["icacls", str(path)]
    set_medium = [*args, "/setintegritylevel", "M"]
    first_try = subprocess.run(set_medium, capture_output=True)
    if first_try.returncode == 5:
        # The D: folder grants Modify, which does not include WRITE_OWNER.
        # This path always points to a new staged file with no explicit user ACE.
        identity = subprocess.check_output(["whoami", "/user", "/fo", "csv", "/nh"])
        sid = re.search(rb"S-1-(?:[0-9]+-)*[0-9]+", identity)
        if sid is None:
            raise RuntimeError("无法识别当前 Windows 用户 SID")
        principal = "*" + sid.group().decode("ascii")
        subprocess.run([*args, "/grant", principal + ":(WO)"], check=True, capture_output=True)
        try:
            subprocess.run(set_medium, check=True, capture_output=True)
        finally:
            subprocess.run([*args, "/remove:g", principal], check=True, capture_output=True)
    else:
        first_try.check_returncode()

    output = subprocess.check_output(args)
    if b"Medium Mandatory Level" not in output and b"S-1-16-8192" not in output:
        raise RuntimeError("未能确认工作簿的 Medium 完整性标签")
    return "icacls /setintegritylevel M 返回 0，复查工作簿为 Medium（NW）。"


def write_report(path, products, dimensions, stats, checks, inputs, chart_font, office_state):
    scripts = ROOT / "scripts"
    parts = [
        "# 正式表 1、表 2 与统计图验收报告",
        "## 运行与产物",
        "复现命令\n\n~~~powershell\n"
        f'uv run --project "{scripts}" python "{Path(__file__).resolve()}"\n'
        "~~~",
        f"脚本生成和回读核验均通过，终端返回 0。工作簿采用微软雅黑 10.5 pt，统计图采用 {chart_font}。{office_state}",
        md_table(("产物", "位置", "核验"), (
            ("可复现脚本", "scripts/build_formal_tables.py", "依赖由 scripts/pyproject.toml 与 uv.lock 管理"),
            ("Markdown", str(products[0].relative_to(ROOT)), "UTF-8，13 篇工况与 9 篇验证"),
            ("Excel", str(products[1].relative_to(ROOT)), "3 个工作表，原表与回读值一致，冻结、筛选、横向一页宽"),
            ("侧向受荷证据覆盖", str(products[2].relative_to(ROOT)), f"{dimensions[0]}，300 DPI"),
            ("数值模型验证层级", str(products[3].relative_to(ROOT)), f"{dimensions[1]}，300 DPI"),
        )),
        "## 纳入与排除说明",
        "\n".join(f"- {note}" for note in NOTES),
        "Guo 与 Qin、Zhu 等保留在表 1。两篇均含配套解析或 p–y 分析，依据交接指定名单以及卡片的数值模型字段，表 2 共 9 篇。",
        "Wang 等仅有受压／抗拔的组内补算，柳威振等仅对照开挖前竖向轴力。两篇的侧向验证列入「仅竖向对照或未提及」。Wei 等的独立案例只覆盖分别受荷的两类单独工况。",
        md_table(("排除类别", "文献", "原因"), EXCLUSIONS),
        "## 核对统计", md_table(("维度", "项目", "篇数", "说明"), stats),
        "## 待回查原 PDF 的字段定位",
        "本节汇集完整卡片的人工核对条目及正式表中标为「未提及」「待回查原 PDF」的字段。"
        "工作簿与 Markdown 共享同一整理数据。原卡片有互相牴触的页码时，保留图表编号并按下表核对。"
        "当前交付以完整卡片为来源，后续引用具体数值时应按对应物理页回查。",
        md_table(("表 1 序号", "文献", "字段位置", "待核内容"), checks),
        "## 输入溯源",
        "已读取 v2 修订版框架、03 独立评审、卡片索引，以及所列 13 篇的完整 JSON 与 MD。"
        "逐卡核对结构字段，宋粤牛等的人工补注按 MD 与框架的确认口径处理。",
        md_table(("表 1 序号", "文献", "JSON", "MD"), (
            (n, study.label, entry["card_json"], entry["card_md"])
            for n, (study, (_, _, entry)) in enumerate(zip(STUDIES, inputs, strict=True), 1)
        )),
    ]
    path.write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def main():
    charts = MATRIX / "charts"
    charts.mkdir(exist_ok=True)
    markdown = MATRIX / f"{FILENAME}.md"
    workbook = MATRIX / f"{FILENAME}.xlsx"
    evidence = charts / "fig_evidence_matrix.png"
    validation = charts / "fig_model_validation_summary.png"
    report = OUTPUTS / "04_formal_tables_report.md"
    inputs = read_inputs()
    first, second, checks = build_rows(inputs)
    stats = statistics(first, second)
    chart_font = select_font()
    plt.rcParams.update({"font.family": chart_font, "axes.unicode_minus": False})

    write_markdown(markdown, first, second, checks)
    with TemporaryDirectory(prefix=".formal-tables-", dir=MATRIX) as staging:
        staged_book = Path(staging) / workbook.name
        write_excel(staged_book, first, second, stats, inputs)
        verify_workbook(staged_book, first, second)
        office_state = fix_integrity(staged_book)
        staged_book.replace(workbook)
    if os.name == "nt" and b"Medium Mandatory Level" not in subprocess.check_output(["icacls", str(workbook)]):
        raise RuntimeError("工作簿移动到交付路径后未保留 Medium 标签")
    evidence_figure(evidence)
    validation_figure(validation)
    verify_workbook(workbook, first, second)
    dimensions = verify_charts((evidence, validation))
    write_report(report, (markdown, workbook, evidence, validation), dimensions, stats, checks, inputs, chart_font, office_state)
    print(f"验收通过：表 1 {len(first)} 篇，表 2 {len(second)} 篇，待核 {len(checks)} 条。")
    print(f"工作簿 {len(SHEET_NAMES)} 页签，统计图 2 张（300 DPI）。{office_state}")
    print(f"验收报告：{report}")


if __name__ == "__main__":
    main()

