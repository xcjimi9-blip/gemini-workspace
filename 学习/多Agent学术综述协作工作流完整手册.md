# 多 Agent 学术综述协作工作流完整手册（通用可复用版）

> **适用场景**：工程、理工科及社科领域的系统性学术综述、专题文献调研、实验/数值模型验证对比研究。  
> **核心架构**：`研究者（Human）` + `总控与核对 Agent（如 Antigravity）` + `工程与独立审稿 Agent（如 Codex）` + `批量结构化抽取 API（如 DeepSeek API）` + `私有可视化看板（可选）`。  
> **脱敏说明**：本手册为通用模板，不含任何个人隐私、密钥或特定课题数据；所有路径与域名均以 `<占位符>` 表示，换新选题可直接复用。

---

## 一、整体协作架构与角色分工

### 1.1 端到端数据流与交接链路

```mermaid
flowchart LR
    U["研究者 (Human)\n定框架 · 精读原文 · 争议仲裁 · 主笔定稿"]
    A["总控与核对 Agent\n架构调度 · 写交接提示词 · 验收 · 原文逐条核验"]
    C["工程与审稿 Agent (Codex)\n批量解析脚本 · 独立审稿 · 制表出图"]
    D["批量抽取 API (DeepSeek)\n高并发结构化抽卡 · 物理页码溯源"]
    B["私有进度看板 (可选)\n单文件 HTML + 静态托管 + 零信任门禁"]

    U -->|"1. 写作框架 + 文献库索引"| A
    A -->|"2. 下发提取脚本提示词"| C
    C -->|"3. 交付带页码 MD + 表格 + 扫描件清单"| A
    A -->|"4. 并发调用抽取结构化卡片"| D
    D -->|"5. 返回 JSON/MD 卡片 + 汇总初稿"| A
    A -->|"6. 各自独立审稿 (反锚定)"| C
    C -->|"7. 输出独立评审意见"| A
    A -->|"8. 双模型共识修订框架 + 制表提示词"| C
    C -->|"9. 交付正式表 (MD/Excel) + 300 DPI 图"| A
    A -->|"10. 验收并聚合状态"| B
    A -->|"11. 交付矩阵与核对包"| U
    U -->|"12. 分节成稿"| A
```

### 1.2 四方职责边界表

| 角色 | 核心定位 | 负责事项 | 明确禁止越界 |
| :--- | :--- | :--- | :--- |
| **研究者 (Human)** | 学术决策者与主笔 | 确定核心科学问题与综述框架；精读关键原文；对原文矛盾/争议数据拍板定稿；主笔正文 | 不手动复制粘贴整理大表、不手工做重复格式转换 |
| **总控与核对 Agent** | 项目经理与事实核查员 | 维护统一工作区与交接契约；运行批量 API 抽取；编写并验收工程 Agent 提示词；聚合全局状态与推送看板；对照原文逐条核验数值与页码 | 不替研究者捏造学术观点；不把未核对的初筛数据直接当定稿 |
| **工程与审稿 Agent** | 程序员与独立审稿人 | 编写可复现的 PDF 解析/制表/绘图/看板脚本；**在不看总控结论的前提下**独立评审框架与草稿（提供“第二意见”） | 不擅自篡改原始文献与原始框架；不编造卡片外数值 |
| **批量抽取 API** | 高并发结构化流水线 | 按固定 JSON Schema 并发抽取全库文献的工况、参数、验证信息与物理页码 | 仅作“初筛索引”，绝不直接当作最终论文引用依据 |

---

## 二、标准目录脚手架与数据契约

新建任意综述课题时，按如下目录结构初始化（原始输入区与工作流产物区严格分离，所有脚本对原始输入区**只读**）：

