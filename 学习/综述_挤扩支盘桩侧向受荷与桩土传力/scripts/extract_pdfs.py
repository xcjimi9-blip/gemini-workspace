"""将综述文献批量提取为带 PDF 物理页码的 Markdown。"""

import argparse
from bisect import bisect_right
import csv
from dataclasses import asdict, dataclass
from hashlib import file_digest
from html import escape
from io import StringIO
import json
from pathlib import Path
import re
import sqlite3
from statistics import median
import sys
from tempfile import NamedTemporaryFile

import pymupdf


WORKSPACE = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = WORKSPACE.parent / "综述所需文献"
DEFAULT_OUTPUT = WORKSPACE / "04_Codex交接区" / "outputs" / "extracted_pdfs"
TRANSLATION_MARKERS = (".zh-cn.mono.pdf", ".zh-cn.lr_dual.pdf", "中文译本.pdf")
ROOT_CATEGORY = "根目录"
SCAN_THRESHOLD = 50
CACHE_VERSION = f"5:{pymupdf.__version__}"
TEXT_CLEANUP = str.maketrans({
    **dict.fromkeys(range(0, 32)),
    **dict.fromkeys(range(127, 160)),
    "\t": " ",
    "ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl",
})
TABLE_CAPTION = re.compile(
    r"^\s*(?:Table\s+|表\s*)[A-Za-z]?\d+(?:[.．\-－]\d+)*"
    r"(?=[\s.:：．、（(]|[^\x00-\x7f]|$)", re.IGNORECASE
)
FIGURE_CAPTION = re.compile(r"^\s*(?:Fig(?:ure)?\.?\s+|图\s*)\d+(?=[\s.:：．、]|[^\x00-\x7f]|$)", re.I)


@dataclass
class Result:
    category: str
    source_pdf: str
    text_md: str = ""
    tables_md: str = ""
    pages: int | None = None
    char_count: int | None = None
    avg_chars_per_page: float | None = None
    table_count: int | None = None
    suspected_scanned: bool | None = None
    status: str = "error"
    error: str = ""


@dataclass
class Table:
    box: pymupdf.Rect
    rows: list[list[str]]
    caption: str = ""


@dataclass
class TextLine:
    box: pymupdf.Rect
    text: str

    @property
    def center_y(self) -> float:
        return (self.box.y0 + self.box.y1) / 2


def literal_md(text: str) -> str:
    # 保留数值、公式符号和表格中的竖线，避免将原文误解释成 Markdown。
    return re.sub(r"([\\|*_~\x60\[\]])", r"\\\1", escape(text, quote=False))


def span_content(spans: list[dict], *, markup: bool) -> str:
    if not spans:
        return ""
    main = max(spans, key=lambda span: span["size"])
    baseline = main["origin"][1]
    parts = []
    for span in spans:
        value = span["text"].translate(TEXT_CLEANUP)
        if markup:
            value = literal_md(value)
            delta = span["origin"][1] - baseline
            if span["size"] < 0.9 * main["size"] and abs(delta) >= 0.8:
                tag = "sup" if delta < 0 else "sub"
                value = f"<{tag}>{value}</{tag}>"
        parts.append(value)
    return "".join(parts).strip().replace("</sup><sup>", "").replace("</sub><sub>", "")


def page_text(blocks: list[dict]) -> tuple[str, int, list[TextLine], list[TextLine]]:
    paragraphs = []
    lines = []
    captions = []
    count = 0
    # 按 PDF 的文本块顺序保留分段，避免逐行横跨双栏或拼接表格数值。
    for block in blocks:
        paragraph = []
        for line in block["lines"]:
            spans = line["spans"]
            plain = span_content(spans, markup=False)
            if not plain:
                continue
            count += sum(not char.isspace() for char in plain)
            content = span_content(spans, markup=True)
            paragraph.append(content)
            box = pymupdf.Rect(line["bbox"])
            if TABLE_CAPTION.match(plain):
                captions.append(TextLine(box, content))
            if abs(line["dir"][1]) < 0.1:
                lines.append(TextLine(box, content))
        if paragraph:
            paragraphs.append("\n".join(paragraph))
    return "\n\n".join(paragraphs), count, lines, captions


