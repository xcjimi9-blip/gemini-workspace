"""轻量本地文件监听脚本：检测到工作区进展变动后自动刷新并推送至 https://100233683.xyz。"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
WORK_ROOT = SCRIPTS_DIR.parent
LEARN_ROOT = WORK_ROOT.parent
PUBLISH_SCRIPT = SCRIPTS_DIR / "publish_dashboard.py"

WATCH_TARGETS = [
    LEARN_ROOT / "综述写作框架.md",
    LEARN_ROOT / "综述所需文献",
    WORK_ROOT / "02_DeepSeek初筛卡片",
    WORK_ROOT / "03_矩阵与大纲",
    WORK_ROOT / "04_Codex交接区",
    WORK_ROOT / "05_成稿与核对",
]

# 排除由看板构建本身生成的产物，避免自触发死循环
IGNORED_PARTS = {"pages_dist", ".venv", "__pycache__"}
IGNORED_NAMES = {"workflow_state.json", "工作流看板.html"}


def snapshot_workspace() -> dict[str, tuple[int, int]]:
    """采集工作区关键文件的 (mtime_ns, size) 指纹快照。"""
    snap: dict[str, tuple[int, int]] = {}
    for target in WATCH_TARGETS:
        if not target.exists():
            continue
        if target.is_file():
            st = target.stat()
            snap[str(target)] = (st.st_mtime_ns, st.st_size)
            continue
        for path in target.rglob("*"):
            if not path.is_file():
                continue
            if path.name in IGNORED_NAMES or path.name.startswith("."):
                continue
            if any(part in IGNORED_PARTS for part in path.parts):
                continue
            try:
                st = path.stat()
                snap[str(path)] = (st.st_mtime_ns, st.st_size)
            except OSError:
                continue
    return snap


def diff_snapshots(old: dict[str, tuple[int, int]], new: dict[str, tuple[int, int]]) -> list[str]:
    """返回发生新增、修改或删除的相对路径列表。"""
    changed: list[str] = []
    for k, v in new.items():
        if old.get(k) != v:
            changed.append(k)
    for k in old:
        if k not in new:
            changed.append(k)
    return changed


def trigger_publish(project_name: str) -> None:
    """调用 publish_dashboard.py 刷新状态并推送至 Cloudflare Pages。"""
    ts = datetime.now().strftime("%H:%M:%S")
    print(f"[{ts}] 检测到工作区更新，开始自动同步线上看板...")
    proc = subprocess.run(
        [sys.executable, str(PUBLISH_SCRIPT), "--project-name", project_name],
        cwd=str(SCRIPTS_DIR),
    )
    ts_end = datetime.now().strftime("%H:%M:%S")
    if proc.returncode == 0:
        print(f"[{ts_end}] 自动同步完成！线上页面将在 15 秒内无刷新热更新。")
    else:
        print(f"[{ts_end}] 自动同步失败（退出码 {proc.returncode}），等待下次变动重试。", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description="监听综述工作区文件变动并自动发布线上看板")
    parser.add_argument("--interval", type=float, default=3.0, help="轮询间隔秒数（默认 3 秒）")
    parser.add_argument("--debounce", type=float, default=5.0, help="防抖等待秒数（默认 5 秒）")
    parser.add_argument("--project-name", default="pelican1", help="Cloudflare Pages 项目名")
    parser.add_argument("--once", action="store_true", help="仅采集快照并打印监控文件数后退出（用于自检）")
    args = parser.parse_args()

    baseline = snapshot_workspace()
    print(
        f"[{datetime.now().strftime('%H:%M:%S')}] 已启动综述工作区实时监听（共纳管 {len(baseline)} 个文件，"
        f"轮询 {args.interval:g}s，防抖 {args.debounce:g}s）。按 Ctrl+C 停止。"
    )
    if args.once:
        return 0

    pending_since: float | None = None
    last_changed: list[str] = []

    try:
        while True:
            time.sleep(args.interval)
            current = snapshot_workspace()
            changed = diff_snapshots(baseline, current)
            if changed:
                baseline = current
                last_changed = changed
                pending_since = time.monotonic()
                print(
                    f"[{datetime.now().strftime('%H:%M:%S')}] 发现 {len(changed)} 处变动"
                    f"（如 {Path(changed[0]).name}），等待 {args.debounce:g}s 防抖后推送..."
                )
            elif pending_since is not None and (time.monotonic() - pending_since) >= args.debounce:
                pending_since = None
                last_changed = []
                trigger_publish(args.project_name)
                # 推送完成后刷新基准快照，避免把刚刚产生的新产物误判为下一次变动
                baseline = snapshot_workspace()
    except KeyboardInterrupt:
        print("\n已停止实时监听。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