```text
<PROJECT_ROOT>/
├── 综述写作框架.md                      # [原始输入·只读] 初始框架
├── 综述所需文献/                        # [原始输入·只读] PDF 原文、译本与文献索引.md
│   ├── 文献索引.md
│   └── <主题子分类目录>/
└── 综述_<课题简称>/                     # [工作流根目录 <WORK_ROOT>]
    ├── README.md                        # 目录约定与交接规范
    ├── 工作流看板.html                  # 单文件离线可视化看板（零外部 CDN）
    ├── scripts/                         # 全部可复现脚本与 uv 环境配置
    │   ├── pyproject.toml
    │   ├── uv.lock
    │   ├── deepseek_client.py           # 零外部依赖标准库 API 客户端
    │   ├── extract_pdfs.py              # PDF 文本/表格提取与扫描件检测
    │   ├── extract_cards.py             # 并发调用 API 抽取结构化卡片
    │   ├── build_formal_tables.py       # 生成正式 MD + Excel + 300 DPI 图
    │   ├── build_workflow_state.py      # 聚合全工作区状态 JSON
    │   ├── render_dashboard.py          # 渲染单文件 HTML 看板
    │   ├── publish_dashboard.py         # 一键构建并推送至静态托管
    │   └── watch_and_publish.py         # 文件变动自动轮询与防抖发布
    ├── 02_DeepSeek初筛卡片/             # 批量抽取的 JSON/MD 卡片与汇总初稿
    │   ├── cards_index.json
    │   └── 00_表1与表2汇总初稿.md
    ├── 03_矩阵与大纲/                   # 定稿级大纲、正式表、统计图与状态 JSON
    │   ├── 综述写作框架_v2修订版.md
    │   ├── 01_正式表1与表2.md
    │   ├── 01_正式表1与表2.xlsx
    │   ├── workflow_state.json
    │   └── charts/
    ├── 04_Codex交接区/                  # 总控与工程 Agent 的文件级通信总线
    │   ├── prompts/                     # 归档每次下发的编号任务书 (01_, 02_...)
    │   └── outputs/                     # 归档每次验收报告与提取产物 (extracted_pdfs/)
    └── 05_成稿与核对/                   # 分节草稿、原文核验记录与审稿意见
```

> **核心工程原则**：所有跨 Agent 协作均通过**文件契约**（`prompts/*.md` → `outputs/*` → `manifest.json` / `cards_index.json` / `workflow_state.json`）完成，禁止仅靠聊天记录口头交接，确保随时可换对话、可审计、可复现。

---

## 三、运行环境与实测避坑指南（Windows + uv）

### 3.1 推荐最小依赖配置（`scripts/pyproject.toml`）

```toml
[project]
name = "review-workflow-scripts"
version = "0.1.0"
description = "多 Agent 学术综述协作工作流脚本"
requires-python = ">=3.11"
dependencies = [
    "pymupdf>=1.28.2,<2",
    "openpyxl>=3.1.5",
    "matplotlib>=3.11.2",
]
```

- **LLM API 客户端零依赖**：使用 Python 标准库 `urllib.request` 直连 OpenAI 兼容接口（如 `https://api.deepseek.com/chat/completions`），从系统环境变量读取 `DEEPSEEK_API_KEY`，**严禁在任何代码、提示词或日志中硬编码 API Key**。
- **统一环境入口**：使用 `uv` 锁定依赖，不污染全局 Python：
  ```powershell
  uv sync --project "<WORK_ROOT>\scripts"
  uv run --project "<WORK_ROOT>\scripts" --locked "<WORK_ROOT>\scripts\<script>.py"
  ```

### 3.2 Windows 实测踩坑速查