def closest_caption(box: pymupdf.Rect, captions: list[TextLine]) -> tuple[float, str]:
    closest = (float("inf"), "")
    for caption in captions:
        if caption.box.x1 <= box.x0 or caption.box.x0 >= box.x1:
            continue
        gap = max(box.y0 - caption.box.y1, caption.box.y0 - box.y1)
        if -2 <= gap <= 28 and abs(gap) < closest[0]:
            closest = (abs(gap), caption.text)
    return closest


def horizontal_rules(drawings: list[dict]) -> list[tuple[float, float, float]]:
    rules = set()
    for drawing in drawings:
        for kind, *items in drawing["items"]:
            if kind == "l":
                start, end = items
                if abs(start.y - end.y) > 1:
                    continue
                y = (start.y + end.y) / 2
                left, right = sorted((start.x, end.x))
            elif kind == "re" and items[0].height <= 2.5:
                rect = items[0]
                y, left, right = (rect.y0 + rect.y1) / 2, rect.x0, rect.x1
            else:
                continue
            if right - left >= 12:
                rules.add((round(y, 2), round(left, 2), round(right, 2)))
    # 部分期刊按列绘制横线，先拼合同一高度上首尾衔接的线段。
    by_height = {}
    for y, left, right in rules:
        by_height.setdefault(round(y * 2) / 2, []).append((left, right))
    merged = []
    for y, segments in sorted(by_height.items()):
        joined = []
        for left, right in sorted(segments):
            if joined and left <= joined[-1][1] + 1.5:
                joined[-1][1] = max(right, joined[-1][1])
            else:
                joined.append([left, right])
        merged.extend((y, left, right) for left, right in joined if right - left >= 35)
    return merged


def group_rows(lines: list[TextLine]) -> list[list[TextLine]]:
    rows = []
    for line in sorted(lines, key=lambda item: item.center_y):
        if not rows or line.center_y - rows[-1][0].center_y > 3:
            rows.append([])
        rows[-1].append(line)
    return [sorted(row, key=lambda item: item.box.x0) for row in rows]


def three_rule_rows(
    header: list[TextLine], body: list[TextLine]
) -> list[list[str]]:
    body_rows = group_rows(body)
    if not header or not body_rows:
        return []
    # 用列数最多的一行定位列间空隙，再将多行表头按列归并。
    widest = max(body_rows, key=lambda row: (len(row), sum(line.box.width for line in row)))
    cuts = [
        (left.box.x1 + right.box.x0) / 2
        for left, right in zip(widest, widest[1:])
        if right.box.x0 - left.box.x1 >= 3
    ]
    if not cuts:
        return []

    def column(line: TextLine) -> int:
        return bisect_right(cuts, (line.box.x0 + line.box.x1) / 2)

    def cells(row: list[TextLine]) -> list[str]:
        values = [[] for _ in range(len(cuts) + 1)]
        for line in sorted(row, key=lambda item: (item.center_y, item.box.x0)):
            values[column(line)].append(line.text)
        return ["<br>".join(parts) for parts in values]

    heading = cells(header)
    if sum(bool(cell) for cell in heading) < 2:
        return []

    # 多行单元格常在其余列的基线两侧。按整行基线判断相邻片段是否属于同一逻辑行。
    row_height = median(line.box.height for line in body)
    merged_rows = []
    for row in body_rows:
        if merged_rows:
            previous = merged_rows[-1]
            distance = median(line.center_y for line in row) - median(
                line.center_y for line in previous
            )
            current_columns = {column(line) for line in row}
            previous_columns = {column(line) for line in previous}
            if distance <= row_height * 0.68 and (
                current_columns.isdisjoint(previous_columns)
                or (min(len(current_columns), len(previous_columns)) == 1
                    and max(len(current_columns), len(previous_columns)) >= 2)
            ):
                previous.extend(row)
                continue
        merged_rows.append(row)
    return [heading, *(cells(row) for row in merged_rows)]


def overlaps(left: pymupdf.Rect, right: pymupdf.Rect) -> bool:
    intersection = (left & right).get_area()
    return intersection > 0.5 * min(left.get_area(), right.get_area())


