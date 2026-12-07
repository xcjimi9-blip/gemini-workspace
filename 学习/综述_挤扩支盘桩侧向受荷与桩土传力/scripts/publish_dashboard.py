"""一键刷新综述工作流状态、重新渲染看板并推送到 Cloudflare Pages（项目：pelican1）。"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
WORK_ROOT = SCRIPTS_DIR.parent
RENDER_SCRIPT = SCRIPTS_DIR / "render_dashboard.py"
DASHBOARD_HTML = WORK_ROOT / "工作流看板.html"
STATE_JSON = WORK_ROOT / "03_矩阵与大纲" / "workflow_state.json"
DIST_DIR = WORK_ROOT / "04_Codex交接区" / "outputs" / "pages_dist"
DEFAULT_PROJECT_NAME = "pelican1"


def run_cmd(cmd: list[str], cwd: Path | None = None) -> int:
    """运行外部命令并实时输出日志。"""
    proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None)
    return proc.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="刷新并发布综述工作流看板至 Cloudflare Pages")
    parser.add_argument("--project-name", default=DEFAULT_PROJECT_NAME, help="Cloudflare Pages 项目名")
    parser.add_argument("--branch", default="main", help="部署分支（默认 main 对应生产环境）")
    parser.add_argument("--skip-refresh", action="store_true", help="跳过刷新 JSON 和 HTML，直接发布现有看板")
    parser.add_argument("--dry-run", action="store_true", help="仅生成 pages_dist/index.html，不执行线上推送")
    args = parser.parse_args()

    # 1. 刷新状态 JSON 并重新渲染看板 HTML
    if not args.skip_refresh:
        print("[1/3] 刷新工作流状态并重新渲染看板 HTML...")
        code = run_cmd([sys.executable, str(RENDER_SCRIPT), "--refresh-state"], cwd=SCRIPTS_DIR)
        if code != 0:
            print("刷新看板失败，已中止发布。", file=sys.stderr)
            return code

    if not DASHBOARD_HTML.exists():
        print(f"未找到看板文件: {DASHBOARD_HTML}", file=sys.stderr)
        return 1

    # 2. 准备 Pages 发布目录（index.html + 供无刷新热更新的 state.json）
    print("[2/3] 准备 Pages 发布目录...")
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    index_html = DIST_DIR / "index.html"
    shutil.copy2(DASHBOARD_HTML, index_html)
    if STATE_JSON.exists():
        shutil.copy2(STATE_JSON, DIST_DIR / "state.json")
    print(f"已更新发布文件: {index_html} ({index_html.stat().st_size:,} 字节) + state.json")

    if args.dry_run:
        print("[dry-run] 已完成本地构建，跳过线上推送。")
        return 0

    # 3. 推送到 Cloudflare Pages
    print(f"[3/3] 推送到 Cloudflare Pages 项目 `{args.project_name}` ...")
    npx_exe = shutil.which("npx.cmd") or shutil.which("npx")
    if not npx_exe:
        print("未检测到 npx，请确认 Node.js 已正确安装。", file=sys.stderr)
        return 1

    deploy_cmd = [
        npx_exe,
        "--yes",
        "wrangler",
        "pages",
        "deploy",
        str(DIST_DIR),
        "--project-name",
        args.project_name,
        "--branch",
        args.branch,
    ]
    code = run_cmd(deploy_cmd, cwd=WORK_ROOT)
    if code != 0:
        print(
            "推送失败。如果是首次使用，请先在终端执行 `npx wrangler login` 完成 Cloudflare 授权后再重试。",
            file=sys.stderr,
        )
        return code

    print("发布成功！请稍候几秒刷新 https://100233683.xyz 查看最新看板。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