| 常见问题 | 实测解决方案 |
| :--- | :--- |
| PowerShell 执行策略禁止 `.ps1`（如 `npx` 报错） | 调用 `npx.cmd` 替代 `npx`（例如 `npx.cmd wrangler pages deploy ...`） |
| 生成的 `.xlsx` / `.docx` 双击触发 Office/WPS 受保护视图报错 | 生成后执行 `icacls "<文件路径>" /setintegritylevel M` 修正完整性级别为 Medium |
| `matplotlib` 中文方块乱码 | 显式设置 `rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]` 与 `axes.unicode_minus = False`，并用视觉检查验证 PNG |
| `manifest.json` 含 UTF-8 BOM 导致解析报错 | 所有 Python 读取 JSON 统一指定 `encoding="utf-8-sig"` |
| PyPI 官方源 TLS 抖动 | `uv sync --default-index https://pypi.tuna.tsinghua.edu.cn/simple` |

---

## 四、七阶段标准作业流程（SOP）

### Stage 0：文献入库与框架对齐
- **执行方**：研究者 + 总控 Agent
- **动作**：将 Zotero/本地文献同步至 `综述所需文献/` 并生成 `文献索引.md`；核对框架引用与本地 PDF 缺口，列出缺 PDF 清单。
- **降级决策**：对无免费获取渠道的文献，由研究者直接拍板“补齐”或“掠过”，避免卡死主线。

### Stage 1：PDF 批量文本/表格提取与扫描件检测
- **执行方**：工程 Agent 写脚本 → 总控 Agent 验收
- **关键契约**：
  1. 输出正文 Markdown 必须注入物理页码标记 `<!-- Page N -->`（从第 1 页计，不与期刊印刷页码混用）；
  2. 独立输出表格 Markdown；
  3. 自动跳过中文译本/双语对照文件，同时记录跳过清单；
  4. 按“平均每页非空白字符数”自动检测疑似扫描件（如 `< 80` 字/页标为 `suspected_scanned: true`）；
  5. 增量缓存（按来源文件指纹复跑不重复耗时）。
- **扫描件回退策略**：先检测本地中文译本是否含有效文本层；若有，则用译本补抽并在卡片显式标注“基于中文译本补抽，页码对应译本”；若译本也无文本层，则标为“暂缓定量引用”或按需走 OCR。

### Stage 2：并发结构化初筛抽卡
- **执行方**：总控 Agent 调度 DeepSeek API（建议 4 线程并发，`temperature=0.1`）
- **关键契约**：
  - 强制输出严格 JSON（同时渲染可读 `.md` 卡片），每条关键数值与发现必须带物理页码 `[P.X, 表Y/图Z]`；
  - 强制区分核心物理口径（例如岩土侧向桩综述中严格区分“单点土压力 / 单位桩长土反力 / 盘段接触力合力”）；
  - 每张卡片强制附带 `manual_check_items`（建议人工回查原 PDF 的疑点清单）。

### Stage 3：双模型“反锚定”独立框架评审
- **执行方**：总控 Agent 与工程 Agent 各自独立评审 → 总控汇总共识与分歧
- **核心设计（反锚定原则）**：
  1. 选定 1–2 篇领域内既有代表性综述作为参照；
  2. 总控 Agent 先独立完成自己的评审，但**绝不把自己的结论写进给工程 Agent 的提示词里**；
  3. 工程 Agent 仅凭“原始框架 + 参照综述原文 + 当前文献证据基线”独立产出评审报告；
  4. 总控 Agent 将两份独立意见交叉合并为 **P0 必改 / P1 建议优化 / P2 可选**，由研究者拍板后生成 `03_矩阵与大纲/综述写作框架_v2修订版.md`（不覆盖原始框架）。

### Stage 4：正式表 1 / 表 2（MD + Excel）与 300 DPI 证据图
- **执行方**：总控下发硬边界提示词 → 工程 Agent 写脚本生成 → 总控肉眼验收
- **关键契约**：
  - 必须读取每篇文献的**完整卡片 JSON/MD**，严禁只读截断版汇总初稿；
  - 明确锁定“纳入名单”与“排除名单及理由”（背景综述、非目标工况、无文本层扫描件、已掠过缺 PDF 均透明列出）；
  - 针对数值研究表，采用**严格分级验证口径**（如：`独立工况实测验证` / `同工况实测校准或趋势对比` / `解析或模型间对照` / `无侧向验证或未提及`）；
  - 生成 2 张高分辨率（300 DPI）视觉矩阵图：一张暴露“证据覆盖缺口”，一张展示“数值模型验证层级”；验收时必须直接查看 PNG 图片确认零乱码、零重叠，并检查 `.xlsx` 完整性标签。