def captioned_tables(
    lines: list[TextLine], captions: list[TextLine], drawings: list[dict]
) -> list[Table]:
    rules = horizontal_rules(drawings)
    tables = []
    for caption in captions:
        candidate = None
        for top, left, right in rules:
            if not (-2 <= top - caption.box.y1 <= 38 and left - 12 <= caption.box.x0 <= right):
                continue
            next_caption = min(
                (line.box.y0 for line in captions
                 if line.box.y0 > top and left - 12 <= line.box.x0 <= right),
                default=float("inf"),
            )
            below = [
                y for y, x0, x1 in rules if y - top >= 7 and y < next_caption
                and abs(x0 - left) <= 3 and abs(x1 - right) <= 3
            ]
            # 用表题、三条同宽横线及表头共同约束范围，避免对整页正文猜表格。
            if len(below) < 2:
                continue
            separator = below[0]
            # 表内分组也可能有同宽横线，继续向下，直到下一表题或整行正文。
            bottom = None
            for y in below[1:]:
                if y - separator < 7:
                    continue
                if any(
                    separator < line.center_y < y and left - 2 <= line.box.x0
                    and line.box.x1 <= right + 2 and line.box.width > (right - left) * 0.75
                    and len(line.text) > 65
                    for line in lines
                ):
                    break
                bottom = y
            if bottom is None:
                continue
            interior = [
                line for line in lines if top < line.center_y < bottom
                and left - 2 <= line.box.x0 and line.box.x1 <= right + 2
            ]
            rows = three_rule_rows(
                [line for line in interior if line.center_y < separator],
                [line for line in interior if line.center_y >= separator],
            )
            if len(rows) < 2 or not any(sum(bool(cell) for cell in row) >= 2 for row in rows[1:]):
                continue
            table = Table(pymupdf.Rect(left, top, right, bottom), rows, caption.text)
            if candidate is None or sum(bool(cell) for row in rows for cell in row) > sum(
                bool(cell) for row in candidate.rows for cell in row
            ):
                candidate = table
        if candidate is not None and not any(overlaps(candidate.box, table.box) for table in tables):
            tables.append(candidate)
    return tables


def table_candidates(
    page: pymupdf.Page, lines: list[TextLine], captions: list[TextLine]
) -> list[Table]:
    if not lines:
        return []
    drawings = page.get_drawings()
    if not drawings:
        return []
    tables = []
    figures = [line for line in lines if FIGURE_CAPTION.match(line.text)]
    for raw in page.find_tables(strategy="lines_strict", paths=drawings, use_layout=False).tables:
        box = pymupdf.Rect(raw.bbox)
        caption_distance, caption = closest_caption(box, captions)
        figure_distance, _ = closest_caption(box, figures)
        if figure_distance < caption_distance:
            continue
        rows = []
        for raw_row in raw.rows:
            row = []
            for cell in raw_row.cells:
                if cell is None:
                    row.append("")
                    continue
                # 单元格内保留从字体基线能恢复的上标和下标。
                _, _, cell_lines, _ = page_text(
                    page.get_text("dict", clip=pymupdf.Rect(cell), flags=pymupdf.TEXTFLAGS_TEXT)["blocks"]
                )
                row.append("<br>".join(line.text for line in cell_lines))
            if any(row):
                rows.append(row)
        # 无表题的小网格至少要有两行不同的值，过滤图例和示意图里的框线。
        distinct_rows = sum(len(set(row) - {""}) >= 2 for row in rows)
        if len(rows) < 2 or raw.col_count < 2 or distinct_rows < (1 if caption else 2):
            continue
        tables.append(Table(box, rows, caption))
    for table in captioned_tables(lines, captions, drawings):
        if not any(overlaps(table.box, existing.box) for existing in tables):
            tables.append(table)
    return sorted(tables, key=lambda table: (table.box.y0, table.box.x0))


def table_markdown(table: Table, number: int) -> str:
    header, *body = table.rows
    rows = [header, ["---"] * len(header), *body]
    heading = table.caption or f"本页检出表格 {number}"
    return "### " + heading + "\n\n" + "\n".join(
        "| " + " | ".join(row) + " |" for row in rows
    )


