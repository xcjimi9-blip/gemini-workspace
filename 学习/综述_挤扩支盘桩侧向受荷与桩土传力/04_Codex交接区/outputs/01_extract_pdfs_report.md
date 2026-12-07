# PDF 批量提取交接与验收

验收日期 2026-12-06

已处理文献库中的 18 篇原文，共 227 页。生成 18 份正文 Markdown、11 份表格 Markdown，检出 60 张表格或同一张表的分页面片段。默认跳过 11 份译本及双语文件。疑似扫描件 2 篇，解析异常 0 篇。

## 运行环境

- 输入文献库为 D:/Gemini 项目/学习/综述所需文献。运行前后比对了库内 30 个文件的路径、大小、最后写入时间和 SHA-256，全部一致。
- 脚本和依赖配置位于综述工作区的 scripts 目录。实测 Python 3.13.16、PyMuPDF 1.28.2，依赖通过原有 pyproject.toml 和 uv.lock 管理。本次从官方 PyPI 安装成功。
- PyMuPDF 读取 PDF 文本块、字体基线和矢量线条。表格提取使用线框检测，并用表题、横线和文字位置补充识别三线表。Poppler 仅用于验收时渲染原文页。[PyMuPDF Page 文档](https://pymupdf.readthedocs.io/en/latest/page.html)

## PowerShell 运行命令

```powershell
Set-Location -LiteralPath 'D:/Gemini 项目/学习/综述_挤扩支盘桩侧向受荷与桩土传力/scripts'
uv sync --locked

# 试跑前两篇原文
uv run --locked extract_pdfs.py --limit 2

# 全库运行，自动复用已有的成功产物
uv run --locked extract_pdfs.py

# 按需指定路径并包含译本
uv run --locked extract_pdfs.py --input 'D:/Gemini 项目/学习/综述所需文献' --output '../04_Codex交接区/outputs/extracted_pdfs' --include-translations

# 强制重新提取
uv run --locked extract_pdfs.py --overwrite
```

若官方 PyPI 遇到 TLS 握手失败，可切换到清华镜像。下列命令允许 uv 更新锁文件中的软件包来源。同步完成后，可继续用上面的 `uv run --locked` 命令。

```powershell
uv sync --default-index https://pypi.tuna.tsinghua.edu.cn/simple
```

## 清单与产物

- [manifest.json](extracted_pdfs/manifest.json) 和 [manifest.csv](extracted_pdfs/manifest.csv) 均采用 UTF-8 with BOM。Python 读取 JSON 时可指定 encoding="utf-8-sig"。source_pdf 相对输入目录，text_md 和 tables_md 相对提取输出目录。一级及嵌套分类沿用原目录，输入根部的文献归入“根目录”。
- 正文和表格文件采用 UTF-8。页码标记 `<!-- Page N -->` 从 PDF 第一张物理页开始计数。部分期刊的印刷页码与此不同，例如 Guo 和 Qin 论文的 PDF 第 6 页对应印刷页 184。表格文件仅标记检出表格的页。
- 状态 ok 表示本次新提取，cached 表示复用了内容校验通过的产物，skipped_translation 表示命中译本文件名规则，error 表示单篇出错。疑似扫描件仍可生成页码 Markdown，正文抽取是否可用应同时读取 suspected_scanned。平均字符数按非空白文本字符数除以总页数计算，判断扫描件使用四舍五入前的值。
- 默认先排除译本，再按目录深度和相对路径排序，根目录优先。--limit N 处理过滤后的前 N 篇，清单同时记录所有命中的译本跳过项。每次运行都会更新两份清单。输出目录下的 SQLite 缓存记录成功提取的来源指纹、产物校验值和统计。

## 实测结果

| 运行 | 新提取成功 | 缓存复用 | 跳过译本 | 疑似扫描件 | 解析异常 | 检出表格或分页面片段 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 两篇试跑 `--limit 2` | 2 | 0 | 11 | 1 | 0 | 4 |
| 全库默认运行 | 16 | 2 | 11 | 2 | 0 | 60 |

| 分类 | 已生成正文 |
| --- | ---: |
| 根目录 | 10 |
| 土体侧向位移对桩的影响 | 2 |
| 承力盘对桩土侧向传力的影响 | 3 |
| 桩顶水平荷载数值分析相关 | 3 |

| 疑似扫描件 | PDF 页数 | 非空白字符数 | 平均每页非空白字符数 |
| --- | ---: | ---: | ---: |
| 1997 - Centrifuge Modelling of Pile Groups Adjacent to Surcharge Loads.pdf | 11 | 308 | 28.00 |
| 土体侧向位移对桩的影响/01_Poulos_1995_Model_tests_single_piles.pdf | 8 | 224 | 28.00 |

逐份检查了 18 份正文的连续页码、11 份表格文件的页码范围和 Markdown 列数，以及两份清单的字段、编码和记录一致性。对照原页抽查了 2021 年地下水位上升论文 PDF 第 5、7、8、10 页的 4 张表，核对了桩长、桩径、荷载、渗透系数及单位。Guo 和 Qin（2010）的 5 张表定位到 PDF 第 6、9、15、16 页。另用临时样本验证了损坏 PDF 后继续处理、嵌套目录、包含译本、强制重跑、源文件变化和缺失输出后的重提取。

## 对接 DeepSeek 与原文核对

从清单选取 ok 或 cached 且 suspected_scanned 为 false 的行，将 text_md 和存在的 tables_md 一并作为结构化抽取输入。将 PDF 物理页码、图表编号、数值、单位和适用工况随抽取结果保留，关键数值回到对应原页复核。

本版使用 PDF 的文本层，暂未执行 OCR。两篇疑似扫描件的文本层仅有水印，已渲染并抽查各自的 PDF 首页。图像形式的局部表格也可能漏检，例如 Ti 等（2009）PDF 第 12 页的 Table 1。复杂合并表头、跨页续表和公式需要结合原页理解，表格文件可能用换行保留同一单元格中的多项内容。
