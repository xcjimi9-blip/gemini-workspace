请在工作区 `d:\Gemini 项目\学习` 下编写一个 Python 脚本，用于将文献库中的 PDF 批量提取为带页码标记的 Markdown 文本和表格，供后续综述工作流（DeepSeek 批量结构化抽取与原文核对）使用。

## 1. 路径与产物约定（请严格遵守）
- **输入目录（只读，严禁修改/移动原始文件）**：`d:\Gemini 项目\学习\综述所需文献`
- **脚本保存路径**：`d:\Gemini 项目\学习\综述_挤扩支盘桩侧向受荷与桩土传力\scripts\extract_pdfs.py`
- **Python 环境配置**：复用 `d:\Gemini 项目\学习\综述_挤扩支盘桩侧向受荷与桩土传力\scripts\pyproject.toml`（本机使用 `uv` 运行，无全局 `python` 命令；若安装依赖如 `pymupdf` / `pdfplumber` 时遇到官方 PyPI TLS 握手失败，请使用镜像源 `https://pypi.tuna.tsinghua.edu.cn/simple`）。
- **提取输出目录**：`d:\Gemini 项目\学习\综述_挤扩支盘桩侧向受荷与桩土传力\04_Codex交接区\outputs\extracted_pdfs`
- **交接验收说明**：`d:\Gemini 项目\学习\综述_挤扩支盘桩侧向受荷与桩土传力\04_Codex交接区\outputs\01_extract_pdfs_report.md`

## 2. 功能需求
1. **递归扫描与过滤**：
   - 递归扫描输入目录下的所有 `.pdf` 文件，保留原有子分类目录结构（如 `土体侧向位移对桩的影响`、`承力盘对桩土侧向传力的影响`、`桩顶水平荷载数值分析相关`、`根目录`）。
   - 默认**跳过译本和双语对照文件**（文件名包含 `.zh-CN.mono.pdf`、`.zh-CN.LR_dual.pdf`、`中文译本.pdf`），同时提供命令行参数 `--include-translations` 允许按需包含。
2. **正文文本提取**：
   - 每篇 PDF 输出一个对应的 `.md` 文件（UTF-8 编码）。
   - 每页开头插入明确的页码标记 `<!-- Page N -->`，方便后续对照原文核验页码、图号、表号和数值。
   - 对断行和多余空白做适度清理，但不要破坏段落和数值表格信息。
3. **表格提取**：
   - 检测并提取 PDF 中的表格，若该篇存在表格，单独输出 `<原文件名>_tables.md`（同样按 `<!-- Page N -->` 标注所在页码，并以标准 Markdown 表格输出）。
4. **扫描件与异常检测**：
   - 统计每篇 PDF 的总页数、提取字符数、平均每页字符数、提取表格数。
   - 若平均每页非空白字符数 < 50，标记 `suspected_scanned = true`，不要静默失败。
   - 单篇解析出错时捕获异常、记录错误信息并继续处理下一篇。
5. **汇总清单**：
   - 在输出目录根部生成 `manifest.json` 和 `manifest.csv`（UTF-8 with BOM，方便 Excel 直接打开），字段包括：`category`、`source_pdf`、`text_md`、`tables_md`、`pages`、`char_count`、`avg_chars_per_page`、`table_count`、`suspected_scanned`、`status`、`error`。
6. **CLI 参数**：
   - 支持 `--input`、`--output`、`--include-translations`、`--limit N`（只处理前 N 篇用于快速测试）和 `--overwrite`（默认跳过已成功提取的未变动文件）。

## 3. 验证与交付要求
- 代码注释使用简体中文，保持结构清晰、模块化。
- 完成后请先用 `--limit 2` 实测运行，确认无报错、Markdown 和表格输出可读、清单生成正常；如果顺利再跑完整个目录（或说明运行命令）。
- 将使用的库、运行命令、实测统计结果（成功几篇、跳过几篇译本、有无疑似扫描件或异常）写入 `d:\Gemini 项目\学习\综述_挤扩支盘桩侧向受荷与桩土传力\04_Codex交接区\outputs\01_extract_pdfs_report.md`。