### Stage 5：全局状态聚合与私有可视化看板（可选）
- **架构**：`build_workflow_state.py`（扫描文件与时间戳生成 `workflow_state.json`）→ `render_dashboard.py`（生成零外部 CDN、带 CSP 校验的单文件 `工作流看板.html`）→ `publish_dashboard.py`（输出 `index.html` + `state.json` 并推送至 Cloudflare Pages，网页端每 15 秒无刷新轮询 `state.json` 热更新）。
- **安全门禁**：在 Cloudflare Zero Trust 中为自定义域名及默认 `*.pages.dev` 域名同时配置邮箱验证码 Access 策略，防止未公开科研进度外泄。
- **自动监听**：运行 `watch_and_publish.py`（3 秒轮询、5 秒防抖，排除自生成产物防死循环）实现文件变动自动同步线上。

### Stage 6：分节精读成稿、交叉审稿与原文逐条核验
- **执行方**：研究者主笔 + 工程 Agent 独立挑刺 + 总控 Agent 对照原文逐条核验
- **推荐动笔顺序**：优先从**证据最充分的核心章节**起笔，再写基准节、机制假设节、共同作用节，最后收束引言（第 0 节）与验证边界/展望（第 5 节）。
- **核验闭环**：每完成一节草稿，依次过两道关——① 工程 Agent 独立审稿（查论证跳跃、口径混用、边界夸大）；② 总控 Agent 按页码逐条核对原文数值、单位与图表编号。

---

## 五、标准化提示词模板库（即拿即用）

### 模板 A：DeepSeek 批量结构化抽卡提示词（核心 System Prompt）

```text
你是一位严谨的学术文献信息抽取助手，正在协助整理《<综述题目>》的结构化初筛卡片。

请严格遵守以下底线：
1. 仅根据提供的论文正文 Markdown（含 <!-- Page N --> 物理页码标记）和表格 Markdown 抽取信息，严禁编造、猜测或用外部常识补全原文未写明的数值、参数或结论。
2. 原文未提及的字段一律填写“未提及”；不适用（如纯试验论文无数值模型）填写“不适用”。
3. 凡涉及关键参数、工况、数值、图表和核心发现，必须在句末标注 PDF 物理页码与图表号，例如 [P.4] 或 [P.2, 表2]。
4. 记录关键物理量与评价指标时，必须严格保留原始定义口径与单位，不得擅自换算或混同不同量纲。
5. 只输出合法的 JSON 对象，不要输出 Markdown 代码块标记或任何额外解释文字。
```

**通用 JSON Schema 骨架**（按学科微调 `table1_conditions` 与 `table2_model_validation` 字段）：

```json
{
  "basic_info": {
    "authors": "作者列表（原文）",
    "year": "出版年份",
    "title": "论文标题",
    "journal": "期刊或来源",
    "study_type": "试验 / 数值模拟 / 现场监测 / 理论解析 / 综述",
    "suggested_sections": ["建议对应的综述章节编号"],
    "relevance_note": "与本综述核心问题相关度的一句话说明"
  },
  "table1_conditions": {
    "primary_pathway": "核心作用路径/实验条件（附页码）",
    "geometry_and_materials": "研究对象几何与材料参数（附单位与页码）",
    "boundary_conditions": "边界与约束条件（附页码）",
    "control_group": "是否设置同工况对照组？对照变量是否严格一致？（附页码）",
    "output_metrics_and_definition": "主要输出指标及严格物理口径与单位（附页码）",
    "key_figures_and_tables": "最关键图号/表号与物理页码清单"
  },
  "table2_model_validation": {
    "has_model": true,
    "method_and_software": "计算方法与软件（附页码）",
    "constitutive_or_assumptions": "核心本构模型或关键假设与参数（附页码）",
    "calibration_data": "校准采用的数据来源与指标（附页码）",
    "independent_validation": "是否采用独立工况检验？检验了哪些指标？（附页码）",
    "scope_and_limitations": "适用范围与模型局限（附页码）"
  },
  "key_findings": ["核心发现（附物理页码与图表号）"],
  "manual_check_items": ["建议人工精读回查原 PDF 的疑点或图表（附物理页码）"]
}
```