def extract(source: Path, result: Result) -> tuple[str, str]:
    text_pages = []
    table_pages = []
    count = 0
    table_count = 0
    with pymupdf.open(source) as document:
        if document.needs_pass:
            raise ValueError("PDF 需要密码")
        result.pages = len(document)
        if not result.pages:
            raise ValueError("PDF 没有可解析页面")
        for number, page in enumerate(document, start=1):
            marker = f"<!-- Page {number} -->"
            try:
                text, chars, lines, captions = page_text(
                    page.get_text("dict", flags=pymupdf.TEXTFLAGS_TEXT)["blocks"]
                )
                tables = table_candidates(page, lines, captions)
            except Exception as exc:
                raise RuntimeError(f"PDF 第 {number} 页：{exc}") from exc
            text_pages.append(f"{marker}\n\n{text}" if text else marker)
            if tables:
                tables_md = "\n\n".join(
                    table_markdown(table, index) for index, table in enumerate(tables, start=1)
                )
                table_pages.append(f"{marker}\n\n{tables_md}")
            count += chars
            table_count += len(tables)
    average = count / result.pages
    result.char_count = count
    result.avg_chars_per_page = round(average, 2)
    result.suspected_scanned = average < SCAN_THRESHOLD
    result.table_count = table_count
    return "\n\n".join(text_pages) + "\n", "\n\n".join(table_pages)


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def atomic_write(path: Path, content: str, *, encoding: str = "utf-8") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(
        mode="w", encoding=encoding, newline="", dir=path.parent, delete=False
    ) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(content)
            stream.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)


def output_path(output: Path, name: str) -> Path:
    path = output / name
    if not path.resolve().is_relative_to(output):
        raise ValueError(f"产物路径指向输出目录之外：{name}")
    return path


def process_file(
    source: Path, output: Path, result: Result, target: str,
    cache: sqlite3.Connection, *, overwrite: bool,
) -> Result:
    try:
        text = output_path(output, target + ".md")
        tables = output_path(output, target + "_tables.md")
        fingerprint = digest(source)
        previous = cache.execute(
            "SELECT version, fingerprint, result, text_hash, table_hash FROM extracted WHERE source = ?",
            (result.source_pdf,),
        ).fetchone()
        if previous is not None and not overwrite:
            version, saved_fingerprint, record, text_hash, table_hash = previous
            if (
                version == CACHE_VERSION and saved_fingerprint == fingerprint
                and text.is_file() and digest(text) == text_hash
                and (table_hash is None and not tables.exists()
                    or table_hash is not None and tables.is_file() and digest(tables) == table_hash)
            ):
                cached = Result(**json.loads(record))
                cached.status = "cached"
                return cached
        body, table_content = extract(source, result)
        if digest(source) != fingerprint:
            raise RuntimeError("PDF 在提取过程中发生变化，请重试")
        atomic_write(text, body)
        if table_content:
            atomic_write(tables, table_content + "\n")
            result.tables_md = tables.relative_to(output).as_posix()
        elif previous is not None and previous[4] is not None:
            # 仅清理由本工具登记、内容仍相同的旧表格产物。
            if tables.is_file() and digest(tables) == previous[4]:
                tables.unlink()
        result.text_md = text.relative_to(output).as_posix()
        result.status = "ok"
        cache.execute(
            "INSERT OR REPLACE INTO extracted VALUES (?, ?, ?, ?, ?, ?)",
            (result.source_pdf, CACHE_VERSION, fingerprint, json.dumps(asdict(result)),
             digest(text), digest(tables) if table_content else None),
        )
    except Exception as exc:
        result.text_md = ""
        result.tables_md = ""
        result.status = "error"
        result.error = f"{type(exc).__name__}: {exc}"
    return result


def write_manifests(output: Path, results: list[Result]) -> None:
    rows = [asdict(result) for result in results]
    csv_text = StringIO(newline="")
    writer = csv.DictWriter(csv_text, fieldnames=tuple(Result.__dataclass_fields__))
    writer.writeheader()
    for row in rows:
        csv_row = {key: str(value).lower() if isinstance(value, bool) else value
                   for key, value in row.items()}
        writer.writerow(csv_row)
    atomic_write(
        output_path(output, "manifest.json"),
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8-sig",
    )
    atomic_write(output_path(output, "manifest.csv"), csv_text.getvalue(), encoding="utf-8-sig")


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("请输入大于 0 的整数")
    return number


