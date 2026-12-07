"""汇总工作区各阶段产物，生成供 HTML 看板渲染的统一状态文件 workflow_state.json。"""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote
from typing import Any

SCRIPTS_DIR = Path(__file__).resolve().parent
WORK_ROOT = SCRIPTS_DIR.parent
LEARN_ROOT = WORK_ROOT.parent

INDEX_MD = LEARN_ROOT / "综述所需文献" / "文献索引.md"
FRAMEWORK_MD = LEARN_ROOT / "综述写作框架.md"
MANIFEST_JSON = WORK_ROOT / "04_Codex交接区" / "outputs" / "extracted_pdfs" / "manifest.json"
CARDS_DIR = WORK_ROOT / "02_DeepSeek初筛卡片"
CARDS_INDEX_JSON = CARDS_DIR / "cards_index.json"
PROMPTS_DIR = WORK_ROOT / "04_Codex交接区" / "prompts"
OUTPUTS_DIR = WORK_ROOT / "04_Codex交接区" / "outputs"
MATRIX_DIR = WORK_ROOT / "03_矩阵与大纲"
DRAFT_DIR = WORK_ROOT / "05_成稿与核对"
STATE_JSON = MATRIX_DIR / "workflow_state.json"

LINK_RE = re.compile(r"\[原文 PDF\]\(([^)]+)\)")
DOI_RE = re.compile(r"DOI:\s*`([^`]+)`")


def file_mtime(path: Path) -> str:
    """返回文件最后修改时间（本地时间），不存在时返回空字符串。"""
    if not path.exists():
        return ""
    return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M")


