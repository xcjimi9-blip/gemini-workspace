"""基于已提取的 PDF Markdown/表格，调用 DeepSeek API 批量生成综述初筛卡片与表1/表2汇总初稿。"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import sys
import time
from pathlib import Path
from typing import Any

from deepseek_client import chat_completion

# 路径默认常量
SCRIPTS_DIR = Path(__file__).resolve().parent
WORK_ROOT = SCRIPTS_DIR.parent
DEFAULT_EXTRACTED_DIR = WORK_ROOT / "04_Codex交接区" / "outputs" / "extracted_pdfs"
DEFAULT_OUTPUT_DIR = WORK_ROOT / "02_DeepSeek初筛卡片"

SYSTEM_PROMPT = """你是一位严谨的岩土工程学术文献信息抽取助手，正在协助整理《挤扩支盘桩侧向受荷与桩土传力研究进展》综述的结构化初筛卡片。

请严格遵守以下底线：
1. 仅根据提供的论文正文 Markdown（含 <!-- Page N --> 物理页码标记）和表格 Markdown 抽取信息，严禁编造、猜测或用外部常识补全原文未写明的数值、参数或结论。
2. 原文未提及的字段一律填写“未提及”；不适用（例如纯试验论文没有数值模型）填写“不适用”。
3. 凡涉及关键参数、工况、数值、图表和核心发现，必须在句末标注 PDF 物理页码与图表号，例如 [P.4] 或 [P.2, 表2]。
4. 记录土反力/土压力指标时，必须严格区分“单点土压力”“单位桩长土反力”“盘段接触力合力”或其他原始口径，并保留单位。
5. 只输出合法的 JSON 对象，不要输出 Markdown 代码块标记（不要 ```json）或任何额外解释文字。"""

USER_PROMPT_TEMPLATE = """请阅读下方文献的提取文本与表格，按指定 JSON 结构输出该文献的结构化初筛卡片（所有字符串值使用简体中文，专有名词/符号/单位保留原文）。

### 文献元信息
- 所属分类目录：{category}
- 源 PDF 文件名：{source_pdf}
- 总页数：{pages}

### 目标 JSON Schema（键名必须完全一致）
{{
  "basic_info": {{
    "authors": "作者列表（原文）",
    "year": "出版年份",
    "title": "论文标题",
    "journal": "期刊或来源",
    "study_type": "数值模拟 / 模型试验 / 离心试验 / 现场监测 / 综述 / 试验+数值（按实际填写）",
    "suggested_sections": ["建议对应的综述章节编号，如 0、1、2、3、4、5"],
    "relevance_note": "与本综述核心问题（侧向加载路径下承力盘对土反力与弯矩分布的影响及验证边界）的相关度一句话说明"
  }},
  "table1_conditions": {{
    "loading_path": "土体侧移(被动) / 桩顶水平荷载(主动) / 共同作用 / 竖向为主 / 其他（附简述与页码）",
    "loading_sequence_and_direction": "加载顺序与方向关系（如先堆载后桩顶加载、桩前/桩后堆载等，附页码）",
    "pile_type_and_geometry": "桩型（等截面直桩/挤扩支盘桩/分支桩/群桩等）、主桩径d、桩长L、盘径D、盘高、盘位、盘数、盘间距、盘面形状（附单位与页码）",
    "soil_conditions": "土层分布及关键物理力学参数（附页码）",
    "pile_head_boundary_and_axial_load": "桩头平动/转动约束、加载点高度、外加弯矩、是否含既有竖向荷载（附页码）",
    "control_group": "是否有同工况等截面直桩对照？对照条件是否一致（土层/主桩径/桩长/边界/荷载）？（附页码）",
    "output_metrics_and_reaction_definition": "主要输出指标（桩顶位移、弯矩剖面、剪力、土压力/盘段反力等），明确区分单点土压力、单位桩长土反力或盘段接触力合力（附页码与图表号）",
    "key_figures_and_tables": "最关键的图号/表号及物理页码清单"
  }},
  "table2_numerical_validation": {{
    "has_numerical_model": true,
    "method_and_software": "计算方法（简化地基梁/两阶段法/三维整体有限元等）及软件（附页码）",
    "soil_constitutive": "土体本构模型与核心参数（附页码）",
    "interface_settings": "桩土界面接触类型、摩擦系数/折减系数等设置（附页码）",
    "free_field_movement_source": "自由场侧移来源（装置给定/两阶段法输入/整体模型堆载或开挖诱发等，附页码）",
    "calibration_data": "模型校准采用了哪些试验或解析数据、校准了哪些指标（附页码）",
    "independent_validation": "是否用独立工况进行验证？验证了哪些指标？（附页码）",
    "scope_and_limitations": "计算条件限制与模型适用边界（附页码）"
  }},
  "key_findings": [
    "核心发现1（定量或定性结论，附物理页码与图表号）",
    "核心发现2",
    "核心发现3"
  ],
  "manual_check_items": [
    "建议人工精读时回到原 PDF 重点核对的图表、公式或数据细节1（附物理页码）",
    "建议人工精读重点核对项2"
  ]
}}

### 论文正文（含物理页码标记）
{text_content}

### 论文提取表格（如有）
{tables_content}
"""


def strip_json_fence(raw: str) -> str:
    """去除模型可能偶尔附带的 Markdown 代码块包裹。"""
    text = raw.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    return text


def format_card_markdown(record: dict[str, Any], data: dict[str, Any], truncated: bool) -> str:
    """将结构化 JSON 渲染为便于人工精读与核对的 Markdown 卡片。"""
    basic = data.get("basic_info", {})
    t1 = data.get("table1_conditions", {})
    t2 = data.get("table2_numerical_validation", {})
    findings = data.get("key_findings", [])
    checks = data.get("manual_check_items", [])

    sections = ", ".join(str(s) for s in basic.get("suggested_sections", [])) or "未提及"
    lines = [
        f"# {basic.get('title') or record['source_pdf']}",
        "",
        f"> **源文件**：`{record['source_pdf']}` | **分类**：{record['category']} | **总页数**：{record['pages']} | **建议对应章节**：第 {sections} 节",
    ]
    if truncated:
        lines.append("> **注意**：原文字符数超过单次输入上限，已对末尾做截断，请人工核对后半部分内容。")

    lines.extend(
        [
            "",
            "## 1. 基本信息",
            f"- **作者**：{basic.get('authors', '未提及')}",
            f"- **年份**：{basic.get('year', '未提及')}",
            f"- **期刊/来源**：{basic.get('journal', '未提及')}",
            f"- **研究类型**：{basic.get('study_type', '未提及')}",
            f"- **与综述相关性**：{basic.get('relevance_note', '未提及')}",
            "",
            "## 2. 表 1 口径：文献工况对照",
            f"- **加载路径**：{t1.get('loading_path', '未提及')}",
            f"- **加载顺序与方向**：{t1.get('loading_sequence_and_direction', '未提及')}",
            f"- **桩型与几何参数**：{t1.get('pile_type_and_geometry', '未提及')}",
            f"- **土层与参数**：{t1.get('soil_conditions', '未提及')}",
            f"- **桩头约束与竖向荷载**：{t1.get('pile_head_boundary_and_axial_load', '未提及')}",
            f"- **等截面直桩对照组**：{t1.get('control_group', '未提及')}",
            f"- **输出指标与反力口径**：{t1.get('output_metrics_and_reaction_definition', '未提及')}",
            f"- **关键图表定位**：{t1.get('key_figures_and_tables', '未提及')}",
            "",
            "## 3. 表 2 口径：数值模型验证对照",
            f"- **是否含数值模型**：{'是' if t2.get('has_numerical_model') else '否'}",
            f"- **计算方法与软件**：{t2.get('method_and_software', '不适用')}",
            f"- **土体本构**：{t2.get('soil_constitutive', '不适用')}",
            f"- **界面设置**：{t2.get('interface_settings', '不适用')}",
            f"- **自由场侧移来源**：{t2.get('free_field_movement_source', '不适用')}",
            f"- **校准数据**：{t2.get('calibration_data', '不适用')}",
            f"- **独立工况验证**：{t2.get('independent_validation', '不适用')}",
            f"- **适用范围与局限**：{t2.get('scope_and_limitations', '不适用')}",
            "",
            "## 4. 核心发现（带物理页码）",
        ]
    )
    for item in findings:
        lines.append(f"- {item}")

    lines.extend(["", "## 5. 建议人工精读重点核对项"])
    for item in checks:
        lines.append(f"- {item}")

    lines.append("")
    return "\n".join(lines)


def clean_cell(val: Any, max_len: int = 120) -> str:
    """清洗 Markdown 表格单元格中的换行和竖线。"""
    text = str(val or "未提及").replace("\r\n", " ").replace("\n", " ").replace("|", "｜").strip()
    if len(text) > max_len:
        text = text[: max_len - 1] + "…"
    return text


def process_one(
    record: dict[str, Any],
    extracted_dir: Path,
    output_dir: Path,
    model: str,
    overwrite: bool,
    max_chars: int = 105000,
) -> dict[str, Any]:
    """处理单篇文献并写出 .json 与 .md 卡片。"""
    text_rel = Path(record["text_md"])
    out_subdir = output_dir / text_rel.parent
    out_subdir.mkdir(parents=True, exist_ok=True)
    stem = text_rel.stem
    md_path = out_subdir / f"{stem}_card.md"
    json_path = out_subdir / f"{stem}_card.json"

    if not overwrite and md_path.exists() and json_path.exists():
        cached_data = json.loads(json_path.read_text(encoding="utf-8"))
        return {
            "source_pdf": record["source_pdf"],
            "category": record["category"],
            "card_md": str(md_path.relative_to(output_dir)).replace("\\", "/"),
            "card_json": str(json_path.relative_to(output_dir)).replace("\\", "/"),
            "status": "cached",
            "error": "",
            "data": cached_data,
        }

    text_content = (extracted_dir / text_rel).read_text(encoding="utf-8")
    tables_content = "（无单独提取表格）"
    if record.get("tables_md"):
        tables_path = extracted_dir / record["tables_md"]
        if tables_path.exists():
            tables_content = tables_path.read_text(encoding="utf-8")

    truncated = False
    if len(text_content) + len(tables_content) > max_chars:
        budget = max(20000, max_chars - min(len(tables_content), 25000))
        text_content = text_content[:budget] + "\n\n[...正文过长已截断...]"
        if len(tables_content) > 25000:
            tables_content = tables_content[:25000] + "\n\n[...表格过长已截断...]"
        truncated = True

    user_prompt = USER_PROMPT_TEMPLATE.format(
        category=record["category"],
        source_pdf=record["source_pdf"],
        pages=record["pages"],
        text_content=text_content,
        tables_content=tables_content,
    )

    last_error = ""
    for attempt in range(1, 4):
        try:
            raw = chat_completion(
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                model=model,
                temperature=0.1,
                max_tokens=4096,
                timeout=180,
            )
            parsed = json.loads(strip_json_fence(raw))
            json_path.write_text(
                json.dumps(parsed, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            md_path.write_text(
                format_card_markdown(record, parsed, truncated=truncated),
                encoding="utf-8",
            )
            return {
                "source_pdf": record["source_pdf"],
                "category": record["category"],
                "card_md": str(md_path.relative_to(output_dir)).replace("\\", "/"),
                "card_json": str(json_path.relative_to(output_dir)).replace("\\", "/"),
                "status": "ok",
                "error": "",
                "data": parsed,
            }
        except Exception as exc:
            last_error = f"尝试 {attempt} 失败: {exc}"
            if attempt < 3:
                time.sleep(2 * attempt)

    return {
        "source_pdf": record["source_pdf"],
        "category": record["category"],
        "card_md": "",
        "card_json": "",
        "status": "error",
        "error": last_error,
        "data": None,
    }


def write_summary(results: list[dict[str, Any]], output_dir: Path) -> None:
    """生成表 1 与表 2 汇总初稿以及 JSON 索引。"""
    index_records = [
        {k: v for k, v in r.items() if k != "data"}
        for r in results
    ]
    (output_dir / "cards_index.json").write_text(
        json.dumps(index_records, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    ok_items = [r for r in results if r["status"] in ("ok", "cached") and r["data"]]
    lines = [
        "# DeepSeek 文献初筛卡片汇总（表 1 与表 2 初稿）",
        "",
        f"> 生成范围：共 {len(ok_items)} 篇非扫描件原文（均需结合卡片中的物理页码回到原 PDF 核对后再定稿）。",
        "",
        "## 表 1 初稿：文献工况对照",
        "",
        "| 文献（年份/作者） | 建议章节 | 研究类型 | 加载路径 | 桩型与几何 | 桩头约束与竖向荷载 | 等截面直桩对照 | 核心输出与反力口径 | 卡片链接 |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for item in ok_items:
        d = item["data"]
        b = d.get("basic_info", {})
        t1 = d.get("table1_conditions", {})
        sec = ",".join(str(s) for s in b.get("suggested_sections", [])) or "-"
        label = f"{b.get('year', '-')} {clean_cell(b.get('authors', '-'), 24)}"
        link = f"[卡片]({item['card_md'].replace(' ', '%20')})"
        lines.append(
            "| "
            + " | ".join(
                [
                    clean_cell(label, 35),
                    clean_cell(sec, 12),
                    clean_cell(b.get("study_type"), 20),
                    clean_cell(t1.get("loading_path"), 45),
                    clean_cell(t1.get("pile_type_and_geometry"), 75),
                    clean_cell(t1.get("pile_head_boundary_and_axial_load"), 60),
                    clean_cell(t1.get("control_group"), 45),
                    clean_cell(t1.get("output_metrics_and_reaction_definition"), 75),
                    link,
                ]
            )
            + " |"
        )

    lines.extend(
        [
            "",
            "## 表 2 初稿：数值模型验证对照（仅含数值研究的文献）",
            "",
            "| 文献（年份/作者） | 方法与软件 | 土体本构 | 界面设置 | 自由场侧移来源 | 校准数据 | 独立工况验证 | 适用范围与局限 |",
            "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
    )
    for item in ok_items:
        d = item["data"]
        b = d.get("basic_info", {})
        t2 = d.get("table2_numerical_validation", {})
        if not t2.get("has_numerical_model"):
            continue
        label = f"{b.get('year', '-')} {clean_cell(b.get('authors', '-'), 24)}"
        lines.append(
            "| "
            + " | ".join(
                [
                    clean_cell(label, 35),
                    clean_cell(t2.get("method_and_software"), 50),
                    clean_cell(t2.get("soil_constitutive"), 55),
                    clean_cell(t2.get("interface_settings"), 55),
                    clean_cell(t2.get("free_field_movement_source"), 50),
                    clean_cell(t2.get("calibration_data"), 60),
                    clean_cell(t2.get("independent_validation"), 55),
                    clean_cell(t2.get("scope_and_limitations"), 65),
                ]
            )
            + " |"
        )

    lines.append("")
    (output_dir / "00_表1与表2汇总初稿.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="调用 DeepSeek API 批量抽取文献结构化卡片")
    parser.add_argument("--extracted-dir", type=Path, default=DEFAULT_EXTRACTED_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    parser.add_argument("--model", type=str, default="deepseek-chat")
    parser.add_argument("--limit", type=int, default=0, help="仅处理前 N 篇（0 表示全部）")
    parser.add_argument("--workers", type=int, default=4, help="并发线程数")
    parser.add_argument("--overwrite", action="store_true", help="覆盖已有卡片")
    args = parser.parse_args()

    manifest_path = args.extracted_dir / "manifest.json"
    if not manifest_path.exists():
        print(f"未找到 manifest.json: {manifest_path}", file=sys.stderr)
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    targets = [
        r
        for r in manifest
        if r.get("status") in ("ok", "cached") and r.get("suspected_scanned") is False
    ]
    if args.limit > 0:
        targets = targets[: args.limit]

    args.output_dir.mkdir(parents=True, exist_ok=True)
    print(f"待处理非扫描件原文: {len(targets)} 篇（模型: {args.model}，并发: {args.workers}）")

    results: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        future_map = {
            pool.submit(
                process_one,
                rec,
                args.extracted_dir,
                args.output_dir,
                args.model,
                args.overwrite,
            ): rec
            for rec in targets
        }
        for future in concurrent.futures.as_completed(future_map):
            res = future.result()
            results.append(res)
            print(f"[{res['status']}] {res['source_pdf']} {res['error']}")

    # 按原始顺序排列并输出汇总
    order = {r["source_pdf"]: idx for idx, r in enumerate(targets)}
    results.sort(key=lambda x: order.get(x["source_pdf"], 999))
    write_summary(results, args.output_dir)

    ok_cnt = sum(1 for r in results if r["status"] == "ok")
    cached_cnt = sum(1 for r in results if r["status"] == "cached")
    err_cnt = sum(1 for r in results if r["status"] == "error")
    print(f"完成：新抽取 {ok_cnt} 篇，缓存复用 {cached_cnt} 篇，失败 {err_cnt} 篇。")
    return 0 if err_cnt == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