def run(args: argparse.Namespace) -> int:
    input_dir, output = args.input.resolve(), args.output.resolve()
    if not input_dir.is_dir():
        raise ValueError(f"输入目录不存在：{input_dir}")
    if output.is_relative_to(input_dir) or input_dir.is_relative_to(output):
        raise ValueError("输入与输出目录必须互相独立，以保护原始文献")
    sources = sorted(
        (source.relative_to(input_dir) for source in input_dir.rglob("*")
         if source.suffix.casefold() == ".pdf" and source.is_file()),
        key=lambda path: (len(path.parts), path.as_posix().casefold(), path.as_posix()),
    )
    results = []
    eligible = []
    owners = {}
    for path in sources:
        category = ROOT_CATEGORY if path.parent == Path(".") else path.parent.as_posix()
        target = f"{category}/{path.stem}"
        result = Result(category=category, source_pdf=path.as_posix())
        if not args.include_translations and any(
            marker in path.name.casefold() for marker in TRANSLATION_MARKERS
        ):
            result.status = "skipped_translation"
            results.append(result)
            continue
        eligible.append((path, result, target))
        for name in (target + ".md", target + "_tables.md"):
            resolved = (output / name).resolve()
            owners.setdefault(resolved.as_posix().casefold(), []).append(result.source_pdf)

    output.mkdir(parents=True, exist_ok=True)
    # 用 SQLite 同时保存断点和持有写锁，避免两个进程交叉覆盖同一套输出。
    with sqlite3.connect(output_path(output, ".extraction_cache.sqlite3")) as cache:
        cache.execute("BEGIN IMMEDIATE")
        cache.execute(
            "CREATE TABLE IF NOT EXISTS extracted ("
            "source TEXT PRIMARY KEY, version TEXT, fingerprint TEXT, result TEXT, "
            "text_hash TEXT, table_hash TEXT)"
        )
        for path, result, target in eligible[:args.limit]:
            colliding = {
                owner for name in (target + ".md", target + "_tables.md")
                for owner in owners[(output / name).resolve().as_posix().casefold()]
                if owner != result.source_pdf
            }
            if colliding:
                result.error = "目标文件名冲突：" + "、".join(sorted(colliding))
            else:
                result = process_file(
                    input_dir / path, output, result, target, cache, overwrite=args.overwrite
                )
            results.append(result)
            print(f"[{result.status}] {result.source_pdf}" + (
                "（疑似扫描件）" if result.suspected_scanned else ""
            ) + (f"：{result.error}" if result.error else ""), flush=True)
        # 试跑只报告本次结果，缓存仍保留此前成功提取过的文献。
        order = {path.as_posix(): index for index, path in enumerate(sources)}
        results.sort(key=lambda result: order[result.source_pdf])
        write_manifests(output, results)

    counts = {name: sum(result.status == name for result in results)
              for name in ("ok", "cached", "skipped_translation", "error")}
    print(
        f"共扫描 {len(sources)} 篇；本次成功 {counts['ok']} 篇，复用 {counts['cached']} 篇，"
        f"跳过译本 {counts['skipped_translation']} 篇，"
        f"疑似扫描件 {sum(result.suspected_scanned is True for result in results)} 篇，"
        f"异常 {counts['error']} 篇。清单：{output}",
        flush=True,
    )
    return int(counts["error"] > 0)


def main() -> int:
    # Windows 重定向日志时可能默认使用本地代码页，统一用 UTF-8 输出中文路径和状态。
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="只读 PDF 文献库路径")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Markdown 与清单输出路径")
    parser.add_argument("--include-translations", action="store_true", help="一并处理译本和双语文件")
    parser.add_argument("--limit", type=positive_int, metavar="N", help="仅处理过滤后的前 N 篇")
    parser.add_argument("--overwrite", action="store_true", help="强制重新提取本次选中的 PDF")
    try:
        return run(parser.parse_args())
    except (OSError, ValueError, sqlite3.Error) as exc:
        parser.exit(2, f"批处理失败：{exc}\n")


if __name__ == "__main__":
    sys.exit(main())