---

### 模板 B：工程 Agent 任务 01 — PDF 批量提取脚本提示词

```text
# 任务：开发可复现 PDF 批量提取脚本（含页码锚点、表格分离与扫描件检测）

## 输入与输出
- 输入目录（只读，严禁修改原文件）：<LITERATURE_DIR>
- 输出目录：<WORK_ROOT>/04_Codex交接区/outputs/extracted_pdfs/
- 脚本路径：<WORK_ROOT>/scripts/extract_pdfs.py
- 验收报告：<WORK_ROOT>/04_Codex交接区/outputs/01_extract_pdfs_report.md

## 功能要求
1. 使用 PyMuPDF 提取全部原文 PDF，保持原有子目录分类，默认跳过文件名含中文译本/双语标记的 PDF（但写入清单记录 status="skipped_translation"）。
2. 正文 Markdown 在每页前插入 `<!-- Page N -->`（物理页码，从 1 开始）；独立提取检出的表格至 `*_tables.md`。
3. 统计每篇总页数、非空白字符数与平均每页字符数，平均每页非空白字符数低于阈值（如 80）标为 `suspected_scanned: true`。
4. 输出 `manifest.json`（UTF-8）与 `manifest.csv`（UTF-8-SIG），支持按文件指纹增量缓存与 `--limit` / `--overwrite` 参数。
5. 完成后先用 `--limit 2` 试跑，再跑全库，核对输入目录文件哈希未发生任何变化，并输出验收报告。
```

---

### 模板 C：工程 Agent 任务 02 — 双模型独立框架审稿提示词（反锚定版）

```text
# 任务：参照既有代表性综述独立评审《综述写作框架》

## 必读输入（绝对路径）
1. 待评审框架：<PROJECT_ROOT>/综述写作框架.md
2. 参照综述提取正文：<WORK_ROOT>/04_Codex交接区/outputs/extracted_pdfs/<参照综述1>.md（及综述2）
3. 当前文献证据基线：<WORK_ROOT>/02_DeepSeek初筛卡片/00_表1与表2汇总初稿.md

## 已知背景约束
- 列出已决定掠过的缺 PDF 文献、基于译本补抽的文献、无文本层扫描件、以及研究者已仲裁定稿的原文矛盾点。

## 评审要求（禁止修改原框架文件）
1. 给出明确总体判定（可用 / 微调后可用 / 需重构）与理由。
2. 输出与参照综述的结构对照表（分类主线、研究对象、核心问题、方法论深度、未覆盖空白），判断差异化定位是否成立。
3. 逐节评估当前证据充实度、脆弱点与论证跳跃风险。
4. 指出可从参照综述吸收的力学/方法要素与应规避的写法（注明原文页码）。
5. 按 P0 必改 / P1 建议优化 / P2 可选输出最小修订清单。

## 交付
写入 <WORK_ROOT>/04_Codex交接区/outputs/03_framework_review_codex.md（UTF-8，简体中文）。
```

---

### 模板 D：工程 Agent 任务 03 — 正式表 1/表 2 与 300 DPI 统计图提示词