def build_agents_and_handoffs(
    counts: dict[str, int],
    prompt_files: list[str],
    matrix_files: list[str],
    draft_files: list[str],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """基于工作区真实文件与产物时间戳，生成各 Agent 任务进展与跨 Agent 交接时间线。"""
    deepseek_client = SCRIPTS_DIR / "deepseek_client.py"
    extract_pdfs_script = SCRIPTS_DIR / "extract_pdfs.py"
    extract_cards_script = SCRIPTS_DIR / "extract_cards.py"
    render_script = SCRIPTS_DIR / "render_dashboard.py"
    publish_script = SCRIPTS_DIR / "publish_dashboard.py"
    report_pdf = OUTPUTS_DIR / "01_extract_pdfs_report.md"
    report_dash = OUTPUTS_DIR / "02_dashboard_report.md"
    summary_md = CARDS_DIR / "00_表1与表2汇总初稿.md"
    pages_dist_index = OUTPUTS_DIR / "pages_dist" / "index.html"

    def make_agent(
        agent_id: str,
        name: str,
        role: str,
        theme: str,
        tasks: list[dict[str, Any]],
    ) -> dict[str, Any]:
        done_n = sum(1 for t in tasks if t["status"] == "done")
        in_prog = [t for t in tasks if t["status"] == "in_progress"]
        pending = [t for t in tasks if t["status"] == "pending"]
        total_n = len(tasks)
        pct = round(done_n / total_n * 100) if total_n else 0
        if in_prog:
            state = "active"
            state_label = "进行中"
            current_focus = in_prog[0]["title"]
        elif done_n == total_n and total_n > 0:
            state = "done"
            state_label = "本阶段完成"
            current_focus = "当前轮次任务已全部交付"
        else:
            state = "standby"
            state_label = "待命 / 随时触发"
            current_focus = pending[0]["title"] if pending else "等待下一轮任务"
        return {
            "id": agent_id,
            "name": name,
            "role": role,
            "theme": theme,
            "state": state,
            "state_label": state_label,
            "done_tasks": done_n,
            "total_tasks": total_n,
            "progress_pct": pct,
            "current_focus": current_focus,
            "tasks": tasks,
        }

    antigravity_tasks = [
        {
            "title": "初始化工作区与零依赖 DeepSeek 客户端",
            "status": "done" if deepseek_client.exists() else "pending",
            "detail": "建立 02–05 标准目录并实测 DeepSeek API 连通性",
            "artifact": "scripts/deepseek_client.py",
            "time": file_mtime(deepseek_client),
        },
        {
            "title": "核对写作框架与 22 篇文献索引缺口",
            "status": "done" if INDEX_MD.exists() and FRAMEWORK_MD.exists() else "pending",
            "detail": f"识别 {counts['missing_pdf']} 篇缺 PDF、{counts['suspected_scanned']} 篇扫描件及王胜 2022 对应关系",
            "artifact": "../综述所需文献/文献索引.md",
            "time": file_mtime(INDEX_MD),
        },
        {
            "title": "编写 Codex 提示词并验收 PDF 提取与看板",
            "status": "done" if report_pdf.exists() and report_dash.exists() else "in_progress",
            "detail": f"归档 {len(prompt_files)} 份交接提示词，抽检宋粤牛/Wang 表格并验收离线看板",
            "artifact": "04_Codex交接区/prompts/",
            "time": file_mtime(report_dash) or file_mtime(report_pdf),
        },
        {
            "title": "构建全流程状态聚合与 Cloudflare 自动发布",
            "status": "done" if publish_script.exists() and pages_dist_index.exists() else "in_progress",
            "detail": "实现 workflow_state.json 自动聚合与一键推送 100233683.xyz",
            "artifact": "scripts/publish_dashboard.py",
            "time": file_mtime(pages_dist_index) or file_mtime(publish_script),
        },
        {
            "title": "对照原文逐条核验表 1 / 表 2 关键数值与引用",
            "status": "done" if draft_files else "in_progress",
            "detail": "宋粤牛 2026 已按原文结论定稿；4 篇缺 PDF 已按决策掠过；待随精读核验其余卡片",
            "artifact": "05_成稿与核对/",
            "time": file_mtime(summary_md),
        },
    ]

    deepseek_tasks = [
        {
            "title": "DeepSeek API 连通性与零依赖通道验证",
            "status": "done" if deepseek_client.exists() else "pending",
            "detail": "通过标准库直连 api.deepseek.com（deepseek-chat）",
            "artifact": "scripts/deepseek_client.py",
            "time": file_mtime(deepseek_client),
        },
        {
            "title": f"批量抽取 {counts['cards_done']} 篇结构化初筛卡片（含 Poulos 1995 译本）",
            "status": "done" if counts["cards_done"] >= counts["extracted_ok"] and counts["cards_done"] > 0 else "in_progress",
            "detail": "按表 1/表 2 口径抽取工况、几何参数、反力定义与物理页码",
            "artifact": "02_DeepSeek初筛卡片/cards_index.json",
            "time": file_mtime(CARDS_INDEX_JSON),
        },
        {
            "title": "生成表 1（工况）与表 2（模型验证）汇总初稿",
            "status": "done" if summary_md.exists() else "pending",
            "detail": f"汇总 {counts['cards_done']} 篇文献，覆盖 {counts['has_numerical_model']} 篇含数值模型研究",
            "artifact": "02_DeepSeek初筛卡片/00_表1与表2汇总初稿.md",
            "time": file_mtime(summary_md),
        },
        {
            "title": "扫描件译本补抽与缺 PDF 处理",
            "status": "done" if counts["cards_done"] > counts["extracted_ok"] else "pending",
            "detail": "Poulos 1995 译本已补抽；4 篇缺 PDF 已掠过；仅 1997 译本无文本层（按需 OCR 或人工摘录）",
            "artifact": "02_DeepSeek初筛卡片/cards_index.json",
            "time": file_mtime(CARDS_INDEX_JSON),
        },
    ]

    codex_tasks = [
        {
            "title": "开发 extract_pdfs.py 并完成全库 18 篇原文提取",
            "status": "done" if extract_pdfs_script.exists() and report_pdf.exists() else "pending",
            "detail": f"提取 227 页正文与 60 张表格，检出 {counts['suspected_scanned']} 篇疑似扫描件，0 异常",
            "artifact": "04_Codex交接区/outputs/01_extract_pdfs_report.md",
            "time": file_mtime(report_pdf),
        },
        {
            "title": "开发 render_dashboard.py 离线单文件看板底座",
            "status": "done" if render_script.exists() and report_dash.exists() else "pending",
            "detail": "零外部依赖、CSP 校验、支持筛选与详情抽屉并通过离线验收",
            "artifact": "04_Codex交接区/outputs/02_dashboard_report.md",
            "time": file_mtime(report_dash),
        },
        {
            "title": "按框架 0–5 节生成正式表 1 / 表 2（MD + Excel）与统计图",
            "status": "pending",
            "detail": "待精读核对后下发提示词生成出版级表格与对比图脚本",
            "artifact": "03_矩阵与大纲/",
            "time": "",
        },
        {
            "title": "作为独立审稿人对综述大纲与草稿交叉挑刺",
            "status": "pending",
            "detail": "检查论证跳跃、口径一致性与模型验证边界遗漏",
            "artifact": "05_成稿与核对/",
            "time": "",
        },
    ]

    lala_tasks = [
        {
            "title": "确定《挤扩支盘桩侧向受荷》综述框架（第 0–5 节）",
            "status": "done" if FRAMEWORK_MD.exists() else "pending",
            "detail": "明确核心问题、三类加载路径、2 图 2 表与证据边界",
            "artifact": "../综述写作框架.md",
            "time": file_mtime(FRAMEWORK_MD),
        },
        {
            "title": "整理 Zotero 文献库并同步至工作区",
            "status": "done" if INDEX_MD.exists() else "pending",
            "detail": f"去重 {counts['total_papers']} 篇，已有 {counts['has_pdf']} 篇本地 PDF 与译本",
            "artifact": "../综述所需文献/文献索引.md",
            "time": file_mtime(INDEX_MD),
        },
        {
            "title": "配置 Cloudflare Zero Trust 私有域名与 Pages 托管",
            "status": "done" if pages_dist_index.exists() else "in_progress",
            "detail": "绑定 100233683.xyz + 邮箱验证码门禁 + wrangler 授权",
            "artifact": "https://100233683.xyz",
            "time": file_mtime(pages_dist_index),
        },
        {
            "title": "精读核心文献并定稿表 1 / 表 2 纳入清单",
            "status": "done" if len(matrix_files) > 0 else "in_progress",
            "detail": "已确认宋粤牛 2026 以原文结论为准、4 篇缺 PDF 掠过；待确认表 1/表 2 最终纳入清单",
            "artifact": "02_DeepSeek初筛卡片/00_表1与表2汇总初稿.md",
            "time": "",
        },
        {
            "title": "定稿文献矩阵并主笔各节成稿",
            "status": "done" if draft_files else "pending",
            "detail": "基于库内 18 篇本地文献定稿矩阵并进入第 0–5 节写作",
            "artifact": "05_成稿与核对/",
            "time": "",
        },
    ]

    agents = [
        make_agent("antigravity", "Antigravity", "总控调度 · 数据聚合 · 原文核对", "antigravity", antigravity_tasks),
        make_agent("codex", "Codex", "工程脚本 · 数据制表 · 独立审稿", "codex", codex_tasks),
        make_agent("deepseek", "DeepSeek API", "批量结构化抽取 · 初筛汇总", "deepseek", deepseek_tasks),
        make_agent("lala", "lala", "框架设计 · 核心精读 · 学术定稿", "lala", lala_tasks),
    ]

    handoff_timeline = [
        {
            "seq": 1,
            "from": "lala",
            "to": "Antigravity",
            "title": "框架与文献库入库核对",
            "artifact": "综述写作框架.md + 文献索引.md",
            "status": "done",
            "time": file_mtime(INDEX_MD),
            "summary": f"移交 22 篇去重文献与第 0–5 节框架，核对出 {counts['missing_pdf']} 篇缺 PDF。",
        },
        {
            "seq": 2,
            "from": "Antigravity",
            "to": "Codex",
            "title": "下发 PDF 批量提取任务",
            "artifact": "prompts/01_pdf_to_md_and_tables.md",
            "status": "done",
            "time": file_mtime(PROMPTS_DIR / "01_pdf_to_md_and_tables.md"),
            "summary": "约定页码标记、表格分离与扫描件检测契约。",
        },
        {
            "seq": 3,
            "from": "Codex",
            "to": "Antigravity",
            "title": "交付 18 篇原文 Markdown 与 60 张表格",
            "artifact": "outputs/01_extract_pdfs_report.md",
            "status": "done",
            "time": file_mtime(report_pdf),
            "summary": f"产出 {counts['extracted_ok']} 篇可用正文与 {counts['suspected_scanned']} 篇扫描件预警，验收 0 异常。",
        },
        {
            "seq": 4,
            "from": "Antigravity",
            "to": "DeepSeek API",
            "title": "并发抽取 16 篇结构化初筛卡片",
            "artifact": "02_DeepSeek初筛卡片/00_表1与表2汇总初稿.md",
            "status": "done",
            "time": file_mtime(summary_md),
            "summary": "按表 1/表 2 口径全部落盘，并标出宋粤牛 2026 待人工核对项。",
        },
        {
            "seq": 5,
            "from": "Antigravity + Codex",
            "to": "lala",
            "title": "上线私有可视化看板并打通自动推送",
            "artifact": "https://100233683.xyz",
            "status": "done" if pages_dist_index.exists() else "in_progress",
            "time": file_mtime(pages_dist_index) or file_mtime(report_dash),
            "summary": "状态聚合 + 单文件离线看板 + Cloudflare Zero Trust 私有托管。",
        },
        {
            "seq": 6,
            "from": "lala",
            "to": "Antigravity + Codex",
            "title": "精读核对核心卡片与定稿表 1 / 表 2",
            "artifact": "03_矩阵与大纲/",
            "status": "in_progress",
            "time": "",
            "summary": "核对关键参数、补齐扫描件/缺 PDF，由 Codex 生成正式出版级表格与统计图。",
        },
        {
            "seq": 7,
            "from": "lala + Codex",
            "to": "Antigravity",
            "title": "分节成稿、交叉审稿与原文逐条核验",
            "artifact": "05_成稿与核对/",
            "status": "pending",
            "time": "",
            "summary": "Codex 独立审稿挑刺，Antigravity 对照原文页码复核每条数据与引用。",
        },
    ]
    return agents, handoff_timeline


def parse_literature_index(path: Path) -> list[dict[str, Any]]:
    """解析 文献索引.md，去重后返回全部文献列表。"""
    if not path.exists():
        return []

    records: list[dict[str, Any]] = []
    seen_keys: dict[str, int] = {}
    current_section = "未分类"

    for raw_line in path.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            heading = line[3:].strip()
            if "缺 PDF" in heading:
                break
            current_section = re.sub(r"（\d+\s*篇）$", "", heading).strip()
            continue

        if not line.startswith("|") or line.startswith("| 年份") or line.startswith("| :---"):
            continue

        parts = [p.strip() for p in line.strip("|").split("|")]
        if len(parts) < 5:
            continue

        year, authors, title, journal, status_col = parts[:5]
        link_match = LINK_RE.search(status_col)
        doi_match = DOI_RE.search(status_col)
        source_pdf = unquote(link_match.group(1)).replace("\\", "/") if link_match else ""
        doi = doi_match.group(1).strip() if doi_match else ""
        has_pdf = bool(source_pdf)

        dedup_key = source_pdf.lower() if source_pdf else (doi.lower() if doi else title.lower())
        category = "根目录" if "根目录" in current_section else current_section

        item = {
            "id": f"P{len(records) + 1:02d}",
            "year": year,
            "authors": authors,
            "title": title,
            "journal": journal,
            "category": category,
            "doi": doi,
            "has_pdf": has_pdf,
            "source_pdf": source_pdf,
        }

        if dedup_key in seen_keys:
            # 若之前记录在根目录，而当前记录在具体子分类，则用具体子分类覆盖
            prev_idx = seen_keys[dedup_key]
            if records[prev_idx]["category"] == "根目录" and category != "根目录":
                records[prev_idx]["category"] = category
            continue

        seen_keys[dedup_key] = len(records)
        records.append(item)

    # 重新编号
    for idx, rec in enumerate(records, start=1):
        rec["id"] = f"P{idx:02d}"
    return records


def build_state() -> dict[str, Any]:
    """聚合全工作区状态。"""
    papers = parse_literature_index(INDEX_MD)

    manifest_by_pdf: dict[str, dict[str, Any]] = {}
    skipped_translations = 0
    if MANIFEST_JSON.exists():
        manifest = json.loads(MANIFEST_JSON.read_text(encoding="utf-8-sig"))
        for row in manifest:
            if row.get("status") == "skipped_translation":
                skipped_translations += 1
            elif row.get("source_pdf"):
                manifest_by_pdf[row["source_pdf"].replace("\\", "/")] = row

    cards_by_pdf: dict[str, dict[str, Any]] = {}
    if CARDS_INDEX_JSON.exists():
        cards_index = json.loads(CARDS_INDEX_JSON.read_text(encoding="utf-8-sig"))
        for row in cards_index:
            if row.get("source_pdf"):
                cards_by_pdf[row["source_pdf"].replace("\\", "/")] = row

    enriched_papers: list[dict[str, Any]] = []
    counts = {
        "total_papers": len(papers),
        "has_pdf": 0,
        "missing_pdf": 0,
        "extracted_ok": 0,
        "suspected_scanned": 0,
        "cards_done": 0,
        "has_numerical_model": 0,
        "has_control_group": 0,
        "skipped_translations": skipped_translations,
    }

    for p in papers:
        src = p["source_pdf"]
        m = manifest_by_pdf.get(src, {}) if src else {}
        c = cards_by_pdf.get(src, {}) if src else {}

        card_detail: dict[str, Any] = {}
        if c.get("card_json"):
            cjson_path = CARDS_DIR / c["card_json"]
            if cjson_path.exists():
                card_detail = json.loads(cjson_path.read_text(encoding="utf-8-sig"))

        basic = card_detail.get("basic_info", {})
        t1 = card_detail.get("table1_conditions", {})
        t2 = card_detail.get("table2_numerical_validation", {})

        if p["has_pdf"]:
            counts["has_pdf"] += 1
        else:
            counts["missing_pdf"] += 1

        suspected_scanned = bool(m.get("suspected_scanned")) if m else False
        extract_status = m.get("status", "missing_pdf" if not p["has_pdf"] else "pending")
        if extract_status in ("ok", "cached") and not suspected_scanned:
            counts["extracted_ok"] += 1
        if suspected_scanned:
            counts["suspected_scanned"] += 1

        card_status = c.get("status", "pending")
        if card_status in ("ok", "cached"):
            counts["cards_done"] += 1
            if t2.get("has_numerical_model"):
                counts["has_numerical_model"] += 1
            ctrl_text = str(t1.get("control_group", ""))
            if "有同工况" in ctrl_text or "有等截面直桩对照" in ctrl_text:
                counts["has_control_group"] += 1

        # 汇总单篇当前最高阶段状态，方便看板着色
        if not p["has_pdf"]:
            stage = "missing_pdf"
            stage_label = "缺 PDF(已掠过)"
        elif card_status in ("ok", "cached"):
            stage = "card_done"
            stage_label = "已出卡片(译本)" if suspected_scanned else "已出卡片"
        elif suspected_scanned:
            stage = "scanned"
            stage_label = "疑似扫描件"
        elif extract_status in ("ok", "cached"):
            stage = "extracted"
            stage_label = "已提文本"
        else:
            stage = "pending"
            stage_label = "待提取"

        enriched_papers.append(
            {
                "id": p["id"],
                "year": basic.get("year") or p["year"],
                "authors": basic.get("authors") if p["authors"] == "-" else p["authors"],
                "title": basic.get("title") or p["title"],
                "journal": basic.get("journal") if p["journal"] == "-" else p["journal"],
                "category": p["category"],
                "doi": p["doi"],
                "has_pdf": p["has_pdf"],
                "source_pdf": src,
                "stage": stage,
                "stage_label": stage_label,
                "extract": {
                    "status": extract_status,
                    "pages": m.get("pages"),
                    "char_count": m.get("char_count"),
                    "table_count": m.get("table_count"),
                    "suspected_scanned": suspected_scanned,
                    "text_md": m.get("text_md", ""),
                    "tables_md": m.get("tables_md", ""),
                },
                "card": {
                    "status": card_status,
                    "card_md": c.get("card_md", ""),
                    "study_type": basic.get("study_type", ""),
                    "suggested_sections": basic.get("suggested_sections", []),
                    "relevance_note": basic.get("relevance_note", ""),
                    "loading_path": t1.get("loading_path", ""),
                    "pile_type_and_geometry": t1.get("pile_type_and_geometry", ""),
                    "control_group": t1.get("control_group", ""),
                    "output_metrics": t1.get("output_metrics_and_reaction_definition", ""),
                    "has_numerical_model": bool(t2.get("has_numerical_model", False)),
                    "method_and_software": t2.get("method_and_software", ""),
                    "key_findings": card_detail.get("key_findings", []),
                    "manual_check_items": card_detail.get("manual_check_items", []),
                },
            }
        )

    prompt_files = sorted(f.name for f in PROMPTS_DIR.glob("*.md")) if PROMPTS_DIR.exists() else []
    draft_files = sorted(f.name for f in DRAFT_DIR.glob("*.md")) if DRAFT_DIR.exists() else []
    matrix_files = sorted(
        f.name for f in MATRIX_DIR.glob("*.md") if f.name != "workflow_state.json"
    ) if MATRIX_DIR.exists() else []

    steps = [
        {
            "id": "step_1",
            "order": 1,
            "title": "文献入库与框架对齐",
            "owner": "lala + Antigravity",
            "status": "done",
            "summary": f"已归档 {counts['has_pdf']}/{counts['total_papers']} 篇 PDF，缺 {counts['missing_pdf']} 篇；写作框架（第 0–5 节）已就绪。",
            "artifacts": ["../综述写作框架.md", "../综述所需文献/文献索引.md"],
        },
        {
            "id": "step_2",
            "order": 2,
            "title": "PDF 批量提取文本与表格",
            "owner": "Codex（脚本）+ Antigravity（验收）",
            "status": "done" if counts["extracted_ok"] > 0 else "pending",
            "summary": f"可用正文 {counts['extracted_ok']} 篇，疑似扫描件 {counts['suspected_scanned']} 篇，跳过译本 {counts['skipped_translations']} 份。",
            "artifacts": [
                "scripts/extract_pdfs.py",
                "04_Codex交接区/outputs/01_extract_pdfs_report.md",
                "04_Codex交接区/outputs/extracted_pdfs/manifest.json",
            ],
        },
        {
            "id": "step_3",
            "order": 3,
            "title": "DeepSeek 批量结构化初筛卡片",
            "owner": "Antigravity + DeepSeek API",
            "status": "done" if counts["cards_done"] >= counts["extracted_ok"] and counts["cards_done"] > 0 else "in_progress",
            "summary": f"已完成 {counts['cards_done']}/{counts['extracted_ok']} 篇非扫描件卡片抽取，并生成表 1 / 表 2 汇总初稿。",
            "artifacts": [
                "scripts/extract_cards.py",
                "02_DeepSeek初筛卡片/00_表1与表2汇总初稿.md",
                "02_DeepSeek初筛卡片/cards_index.json",
            ],
        },
        {
            "id": "step_4",
            "order": 4,
            "title": "精读核对与正式表 1 / 表 2 矩阵",
            "owner": "lala（精读定稿）+ Antigravity + Codex（制表）",
            "status": "in_progress" if counts["cards_done"] > 0 else "pending",
            "summary": f"当前矩阵目录已有 {len(matrix_files)} 份正式文档；待结合原文核对关键参数并按第 0–5 节定稿。",
            "artifacts": ["03_矩阵与大纲/workflow_state.json"],
        },
        {
            "id": "step_5",
            "order": 5,
            "title": "分节成稿、Codex 交叉审稿与原文核验",
            "owner": "lala（主笔）+ Codex（审稿/出图）+ Antigravity（逐条核对）",
            "status": "in_progress" if draft_files else "pending",
            "summary": f"当前成稿目录已有 {len(draft_files)} 份文件，Codex 提示词归档 {len(prompt_files)} 份。",
            "artifacts": ["04_Codex交接区/prompts/", "05_成稿与核对/"],
        },
    ]

    agents, handoff_timeline = build_agents_and_handoffs(
        counts=counts,
        prompt_files=prompt_files,
        matrix_files=matrix_files,
        draft_files=draft_files,
    )

    return {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "project_title": "挤扩支盘桩侧向受荷与桩土传力研究进展 — AI 综述工作流看板",
        "workspace_root": str(WORK_ROOT).replace("\\", "/"),
        "counts": counts,
        "agents": agents,
        "handoff_timeline": handoff_timeline,
        "workflow_steps": steps,
        "papers": enriched_papers,
        "codex_prompts": prompt_files,
        "matrix_files": matrix_files,
        "draft_files": draft_files,
    }


def main() -> int:
    MATRIX_DIR.mkdir(parents=True, exist_ok=True)
    state = build_state()
    STATE_JSON.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    c = state["counts"]
    print(
        f"已生成状态文件: {STATE_JSON}\n"
        f"文献总数: {c['total_papers']} | 有PDF: {c['has_pdf']} | 缺PDF: {c['missing_pdf']} | "
        f"可用提取: {c['extracted_ok']} | 疑似扫描: {c['suspected_scanned']} | 已出卡片: {c['cards_done']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
