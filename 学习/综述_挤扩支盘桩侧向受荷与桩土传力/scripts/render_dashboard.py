"""将综述工作流状态渲染为可离线打开的单文件 HTML。"""

from __future__ import annotations

import argparse
from base64 import b64encode
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile
from typing import Any


SCRIPTS_DIR = Path(__file__).resolve().parent
WORKSPACE = SCRIPTS_DIR.parent
STATE_PATH = WORKSPACE / "03_矩阵与大纲" / "workflow_state.json"
STATE_BUILDER = SCRIPTS_DIR / "build_workflow_state.py"
DASHBOARD_PATH = WORKSPACE / "工作流看板.html"
KPI_KEYS = (
    "total_papers", "has_pdf", "missing_pdf",
    "extracted_ok", "suspected_scanned", "cards_done",
)
SCRIPT_ESCAPES = str.maketrans(
    {"<": r"\u003c", ">": r"\u003e", "&": r"\u0026", "\u2028": r"\u2028", "\u2029": r"\u2029"}
)


HTML = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; connect-src 'self'; style-src 'unsafe-inline'; script-src 'sha256-__SCRIPT_HASH__'; base-uri 'none'; form-action 'none'">
  <title>AI 综述工作流看板</title>
  <style>
    :root {
      font-family: "Segoe UI", "Microsoft YaHei UI", "Microsoft YaHei", system-ui, sans-serif;
      font-synthesis: none;
      color: #172b32;
      background: #f3f6f6;
      --ink: #172b32;
      --muted: #52666d;
      --line: #dce5e7;
      --surface: #fff;
      --accent: #116660;
      --accent-soft: #e5f3ef;
      --mono: "Cascadia Code", Consolas, "Microsoft YaHei UI", monospace;
    }
    *, *::before, *::after { box-sizing: border-box; }
    body { margin: 0; font-size: 14px; line-height: 1.5; }
    body:has(.drawer[open]) { overflow: hidden; }
    h1, h2, h3, p, dl, dd { margin: 0; }
    button, input, select { font: inherit; }
    button { cursor: pointer; }
    [hidden] { display: none !important; }
    :focus-visible { outline: 2px solid #147b74; outline-offset: 3px; }
    .wrap { width: min(calc(100% - 72px), 1488px); margin-inline: auto; }
    .masthead { position: relative; background: linear-gradient(180deg, #ffffff 0%, #f8fbfb 100%); border-bottom: 1px solid var(--line); }
    .masthead::before { content: ""; position: absolute; inset: 0 0 auto 0; height: 4px; background: linear-gradient(90deg, #0f766e, #4f46e5, #d97706, #be123c, #0f766e); background-size: 240% 100%; animation: top-flow 10s linear infinite; }
    .masthead .wrap { display: flex; align-items: center; justify-content: space-between; gap: 24px; padding-block: 24px; }
    .identity { min-width: 0; }
    .product { display: flex; align-items: center; gap: 8px; color: var(--accent); font-size: 12px; font-weight: 750; letter-spacing: .08em; }
    .product .icon { width: 18px; height: 18px; }
    h1 { margin-top: 6px; font-size: clamp(23px, 2.5vw, 37px); line-height: 1.24; font-weight: 750; overflow-wrap: anywhere; }
    .updated { flex: none; padding-left: 20px; border-left: 1px solid var(--line); }
    .updated span { display: flex; align-items: center; gap: 7px; color: var(--muted); font-size: 12px; }
    .live-dot { width: 8px; height: 8px; border-radius: 50%; background: #10b981; position: relative; flex: none; }
    .live-dot::after { content: ""; position: absolute; inset: -4px; border-radius: 50%; border: 2px solid #10b981; opacity: .55; animation: pulse-ring 2.2s cubic-bezier(.22,1,.36,1) infinite; }
    .updated time { font-family: var(--mono); font-size: 13px; font-weight: 600; }
    .sync-tag { display: inline-flex; align-items: center; gap: 5px; margin-top: 4px; font-size: 11px; font-weight: 650; color: #0f766e; background: #e6f4f1; padding: 2px 7px; border-radius: 999px; }
    .sync-toast { position: fixed; right: 20px; bottom: 20px; z-index: 40; padding: 9px 14px; border-radius: 10px; background: #103738; color: #effaf8; font-size: 12.5px; font-weight: 650; box-shadow: 0 12px 28px #0c262738; animation: rise-in .3s cubic-bezier(.22,1,.36,1) both; }
    main.wrap { padding-block: 24px 40px; }
    main > section + section { margin-top: 30px; }
    .section-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 14px; flex-wrap: wrap; }
    .section-sub { color: var(--muted); font-size: 12.5px; font-weight: 550; }
    h2 { font-size: 20px; line-height: 1.35; letter-spacing: .02em; }
    .icon { width: 17px; height: 17px; flex: none; fill: none; stroke: currentColor; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; vertical-align: middle; }
    .kpis { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 12px; }
    .metric { min-width: 0; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 14px 15px 12px; box-shadow: 0 1px 2px #102a3008; transition: transform .26s cubic-bezier(.22,1,.36,1), box-shadow .26s ease, border-color .26s ease; animation: rise-in .55s cubic-bezier(.22,1,.36,1) both; animation-delay: var(--d, 0ms); }
    .metric:hover { transform: translateY(-3px); box-shadow: 0 10px 22px -12px #102a3026; border-color: #b8d2d0; }
    .metric.warning { background: #fff7eb; border-color: #efdfc5; }
    .metric.missing { background: #fff2ee; border-color: #efdad3; }
    /* 多 Agent 协作指挥台 */
    .agents-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; }
    .agent-card { --ac: #0f766e; --ac-soft: #e6f4f1; --ac-border: #bfe3dc; position: relative; display: flex; flex-direction: column; min-width: 0; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid var(--ac); border-radius: 13px; padding: 15px 15px 14px; box-shadow: 0 2px 6px #102a3008; transition: transform .28s cubic-bezier(.22,1,.36,1), box-shadow .28s ease; animation: rise-in .6s cubic-bezier(.22,1,.36,1) both; animation-delay: var(--d, 0ms); }
    .agent-card:hover { transform: translateY(-4px); box-shadow: 0 14px 28px -14px #102a302b; }
    .agent-card.codex { --ac: #b45309; --ac-soft: #fef3e2; --ac-border: #f3d5a5; }
    .agent-card.deepseek { --ac: #4338ca; --ac-soft: #eef0ff; --ac-border: #c7cdfa; }
    .agent-card.lala { --ac: #be123c; --ac-soft: #fff0f4; --ac-border: #f7c5d3; }
    .agent-top { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
    .agent-id-wrap { display: flex; align-items: center; gap: 10px; min-width: 0; }
    .agent-avatar { width: 36px; height: 36px; border-radius: 10px; background: var(--ac-soft); color: var(--ac); border: 1px solid var(--ac-border); display: grid; place-items: center; font-weight: 800; font-size: 13px; flex: none; }
    .agent-name { font-size: 15px; font-weight: 780; color: var(--ink); line-height: 1.25; }
    .agent-role { font-size: 11.5px; color: var(--muted); margin-top: 2px; line-height: 1.35; }
    .ring-wrap { position: relative; width: 52px; height: 52px; flex: none; display: grid; place-items: center; }
    .ring-svg { width: 52px; height: 52px; transform: rotate(-90deg); }
    .ring-track { fill: none; stroke: #e7eef0; stroke-width: 5; }
    .ring-fill { fill: none; stroke: var(--ac); stroke-width: 5; stroke-linecap: round; transition: stroke-dashoffset 1.05s cubic-bezier(.22,1,.36,1); }
    .ring-text { position: absolute; font: 750 11.5px/1 var(--mono); color: var(--ink); }
    .agent-status-bar { display: flex; align-items: center; justify-content: space-between; gap: 8px; margin-top: 12px; padding: 7px 10px; border-radius: 8px; background: var(--ac-soft); color: var(--ac); font-size: 12px; font-weight: 680; }
    .agent-state-pill { display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; }
    .state-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--ac); position: relative; }
    .agent-card.active .state-dot::after { content: ""; position: absolute; inset: -4px; border-radius: 50%; border: 2px solid var(--ac); animation: pulse-ring 1.8s cubic-bezier(.22,1,.36,1) infinite; }
    .agent-count { font: 700 11.5px/1 var(--mono); opacity: .9; white-space: nowrap; }
    .agent-focus { margin-top: 9px; font-size: 12px; color: #364f57; line-height: 1.45; }
    .agent-focus strong { color: var(--ink); }
    .agent-tasks { list-style: none; margin: 11px 0 0; padding: 10px 0 0; border-top: 1px dashed #e2ebed; display: flex; flex-direction: column; gap: 8px; flex: 1; }
    .task-item { display: flex; align-items: flex-start; gap: 8px; padding: 6px 8px; border-radius: 7px; background: #f8fbfb; border: 1px solid #edf2f3; transition: background .2s ease, border-color .2s ease; }
    .task-item.in_progress { background: var(--ac-soft); border-color: var(--ac-border); }
    .task-item.pending { opacity: .72; background: #fafcfc; }
    .task-mark { width: 17px; height: 17px; border-radius: 50%; display: grid; place-items: center; font-size: 10px; font-weight: 800; flex: none; margin-top: 1px; }
    .task-item.done .task-mark { background: #dcf3ea; color: #116b52; }
    .task-item.in_progress .task-mark { background: var(--ac); color: #fff; animation: soft-beat 1.8s ease-in-out infinite; }
    .task-item.pending .task-mark { background: #e5ecee; color: #677d85; }
    .task-body { min-width: 0; flex: 1; }
    .task-title { font-size: 12.2px; font-weight: 680; color: var(--ink); line-height: 1.38; }
    .task-detail { font-size: 11.2px; color: var(--muted); line-height: 1.4; margin-top: 2px; }
    .task-meta { display: flex; align-items: center; justify-content: space-between; gap: 6px; margin-top: 3px; font: 10.5px/1.35 var(--mono); color: #5b747d; flex-wrap: wrap; }
    /* 跨 Agent 交接时间线 */
    .timeline { list-style: none; margin: 0; padding: 4px 0 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); gap: 10px; }
    .tl-item { position: relative; min-width: 0; background: var(--surface); border: 1px solid var(--line); border-radius: 11px; padding: 11px 11px 10px; transition: transform .25s cubic-bezier(.22,1,.36,1), box-shadow .25s ease; animation: rise-in .55s cubic-bezier(.22,1,.36,1) both; animation-delay: var(--d, 0ms); }
    .tl-item:hover { transform: translateY(-3px); box-shadow: 0 10px 20px -12px #102a3026; }
    .tl-item.done { border-bottom: 3px solid #3c9b7e; }
    .tl-item.in_progress { border-bottom: 3px solid #2b82c4; box-shadow: 0 0 0 2px #2b82c41c; }
    .tl-item.pending { border-bottom: 3px solid #cbd7da; opacity: .82; }
    .tl-head { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .tl-seq { font: 750 11px/1 var(--mono); color: var(--accent); background: var(--accent-soft); padding: 3px 6px; border-radius: 5px; }
    .tl-time { font: 10.5px/1 var(--mono); color: var(--muted); }
    .tl-route { display: flex; align-items: center; flex-wrap: wrap; gap: 4px; margin-top: 8px; font-size: 11px; font-weight: 700; }
    .tl-arrow { color: #197870; font-weight: 800; animation: arrow-nudge 1.9s ease-in-out infinite; }
    .tl-item.pending .tl-arrow { animation: none; color: #8ba0a8; }
    .tl-title { margin-top: 7px; font-size: 12.5px; font-weight: 740; color: var(--ink); line-height: 1.35; }
    .tl-summary { margin-top: 4px; font-size: 11.3px; color: #475f67; line-height: 1.45; }
    .tl-file { display: block; margin-top: 6px; padding-top: 6px; border-top: 1px solid #edf2f3; font: 10px/1.4 var(--mono); color: var(--muted); overflow-wrap: anywhere; }
    @keyframes top-flow { 0% { background-position: 0% 50%; } 100% { background-position: 240% 50%; } }
    @keyframes pulse-ring { 0% { transform: scale(.85); opacity: .75; } 100% { transform: scale(1.9); opacity: 0; } }
    @keyframes soft-beat { 0%, 100% { transform: scale(1); } 50% { transform: scale(1.12); } }
    @keyframes rise-in { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: translateY(0); } }
    @keyframes dash-flow { to { background-position: 24px 0; } }
    @keyframes arrow-nudge { 0%, 100% { transform: translateX(0); } 50% { transform: translateX(3px); } }
    @keyframes drawer-in { from { opacity: 0; transform: translateX(32px); } to { opacity: 1; transform: translateX(0); } }
    @keyframes fade-in { from { opacity: 0; } to { opacity: 1; } }
    .metric dt { display: flex; align-items: center; gap: 7px; font-weight: 650; color: #395058; white-space: nowrap; }
    .metric dt .icon { color: #22746e; }
    .metric.warning dt, .metric.warning dt .icon { color: #815018; }
    .metric.missing dt, .metric.missing dt .icon { color: #883f31; }
    .metric dd { display: flex; align-items: baseline; gap: 6px; margin-top: 3px; }
    .metric .number { font-size: clamp(27px, 2.7vw, 38px); font-weight: 750; line-height: 1.15; font-variant-numeric: tabular-nums; letter-spacing: -.035em; }
    .metric .unit { font-size: 12px; color: var(--muted); }
    .progress { display: flex; align-items: center; gap: 10px; color: var(--muted); font-size: 12px; font-weight: 650; white-space: nowrap; }
    .segments { display: flex; gap: 3px; }
    .segment { width: 12px; height: 5px; background: #dfe6e8; border-radius: 2px; }
    .segment.done { background: #3a9378; }
    .segment.in_progress { background: #5093c3; }
    .flow { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 22px; }
    .flow-step { position: relative; min-width: 0; background: var(--surface); border: 1px solid var(--line); border-top: 3px solid #a6b2b8; border-radius: 12px; padding: 12px 13px 13px; box-shadow: 0 2px 5px #102a3008; transition: transform .26s cubic-bezier(.22,1,.36,1), box-shadow .26s ease; animation: rise-in .58s cubic-bezier(.22,1,.36,1) both; animation-delay: var(--d, 0ms); }
    .flow-step:hover { transform: translateY(-3px); box-shadow: 0 12px 24px -14px #102a302b; }
    .flow-step.done { border-top-color: #2f9b78; }
    .flow-step.in_progress { border-top-color: #2980c4; box-shadow: 0 0 0 2px #2980c41e, 0 8px 20px -12px #2980c438; }
    .flow-step:not(:last-child)::before { content: ""; position: absolute; top: 23px; right: -22px; width: 22px; height: 3px; background: repeating-linear-gradient(90deg, #b8c9ce 0 6px, transparent 6px 12px); }
    .flow-step.done:not(:last-child)::before { background: repeating-linear-gradient(90deg, #2f9b78 0 6px, transparent 6px 12px); background-size: 24px 3px; animation: dash-flow 1.1s linear infinite; }
    .flow-step.in_progress:not(:last-child)::before { background: repeating-linear-gradient(90deg, #2980c4 0 6px, transparent 6px 12px); background-size: 24px 3px; animation: dash-flow 1.4s linear infinite; }
    .flow-step:not(:last-child)::after { content: "▸"; position: absolute; top: 15px; right: -16px; color: #6c838b; font-size: 13px; font-weight: 800; line-height: 1; }
    .flow-step.done:not(:last-child)::after { color: #1d7f61; }
    .flow-step.in_progress:not(:last-child)::after { color: #2472b2; }
    .step-top, .detail-id { display: flex; justify-content: space-between; align-items: center; gap: 6px; }
    .step-no, .paper-id { color: var(--accent); font: 700 12px/1.5 var(--mono); }
    .step-title { margin: 8px 0; min-height: 2.75em; font-size: 14px; line-height: 1.38; overflow-wrap: anywhere; }
    .owners { display: flex; flex-wrap: wrap; align-content: flex-start; gap: 4px; }
    .badge, .owner { display: inline-flex; align-items: center; gap: 5px; border-radius: 5px; padding: 2px 6px; font-size: 11px; line-height: 1.45; font-weight: 700; white-space: nowrap; }
    .badge::before { content: ""; width: 5px; height: 5px; border-radius: 50%; background: currentColor; flex: none; }
    .badge.done, .badge.card_done { color: #19614e; background: #e5f3eb; }
    .badge.in_progress, .badge.extracted { color: #225d89; background: #e8f2fb; }
    .badge.pending, .badge.unknown { color: #506168; background: #edf1f3; }
    .badge.scanned, .badge.missing_pdf { color: #884c15; background: #fff0d9; }
    .owner { white-space: normal; color: #425767; background: #ebf0f4; overflow-wrap: anywhere; }
    .owner.lala { color: #be123c; background: #fff0f4; }
    .owner.antigravity { color: #0f766e; background: #e6f4f1; }
    .owner.deepseek { color: #4338ca; background: #eef0ff; }
    .owner.codex { color: #b45309; background: #fef3e2; }
    .step-summary { margin-top: 9px; color: #425860; line-height: 1.55; font-size: 12px; overflow-wrap: anywhere; }
    .step-files { list-style: none; margin: 9px 0 0; padding: 8px 0 0; border-top: 1px solid #e9eef0; }
    .step-files li { display: flex; align-items: baseline; gap: 4px; color: var(--muted); }
    .step-files li::before { content: "›"; flex: none; color: #567c81; }
    .step-files code { font: 10.5px/1.55 var(--mono); overflow-wrap: anywhere; min-width: 0; }
    .papers-panel { overflow: hidden; background: var(--surface); border: 1px solid var(--line); border-radius: 12px; }
    .toolbar { display: flex; flex-wrap: wrap; gap: 10px 16px; align-items: center; justify-content: space-between; padding: 12px 14px; }
    .statuses { display: flex; flex-wrap: wrap; gap: 3px; padding: 3px; background: #f0f4f4; border: 1px solid #e7edee; border-radius: 8px; }
    .status-filter { border: 1px solid transparent; background: transparent; color: #455a63; border-radius: 6px; padding: 5px 8px; white-space: nowrap; font-size: 12px; font-weight: 650; }
    .status-filter:hover { color: var(--accent); }
    .status-filter[aria-pressed="true"] { color: #155d57; border-color: #d4e4df; background: white; box-shadow: 0 1px 2px #15362b0e; }
    .filter-count { margin-left: 5px; color: var(--muted); font-variant-numeric: tabular-nums; }
    .fields { display: flex; flex-wrap: wrap; gap: 8px; }
    .field { display: flex; align-items: center; gap: 6px; }
    .field-label { color: var(--muted); white-space: nowrap; font-size: 12px; font-weight: 650; }
    select, input[type="search"] { min-width: 0; height: 35px; padding: 4px 9px; border: 1px solid #d1dee1; border-radius: 7px; background: white; color: var(--ink); font-size: 13px; }
    select { max-width: 250px; }
    .search { position: relative; width: 270px; max-width: 100%; }
    .search .icon { color: #688188; position: absolute; left: 9px; top: 9px; pointer-events: none; }
    input[type="search"] { padding-left: 31px; width: 100%; }
    input::placeholder { color: #5d7077; opacity: 1; }
    .result { color: var(--muted); font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums; }
    .table-scroll { overflow-x: auto; border-top: 1px solid var(--line); }
    .table-scroll:focus-visible { outline-offset: -2px; }
    table { width: 100%; min-width: 1100px; table-layout: fixed; border-collapse: collapse; font-size: 13px; }
    .col-number { width: 5%; }
    .col-year { width: 5%; }
    .col-authors { width: 10%; }
    .col-title { width: 25%; }
    .col-category { width: 9%; }
    .col-stage { width: 8%; }
    .col-counts { width: 7%; }
    .col-type { width: 9%; }
    .col-model { width: 7%; }
    .col-load { width: 15%; }
    th, td { padding: 9px 10px; text-align: left; overflow-wrap: anywhere; }
    thead { background: #eef4f4; color: #3c555a; }
    thead th { font-size: 12px; font-weight: 750; white-space: nowrap; border-bottom: 1px solid var(--line); }
    th:first-child, td:first-child { padding-left: 15px; }
    tbody td { border-bottom: 1px solid #e8eef0; vertical-align: top; }
    tbody tr:last-child td { border-bottom: 0; }
    tbody tr:nth-child(even) { background: #f9fbfb; }
    tbody tr[data-index] { cursor: pointer; }
    tbody tr[data-index]:hover, tbody tr[data-index]:focus-within { background: #ecf6f3; }
    .paper-title { background: none; border: 0; padding: 0; color: #153c41; font-weight: 700; text-align: left; width: fit-content; max-width: 100%; overflow-wrap: anywhere; font-size: inherit; }
    .paper-title:hover { color: var(--accent); text-decoration: underline; text-underline-offset: 3px; }
    .doi { display: block; margin-top: 2px; color: var(--muted); font: 10.5px/1.4 var(--mono); overflow-wrap: anywhere; }
    .numeric { font-variant-numeric: tabular-nums; }
    .secondary { color: var(--muted); }
    .model-yes { color: #1a6759; font-weight: 700; }
    .short-text { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden; }
    .empty { padding: 32px 16px !important; text-align: center; color: var(--muted); }
    .refresh { margin-top: 22px; padding: 14px 16px; border: 1px solid #d5e5e2; background: #eaf3f1; border-radius: 10px; }
    .refresh h2 { display: flex; align-items: center; gap: 7px; color: #1d5652; font-size: 14px; }
    .refresh pre { margin: 7px 0 0; font: 12px/1.65 var(--mono); color: #274b4d; white-space: pre-wrap; overflow-wrap: anywhere; user-select: all; }
    .visually-hidden { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
    .drawer { position: fixed; inset: 0 0 0 auto; max-width: none; max-height: none; height: 100%; width: min(640px, 100%); margin: 0; padding: 0; border: 0; border-left: 1px solid #d1dee1; color: var(--ink); background: white; box-shadow: -12px 0 44px #17383e25; }
    .drawer[open] { animation: drawer-in .32s cubic-bezier(.22,1,.36,1) both; }
    .drawer::backdrop { background: #132d396b; backdrop-filter: blur(4px); animation: fade-in .22s ease both; }
    .drawer-panel { height: 100%; display: flex; flex-direction: column; }
    .drawer-header { flex: none; padding: 19px 24px 16px; border-bottom: 1px solid var(--line); background: #f9fbfb; }
    .detail-id { justify-content: flex-start; }
    .drawer-title-line { display: flex; justify-content: space-between; align-items: flex-start; gap: 12px; }
    .drawer-title { margin-top: 8px; color: #163539; font-size: 23px; line-height: 1.35; overflow-wrap: anywhere; }
    .close { display: grid; place-items: center; height: 34px; width: 34px; flex: none; border: 1px solid #d2dee1; border-radius: 7px; background: white; color: #35575c; }
    .close:hover, .copy:hover { background: #edf7f4; color: var(--accent); }
    .detail-meta { margin-top: 6px; color: var(--muted); font-size: 12px; overflow-wrap: anywhere; }
    .drawer-body { min-height: 0; overflow-y: auto; overscroll-behavior: contain; padding: 16px 24px 26px; }
    .details-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .detail-field { min-width: 0; padding: 11px 12px; border: 1px solid #e1e9eb; border-radius: 8px; background: #f8fbfb; }
    .detail-field.full { grid-column: 1 / -1; }
    .detail-field dt, .detail-section h3 { margin-bottom: 5px; color: #214d4d; font-weight: 750; font-size: 13px; }
    .detail-field dd, .detail-section li { font-size: 13px; line-height: 1.65; white-space: pre-wrap; overflow-wrap: anywhere; }
    .detail-section { margin-top: 16px; padding-top: 13px; border-top: 1px solid var(--line); }
    .detail-section ul, .detail-section ol { padding-left: 21px; margin: 5px 0 0; }
    .detail-section li + li { margin-top: 5px; }
    .path-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; padding: 8px 0; }
    .path-row + .path-row { border-top: 1px solid #edf2f3; }
    .path-text { min-width: 0; }
    .path-label { display: block; margin-bottom: 3px; font-size: 12px; color: var(--muted); }
    .path-row code { font: 11px/1.5 var(--mono); overflow-wrap: anywhere; }
    .copy { flex: none; padding: 5px 8px; border: 1px solid #cfdfdd; border-radius: 6px; background: white; color: #246762; font-weight: 650; font-size: 12px; }
    .copy-message { min-height: 18px; margin-top: 5px; color: #22675b; font-size: 12px; }
    .load-error { padding: 14px; background: #fff0d9; color: #794713; border-radius: 8px; }
    @media (max-width: 1260px) {
      .agents-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .timeline { grid-template-columns: repeat(3, minmax(0, 1fr)); }
    }
    @media (max-width: 1080px) {
      .wrap { width: calc(100% - 40px); }
      .flow { gap: 14px; }
      .flow-step { padding-inline: 9px; }
      .flow-step:not(:last-child)::before { width: 14px; right: -14px; }
      .flow-step:not(:last-child)::after { right: -12px; font-size: 12px; }
    }
    @media (max-width: 900px) {
      .kpis { grid-template-columns: repeat(3, minmax(0, 1fr)); }
      .timeline { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .flow { grid-template-columns: 1fr; gap: 16px; }
      .flow-step { padding: 11px 14px; }
      .flow-step:not(:last-child)::before { display: none; }
      .flow-step:not(:last-child)::after { content: "↓"; top: auto; bottom: -15px; right: 50%; font-size: 13px; }
      .step-title { min-height: 0; }
      .step-files code { font-size: 11px; }
    }
    @media (max-width: 640px) {
      .agents-grid, .timeline { grid-template-columns: 1fr; }
    }
    @media (max-width: 560px) {
      .wrap { width: calc(100% - 24px); }
      .masthead .wrap { flex-direction: column; align-items: flex-start; gap: 10px; padding-block: 15px; }
      .updated { padding-left: 0; border: 0; display: flex; align-items: center; gap: 8px; }
      main.wrap { padding-top: 14px; }
      .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
      .metric { padding: 10px 12px; }
      .progress { gap: 6px; }
      .segment { width: 7px; }
      .toolbar { padding: 10px; }
      .fields, .search, input[type="search"] { width: 100%; }
      .drawer-header, .drawer-body { padding-inline: 15px; }
      .details-grid { grid-template-columns: 1fr; }
    }
    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; }
    }
  </style>
</head>
<body>
  <svg width="0" height="0" aria-hidden="true" class="visually-hidden" xmlns="http://www.w3.org/2000/svg">
    <symbol id="i-layers" viewBox="0 0 24 24"><path d="m12 3 9 5-9 5-9-5zM3 12l9 5 9-5M3 16l9 5 9-5"/></symbol>
    <symbol id="i-library" viewBox="0 0 24 24"><path d="M3 5h4v14H3zM10 5h4v14h-4zM17 6l3-1 3 13-3 1z"/></symbol>
    <symbol id="i-file" viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6zM14 3v5h4M9 12h6M9 16h6"/></symbol>
    <symbol id="i-missing" viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6zM14 3v5h4M9 15h6"/></symbol>
    <symbol id="i-text" viewBox="0 0 24 24"><path d="M5 6h14M5 10h14M5 14h10M5 18h7"/></symbol>
    <symbol id="i-scan" viewBox="0 0 24 24"><path d="M9 4H4v5m11-5h5v5m0 6v5h-5m-6 0H4v-5m0-3h16"/></symbol>
    <symbol id="i-card" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="14" rx="2"/><path d="M8 10h8m-8 4h5"/></symbol>
    <symbol id="i-search" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="5.5"/><path d="m15 15 4 4"/></symbol>
    <symbol id="i-refresh" viewBox="0 0 24 24"><path d="M19 9a7.5 7.5 0 1 0 .2 5M19 4v5h-5"/></symbol>
    <symbol id="i-close" viewBox="0 0 24 24"><path d="m6 6 12 12M6 18 18 6"/></symbol>
  </svg>
  <header class="masthead">
    <div class="wrap">
      <div class="identity">
        <p class="product"><svg class="icon" aria-hidden="true"><use href="#i-layers"></use></svg><span id="project-kind">AI 综述工作流看板</span></p>
        <h1 id="project-title"></h1>
      </div>
      <div class="updated"><span><i class="live-dot" aria-hidden="true"></i>数据生成时间</span><time id="updated-at"></time><div class="sync-tag" id="sync-status">离线快照</div></div>
    </div>
  </header>
  <main class="wrap">
    <noscript><p class="load-error">请在浏览器中启用 JavaScript 以查看看板。</p></noscript>
    <p id="load-error" class="load-error" role="alert" hidden>状态数据无法读取，请重新生成看板。</p>
    <section aria-label="总览指标"><dl class="kpis" id="metrics"></dl></section>
    <section aria-labelledby="agents-title">
      <div class="section-head">
        <h2 id="agents-title">多 Agent 协作指挥台</h2>
        <span class="section-sub" id="agents-summary"></span>
      </div>
      <div class="agents-grid" id="agents-grid"></div>
    </section>
    <section aria-labelledby="flow-title">
      <div class="section-head">
        <h2 id="flow-title">AI 协作流程管线</h2>
        <div class="progress"><div class="segments" id="segments" aria-hidden="true"></div><span id="steps-completed"></span></div>
      </div>
      <ol class="flow" id="workflow"></ol>
    </section>
    <section aria-labelledby="timeline-title">
      <div class="section-head">
        <h2 id="timeline-title">跨 Agent 交接流水线</h2>
        <span class="section-sub">记录每次真实交接方向、产物与状态</span>
      </div>
      <ol class="timeline" id="handoff-timeline"></ol>
    </section>
    <section aria-labelledby="papers-title">
      <div class="section-head">
        <h2 id="papers-title">文献全流程追踪</h2>
        <p class="result" id="result-count" role="status"></p>
      </div>
      <div class="papers-panel">
        <div class="toolbar">
          <div class="statuses" id="status-filters" role="group" aria-label="按文献状态筛选"></div>
          <div class="fields">
            <label class="field"><span class="field-label">分类</span><select id="category"><option value="">全部分类</option></select></label>
            <label class="field search"><span class="visually-hidden">搜索文献</span><svg class="icon" aria-hidden="true"><use href="#i-search"></use></svg><input id="search" type="search" placeholder="标题、作者、加载路径或方法" autocomplete="off"></label>
          </div>
        </div>
        <div class="table-scroll" tabindex="0" role="region" aria-label="文献全流程追踪表，可横向滚动">
          <table aria-labelledby="papers-title">
            <colgroup>
              <col class="col-number"><col class="col-year"><col class="col-authors"><col class="col-title"><col class="col-category">
              <col class="col-stage"><col class="col-counts"><col class="col-type"><col class="col-model"><col class="col-load">
            </colgroup>
            <thead><tr>
              <th scope="col">编号</th><th scope="col">年份</th><th scope="col">作者</th><th scope="col">标题</th><th scope="col">分类</th>
              <th scope="col">状态</th><th scope="col">页数 / 表数</th><th scope="col">研究类型</th><th scope="col">数值模型</th><th scope="col">加载路径</th>
            </tr></thead>
            <tbody id="papers"></tbody>
          </table>
        </div>
      </div>
    </section>
    <footer class="refresh">
      <h2><svg class="icon" aria-hidden="true"><use href="#i-refresh"></use></svg>PowerShell 一键刷新</h2>
      <pre><code>__REFRESH_COMMAND__</code></pre>
    </footer>
  </main>
  <dialog class="drawer" id="detail" aria-labelledby="detail-title">
    <div class="drawer-panel">
      <header class="drawer-header">
        <div class="drawer-title-line">
          <div>
            <div class="detail-id" id="detail-id"></div>
            <h2 class="drawer-title" id="detail-title"></h2>
          </div>
          <button id="close-detail" class="close" type="button" aria-label="关闭详情" autofocus><svg class="icon" aria-hidden="true"><use href="#i-close"></use></svg></button>
        </div>
        <p class="detail-meta" id="detail-meta"></p>
      </header>
      <div class="drawer-body" id="detail-body"></div>
    </div>
  </dialog>
  <div class="sync-toast" id="sync-toast" role="status" hidden></div>
  <script type="application/json" id="workflow-data">__STATE_JSON__</script>
  <script>__SCRIPT__</script>
</body>
</html>
"""


SCRIPT = r"""
"use strict";
(() => {
  const byId = (id) => document.getElementById(id);
  const number = new Intl.NumberFormat("zh-CN");
  const dash = "—";
  const metrics = [
    ["total_papers", "文献总数", "library"], ["has_pdf", "已有 PDF", "file"],
    ["missing_pdf", "缺 PDF", "missing", true], ["extracted_ok", "可用提取", "text"],
    ["suspected_scanned", "疑似扫描件", "scan", true], ["cards_done", "已出卡片", "card"],
  ];
  const stepStates = new Map([["done", "已完成"], ["in_progress", "进行中"], ["pending", "待开始"]]);
  const paperStates = new Map([
    ["card_done", "已出卡片"], ["scanned", "疑似扫描件"], ["missing_pdf", "缺 PDF"],
    ["extracted", "已提文本"], ["pending", "待提取"],
  ]);
  const filterOptions = [["", "全部"], ...Array.from(paperStates).slice(0, 3)];
  const roleStyles = new Map([["lala", "lala"], ["Antigravity", "antigravity"], ["DeepSeek API", "deepseek"], ["Codex", "codex"]]);
  const reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function animateCount(element, target) {
    if (reduceMotion || !Number.isFinite(target) || target <= 0) {
      element.textContent = number.format(target);
      return;
    }
    const duration = 680;
    const start = performance.now();
    const tick = (now) => {
      const progress = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - progress, 3);
      element.textContent = number.format(Math.round(target * eased));
      if (progress < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  function node(tag, classes, value) {
    const element = document.createElement(tag);
    if (classes) element.className = classes;
    if (value !== undefined) element.textContent = value;
    return element;
  }

  function icon(name) {
    const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    const use = document.createElementNS(svg.namespaceURI, "use");
    svg.setAttribute("class", "icon");
    svg.setAttribute("aria-hidden", "true");
    use.setAttribute("href", "#i-" + name);
    svg.append(use);
    return svg;
  }

  function display(value, fallback = dash) {
    return value === null || value === undefined || value === "" ? fallback : String(value);
  }

  function statusBadge(status, labels, suppliedLabel) {
    const known = labels.has(status);
    return node("span", "badge " + (known ? status : "unknown"), suppliedLabel || labels.get(status) || "待确认");
  }

  function renderOverview(state) {
    // 标题后缀作为应用名称显示，浏览器标签保留原始完整项目标题。
    const title = state.project_title;
    const suffix = " — AI 综述工作流看板";
    document.title = title;
    byId("project-title").textContent = title.endsWith(suffix) ? title.slice(0, -suffix.length) : title;
    const time = byId("updated-at");
    time.textContent = state.generated_at;
    if (/^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}$/.test(state.generated_at)) {
      time.dateTime = state.generated_at.replace(" ", "T");
    }
    byId("metrics").replaceChildren();
    metrics.forEach(([key, label, graphic, warning], idx) => {
      const card = node("div", warning ? "metric warning " + graphic : "metric");
      card.style.setProperty("--d", (idx * 55) + "ms");
      const heading = node("dt");
      heading.append(icon(graphic), node("span", "", label));
      const value = node("dd");
      const numEl = node("span", "number", "0");
      value.append(numEl, node("span", "unit", "篇"));
      card.append(heading, value);
      byId("metrics").append(card);
      animateCount(numEl, Number(state.counts[key] || 0));
    });
  }

  function renderAgents(agents) {
    const container = byId("agents-grid");
    container.replaceChildren();
    if (!Array.isArray(agents) || !agents.length) return;
    let totalDone = 0;
    let totalAll = 0;
    const avatars = { antigravity: "AG", codex: "CX", deepseek: "DS", lala: "LA" };
    const marks = { done: "✓", in_progress: "●", pending: "○" };
    const radius = 21;
    const circumference = 2 * Math.PI * radius;

    agents.forEach((agent, idx) => {
      totalDone += Number(agent.done_tasks || 0);
      totalAll += Number(agent.total_tasks || 0);
      const card = node("article", "agent-card " + (agent.theme || "") + " " + (agent.state || ""));
      card.style.setProperty("--d", (idx * 85) + "ms");

      const top = node("div", "agent-top");
      const idWrap = node("div", "agent-id-wrap");
      idWrap.append(node("div", "agent-avatar", avatars[agent.id] || "AI"));
      const names = node("div");
      names.append(node("h3", "agent-name", display(agent.name)), node("p", "agent-role", display(agent.role)));
      idWrap.append(names);

      const ringWrap = node("div", "ring-wrap");
      const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
      svg.setAttribute("class", "ring-svg");
      svg.setAttribute("viewBox", "0 0 52 52");
      svg.setAttribute("aria-hidden", "true");
      const track = document.createElementNS(svg.namespaceURI, "circle");
      track.setAttribute("class", "ring-track");
      track.setAttribute("cx", "26");
      track.setAttribute("cy", "26");
      track.setAttribute("r", String(radius));
      const fill = document.createElementNS(svg.namespaceURI, "circle");
      fill.setAttribute("class", "ring-fill");
      fill.setAttribute("cx", "26");
      fill.setAttribute("cy", "26");
      fill.setAttribute("r", String(radius));
      fill.setAttribute("stroke-dasharray", String(circumference));
      const pct = Math.max(0, Math.min(100, Number(agent.progress_pct || 0)));
      const targetOffset = circumference * (1 - pct / 100);
      fill.setAttribute("stroke-dashoffset", reduceMotion ? String(targetOffset) : String(circumference));
      svg.append(track, fill);
      ringWrap.append(svg, node("span", "ring-text", pct + "%"));
      top.append(idWrap, ringWrap);

      const statusBar = node("div", "agent-status-bar");
      const pill = node("span", "agent-state-pill");
      pill.append(node("i", "state-dot"), node("span", "", display(agent.state_label)));
      statusBar.append(pill, node("span", "agent-count", agent.done_tasks + " / " + agent.total_tasks + " 项"));

      const focus = node("p", "agent-focus");
      focus.append(node("strong", "", "当前推进："), node("span", "", display(agent.current_focus)));

      const list = node("ul", "agent-tasks");
      for (const task of (agent.tasks || [])) {
        const st = task.status || "pending";
        const li = node("li", "task-item " + st);
        li.append(node("span", "task-mark", marks[st] || "○"));
        const body = node("div", "task-body");
        body.append(node("div", "task-title", display(task.title)));
        if (task.detail) body.append(node("div", "task-detail", task.detail));
        const meta = node("div", "task-meta");
        meta.append(node("span", "", display(task.artifact, "")));
        if (task.time) meta.append(node("span", "", task.time));
        body.append(meta);
        li.append(body);
        list.append(li);
      }

      card.append(top, statusBar, focus, list);
      container.append(card);

      if (!reduceMotion) {
        requestAnimationFrame(() => {
          setTimeout(() => { fill.setAttribute("stroke-dashoffset", String(targetOffset)); }, 120 + idx * 90);
        });
      }
    });
    byId("agents-summary").textContent = "4 个协作角色 · 累计已完成 " + totalDone + " / " + totalAll + " 项子任务";
  }

  function renderTimeline(items) {
    const container = byId("handoff-timeline");
    container.replaceChildren();
    if (!Array.isArray(items) || !items.length) return;
    const roleChip = (label) => {
      const first = display(label, "").split(/\s*\+\s*/)[0].trim();
      return node("span", "owner " + (roleStyles.get(first) || ""), display(label));
    };
    items.forEach((entry, idx) => {
      const st = stepStates.has(entry.status) ? entry.status : "pending";
      const li = node("li", "tl-item " + st);
      li.style.setProperty("--d", (idx * 65) + "ms");
      const head = node("div", "tl-head");
      head.append(node("span", "tl-seq", "H" + String(entry.seq).padStart(2, "0")), statusBadge(st, stepStates));
      const route = node("div", "tl-route");
      route.append(roleChip(entry.from), node("span", "tl-arrow", "→"), roleChip(entry.to));
      li.append(head, route, node("h3", "tl-title", display(entry.title)), node("p", "tl-summary", display(entry.summary)));
      if (entry.artifact || entry.time) {
        li.append(node("code", "tl-file", [entry.artifact, entry.time].filter(Boolean).join(" · ")));
      }
      container.append(li);
    });
  }

  function renderWorkflow(steps) {
    byId("workflow").replaceChildren();
    byId("segments").replaceChildren();
    let complete = 0;
    [...steps].sort((first, second) => first.order - second.order).forEach((step, idx) => {
      const status = stepStates.has(step.status) ? step.status : "pending";
      const item = node("li", "flow-step " + status);
      item.style.setProperty("--d", (idx * 75) + "ms");
      const top = node("div", "step-top");
      top.append(node("span", "step-no", String(step.order).padStart(2, "0")), statusBadge(step.status, stepStates));
      const owners = node("div", "owners");
      for (const owner of display(step.owner, "").split(/\s*\+\s*/).filter(Boolean)) {
        const role = owner.split(/[（(]/, 1)[0].trim();
        owners.append(node("span", "owner " + (roleStyles.get(role) || ""), owner));
      }
      item.append(top, node("h3", "step-title", display(step.title)), owners, node("p", "step-summary", display(step.summary)));
      if (Array.isArray(step.artifacts) && step.artifacts.length) {
        const files = node("ul", "step-files");
        files.setAttribute("aria-label", "关联文件");
        for (const path of step.artifacts) {
          const row = node("li");
          row.append(node("code", "", path));
          files.append(row);
        }
        item.append(files);
      }
      byId("workflow").append(item);
      byId("segments").append(node("span", "segment " + status));
      if (status === "done") complete += 1;
    });
    byId("steps-completed").textContent = "已完成 " + complete + " / " + steps.length + " 步";
  }

  function normalized(value) {
    return display(value, "").normalize("NFKC").toLowerCase().replace(/\s+/gu, "");
  }

  function modelLabel(card) {
    if (!["ok", "cached"].includes(card.status) || typeof card.has_numerical_model !== "boolean") return dash;
    return card.has_numerical_model ? "有" : "无";
  }

  function paperRow(paper, index) {
    const card = paper.card || {};
    const extraction = paper.extract || {};
    const row = node("tr");
    row.dataset.index = String(index);
    row.append(node("td", "paper-id", display(paper.id)));
    row.append(node("td", "numeric", display(paper.year)));
    row.append(node("td", "secondary", display(paper.authors)));
    const title = node("td");
    const open = node("button", "paper-title", display(paper.title, "未题名"));
    open.type = "button";
    open.setAttribute("aria-haspopup", "dialog");
    title.append(open);
    if (paper.doi) title.append(node("span", "doi", "DOI " + paper.doi));
    row.append(title, node("td", "secondary", display(paper.category)));
    const stage = node("td");
    stage.append(statusBadge(paper.stage, paperStates, paper.stage_label));
    row.append(stage, node("td", "numeric secondary", display(extraction.pages) + " / " + display(extraction.table_count)));
    const model = modelLabel(card);
    row.append(node("td", "", display(card.study_type)), node("td", model === "有" ? "model-yes" : "secondary", model));
    const load = node("td", "secondary");
    const excerpt = node("span", "short-text", display(card.loading_path));
    if (card.loading_path) excerpt.title = card.loading_path;
    load.append(excerpt);
    row.append(load);
    return row;
  }

  let tableController = null;

  function activateTable(papers) {
    const search = byId("search");
    const category = byId("category");
    const statuses = byId("status-filters");
    const body = byId("papers");
    let currentPapers = papers;
    let filter = "";
    let searchable = [];

    function rebuildMeta() {
      const prevCat = category.value;
      searchable = currentPapers.map((paper) => {
        const card = paper.card || {};
        return [paper.title, paper.authors, card.loading_path, card.study_type, card.method_and_software].map(normalized);
      });
      category.replaceChildren(node("option", "", "全部分类"));
      category.firstChild.value = "";
      const categories = new Set(currentPapers.map((paper) => display(paper.category, "未分类")));
      for (const label of categories) {
        const option = node("option", "", label);
        option.value = label;
        category.append(option);
      }
      if (categories.has(prevCat)) category.value = prevCat;
      statuses.replaceChildren();
      for (const [stage, label] of filterOptions) {
        const button = node("button", "status-filter", label);
        button.type = "button";
        button.dataset.stage = stage;
        button.setAttribute("aria-pressed", String(stage === filter));
        const count = currentPapers.filter((paper) => matchesStage(paper, stage)).length;
        button.append(node("span", "filter-count", number.format(count)));
        statuses.append(button);
      }
    }

    const matchesStage = (paper, stage) => !stage || paper.stage === stage;

    function renderRows() {
      const keywords = search.value.trim().split(/\s+/u).map(normalized).filter(Boolean);
      const rows = document.createDocumentFragment();
      let shown = 0;
      currentPapers.forEach((paper, index) => {
        if (!matchesStage(paper, filter)) return;
        if (category.value && category.value !== display(paper.category, "未分类")) return;
        if (!keywords.every((word) => searchable[index].some((field) => field.includes(word)))) return;
        rows.append(paperRow(paper, index));
        shown += 1;
      });
      if (!shown) {
        const emptyRow = node("tr");
        const emptyCell = node("td", "empty", "没有符合当前筛选条件的文献。");
        emptyCell.colSpan = 10;
        emptyRow.append(emptyCell);
        rows.append(emptyRow);
      }
      body.replaceChildren(rows);
      byId("result-count").textContent = "显示 " + number.format(shown) + " / " + number.format(currentPapers.length) + " 篇";
    }

    statuses.addEventListener("click", (event) => {
      const button = event.target.closest("button[data-stage]");
      if (!button) return;
      filter = button.dataset.stage;
      for (const candidate of statuses.querySelectorAll("button")) {
        candidate.setAttribute("aria-pressed", String(candidate === button));
      }
      renderRows();
    });
    category.addEventListener("change", renderRows);
    search.addEventListener("input", renderRows);
    body.addEventListener("click", (event) => {
      const row = event.target.closest("tr[data-index]");
      if (!row || (!event.target.closest("button") && window.getSelection()?.toString())) return;
      const opener = row.querySelector(".paper-title");
      opener.focus({preventScroll: true});
      openDetail(currentPapers[Number(row.dataset.index)]);
    });

    rebuildMeta();
    renderRows();
    return {
      update(nextPapers) {
        currentPapers = nextPapers;
        rebuildMeta();
        renderRows();
      },
    };
  }

  function detailField(list, label, value, full = false) {
    const field = node("div", "detail-field" + (full ? " full" : ""));
    field.append(node("dt", "", label), node("dd", value ? "" : "secondary", display(value, "暂无数据")));
    list.append(field);
  }

  function listSection(label, items) {
    const section = node("section", "detail-section");
    section.append(node("h3", "", label));
    const entries = Array.isArray(items) ? items.filter(Boolean) : [];
    if (entries.length) {
      const list = node("ol");
      for (const entry of entries) list.append(node("li", "", entry));
      section.append(list);
    } else {
      section.append(node("p", "secondary", "暂无数据"));
    }
    return section;
  }

  async function copyPath(path, button, code, message) {
    let copied = false;
    try {
      // file:// 在不同浏览器中的剪贴板能力不同，保留用户点击时可用的兼容路径。
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(path);
        copied = true;
      }
    } catch {
      // 写入权限受限时，尝试当前对话框内的临时选择。
    }
    if (!copied && button.isConnected) {
      const field = node("textarea", "visually-hidden");
      field.value = path;
      field.readOnly = true;
      byId("detail").append(field);
      field.select();
      try {
        copied = document.execCommand("copy");
      } catch {
        // 浏览器也可能禁用兼容复制接口。
      } finally {
        field.remove();
        button.focus({preventScroll: true});
      }
    }
    if (!button.isConnected) return;
    window.clearTimeout(button.copyReset);
    message.lastCopy = button;
    if (copied) {
      message.textContent = "已复制路径";
      button.textContent = "已复制";
      button.copyReset = window.setTimeout(() => {
        button.textContent = "复制路径";
        if (message.lastCopy === button) message.textContent = "";
      }, 1700);
    } else {
      button.textContent = "复制路径";
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(code);
      selection.removeAllRanges();
      selection.addRange(range);
      message.textContent = "路径已选中，请按 Ctrl+C 复制";
    }
  }

  function pathSection(card, extraction) {
    const section = node("section", "detail-section");
    section.append(node("h3", "", "文件路径（相对综述工作区）"));
    const message = node("p", "copy-message");
    message.setAttribute("role", "status");
    const paths = [
      ["初筛卡片", "02_DeepSeek初筛卡片/", card.card_md],
      ["提取正文", "04_Codex交接区/outputs/extracted_pdfs/", extraction.text_md],
      ["提取表格", "04_Codex交接区/outputs/extracted_pdfs/", extraction.tables_md],
    ];
    for (const [label, base, relative] of paths) {
      const value = relative ? base + String(relative).replace(/\\/g, "/") : "";
      const row = node("div", "path-row");
      const path = node("div", "path-text");
      const code = node("code", value ? "" : "secondary", value || "暂无文件");
      path.append(node("span", "path-label", label), code);
      row.append(path);
      if (value) {
        const button = node("button", "copy", "复制路径");
        button.type = "button";
        button.setAttribute("aria-label", "复制路径：" + label);
        button.addEventListener("click", () => copyPath(value, button, code, message));
        row.append(button);
      }
      section.append(row);
    }
    section.append(message);
    return section;
  }

  function openDetail(paper) {
    const dialog = byId("detail");
    const card = paper.card || {};
    const extraction = paper.extract || {};
    byId("detail-id").replaceChildren(node("span", "paper-id", display(paper.id)), statusBadge(paper.stage, paperStates, paper.stage_label));
    byId("detail-title").textContent = display(paper.title, "未题名");
    byId("detail-meta").textContent = [paper.year, paper.authors, paper.journal, paper.category, paper.doi && "DOI " + paper.doi]
      .filter((value) => value && value !== "-").join(" · ");
    const fields = node("dl", "details-grid");
    detailField(fields, "相关性说明", card.relevance_note, true);
    detailField(fields, "加载路径", card.loading_path);
    detailField(fields, "桩型与几何", card.pile_type_and_geometry);
    detailField(fields, "等截面直桩对照组", card.control_group);
    detailField(fields, "反力口径与输出指标", card.output_metrics);
    detailField(fields, "数值方法与软件", card.method_and_software, true);
    const body = byId("detail-body");
    body.replaceChildren(
      fields,
      listSection("核心发现", card.key_findings),
      listSection("建议人工精读核对项", card.manual_check_items),
      pathSection(card, extraction),
    );
    dialog.showModal();
    body.scrollTop = 0;
  }

  byId("close-detail").addEventListener("click", () => byId("detail").close());
  byId("detail").addEventListener("click", (event) => {
    const dialog = event.currentTarget;
    if (event.target === dialog && event.clientX < dialog.getBoundingClientRect().left) dialog.close();
  });

  function showToast(text) {
    const toast = byId("sync-toast");
    toast.textContent = text;
    toast.hidden = false;
    window.clearTimeout(toast.hideTimer);
    toast.hideTimer = window.setTimeout(() => { toast.hidden = true; }, 3200);
  }

  function applyState(state, isInitial) {
    renderOverview(state);
    renderAgents(state.agents);
    renderWorkflow(state.workflow_steps);
    renderTimeline(state.handoff_timeline);
    if (isInitial || !tableController) {
      tableController = activateTable(state.papers);
    } else {
      tableController.update(state.papers);
    }
  }

  function startLiveSync(initialState) {
    const badge = byId("sync-status");
    if (!location.protocol.startsWith("http")) {
      badge.textContent = "离线快照模式";
      return;
    }
    let lastGenerated = initialState.generated_at;
    badge.textContent = "实时热更新 · 每 15 秒同步";
    const poll = async () => {
      if (document.hidden) return;
      try {
        const res = await fetch("./state.json?t=" + Date.now(), { cache: "no-store", credentials: "same-origin" });
        if (!res.ok) return;
        const next = await res.json();
        if (next && next.generated_at && next.generated_at !== lastGenerated) {
          lastGenerated = next.generated_at;
          applyState(next, false);
          showToast("已无刷新同步最新进度 · " + next.generated_at.slice(11));
        }
      } catch {
        // 网络短暂波动时静默等待下一次轮询
      }
    };
    window.setInterval(poll, 15000);
    document.addEventListener("visibilitychange", () => { if (!document.hidden) poll(); });
  }

  try {
    const state = JSON.parse(byId("workflow-data").textContent);
    applyState(state, true);
    startLiveSync(state);
  } catch (error) {
    byId("load-error").hidden = false;
    console.error("看板渲染失败", error);
  }
})();
"""


def load_state() -> dict[str, Any]:
    """检查顶层契约，单篇尚未生成的字段由界面显示为空。"""
    state = json.loads(STATE_PATH.read_text(encoding="utf-8-sig"))
    if not isinstance(state, dict):
        raise ValueError("workflow_state.json 顶层必须是对象")
    for key in ("generated_at", "project_title"):
        if not isinstance(state.get(key), str) or not state[key].strip():
            raise ValueError(f"workflow_state.json 缺少有效的 {key}")
    counts = state.get("counts")
    if not isinstance(counts, dict) or any(
        type(counts.get(key)) is not int or counts[key] < 0 for key in KPI_KEYS
    ):
        raise ValueError("workflow_state.json 缺少有效的六项指标")
    for key in ("workflow_steps", "papers"):
        rows = state.get(key)
        if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
            raise ValueError(f"workflow_state.json 的 {key} 必须是对象列表")
    return state


def render_html(state: dict[str, Any]) -> str:
    # JSON script 块也受 HTML 分词规则约束，转义小于号以阻断结束标签。
    state_json = json.dumps(state, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    script_hash = b64encode(sha256(SCRIPT.encode("utf-8")).digest()).decode("ascii")
    scripts_path = SCRIPTS_DIR.as_posix().replace("'", "''")
    command = (
        f"Set-Location -LiteralPath '{scripts_path}'\n"
        "uv run --locked publish_dashboard.py   # 一键刷新状态、渲染看板并同步至 https://100233683.xyz"
    )
    return (
        HTML.replace("__SCRIPT_HASH__", script_hash, 1)
        .replace("__REFRESH_COMMAND__", escape(command), 1)
        .replace("__SCRIPT__", SCRIPT, 1)
        .replace("__STATE_JSON__", state_json.translate(SCRIPT_ESCAPES), 1)
    )


def write_dashboard(content: str) -> None:
    # 同目录原子替换，避免刷新中途留下半份 HTML。
    temporary = None
    try:
        with NamedTemporaryFile(
            mode="w", encoding="utf-8", newline="\n",
            dir=DASHBOARD_PATH.parent, prefix=".dashboard-", suffix=".tmp", delete=False,
        ) as stream:
            temporary = Path(stream.name)
            stream.write(content)
        temporary.replace(DASHBOARD_PATH)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-state", action="store_true", help="先运行状态聚合脚本，再生成看板")
    args = parser.parse_args()
    try:
        if args.refresh_state:
            subprocess.run([sys.executable, "-X", "utf8", str(STATE_BUILDER)], cwd=SCRIPTS_DIR, check=True)
        state = load_state()
        write_dashboard(render_html(state))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"生成看板失败：{error}\n")
    print(f"已生成看板：{DASHBOARD_PATH}（{DASHBOARD_PATH.stat().st_size:,} 字节）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