```text
# 任务：生成正式表 1 / 表 2（Markdown + Excel）与 300 DPI 证据对比图

## 必读输入
1. 修订版写作框架：<WORK_ROOT>/03_矩阵与大纲/综述写作框架_v2修订版.md
2. 完整卡片索引与每篇完整 `*_card.json` / `*_card.md`（严禁只读截断汇总表）

## 纳入与排除边界（严格执行，不得擅自增删）
- 纳入表 1：<列出 N 篇及章节排序>
- 纳入表 2：<列出 M 篇数值/模型研究>
- 明确排除：<列出背景综述、非目标工况、无文本层扫描件、已掠过缺 PDF 及理由>
- 特殊人工仲裁口径：<列出已确认的原文矛盾处理方式与译本来源标注>

## 输出产物与规范
1. 可复现脚本：<WORK_ROOT>/scripts/build_formal_tables.py（依赖用 uv 管理）
2. 正式 Markdown：<WORK_ROOT>/03_矩阵与大纲/01_正式表1与表2.md（含纳入/排除说明与待回查原 PDF 清单）
3. 出版级 Excel：<WORK_ROOT>/03_矩阵与大纲/01_正式表1与表2.xlsx（多工作表、微软雅黑/宋体 10.5pt、表头着色、自动换行、冻结首行、筛选、横向适应一页宽；生成后执行 `icacls "<路径>" /setintegritylevel M`）
4. 2 张 300 DPI PNG 图（输出至 `03_矩阵与大纲/charts/`）：
   - `fig_evidence_matrix.png`：核心文献按章节 × 研究手段 × 对照组 × 核心指标口径的证据覆盖矩阵图（高亮暴露研究缺口）
   - `fig_model_validation_summary.png`：建模研究按计算路线 × 核心假设 × 验证层级的分级统计图
5. 验收报告：<WORK_ROOT>/04_Codex交接区/outputs/04_formal_tables_report.md
```

---

## 六、学术严谨性与防翻车红线

1. **物理页码强绑定**：所有初筛提取、正式表和审稿意见中的数值与图表结论必须绑定物理页码 `[P.N]`；遇到卡片内页码自相冲突或原文截断，必须自动归集到“待回查原 PDF 清单”，禁止静默跳过。
2. **原文矛盾仲裁留痕**：当某篇文献自身正文与结论存在出入、或单位印刷有误时，必须由研究者核对原文拍板唯一取数口径，并写入卡片与框架，全流程各 Agent 统一遵守。
3. **验证层级绝不注水**：区分“独立工况实测验证”、“同工况校准/趋势对比”、“解析或模型间对照”与“无验证/仅非目标工况对照”；不把模型间对比写成“试验验证”。
4. **缺口措辞克制有据**：学术缺口严格限定在“本次纳入核对的材料范围内”，不做无依据的“全领域空白”式夸大断言。
5. **安全与脱敏红线**：API Key 只走系统环境变量；公开分享或导出模板前剥离 `.venv`、`.wrangler`、`__pycache__` 及私人域名/邮箱配置。

---

## 七、新课题 10 分钟快速启动清单

1. **建目录**：创建 `<PROJECT_ROOT>`，放入 `综述写作框架.md` 与 `综述所需文献/`（含 `文献索引.md`），新建 `02`–`05` 与 `scripts/` 目录。
2. **配环境**：将 `scripts/pyproject.toml` 复制进新项目，执行 `uv sync --project "<WORK_ROOT>\scripts"`，配置环境变量 `DEEPSEEK_API_KEY`。
3. **跑提取**：向工程 Agent 发送**模板 B**，验收 `01_extract_pdfs_report.md` 与 `manifest.json`。
4. **跑抽卡**：执行 `extract_cards.py`（并发 4 线程），对扫描件按需补抽译本。
5. **双审框架**：总控独立评审 + 向工程 Agent 发送**模板 C**（反锚定），合并意见生成 `综述写作框架_v2修订版.md`。
6. **出表出图**：向工程 Agent 发送**模板 D**，肉眼核验 PNG 与 `.xlsx`，进入分节精读成稿与逐条核验闭环。
