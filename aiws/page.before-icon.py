# -*- coding: utf-8 -*-
"""Frontend HTML/CSS/JS served by the local server."""

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>AI-Assisted Workspace</title>
<style>
  :root, :root[data-theme="warm"] {
    --bg: #f5f2eb;
    --sidebar: #f1ede5;
    --sidebar-head: #ece7de;
    --panel: #fcfbf8;
    --panel-head: #f7f4ee;
    --border: #e4ded3;
    --text: #2c2925;
    --muted: #7b746a;
    --accent: #c46b3b;
    --accent-soft: #f5e6dc;
    --accent-border: #e6c2ad;
    --accent-fg: #8c4520;
    --hover-bg: #e8e2d7;
    --green: #2d6a4f;
    --green-soft: #e6f2ec;
    --green-border: #bddcc9;
    --warn: #9a6700;
    --warn-soft: #fbf2d9;
    --warn-border: #e3cd8d;
    --err: #b83a2d;
    --err-soft: #fae8e6;
    --err-border: #eab9b3;
    --code-bg: #f2eee6;
    --code-fg: #8c4520;
    --pre-bg: #26231f;
    --pre-fg: #f2ede4;
    --user-bg: #2c2925;
    --user-fg: #fcfbf8;
    --editor-bg: #faf8f3;
    --gutter-bg: #f2eee6;
    --gutter-border: #e6dfd4;
    --gutter-text: #9b9387;
    --chat-bg: #f6f3ed;
    --bot-bg: #fcfbf8;
    --bot-border: #e8e2d7;
    --input-bg: #faf8f3;
    --input-focus-bg: #ffffff;
    --focus-ring: rgba(196, 107, 59, 0.16);
    --scroll-thumb: #d6cec1;
    --scroll-thumb-hover: #bfb5a5;
    --topbar-bg: #fcfbf8;
    --topbar-border: #e4ded3;
    --topbar-brand: #c46b3b;
    --topbar-text: #2c2925;
    --topbar-muted: #7b746a;
    --topbar-pill-bg: #f5f2eb;
    --topbar-pill-border: #e4ded3;
  }

  :root[data-theme="dark"] {
    --bg: #0d1117;
    --sidebar: #13171e;
    --sidebar-head: #161b22;
    --panel: #161b22;
    --panel-head: #1b212b;
    --border: #30363d;
    --text: #e6edf3;
    --muted: #8b949e;
    --accent: #58a6ff;
    --accent-soft: #1f3552;
    --accent-border: #355d8f;
    --accent-fg: #9ecbff;
    --hover-bg: #21262d;
    --green: #3fb950;
    --green-soft: #163322;
    --green-border: #2b6a3f;
    --warn: #d29922;
    --warn-soft: #33270d;
    --warn-border: #6e4f12;
    --err: #f85149;
    --err-soft: #3b1818;
    --err-border: #7d2c2a;
    --code-bg: #21262d;
    --code-fg: #9ecbff;
    --pre-bg: #0d1117;
    --pre-fg: #e6edf3;
    --user-bg: #1f6feb;
    --user-fg: #ffffff;
    --editor-bg: #0d1117;
    --gutter-bg: #161b22;
    --gutter-border: #262c34;
    --gutter-text: #6e7681;
    --chat-bg: #0d1117;
    --bot-bg: #1c2128;
    --bot-border: #30363d;
    --input-bg: #0d1117;
    --input-focus-bg: #13171e;
    --focus-ring: rgba(88, 166, 255, 0.22);
    --scroll-thumb: #30363d;
    --scroll-thumb-hover: #484f58;
    --topbar-bg: #161b22;
    --topbar-border: #30363d;
    --topbar-brand: #58a6ff;
    --topbar-text: #e6edf3;
    --topbar-muted: #8b949e;
    --topbar-pill-bg: #0d1117;
    --topbar-pill-border: #30363d;
  }

  :root[data-theme="academic"] {
    --bg: #eef3f8;
    --sidebar: #f5f9fd;
    --sidebar-head: #ebf2fa;
    --panel: #ffffff;
    --panel-head: #f7fafd;
    --border: #d5e0ec;
    --text: #1a2b3c;
    --muted: #5a6f85;
    --accent: #1b4d7e;
    --accent-soft: #e6f0fa;
    --accent-border: #b8d2ec;
    --accent-fg: #163a5f;
    --hover-bg: #e5eef8;
    --green: #0e7c7b;
    --green-soft: #e3f5f4;
    --green-border: #a7dbd9;
    --warn: #9a6700;
    --warn-soft: #fff8db;
    --warn-border: #e3c86e;
    --err: #c92a2a;
    --err-soft: #ffe9e9;
    --err-border: #f0a8a8;
    --code-bg: #eef4fa;
    --code-fg: #1b4d7e;
    --pre-bg: #162436;
    --pre-fg: #edf4fc;
    --user-bg: #1b4d7e;
    --user-fg: #ffffff;
    --editor-bg: #ffffff;
    --gutter-bg: #f4f8fc;
    --gutter-border: #e1ebf5;
    --gutter-text: #7d93aa;
    --chat-bg: #f2f6fb;
    --bot-bg: #ffffff;
    --bot-border: #d5e0ec;
    --input-bg: #f8fbfe;
    --input-focus-bg: #ffffff;
    --focus-ring: rgba(27, 77, 126, 0.16);
    --scroll-thumb: #c4d3e3;
    --scroll-thumb-hover: #9fb7d0;
    --topbar-bg: #163a5f;
    --topbar-border: #102c49;
    --topbar-brand: #ffffff;
    --topbar-text: #f0f6fc;
    --topbar-muted: #b7cde4;
    --topbar-pill-bg: #1f4d7a;
    --topbar-pill-border: #2e6499;
  }

  /* ===== 杏花主题（梵高《杏花》：青蓝天空、枝干青绿、杏花白） ===== */
  :root[data-theme="almond"] {
    --bg: #6ca5ab;
    --sidebar: #d9e6dc;
    --sidebar-head: #c9dccf;
    --panel: #f6f8f1;
    --panel-head: #e8efe4;
    --border: #a9c4b6;
    --text: #1d3630;
    --muted: #4f6b62;
    --accent: #2f6f62;
    --accent-soft: #d8ebe3;
    --accent-border: #8fb9aa;
    --accent-fg: #1f5449;
    --hover-bg: #d3e4d8;
    --green: #2f6b45;
    --green-soft: #e0efe2;
    --green-border: #a6cdb0;
    --warn: #8a6410;
    --warn-soft: #f7f0d4;
    --warn-border: #dcc98a;
    --err: #b23b30;
    --err-soft: #f8e6e2;
    --err-border: #e6b0a8;
    --code-bg: #e6efe6;
    --code-fg: #1f5449;
    --pre-bg: #1f3a34;
    --pre-fg: #eef5ee;
    --user-bg: #2b6459;
    --user-fg: #f7fbf6;
    --editor-bg: #fbfcf7;
    --gutter-bg: #edf3ea;
    --gutter-border: #d3e0d4;
    --gutter-text: #7c968b;
    --chat-bg: #7fb1b6;
    --bot-bg: #f8faf4;
    --bot-border: #b9d0c4;
    --input-bg: #fbfcf7;
    --input-focus-bg: #ffffff;
    --focus-ring: rgba(47, 111, 98, 0.22);
    --scroll-thumb: #8fb3a6;
    --scroll-thumb-hover: #6f9a8b;
    --topbar-bg: #2f5a50;
    --topbar-border: #244840;
    --topbar-brand: #f4f7ec;
    --topbar-text: #f1f6ef;
    --topbar-muted: #c6dccf;
    --topbar-pill-bg: #3a6b5f;
    --topbar-pill-border: #4d8073;
  }
  :root[data-theme="almond"] .contact-pill {
    background: var(--topbar-pill-bg); border-color: var(--topbar-pill-border); color: #eef6ef;
  }
  :root[data-theme="almond"] .topbar button:not(.refresh-models):not(.contact-pill) {
    background: var(--topbar-pill-bg); color: var(--topbar-text); border-color: var(--topbar-pill-border);
  }
  :root[data-theme="almond"] .topbar button:not(.refresh-models):not(.contact-pill):hover {
    background: #477c6f;
  }
  :root[data-theme="almond"] .run-term .t-c37 { color: #4f6b62; }
  :root[data-theme="almond"] .run-term .t-c97 { color: #1d3630; }
  :root[data-theme="almond"] .run-term .t-c93 { color: #9a7510; }

  * { box-sizing: border-box; }
  html, body {
    margin: 0; padding: 0; height: 100%; overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
    background: var(--bg); color: var(--text); font-size: 14px;
    -webkit-font-smoothing: antialiased;
  }
  ::-webkit-scrollbar { width: 7px; height: 7px; }
  ::-webkit-scrollbar-track { background: transparent; }
  ::-webkit-scrollbar-thumb { background: var(--scroll-thumb); border-radius: 999px; }
  ::-webkit-scrollbar-thumb:hover { background: var(--scroll-thumb-hover); }

  .topbar {
    height: 50px; padding: 0 18px; background: var(--topbar-bg);
    border-bottom: 1px solid var(--topbar-border); color: var(--topbar-text);
    display: flex; align-items: center; justify-content: space-between; gap: 12px;
  }
  .topbar-left { display: flex; align-items: center; gap: 10px; min-width: 0; }
  .brand { font-weight: 700; font-size: 15px; color: var(--topbar-brand); letter-spacing: 0.2px; white-space: nowrap; }
  .contact-pill {
    display: inline-flex; align-items: center; gap: 5px;
    font-size: 12px; color: var(--accent-fg); background: var(--accent-soft);
    border: 1px solid var(--accent-border); border-radius: 999px;
    padding: 3px 10px; max-width: 260px; white-space: nowrap;
    overflow: hidden; text-overflow: ellipsis; cursor: pointer;
    transition: background 0.15s, border-color 0.15s;
  }
  :root[data-theme="academic"] .contact-pill {
    background: var(--topbar-pill-bg); border-color: var(--topbar-pill-border); color: #e6f0fa;
  }
  .contact-pill:hover { filter: brightness(0.95); }
  .contact-pill .edit-hint { font-size: 11px; opacity: 0.7; }
  .root-path {
    font-family: "Cascadia Mono", Consolas, "Courier New", monospace; font-size: 12px;
    color: var(--topbar-muted); background: var(--topbar-pill-bg); padding: 4px 10px;
    border-radius: 7px; border: 1px solid var(--topbar-pill-border);
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  }
  .topbar-right { display: flex; align-items: center; gap: 7px; white-space: nowrap; }
  .pill {
    font-size: 12px; padding: 4px 10px; border-radius: 999px;
    background: var(--topbar-pill-bg); border: 1px solid var(--topbar-pill-border); color: var(--topbar-muted);
  }
  .pill strong { color: var(--topbar-text); font-weight: 600; }
  .model-picker, .theme-picker {
    display: inline-flex; align-items: center; gap: 4px;
    font-size: 12px; padding: 2px 6px 2px 10px; border-radius: 999px;
    background: var(--topbar-pill-bg); border: 1px solid var(--topbar-pill-border); color: var(--topbar-muted);
  }
  .model-picker select, .theme-picker select {
    border: none; background: transparent; color: var(--topbar-text);
    font-family: inherit; font-size: 12.5px; font-weight: 600;
    outline: none; cursor: pointer; max-width: 175px;
  }
  .model-picker select option, .theme-picker select option {
    background: var(--panel); color: var(--text);
  }
  .model-picker .refresh-models {
    border: none; background: transparent; color: var(--topbar-muted);
    padding: 2px 5px; font-size: 12px; border-radius: 999px; line-height: 1;
  }
  .model-picker .refresh-models:hover { background: rgba(128,128,128,0.18); color: var(--topbar-text); }
  button {
    cursor: pointer; font-family: inherit; font-size: 13px;
    border: 1px solid var(--border); background: var(--panel); color: var(--text);
    padding: 5px 11px; border-radius: 7px; transition: background 0.15s, border-color 0.15s;
  }
  button:hover { background: var(--hover-bg); }
  :root[data-theme="academic"] .topbar button:not(.refresh-models):not(.contact-pill) {
    background: var(--topbar-pill-bg); color: var(--topbar-text); border-color: var(--topbar-pill-border);
  }
  :root[data-theme="academic"] .topbar button:not(.refresh-models):not(.contact-pill):hover {
    background: #285d92;
  }
  button.primary { background: var(--accent); color: #fff; border-color: var(--accent); }
  button.primary:hover { filter: brightness(0.94); }
  button.save-dirty { background: var(--green); color: #fff; border-color: var(--green); }
  button:disabled { opacity: 0.45; cursor: not-allowed; }

  .workspace {
    height: calc(100vh - 50px);
    width: 100%;
    display: flex;
    flex-direction: row;
    overflow: hidden;
  }
  .pane {
    display: flex; flex-direction: column; min-height: 0; min-width: 0;
    background: var(--panel);
  }
  #paneLeft { background: var(--sidebar); flex: 0 0 248px; min-width: 150px; }
  #paneMiddle { flex: 1 1 auto; min-width: 220px; }
  #paneRight { flex: 0 0 420px; min-width: 260px; }
  .resizer {
    width: 5px; flex: 0 0 5px; cursor: col-resize;
    background: transparent; position: relative; z-index: 5;
    user-select: none; touch-action: none;
  }
  .resizer::after {
    content: ""; position: absolute; top: 0; bottom: 0; left: 2px; width: 1px;
    background: var(--border); transition: background 0.15s, width 0.15s, left 0.15s;
  }
  .resizer:hover::after, .resizer.dragging::after {
    background: var(--accent); width: 3px; left: 1px;
  }
  body.is-resizing { cursor: col-resize !important; user-select: none !important; }
  body.is-resizing embed, body.is-resizing iframe { pointer-events: none !important; }

  .pane-header {
    height: 42px; padding: 0 14px; border-bottom: 1px solid var(--border);
    display: flex; align-items: center; justify-content: space-between;
    background: var(--panel-head); font-weight: 600; font-size: 13px; color: var(--text); gap: 8px;
  }
  #paneLeft .pane-header { background: var(--sidebar-head); }
  .pane-header .meta {
    font-weight: 400; font-size: 12px; color: var(--muted);
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  }
  .title-wrap { display: flex; align-items: center; gap: 6px; min-width: 0; }
  .title-text { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .dirty-badge {
    font-size: 11px; padding: 1px 7px; border-radius: 999px;
    background: var(--warn-soft); color: var(--warn); border: 1px solid var(--warn-border);
    display: none; white-space: nowrap;
  }
  .dirty-badge.show { display: inline-block; }

  /* Left file tree & session history */
  .ws-empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 8px; padding: 28px 14px; margin: 8px 4px; border: 1px dashed var(--border, #d0d7de); border-radius: 10px; color: var(--muted); }
  .ws-empty-state .ws-empty-icon { font-size: 30px; line-height: 1; }
  .ws-empty-state .ws-empty-title { font-weight: 600; color: var(--text); font-size: 14px; }
  .ws-empty-state .ws-empty-desc { font-size: 12px; line-height: 1.6; }
  .ws-empty-state button { margin-top: 6px; padding: 6px 14px; border-radius: 6px; border: 1px solid var(--accent, #2f5597); background: var(--accent, #2f5597); color: #fff; cursor: pointer; font-size: 13px; }
  .ws-empty-state button:hover { filter: brightness(1.08); }
  .tree { flex: 1.3; min-height: 120px; overflow: auto; padding: 8px; }
  .sessions-section {
    flex: 1; min-height: 140px; display: flex; flex-direction: column;
    border-top: 1px solid var(--border); min-width: 0;
  }
  .sessions-list { flex: 1; overflow: auto; padding: 8px; display: flex; flex-direction: column; gap: 4px; }
  .session-item {
    padding: 7px 9px; border-radius: 8px; cursor: pointer;
    border: 1px solid transparent; transition: background 0.15s, border-color 0.15s;
  }
  .session-item:hover { background: var(--hover-bg); }
  .session-item.active { background: var(--accent-soft); border-color: var(--accent-border); }
  .session-title {
    font-size: 12.5px; font-weight: 600; color: var(--text);
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap;
  }
  .session-item.active .session-title { color: var(--accent-fg); }
  .session-meta { font-size: 11px; color: var(--muted); margin-top: 2px; }
  .tree-item {
    display: flex; align-items: center; gap: 6px;
    padding: 5px 9px; border-radius: 7px; cursor: pointer;
    user-select: none; font-size: 13px; color: var(--text);
    transition: background 0.12s;
  }
  .tree-item:hover { background: var(--hover-bg); }
  .tree-item.active { background: var(--accent-soft); color: var(--accent-fg); font-weight: 600; }
  .tree-item .name { flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .tree-item .size { font-size: 11px; color: var(--muted); }
  .tree-actions { display: none; align-items: center; gap: 2px; margin-left: 2px; flex-shrink: 0; }
  .tree-item:hover .tree-actions { display: inline-flex; }
  .tree-act-btn, .session-rename-btn {
    border: none; background: transparent; cursor: pointer; padding: 0 3px; border-radius: 4px;
    font-size: 12px; line-height: 1.3; color: var(--muted); opacity: 0.8;
  }
  .tree-act-btn:hover, .session-rename-btn:hover { background: var(--accent-soft); color: var(--text); opacity: 1; }
  .tree-act-btn.danger:hover { color: #d1242f; }
  .session-item { position: relative; }
  .session-actions {
    position: absolute; right: 6px; top: 50%; transform: translateY(-50%);
    display: none; align-items: center; gap: 3px;
  }
  .session-item:hover .session-actions, .session-item:focus-within .session-actions { display: inline-flex; }
  .session-actions button {
    border: 1px solid var(--border); background: var(--panel); color: var(--muted);
    border-radius: 5px; padding: 1px 5px; font-size: 11px; line-height: 1.3; cursor: pointer;
  }
  .session-actions button:hover { color: var(--text); border-color: var(--accent-border); }
  .session-actions button.del:hover { color: var(--err); border-color: var(--err-border); background: var(--err-soft); }
    .session-rename-btn { display: none; position: absolute; top: 5px; right: 6px; }
  .session-item:hover .session-rename-btn { display: inline-block; }
  .session-item:hover .session-title { padding-right: 20px; }
  .badge-mod {
    font-size: 10px; padding: 1px 5px; border-radius: 4px;
    background: var(--green-soft); color: var(--green); font-weight: 600;
  }
  .tree-children { padding-left: 14px; }

  /* Multi-file tabs bar */
  .tabs-bar {
    display: none; align-items: stretch; gap: 2px;
    background: var(--panel-head); border-bottom: 1px solid var(--border);
    padding: 4px 8px 0; overflow-x: auto; overflow-y: hidden;
    flex-shrink: 0; min-height: 34px;
  }
  .tabs-bar.has-tabs { display: flex; }
  .tabs-bar::-webkit-scrollbar { height: 4px; }
  .tab-item {
    position: relative;
    display: inline-flex; align-items: center; gap: 6px;
    max-width: 200px; padding: 5px 9px 6px 11px;
    border-radius: 7px 7px 0 0; border: 1px solid transparent; border-bottom: none;
    background: transparent; color: var(--muted);
    font-size: 12.5px; cursor: pointer; user-select: none;
    white-space: nowrap; transition: background 0.12s, color 0.12s;
  }
  .tab-item:hover { background: var(--hover-bg); color: var(--text); }
  .tab-item.active {
    background: var(--editor-bg); color: var(--text); font-weight: 600;
    border-color: var(--border); position: relative; top: 1px;
    box-shadow: 0 -2px 0 var(--accent) inset;
  }
  .tab-name { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .tab-dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--warn); flex-shrink: 0; display: none;
  }
  .tab-item.dirty .tab-dot { display: inline-block; }
  .tab-close {
    border: none; background: transparent; color: var(--muted);
    padding: 0 3px; font-size: 14px; line-height: 1; border-radius: 4px;
    flex-shrink: 0;
  }
  .tab-close:hover { background: var(--hover-bg); color: var(--err); }

  /* 拖动标签调整顺序 */
  .tab-item.tab-dragging { opacity: 0.45; }
  .tab-item.tab-drop-before::before, .tab-item.tab-drop-after::after {
    content: ""; position: absolute; top: 2px; bottom: 1px; width: 3px;
    background: var(--accent); border-radius: 2px; pointer-events: none; z-index: 3;
  }
  .tab-item.tab-drop-before::before { left: -2px; }
  .tab-item.tab-drop-after::after { right: -2px; }
  body.tab-reordering, body.tab-reordering * { cursor: grabbing !important; user-select: none !important; }

  /* Middle code editor with line numbers */
  .save-banner {
    display: none; padding: 7px 14px; font-size: 12.5px;
    border-bottom: 1px solid var(--border);
  }
  .save-banner.ok { display: block; background: var(--green-soft); color: var(--green); border-color: var(--green-border); }
  .save-banner.err { display: block; background: var(--err-soft); color: var(--err); border-color: var(--err-border); }
  .save-banner.warn { display: block; background: var(--warn-soft); color: var(--warn); border-color: var(--warn-border); }
  .code-wrap {
    flex: 1; min-height: 0; position: relative; background: var(--editor-bg);
    display: flex; overflow: hidden;
  }
  .code-empty {
    width: 100%; height: 100%; display: flex; align-items: center; justify-content: center;
    color: var(--muted); text-align: center; padding: 28px; line-height: 1.7;
  }
  .editor-shell { display: none; width: 100%; height: 100%; min-height: 0; }
  .editor-shell.active { display: flex; }
  .pdf-shell {
    display: none; flex-direction: column; width: 100%; height: 100%; min-height: 0;
    background: #525659; overflow: hidden;
  }
  .pdf-shell.active { display: flex; }
  .pdf-toolbar {
    display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
    padding: 6px 12px; border-bottom: 1px solid var(--border);
    background: var(--panel-head); color: var(--text); font-size: 12px; flex-shrink: 0;
  }
  .pdf-toolbar button {
    border: 1px solid var(--border); background: var(--panel); color: var(--text);
    border-radius: 6px; padding: 3px 9px; font-size: 12px; cursor: pointer; font-family: inherit;
  }
  .pdf-toolbar button:hover:not(:disabled) { background: var(--hover-bg); }
  .pdf-toolbar button:disabled { opacity: 0.45; cursor: not-allowed; }
  .pdf-toolbar button.active-mode {
    background: var(--accent-soft); color: var(--accent-fg); border-color: var(--accent-border); font-weight: 600;
  }
  .pdf-toolbar .pdf-sep { width: 1px; height: 16px; background: var(--border); margin: 0 2px; }
  .pdf-page-input {
    width: 48px; padding: 2px 5px; border: 1px solid var(--border); border-radius: 5px;
    background: var(--panel); color: var(--text); text-align: center; font-size: 12px; font-family: inherit;
  }
  .pdf-zoom-val { min-width: 44px; text-align: center; font-variant-numeric: tabular-nums; color: var(--muted); }
  .pdf-tip { color: var(--muted); font-size: 11.5px; margin-left: auto; }
  .pdf-viewport {
    flex: 1; min-height: 0; overflow: auto; padding: 16px 18px 36px;
    background: #525659;
  }
  .pdf-pages {
    display: flex; flex-direction: column; align-items: center; gap: 16px;
  }
  .pdf-page-wrap {
    position: relative; background: #fff; box-shadow: 0 4px 16px rgba(0, 0, 0, 0.35);
    overflow: hidden; flex-shrink: 0;
  }
  .pdf-page-img {
    display: block; width: 100%; height: 100%; user-select: none; -webkit-user-drag: none;
    pointer-events: none;
  }
  .pdf-page-loading {
    position: absolute; inset: 0; display: flex; align-items: center; justify-content: center;
    color: #888; font-size: 13px; user-select: none; pointer-events: none;
  }
  .pdf-text-layer {
    position: absolute; inset: 0; overflow: hidden; line-height: 1;
    user-select: text; -webkit-user-select: text; cursor: text;
  }
  .pdf-tline { position: static; }
  .pdf-text-layer span {
    position: absolute; color: transparent; white-space: pre; line-height: 1;
    font-family: sans-serif; transform-origin: 0 0; cursor: text;
    user-select: text; -webkit-user-select: text;
  }
  .pdf-text-layer span::selection, .pdf-text-layer::selection {
    background: rgba(59, 130, 246, 0.32); color: transparent;
  }
  .pdf-page-badge {
    position: absolute; right: 8px; bottom: 6px; padding: 1px 6px; border-radius: 4px;
    background: rgba(0, 0, 0, 0.45); color: #fff; font-size: 10.5px;
    pointer-events: none; user-select: none;
  }
  .data-shell {
    display: none; flex-direction: column; width: 100%; height: 100%; min-height: 0;
    background: var(--editor-bg); overflow: hidden;
  }
  .data-shell.active { display: flex; }
  .data-toolbar {
    display: flex; flex-wrap: wrap; align-items: center; gap: 8px;
    padding: 8px 12px; border-bottom: 1px solid var(--border);
    background: var(--panel-head); font-size: 12px;
  }
  .data-toolbar label {
    display: inline-flex; align-items: center; gap: 4px; color: var(--muted); font-weight: 500;
  }
  .data-toolbar select {
    border: 1px solid var(--border); background: var(--panel); color: var(--text);
    border-radius: 6px; padding: 3px 7px; font-size: 12px; font-family: inherit; outline: none;
  }
  .y-cols-wrap {
    display: flex; flex-wrap: wrap; align-items: center; gap: 5px;
    padding: 6px 12px; border-bottom: 1px solid var(--border);
    background: var(--panel); font-size: 12px; max-height: 76px; overflow: auto;
  }
  .y-pill {
    display: inline-flex; align-items: center; gap: 4px;
    padding: 2px 8px; border-radius: 999px; cursor: pointer; user-select: none;
    border: 1px solid var(--border); background: var(--bg); color: var(--muted);
    font-size: 11.5px; transition: all 0.12s;
  }
  .y-pill.on { background: var(--accent-soft); color: var(--accent-fg); border-color: var(--accent-border); font-weight: 600; }
  .y-swatch { width: 8px; height: 8px; border-radius: 50%; display: inline-block; }
  .chart-box {
    flex: 1.4; min-height: 210px; position: relative; padding: 10px 12px;
    background: var(--editor-bg); overflow: hidden;
  }
  .chart-box canvas { width: 100%; height: 100%; display: block; }
  .chart-tip {
    position: absolute; pointer-events: none; display: none; z-index: 10;
    background: var(--panel); color: var(--text); border: 1px solid var(--border);
    border-radius: 7px; padding: 6px 9px; font-size: 11.5px; line-height: 1.45;
    box-shadow: 0 4px 12px rgba(0,0,0,0.14); white-space: nowrap;
  }
  .data-table-wrap {
    flex: 1; min-height: 120px; overflow: auto; border-top: 1px solid var(--border);
    background: var(--panel);
  }
  .data-table {
    width: 100%; border-collapse: collapse; font-size: 12px;
    font-family: "Cascadia Mono", Consolas, monospace;
  }
  .data-table th {
    position: sticky; top: 0; background: var(--panel-head); color: var(--text);
    text-align: left; padding: 5px 9px; border-bottom: 1px solid var(--border);
    border-right: 1px solid var(--border); white-space: nowrap; font-weight: 600;
  }
  .data-table td {
    padding: 4px 9px; border-bottom: 1px solid var(--border);
    border-right: 1px solid var(--border); color: var(--text); white-space: nowrap;
  }
  .data-table tr:hover td { background: var(--hover-bg); }
  .view-mode-btn { display: none; }
  .view-mode-btn.show { display: inline-block; }
  .editor-gutter {
    width: 52px; flex-shrink: 0; overflow: hidden;
    background: var(--gutter-bg); border-right: 1px solid var(--gutter-border);
    color: var(--gutter-text); text-align: right; user-select: none;
    padding: 12px 10px 12px 4px;
    font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
    font-size: 13px; line-height: 1.6; white-space: pre;
  }
  .editor-area {
    flex: 1; width: 100%; height: 100%; border: none; outline: none; resize: none;
    padding: 12px 14px; margin: 0; overflow: auto;
    background: var(--editor-bg); color: var(--text);
    font-family: "Cascadia Mono", Consolas, "Courier New", monospace;
    font-size: 13px; line-height: 1.6; tab-size: 4;
    white-space: pre; overflow-wrap: normal;
  }
  .live-dot {
    display: inline-block; width: 7px; height: 7px; border-radius: 50%;
    background: var(--green); margin-right: 5px;
  }
  .sel-float-btn {
    position: fixed; z-index: 60; display: none;
    align-items: center; gap: 5px;
    padding: 5px 12px; border-radius: 999px;
    background: var(--accent); color: #fff; border: 1px solid rgba(255,255,255,0.18);
    font-size: 12px; font-weight: 600; cursor: pointer;
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.18);
    transition: transform 0.1s ease, filter 0.15s ease;
  }
  .sel-float-btn:hover { background: var(--accent); filter: brightness(0.92); transform: translateY(-1px); }
  .sel-float-btn.show { display: inline-flex; }

  /* Right chat */
  .chat-log {
    flex: 1; overflow: auto; padding: 16px; display: flex;
    flex-direction: column; gap: 14px; background: var(--chat-bg);
  }
  .msg { display: flex; flex-direction: column; gap: 6px; max-width: 100%; }
  .msg.user { align-items: flex-end; }
  .msg.bot { align-items: flex-start; }
  .bubble {
    padding: 11px 14px; border-radius: 12px; line-height: 1.65;
    max-width: 94%; word-break: break-word;
  }
  .msg.user .bubble {
    background: var(--user-bg); color: var(--user-fg); border-bottom-right-radius: 4px;
    white-space: pre-wrap; box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
  }
  .msg.bot .bubble {
    background: var(--bot-bg); border: 1px solid var(--bot-border);
    border-bottom-left-radius: 4px; width: 100%;
    box-shadow: 0 1px 2px rgba(0, 0, 0, 0.03);
  }
  .msg.err .bubble {
    background: var(--err-soft); border: 1px solid var(--err-border); color: var(--err); width: 100%;
  }
  .bubble h1, .bubble h2, .bubble h3 { margin: 8px 0 6px; line-height: 1.4; color: var(--text); }
  .bubble h1 { font-size: 16px; }
  .bubble h2 { font-size: 15px; }
  .bubble h3 { font-size: 14px; }
  .bubble p { margin: 6px 0; }
  .bubble ul, .bubble ol { margin: 6px 0; padding-left: 20px; }
  .bubble code {
    font-family: "Cascadia Mono", Consolas, monospace; font-size: 12.5px;
    background: var(--code-bg); color: var(--code-fg); padding: 1px 5px; border-radius: 4px;
  }
  .bubble pre {
    background: var(--pre-bg); color: var(--pre-fg); padding: 11px 13px;
    border-radius: 9px; overflow: auto; margin: 8px 0;
  }
  .bubble pre code { background: none; color: inherit; padding: 0; }
  .tools-bar { display: flex; flex-wrap: wrap; gap: 6px; }
  .tool-chip {
    font-size: 12px; padding: 3px 9px; border-radius: 6px;
    background: var(--accent-soft); color: var(--accent-fg);
    border: 1px solid var(--accent-border); cursor: pointer;
  }
  .tool-chip.write {
    background: var(--green-soft); color: var(--green); border-color: var(--green-border);
  }
  .usage-line { font-size: 11px; color: var(--muted); }

  /* ===== 长消息收起 / 展开 ===== */
  .msg > .bubble.fold-collapsed {
    position: relative; overflow-x: hidden; overflow-y: auto;
    overscroll-behavior-y: auto; scrollbar-width: thin;
    scrollbar-color: var(--scroll-thumb) transparent;
  }
  /* 收起的长消息：底部渐隐只在内部滚动停在顶部时显示；渐隐不拦截鼠标，滚轮和选中文字都不受影响 */
  .msg > .bubble.fold-collapsed::after {
    content: ""; position: sticky; display: block; float: left;
    left: 0; bottom: 0; width: 100%; height: 3.2em; margin-top: -3.2em;
    pointer-events: none; opacity: 1; transition: opacity .15s;
  }
  .msg > .bubble.fold-collapsed.fold-scrolled::after { opacity: 0; }
  .msg.bot > .bubble.fold-collapsed::after { background: linear-gradient(to bottom, transparent, var(--bot-bg) 92%); }
  .msg.user > .bubble.fold-collapsed::after { background: linear-gradient(to bottom, transparent, var(--user-bg) 92%); }
  .msg.err > .bubble.fold-collapsed::after { background: linear-gradient(to bottom, transparent, var(--err-soft) 92%); }
  .msg > .bubble.fold-collapsed::-webkit-scrollbar { width: 6px; }
  .msg > .bubble.fold-collapsed::-webkit-scrollbar-track { background: transparent; }
  .msg > .bubble.fold-collapsed::-webkit-scrollbar-thumb { background: var(--scroll-thumb); border-radius: 999px; }
  .msg > .bubble.fold-collapsed::-webkit-scrollbar-thumb:hover { background: var(--scroll-thumb-hover); }
  .msg.user > .bubble.fold-collapsed { scrollbar-color: rgba(255, 255, 255, 0.45) transparent; }
  .msg.user > .bubble.fold-collapsed::-webkit-scrollbar-thumb { background: rgba(255, 255, 255, 0.45); }
  .msg.user > .bubble.fold-collapsed::-webkit-scrollbar-thumb:hover { background: rgba(255, 255, 255, 0.7); }
  .msg-fold-btn {
    display: inline-flex; align-items: center; gap: 4px;
    font-family: inherit; font-size: 11.5px; line-height: 1.4;
    padding: 1px 9px; border-radius: 999px; cursor: pointer;
    background: transparent; color: var(--muted);
    border: 1px solid var(--border); user-select: none;
  }
  .msg-fold-btn:hover { color: var(--accent-fg); border-color: var(--accent-border); background: var(--accent-soft); }
  .msg-fold-btn .fold-ico { display: inline-block; font-size: 10px; transition: transform .15s; }
  .msg-fold-btn[aria-expanded="true"] .fold-ico { transform: rotate(180deg); }
  .msg.user > .msg-fold-btn { align-self: flex-end; }
  .msg.bot > .msg-fold-btn, .msg.err > .msg-fold-btn { align-self: flex-start; margin-left: 4px; }
  #paneRight .msg-fold-btn { font-size: calc(var(--rfs) - 2.5px); }

  /* ===== 上下分区拖动调节高度 ===== */
  .vsplit {
    flex: 0 0 6px; height: 6px; position: relative; cursor: row-resize;
    background: transparent; z-index: 6; user-select: none; touch-action: none;
  }
  .vsplit::after {
    content: ""; position: absolute; left: 0; right: 0; top: 2px; height: 1px;
    background: var(--border); transition: background 0.15s, height 0.15s, top 0.15s;
  }
  .vsplit:hover::after, .vsplit.dragging::after { background: var(--accent); height: 3px; top: 1px; }
  .vsplit.hidden { display: none !important; }
  body.is-vresizing { cursor: row-resize !important; user-select: none !important; }
  body.is-vresizing embed, body.is-vresizing iframe, body.is-vresizing canvas { pointer-events: none !important; }
  #paneLeft > .vsplit { background: var(--sidebar); }
  .run-dock > .vsplit { position: absolute; left: 0; right: 0; top: -4px; height: 7px; flex: none; z-index: 21; }
  .run-dock > .vsplit::after { top: 3px; }
  .run-dock > .vsplit:hover::after, .run-dock > .vsplit.dragging::after { top: 2px; }

  .composer {
    padding: 12px 14px; border-top: 1px solid var(--border);
    background: var(--panel); display: flex; flex-direction: column; gap: 8px;
  }
  .composer textarea {
    width: 100%; min-height: 70px; max-height: 180px; resize: vertical;
    padding: 10px 12px; border: 1px solid var(--border); border-radius: 9px;
    background: var(--input-bg); color: var(--text);
    font-family: inherit; font-size: 14px; line-height: 1.55; outline: none;
  }
  .composer textarea:focus { border-color: var(--accent); background: var(--input-focus-bg); box-shadow: 0 0 0 3px var(--focus-ring); }
  .composer-foot { display: flex; align-items: center; justify-content: space-between; }
  .hint { font-size: 12px; color: var(--muted); }
  .composer-actions { display: flex; align-items: center; gap: 8px; }
  button.voice-btn {
    display: inline-flex; align-items: center; gap: 5px;
    background: var(--panel); color: var(--text); border-color: var(--border);
  }
  button.voice-btn.recording {
    background: var(--err-soft); color: var(--err); border-color: var(--err-border);
    animation: voicePulse 1.2s ease-in-out infinite;
  }
  @keyframes voicePulse {
    0%, 100% { box-shadow: 0 0 0 0 rgba(184, 58, 45, 0.25); }
    50% { box-shadow: 0 0 0 5px rgba(184, 58, 45, 0); }
  }

  /* ===== 新增功能样式 ===== */
  .feature-btn { display: none; }
  .feature-btn.show { display: inline-block; }
  button.run-btn { background: var(--green-soft); color: var(--green); border-color: var(--green-border); font-weight: 600; }
  button.diff-btn { background: var(--warn-soft); color: var(--warn); border-color: var(--warn-border); }
  .root-switch-btn { font-size: 12px; padding: 4px 9px; }
  .ws-search-wrap { padding: 8px 8px 0; flex-shrink: 0; }
  .ws-search-wrap input {
    width: 100%; box-sizing: border-box; font-family: inherit; font-size: 12.5px;
    padding: 6px 9px; border-radius: 7px; border: 1px solid var(--border);
    background: var(--input-bg); color: var(--text); outline: none;
  }
  .ws-search-wrap input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px var(--focus-ring); }
  .ws-search-results { flex: 1.3; min-height: 120px; overflow: auto; padding: 6px 8px; display: none; }
  .ws-search-results.show { display: block; }
  .ws-group-title { font-size: 11px; color: var(--muted); padding: 6px 4px 3px; font-weight: 600; }
  .ws-hit { padding: 5px 6px; border-radius: 6px; cursor: pointer; font-size: 12.5px; line-height: 1.45; }
  .ws-hit:hover { background: var(--hover-bg); }
  .ws-hit .ws-path { color: var(--accent-fg); font-weight: 600; word-break: break-all; }
  .ws-hit .ws-line { color: var(--muted); font-size: 11px; margin-left: 4px; }
  .ws-hit .ws-text {
    font-family: "Cascadia Mono", Consolas, "Courier New", monospace; font-size: 11.5px;
    color: var(--text); white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  .ws-hit mark { background: var(--warn-soft); color: var(--warn); border-radius: 2px; padding: 0 1px; }
  .ws-empty { padding: 10px 6px; font-size: 12px; color: var(--muted); }
  .run-dock {
    display: none; position: absolute; left: 0; right: 0; bottom: 0; max-height: 48%;
    flex-direction: column; background: var(--panel); border-top: 2px solid var(--border);
    box-shadow: 0 -6px 18px rgba(0,0,0,0.08); z-index: 20;
  }
  .run-dock.show { display: flex; }
  .run-dock.collapsed .run-dock-body { display: none; }
  .run-dock-head {
    display: flex; align-items: center; gap: 8px; padding: 6px 10px; flex-wrap: wrap;
    background: var(--panel-head); border-bottom: 1px solid var(--border); font-size: 12.5px;
  }
  .run-dock-head .run-title { font-weight: 600; }
  .run-dock-head button { font-size: 12px; padding: 3px 9px; }
  .run-badge { font-size: 11.5px; padding: 2px 8px; border-radius: 999px; border: 1px solid var(--border); }
  .run-badge.ok { background: var(--green-soft); color: var(--green); border-color: var(--green-border); }
  .run-badge.err { background: var(--err-soft); color: var(--err); border-color: var(--err-border); }
  .run-badge.busy { background: var(--warn-soft); color: var(--warn); border-color: var(--warn-border); }
  .run-dock-body pre.run-term {
    white-space: pre; word-break: normal; line-height: 1.25;
    font-family: "Cascadia Mono", Consolas, "Courier New", "NSimSun", monospace;
    color: var(--text); tab-size: 8;
  }
  .run-stop-btn { color: var(--err) !important; }
  .run-term .t-bold { font-weight: 700; }
  .run-term .t-dim { opacity: 0.6; }
  .run-term .t-c30 { color: #3b3b3b; } .run-term .t-c31 { color: #c0392b; } .run-term .t-c32 { color: #2e8b3a; }
  .run-term .t-c33 { color: #a0781a; } .run-term .t-c34 { color: #2b62c4; } .run-term .t-c35 { color: #9b3fb5; }
  .run-term .t-c36 { color: #1f8a99; } .run-term .t-c37 { color: #bfbfbf; }
  .run-term .t-c90 { color: #7a7a7a; } .run-term .t-c91 { color: #e74c3c; } .run-term .t-c92 { color: #3fbf55; }
  .run-term .t-c93 { color: #e0b020; } .run-term .t-c94 { color: #4f8df7; } .run-term .t-c95 { color: #d05ce3; }
  .run-term .t-c96 { color: #2cc4d9; } .run-term .t-c97 { color: #ffffff; }
  :root[data-theme="warm"] .run-term .t-c37, :root:not([data-theme]) .run-term .t-c37 { color: #5a554d; }
  :root[data-theme="warm"] .run-term .t-c97, :root:not([data-theme]) .run-term .t-c97 { color: #2c2925; }
  :root[data-theme="academic"] .run-term .t-c37 { color: #4a5b6e; }
  :root[data-theme="academic"] .run-term .t-c97 { color: #16304d; }
  :root[data-theme="academic"] .run-term .t-c93 { color: #b8860b; }
  .run-term .t-b40 { background: #000; } .run-term .t-b41 { background: #c0392b; } .run-term .t-b42 { background: #2e8b3a; }
  .run-term .t-b43 { background: #a0781a; } .run-term .t-b44 { background: #2b62c4; } .run-term .t-b45 { background: #9b3fb5; }
  .run-term .t-b46 { background: #1f8a99; } .run-term .t-b47 { background: #ddd; }
  .run-dock-body { overflow: auto; padding: 8px 12px; min-height: 0; }
  .run-dock-body pre {
    margin: 0 0 6px; white-space: pre-wrap; word-break: break-word;
    font-family: "Cascadia Mono", Consolas, "Courier New", monospace; font-size: 12.5px; line-height: 1.5;
  }
  .run-dock-body pre.run-stderr { color: var(--err); }
  .run-dock-body pre.run-muted { color: var(--muted); }
  .run-imgs { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; margin-top: 4px; font-size: 12px; }
  .run-img-chip {
    cursor: pointer; border: 1px solid var(--accent-border); background: var(--accent-soft); color: var(--accent-fg);
    border-radius: 999px; padding: 2px 10px; font-size: 12px;
  }
  .run-img-chip:hover { filter: brightness(0.95); }
  .img-shell { display: none; flex-direction: column; width: 100%; height: 100%; min-height: 0; background: var(--editor-bg); }
  .img-shell.active { display: flex; }
  .img-toolbar {
    display: flex; align-items: center; gap: 6px; padding: 6px 10px; flex-shrink: 0;
    background: var(--panel-head); border-bottom: 1px solid var(--border); font-size: 12.5px;
  }
  .img-toolbar button { font-size: 12px; padding: 3px 9px; }
  .img-zoom-label { min-width: 60px; text-align: center; color: var(--muted); }
  .img-stage {
    flex: 1; min-height: 0; overflow: auto; display: flex; align-items: center; justify-content: center;
    padding: 12px; background-color: var(--gutter-bg);
  }
  .img-stage img { display: block; box-shadow: 0 2px 10px rgba(0,0,0,0.15); background: #fff; }
  .img-stage.fit { overflow: hidden; }
  .img-stage.fit img { max-width: 100%; max-height: 100%; object-fit: contain; }
  .img-stage.zoomed { align-items: flex-start; justify-content: flex-start; }
  .modal-overlay {
    display: none; position: fixed; inset: 0; background: rgba(0,0,0,0.42); z-index: 1000;
    align-items: center; justify-content: center; padding: 24px;
  }
  .modal-overlay.show { display: flex; }
  .modal-box {
    background: var(--panel); color: var(--text); border: 1px solid var(--border); border-radius: 12px;
    width: min(980px, 96vw); max-height: 88vh; display: flex; flex-direction: column; overflow: hidden;
    box-shadow: 0 16px 48px rgba(0,0,0,0.28);
  }
  .modal-box.narrow { width: min(620px, 96vw); }
  .modal-head {
    display: flex; align-items: center; gap: 10px; padding: 10px 14px; background: var(--panel-head);
    border-bottom: 1px solid var(--border); font-weight: 600;
  }
  .modal-head .modal-sub { font-weight: 400; font-size: 12px; color: var(--muted); }
  .modal-head .spacer { flex: 1; }
  .modal-body { overflow: auto; padding: 10px 14px; min-height: 0; }
  .modal-foot { display: flex; gap: 8px; justify-content: flex-end; padding: 10px 14px; border-top: 1px solid var(--border); }
  .diff-view {
    margin: 0; font-family: "Cascadia Mono", Consolas, "Courier New", monospace; font-size: 12.5px; line-height: 1.55;
    white-space: pre; overflow: auto;
  }
  .diff-view .dl { display: block; padding: 0 6px; }
  .diff-view .dl.add { background: var(--green-soft); color: var(--green); }
  .diff-view .dl.del { background: var(--err-soft); color: var(--err); }
  .diff-view .dl.hunk { background: var(--accent-soft); color: var(--accent-fg); font-weight: 600; }
  .diff-view .dl.file { color: var(--muted); font-weight: 600; }
  .diff-stat-add { color: var(--green); font-weight: 600; }
  .diff-stat-del { color: var(--err); font-weight: 600; }
  .usage-bar {
    display: flex; align-items: center; gap: 8px; padding: 5px 12px; font-size: 12px; color: var(--muted);
    background: var(--panel-head); border-bottom: 1px solid var(--border); flex-shrink: 0;
  }
  .usage-bar button { font-size: 12px; padding: 2px 9px; margin-left: auto; }
  .compress-banner { display: none; padding: 6px 12px; font-size: 12px; border-bottom: 1px solid var(--border); }
  .compress-banner.show { display: block; }
  .compress-banner.ok { background: var(--green-soft); color: var(--green); }
  .compress-banner.err { background: var(--err-soft); color: var(--err); }
  .compress-banner.busy { background: var(--warn-soft); color: var(--warn); }
  .ws-input {
    width: 100%; box-sizing: border-box; font-family: "Cascadia Mono", Consolas, "Courier New", monospace; font-size: 13px;
    padding: 7px 9px; border-radius: 7px; border: 1px solid var(--border); background: var(--input-bg); color: var(--text); outline: none;
  }
  .ws-input:focus { border-color: var(--accent); }
  .recent-list { display: flex; flex-direction: column; gap: 4px; margin-top: 6px; }
  .recent-item {
    cursor: pointer; padding: 5px 8px; border-radius: 6px; border: 1px solid var(--border); font-size: 12.5px;
    font-family: "Cascadia Mono", Consolas, "Courier New", monospace; word-break: break-all;
  }
  .recent-item:hover { background: var(--hover-bg); }
  .ws-error { color: var(--err); font-size: 12.5px; margin-top: 6px; min-height: 16px; }
  #workspaceModal .modal-box.narrow { width: min(760px, 96vw); }
  .ws-input-row { display: flex; gap: 6px; align-items: stretch; }
  .ws-input-row .ws-input { flex: 1; min-width: 0; }
  .ws-input-row button { white-space: nowrap; flex-shrink: 0; }
  .ws-browser {
    margin-top: 10px; border: 1px solid var(--border); border-radius: 8px; background: var(--panel);
    display: flex; flex-direction: column; overflow: hidden;
  }
  .ws-browser-title {
    font-size: 12.5px; color: var(--muted); padding: 6px 10px 0;
  }
  .ws-pills { display: flex; flex-wrap: wrap; gap: 5px; padding: 6px 10px; }
  .ws-pill {
    font-family: inherit; font-size: 12px; padding: 2px 9px; border-radius: 999px; cursor: pointer;
    border: 1px solid var(--border); background: var(--panel-head); color: var(--text); line-height: 1.6;
  }
  .ws-pill:hover { background: var(--hover-bg); border-color: var(--accent-border); }
  .ws-pill.active { background: var(--accent-soft); color: var(--accent-fg); border-color: var(--accent-border); font-weight: 600; }
  .ws-crumb {
    display: flex; align-items: center; gap: 6px; padding: 5px 10px; border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border); background: var(--panel-head);
  }
  .ws-crumb button { font-size: 12px; padding: 2px 8px; white-space: nowrap; flex-shrink: 0; }
  .ws-crumb .ws-use-btn {
    background: var(--accent-soft); color: var(--accent-fg); border-color: var(--accent-border); font-weight: 600;
  }
  .ws-crumb-path {
    flex: 1; min-width: 0; font-family: "Cascadia Mono", Consolas, "Courier New", monospace; font-size: 12.5px;
    overflow: hidden; text-overflow: ellipsis; white-space: nowrap; direction: rtl; text-align: left;
  }
  .ws-crumb-path > span { direction: ltr; unicode-bidi: plaintext; }
  .ws-dir-list {
    height: 230px; overflow: auto; padding: 4px; display: flex; flex-direction: column; gap: 1px;
  }
  .ws-dir-item {
    cursor: pointer; padding: 4px 8px; border-radius: 6px; font-size: 13px; display: flex; align-items: center; gap: 6px;
    user-select: none; word-break: break-all;
  }
  .ws-dir-item:hover { background: var(--hover-bg); }
  .ws-dir-item.selected { background: var(--accent-soft); color: var(--accent-fg); }
  .ws-dir-item .ws-dir-icon { flex-shrink: 0; }
  .ws-file-item { cursor: default; color: var(--muted); }
  .ws-file-item:hover { background: transparent; }
  .ws-dir-msg { padding: 10px; font-size: 12.5px; color: var(--muted); }
  .ws-dir-msg.err { color: var(--err); }
  /* Pane font-size controls (left / right independent) */
  .pane-tools { display: inline-flex; align-items: center; gap: 3px; margin-left: auto; flex-shrink: 0; }
  .fs-btn, .pane-collapse-btn {
    font-family: inherit; font-size: 11px; font-weight: 600; line-height: 1;
    padding: 3px 6px; min-width: 22px; border-radius: 5px; cursor: pointer;
    border: 1px solid var(--border); background: var(--panel); color: var(--muted);
  }
  .fs-btn:hover, .pane-collapse-btn:hover { color: var(--accent-fg); border-color: var(--accent-border); background: var(--accent-soft); }
  .fs-val { font-size: 10.5px; font-weight: 400; color: var(--muted); min-width: 16px; text-align: center; }
  .sec-caret { display: inline-block; width: 12px; font-size: 10px; color: var(--muted); transition: transform 0.15s; }
  #paneLeft .pane-header.sec-head { cursor: pointer; user-select: none; }
  #paneLeft .pane-header.sec-head:hover { filter: brightness(0.97); }
  #paneLeft.files-collapsed .ws-search-wrap,
  #paneLeft.files-collapsed #fileTree,
  #paneLeft.files-collapsed #wsSearchResults { display: none !important; }
  #paneLeft.files-collapsed #filesCaret { transform: rotate(-90deg); }
  #paneLeft.sessions-collapsed .sessions-list { display: none !important; }
  #paneLeft.sessions-collapsed .sessions-section { flex: 0 0 auto !important; min-height: 0; }
  #paneLeft.sessions-collapsed #sessionsCaret { transform: rotate(-90deg); }
  #paneLeft.files-collapsed:not(.sessions-collapsed) .sessions-section { flex: 1 1 auto !important; }
  .left-rail {
    display: none; flex: 0 0 26px; flex-direction: column; align-items: center;
    padding-top: 8px; gap: 8px; background: var(--sidebar); border-right: 1px solid var(--border);
    cursor: pointer; user-select: none;
  }
  .left-rail:hover { background: var(--hover-bg); }
  .left-rail button {
    writing-mode: vertical-rl; font-size: 12px; padding: 8px 2px; border: none; background: transparent;
    color: var(--muted); cursor: pointer; letter-spacing: 2px;
  }
  .left-rail:hover button { color: var(--accent-fg); }
  .workspace.left-collapsed #paneLeft, .workspace.left-collapsed #resizerLeft { display: none !important; }
  .workspace.left-collapsed .left-rail { display: flex; }

  /* Left pane font size (base 13px, default appearance unchanged) */
  #paneLeft { --lfs: 13px; }
  #paneLeft .tree-item { font-size: var(--lfs); }
  #paneLeft .tree-item .size, #paneLeft .session-meta { font-size: calc(var(--lfs) - 2px); }
  #paneLeft .badge-mod { font-size: calc(var(--lfs) - 3px); }
  #paneLeft .session-title { font-size: calc(var(--lfs) - 0.5px); }
  #paneLeft .ws-search-wrap input, #paneLeft .ws-hit { font-size: calc(var(--lfs) - 0.5px); }
  #paneLeft .ws-group-title, #paneLeft .ws-hit .ws-line { font-size: calc(var(--lfs) - 2px); }
  #paneLeft .ws-hit .ws-text { font-size: calc(var(--lfs) - 1.5px); }
  #paneLeft .ws-empty, #paneLeft .sessions-list > div { font-size: calc(var(--lfs) - 1px) !important; }

  /* Right pane font size (base 14px, default appearance unchanged) */
  #paneRight { --rfs: 14px; }
  #paneRight .bubble { font-size: var(--rfs); }
  #paneRight .bubble h1 { font-size: calc(var(--rfs) + 2px); }
  #paneRight .bubble h2 { font-size: calc(var(--rfs) + 1px); }
  #paneRight .bubble h3 { font-size: var(--rfs); }
  #paneRight .bubble code { font-size: calc(var(--rfs) - 1.5px); }
  #paneRight .tool-chip { font-size: calc(var(--rfs) - 2px); }
  #paneRight .usage-line { font-size: calc(var(--rfs) - 3px); }
  #paneRight .composer textarea { font-size: var(--rfs); }
  #paneRight .hint, #paneRight .usage-bar, #paneRight .compress-banner { font-size: calc(var(--rfs) - 2px); }
  /* ===== Word (.docx) 编辑器 ===== */
  .docx-shell { display: none; flex-direction: column; width: 100%; height: 100%; min-height: 0; background: var(--bg); }
  .docx-shell.active { display: flex; }
  .docx-toolbar {
    display: flex; flex-wrap: wrap; align-items: center; gap: 8px; padding: 7px 12px;
    background: var(--panel-head); border-bottom: 1px solid var(--border); flex-shrink: 0;
  }
  .docx-toolbar .docx-name { font-weight: 600; font-size: 13px; color: var(--text); max-width: 260px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .docx-toolbar .docx-stats { font-size: 11.5px; color: var(--muted); background: var(--panel); border: 1px solid var(--border); border-radius: 999px; padding: 1px 9px; }
  .docx-toolbar button { font-family: inherit; font-size: 12.5px; padding: 3px 10px; border-radius: 6px; border: 1px solid var(--border); background: var(--panel); color: var(--text); cursor: pointer; }
  .docx-toolbar button:hover { background: var(--hover-bg); }
  .docx-toolbar button.primary { background: var(--accent); color: #fff; border-color: var(--accent); }
  .docx-toolbar .docx-dirty { display: none; font-size: 11.5px; color: var(--warn); background: var(--warn-soft); border: 1px solid var(--warn-border); border-radius: 999px; padding: 1px 8px; margin-left: auto; }
  .docx-toolbar .docx-dirty.show { display: inline-block; }
  .docx-canvas { flex: 1; min-height: 0; overflow: auto; padding: 18px 16px 40px; }
  .docx-page {
    max-width: 860px; margin: 0 auto; background: var(--panel); border: 1px solid var(--border);
    border-radius: 6px; box-shadow: 0 2px 10px rgba(0,0,0,0.06); padding: 34px 40px 30px 18px;
    color: var(--text); font-family: "Segoe UI", "Microsoft YaHei", "PingFang SC", sans-serif; font-size: 14.5px;
  }
  :root[data-theme="dark"] .docx-page { box-shadow: 0 2px 12px rgba(0,0,0,0.35); }
  .docx-block { position: relative; }
  .docx-p { display: flex; align-items: flex-start; gap: 8px; padding: 2px 0; border-radius: 4px; }
  .docx-p:hover { background: var(--hover-bg); }
  .docx-side { flex: 0 0 62px; padding-top: 4px; opacity: 0.35; transition: opacity 0.12s; }
  .docx-p:hover .docx-side, .docx-p:focus-within .docx-side { opacity: 1; }
  .docx-style-sel { width: 62px; font-family: inherit; font-size: 11px; padding: 1px 2px; border-radius: 4px; border: 1px solid var(--border); background: var(--panel); color: var(--muted); }
  .docx-main { flex: 1; min-width: 0; }
  .docx-text, .docx-cell {
    display: block; width: 100%; border: none; outline: none; resize: none; overflow: hidden;
    background: transparent; color: var(--text); font-family: inherit; padding: 2px 4px; margin: 0;
    font-size: 14.5px; line-height: 1.75; white-space: pre-wrap; overflow-wrap: anywhere; border-radius: 3px;
  }
  .docx-text:focus, .docx-cell:focus { background: var(--input-focus-bg); box-shadow: 0 0 0 2px var(--focus-ring); }
  .docx-p.kind-title .docx-text { font-size: 24px; font-weight: 700; text-align: center; line-height: 1.4; margin: 6px 0; }
  .docx-p.kind-h1 .docx-text { font-size: 21px; font-weight: 700; line-height: 1.45; margin-top: 8px; }
  .docx-p.kind-h2 .docx-text { font-size: 18px; font-weight: 700; line-height: 1.5; margin-top: 5px; }
  .docx-p.kind-h3 .docx-text { font-size: 16px; font-weight: 700; line-height: 1.55; }
  .docx-p.kind-h4 .docx-text { font-size: 15px; font-weight: 700; }
  .docx-p.is-new .docx-text { border-left: 2px solid var(--accent); }
  .docx-img-list { display: flex; flex-direction: column; align-items: flex-start; gap: 6px; margin: 4px 0 2px; }
  .docx-inline-img { max-width: 100%; max-height: 520px; width: auto; height: auto; display: block; margin: 8px 0; border-radius: 6px; border: 1px solid var(--border); background: #fff; cursor: zoom-in; }
  .docx-inline-img:hover { box-shadow: 0 2px 10px rgba(0,0,0,0.14); }
  .docx-img-list .docx-img-caption { font-size: 11px; color: var(--muted); margin: -4px 0 2px 2px; opacity: 0.8; }
  .docx-cell-img-list { margin: 2px 0 0; }
  .docx-cell-img-list .docx-inline-img { max-height: 260px; margin: 4px 0; }
  .docx-lightbox { position: fixed; inset: 0; z-index: 9999; display: flex; align-items: center; justify-content: center; background: rgba(0,0,0,0.78); cursor: zoom-out; padding: 24px; }
  .docx-lightbox img { max-width: 96vw; max-height: 92vh; width: auto; height: auto; background: #fff; border-radius: 6px; box-shadow: 0 8px 40px rgba(0,0,0,0.5); cursor: default; }
  .docx-lightbox .docx-lightbox-close { position: absolute; top: 14px; right: 18px; font-size: 26px; line-height: 1; color: #fff; background: rgba(255,255,255,0.12); border: none; border-radius: 50%; width: 38px; height: 38px; cursor: pointer; }
  .docx-lightbox .docx-lightbox-name { position: absolute; left: 0; right: 0; bottom: 8px; text-align: center; color: rgba(255,255,255,0.8); font-size: 12px; pointer-events: none; }
  .docx-img-badge { display: inline-block; font-size: 11px; color: var(--muted); background: var(--code-bg); border: 1px dashed var(--border); border-radius: 4px; padding: 0 6px; margin: 1px 0 3px 4px; }
  .docx-acts { flex: 0 0 auto; display: flex; gap: 4px; padding-top: 3px; opacity: 0; transition: opacity 0.12s; }
  .docx-p:hover .docx-acts, .docx-p:focus-within .docx-acts { opacity: 1; }
  .docx-acts button { font-family: inherit; font-size: 11px; padding: 1px 6px; border-radius: 4px; border: 1px solid var(--border); background: var(--panel); color: var(--muted); cursor: pointer; white-space: nowrap; }
  .docx-acts button:hover { color: var(--text); background: var(--hover-bg); }
  .docx-acts button.danger:hover { color: var(--err); border-color: var(--err-border); }
  .docx-table { margin: 10px 0 12px 70px; }
  .docx-table-label { font-size: 11px; color: var(--muted); margin-bottom: 3px; }
  .docx-table-scroll { overflow-x: auto; border: 1px solid var(--border); border-radius: 4px; }
  .docx-table table { border-collapse: collapse; width: 100%; background: var(--panel); }
  .docx-table th, .docx-table td { border: 1px solid var(--border); padding: 2px 3px; vertical-align: top; min-width: 70px; }
  .docx-table th { background: var(--panel-head); }
  .docx-table th .docx-cell { font-weight: 600; }
  .docx-cell { font-size: 13.5px; line-height: 1.6; }
  .docx-empty { color: var(--muted); text-align: center; padding: 30px; }
  .docx-tail { margin: 14px 0 0 70px; color: var(--muted); font-size: 12px; cursor: pointer; padding: 6px; border: 1px dashed var(--border); border-radius: 4px; text-align: center; opacity: 0.6; }
  .docx-tail:hover { opacity: 1; color: var(--accent); border-color: var(--accent-border); }

  /* ===== 可选的梵高《杏花》背景（默认关闭；由顶栏「杏花背景」开关控制，记在 localStorage） ===== */
  .almond-bg-toggle { cursor: pointer; user-select: none; padding: 3px 10px; }
  .almond-bg-toggle input { margin: 0 2px 0 0; cursor: pointer; accent-color: var(--accent); }
  .almond-bg-toggle.on { color: var(--topbar-text); border-color: var(--topbar-text); }
  :root[data-almond-bg="on"] body {
    background-color: #6ca5ab;
    background-image: url("/almond-blossom.png");
    background-size: cover; background-position: center; background-repeat: no-repeat;
    background-attachment: fixed;
  }
  :root[data-almond-bg="on"] .workspace { padding: 8px; gap: 8px; }
  :root[data-almond-bg="on"] .workspace .resizer { margin: 0 -8px; width: 13px; flex-basis: 13px; }
  :root[data-almond-bg="on"] .workspace .resizer::after { left: 6px; }
  :root[data-almond-bg="on"] .workspace .resizer:hover::after,
  :root[data-almond-bg="on"] .workspace .resizer.dragging::after { left: 5px; }
  :root[data-almond-bg="on"] .pane,
  :root[data-almond-bg="on"] .left-rail {
    border: 1px solid rgba(255, 255, 255, 0.55); border-radius: 10px; overflow: hidden;
    box-shadow: 0 2px 14px rgba(20, 50, 50, 0.18);
  }
  /* 面板半透明，让杏花从底下透出来；文字所在区域保持较高不透明度，保证可读 */
  :root[data-almond-bg="on"] .pane { background: color-mix(in srgb, var(--panel) 80%, transparent); }
  :root[data-almond-bg="on"] #paneLeft,
  :root[data-almond-bg="on"] .left-rail,
  :root[data-almond-bg="on"] #paneLeft > .vsplit { background: color-mix(in srgb, var(--sidebar) 76%, transparent); }
  :root[data-almond-bg="on"] .pane-header,
  :root[data-almond-bg="on"] .tabs-bar { background: color-mix(in srgb, var(--panel-head) 84%, transparent); }
  :root[data-almond-bg="on"] #paneLeft .pane-header { background: color-mix(in srgb, var(--sidebar-head) 82%, transparent); }
  :root[data-almond-bg="on"] #paneMiddle { background: color-mix(in srgb, var(--panel) 80%, transparent); }
  :root[data-almond-bg="on"] .code-wrap,
  :root[data-almond-bg="on"] .editor-shell,
  :root[data-almond-bg="on"] .editor-area,
  :root[data-almond-bg="on"] .data-shell,
  :root[data-almond-bg="on"] .chart-box,
  :root[data-almond-bg="on"] .img-shell,
  :root[data-almond-bg="on"] .run-dock { background: transparent; }
  :root[data-almond-bg="on"] .editor-gutter { background: color-mix(in srgb, var(--gutter-bg) 45%, transparent); }
  :root[data-almond-bg="on"] .tab-item.active { background: color-mix(in srgb, var(--editor-bg) 76%, transparent); }
  :root[data-almond-bg="on"] .docx-shell { background: color-mix(in srgb, var(--bg) 55%, transparent); }
  :root[data-almond-bg="on"] .chat-log { background: color-mix(in srgb, var(--chat-bg) 58%, transparent); }
  :root[data-almond-bg="on"] .composer { background: color-mix(in srgb, var(--panel) 84%, transparent); }
  :root[data-almond-bg="on"] .topbar { background: color-mix(in srgb, var(--topbar-bg) 90%, transparent); }
</style>
</head>
<body>
  <div class="topbar">
    <div class="topbar-left">
      <span class="brand">AI-Assisted Workspace</span>
      <button type="button" class="contact-pill" id="contactPill" onclick="editContact()" title="点击编辑你的联系方式">
        <span id="contactText"></span><span class="edit-hint">✎</span>
      </button>
      <span class="root-path" id="rootPath" title="点击切换工作文件夹" style="cursor:pointer;" onclick="openWorkspaceModal()">加载中...</span>
      <button type="button" class="root-switch-btn" id="switchWorkspaceBtn" onclick="openWorkspaceModal()" title="切换到其他项目文件夹">📁 切换目录</button>
    </div>
    <div class="topbar-right">
      <div class="theme-picker" title="自由切换界面主题风格">
        <span>主题：</span>
        <select id="themeSelect" onchange="onThemeChange()">
          <option value="warm">暖纸极简</option>
          <option value="dark">深色护眼</option>
          <option value="academic">科研学术蓝</option>
          <option value="almond">杏花</option>
        </select>
      </div>
      <label class="theme-picker almond-bg-toggle" id="almondBgLabel" title="打开或关闭梵高《杏花》画作背景（会记住你的选择）">
        <input type="checkbox" id="almondBgToggle" onchange="onAlmondBgChange()" />
        <span>杏花背景</span>
      </label>
      <div class="model-picker" title="点击切换平台上的不同模型">
        <span>模型：</span>
        <select id="modelSelect" onchange="onModelChange()"></select>
        <button type="button" class="refresh-models" onclick="loadModels(true)" title="从接口刷新最新模型列表">↻</button>
      </div>
      <span class="pill">累计 Token：<strong id="totalTokens">0</strong></span>
      <button onclick="loadTree()">刷新目录</button>
      <button onclick="resetChat()">新建对话</button>
    </div>
  </div>

  <div class="workspace">
    <!-- Left: File Tree + Session History -->
    <section class="pane" id="paneLeft">
      <div class="pane-header sec-head" id="filesSectionHead" onclick="toggleLeftSection('files')" title="点击折叠 / 展开文件目录（弹下 / 弹出）">
        <span><span class="sec-caret" id="filesCaret">▼</span> 文件目录</span>
        <span class="pane-tools" onclick="event.stopPropagation()">
          <button type="button" class="fs-btn" onclick="changePaneFont('left', -1)" title="缩小左栏字体">A-</button>
          <span class="fs-val" id="leftFontVal" title="左栏字号（px），点击恢复默认" onclick="resetPaneFont('left')" style="cursor:pointer;">13</span>
          <button type="button" class="fs-btn" onclick="changePaneFont('left', 1)" title="放大左栏字体">A+</button>
          <button type="button" class="pane-collapse-btn" id="leftCollapseBtn" onclick="setLeftCollapsed(true)" title="弹下：收起整个左栏">◀</button>
        </span>
        <span class="meta" id="fileCount" style="margin-left:0;"></span>
      </div>
      <div class="ws-search-wrap">
        <input type="search" id="wsSearchInput" placeholder="搜索文件名或代码内容..." autocomplete="off" spellcheck="false" />
      </div>
      <div class="tree" id="fileTree"></div>
      <div class="ws-search-results" id="wsSearchResults"></div>
      <div class="sessions-section">
        <div class="pane-header sec-head" id="sessionsSectionHead" onclick="toggleLeftSection('sessions')" title="点击折叠 / 展开历史会话（弹下 / 弹出）">
          <span><span class="sec-caret" id="sessionsCaret">▼</span> 历史会话</span>
          <span class="meta" id="sessionCount">0 条</span>
        </div>
        <div class="sessions-list" id="sessionList"></div>
      </div>
    </section>

    <div class="left-rail" id="leftRail" onclick="setLeftCollapsed(false)" title="弹出：展开左栏">
      <button type="button" tabindex="-1">▶ 展开左栏</button>
    </div>

    <div class="resizer" id="resizerLeft" title="拖拽调整宽度（双击恢复默认）"></div>

    <!-- Middle: Editable Code Panel -->
    <section class="pane" id="paneMiddle">
      <div class="pane-header">
        <div class="title-wrap">
          <span class="title-text" id="previewTitle">代码编辑区</span>
          <span class="dirty-badge" id="dirtyBadge">未保存</span>
        </div>
        <div style="display:flex;align-items:center;gap:6px;flex-shrink:0;">
          <span class="meta" id="previewMeta"><span class="live-dot"></span>实时同步</span>
          <button type="button" class="feature-btn run-btn" id="runBtn" onclick="runCurrentScript()" title="运行当前 Python 脚本（实时输出，可随时点「停止」）">▶ 运行</button>
          <button type="button" class="feature-btn diff-btn" id="diffBtn" onclick="openDiffModal()" title="查看与备份文件的差异，或撤销恢复备份">± Diff / 撤销</button>
          <button type="button" class="view-mode-btn" id="viewModeBtn" onclick="toggleDataViewMode()">表格与作图</button>
          <button type="button" class="view-mode-btn" id="pdfTxtBtn" onclick="extractCurrentPdfToTxt()">📄 提取 TXT</button>
          <button type="button" class="view-mode-btn" id="pdfAskBtn" onclick="askAiAboutCurrentPdf()">✦ 让 AI 读此 PDF</button>
          <button id="askAiBtn" onmousedown="event.preventDefault()" onclick="sendSelectionToChat()" disabled>发送到 AI (Ctrl+L)</button>
          <button id="copyBtn" onclick="copyPreview()" disabled>复制</button>
          <button id="saveBtn" class="primary" onclick="saveCurrentFile()" disabled>保存 (Ctrl+S)</button>
        </div>
      </div>
      <div class="tabs-bar" id="tabsBar"></div>
      <div class="save-banner" id="saveBanner"></div>
      <div class="code-wrap">
        <div class="code-empty" id="codeEmpty">点击左侧任意文件即可查看和直接编辑代码。<br/>支持 <strong>Ctrl+S</strong> 保存，保存前会自动备份原文件。</div>
        <div class="editor-shell" id="editorShell">
          <div class="editor-gutter" id="editorGutter">1</div>
          <textarea class="editor-area" id="editorArea" spellcheck="false" wrap="off"></textarea>
        </div>
        <div class="pdf-shell" id="pdfShell"></div>
        <div class="docx-shell" id="docxShell"></div>
        <div class="img-shell" id="imgShell">
          <div class="img-toolbar">
            <button type="button" onclick="zoomImage(-0.25)" title="缩小">−</button>
            <span class="img-zoom-label" id="imgZoomLabel">适应窗口</span>
            <button type="button" onclick="zoomImage(0.25)" title="放大">+</button>
            <button type="button" onclick="fitImage()">适应窗口</button>
            <button type="button" onclick="actualImage()">100%</button>
            <span class="meta" id="imgInfo" style="margin-left:auto;"></span>
          </div>
          <div class="img-stage fit" id="imgStage"></div>
        </div>
        <div class="run-dock" id="runOutputDock">
          <div class="run-dock-head">
            <span class="run-title" id="runDockTitle">运行输出</span>
            <span class="run-badge" id="runBadge"></span>
            <span style="flex:1;"></span>
            <button type="button" id="runAskAiBtn" style="display:none;" onclick="askAiAboutRunError()">✦ 让 AI 诊断报错</button>
            <button type="button" class="run-stop-btn" id="runStopBtn" style="display:none;" onclick="stopLiveRun()" title="停止正在运行的脚本">■ 停止</button>
          <button type="button" id="runCollapseBtn" onclick="toggleRunDock()">折叠</button>
            <button type="button" onclick="closeRunDock()">关闭</button>
          </div>
          <div class="run-dock-body" id="runDockBody"></div>
        </div>
        <div class="data-shell" id="dataShell">
          <div class="data-toolbar">
            <label id="sheetLabel" style="display:none;">工作表：<select id="chartSheet" onchange="onSheetChange()"></select></label>
            <label>图型：
              <select id="chartType" onchange="renderDataChart()">
                <option value="line">折线图</option>
                <option value="scatter">散点图</option>
                <option value="bar">柱状图</option>
                <option value="hist">直方图</option>
              </select>
            </label>
            <label>X 轴：<select id="chartX" onchange="renderDataChart()"></select></label>
            <label style="cursor:pointer;"><input type="checkbox" id="chartRevX" onchange="renderDataChart()" /> 反转 X 轴</label>
            <button type="button" onclick="downloadChartPng()">下载 PNG</button>
            <span class="meta" id="tableSummary" style="margin-left:auto;"></span>
          </div>
          <div class="y-cols-wrap" id="yColsWrap"></div>
          <div class="chart-box" id="chartBox">
            <canvas id="dataCanvas"></canvas>
            <div class="chart-tip" id="chartTip"></div>
          </div>
          <div class="data-table-wrap" id="dataTableWrap"></div>
        </div>
        <button type="button" class="sel-float-btn" id="selFloatBtn" onmousedown="event.preventDefault()" onclick="sendSelectionToChat()">发送到 AI</button>
      </div>
    </section>

    <div class="resizer" id="resizerRight" title="拖拽调整宽度（双击恢复默认）"></div>

    <!-- Right: AI Chat -->
    <section class="pane" id="paneRight">
      <div class="pane-header">
        <span>AI 对话</span>
        <span class="pane-tools">
          <button type="button" class="fs-btn" onclick="changePaneFont('right', -1)" title="缩小右栏字体">A-</button>
          <span class="fs-val" id="rightFontVal" title="右栏字号（px），点击恢复默认" onclick="resetPaneFont('right')" style="cursor:pointer;">14</span>
          <button type="button" class="fs-btn" onclick="changePaneFont('right', 1)" title="放大右栏字体">A+</button>
        </span>
        <span class="meta" id="chatStatus">就绪</span>
      </div>
      <div class="usage-bar" id="usageBar">
        <span id="sessionUsageText">累计 Token：0（输入 0 / 输出 0）</span>
        <button type="button" id="compressBtn" onclick="compressHistory()" title="把较早的对话压缩成摘要，减少后续每轮消耗的 Token">🗜 压缩历史</button>
      </div>
      <div class="compress-banner" id="compressBanner"></div>
      <div class="chat-log" id="chatLog">
        <div class="msg bot">
          <div class="bubble">
            你好！我已经连接到当前文件夹，可以直接让我<strong>读文件、讲代码、改代码或写新文件</strong>。你也可以直接在中间编辑代码并按 <code>Ctrl+S</code> 保存，覆盖前都会自动备份原文件。
          </div>
        </div>
      </div>
      <div class="composer">
        <textarea id="promptInput" placeholder="输入你的任务，比如：读一下 README.md 并总结，或者帮我检查 CH2O-CHOO Run.R 里的参数设置..."></textarea>
        <div class="composer-foot">
          <span class="hint" id="composerHint">Enter 发送 · Shift+Enter 换行 · 长按 Shift 说话（松开结束）</span>
          <div class="composer-actions">
            <button type="button" class="voice-btn" id="voiceBtn" onclick="toggleVoiceInput()" title="点击开始或停止语音转文字（也可随时按 Win+H）">🎙 语音输入</button>
            <button class="primary" id="sendBtn" onclick="sendPrompt()">发送</button>
          </div>
        </div>
      </div>
    </section>
  </div>

  <div class="modal-overlay" id="diffModal" onclick="if (event.target === this) closeDiffModal()">
    <div class="modal-box">
      <div class="modal-head">
        <span>± 修改对比</span>
        <span class="modal-sub" id="diffModalSub"></span>
        <span class="spacer"></span>
        <span id="diffStats"></span>
        <button type="button" onclick="closeDiffModal()">×</button>
      </div>
      <div class="modal-body"><pre class="diff-view" id="diffView"></pre></div>
      <div class="modal-foot">
        <button type="button" onclick="closeDiffModal()">关闭</button>
        <button type="button" class="primary" id="revertBtn" onclick="revertCurrentFile()">↩ 一键撤销恢复备份</button>
      </div>
    </div>
  </div>

  <div class="modal-overlay" id="workspaceModal" onclick="if (event.target === this) closeWorkspaceModal()">
    <div class="modal-box narrow">
      <div class="modal-head">
        <span>📁 切换工作文件夹</span>
        <span class="spacer"></span>
        <button type="button" onclick="closeWorkspaceModal()">×</button>
      </div>
      <div class="modal-body">
        <div style="font-size:12.5px;color:var(--muted);margin-bottom:6px;">当前：<span id="wsCurrentRoot"></span></div>
        <div class="ws-input-row">
          <input type="text" class="ws-input" id="wsPathInput" placeholder="输入本地文件夹路径，例如 D:\model_code\my_project" spellcheck="false" />
          <button type="button" id="wsNativeBtn" onclick="pickWorkspaceNative()" title="打开 Windows 系统文件夹选择框">📂 系统选择框</button>
        </div>
        <div class="ws-browser" id="wsBrowser">
          <div class="ws-browser-title">浏览文件夹（单击进入文件夹，进入后会列出其中的文件；路径会自动填入上方输入框）</div>
          <div class="ws-pills" id="wsPills"></div>
          <div class="ws-crumb">
            <button type="button" id="wsUpBtn" onclick="browseWorkspaceUp()" title="返回上一级">⬆ 上一级</button>
            <div class="ws-crumb-path" id="wsCrumbPath"><span></span></div>
            <button type="button" class="ws-use-btn" id="wsUseBtn" onclick="useBrowsedWorkspace()" title="把当前浏览的文件夹作为工作文件夹">✓ 使用当前文件夹</button>
          </div>
          <div class="ws-dir-list" id="wsDirList"></div>
        </div>
        <div class="ws-error" id="wsError"></div>
        <div style="font-size:12.5px;color:var(--muted);margin-top:8px;">最近打开的文件夹（单击填入，双击直接切换）</div>
        <div class="recent-list" id="wsRecentList"></div>
      </div>
      <div class="modal-foot">
        <button type="button" onclick="closeWorkspaceModal()">取消</button>
        <button type="button" class="primary" id="wsSwitchBtn" onclick="submitWorkspaceSwitch()">切换</button>
      </div>
    </div>
  </div>

<script>
let currentFile = null;
let currentMtime = 0;
let savedContent = "";
let canEditCurrent = false;
let isDirty = false;
let isSaving = false;
let modifiedSet = new Set();
let collapsedDirs = new Set();
let sending = false;
let bannerTimer = null;

const editorShell = document.getElementById("editorShell");
const pdfShell = document.getElementById("pdfShell");
const dataShell = document.getElementById("dataShell");
const viewModeBtn = document.getElementById("viewModeBtn");
const pdfTxtBtn = document.getElementById("pdfTxtBtn");
const pdfAskBtn = document.getElementById("pdfAskBtn");
const editorGutter = document.getElementById("editorGutter");
const editorArea = document.getElementById("editorArea");
const codeEmpty = document.getElementById("codeEmpty");
const dirtyBadge = document.getElementById("dirtyBadge");
const saveBtn = document.getElementById("saveBtn");
const askAiBtn = document.getElementById("askAiBtn");
const copyBtn = document.getElementById("copyBtn");
const saveBanner = document.getElementById("saveBanner");

function esc(s) {
  return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
}

function fmtSize(n) {
  if (n < 1024) return n + " B";
  if (n < 1024 * 1024) return (n / 1024).toFixed(1) + " KB";
  return (n / (1024 * 1024)).toFixed(1) + " MB";
}

function showBanner(type, text, autoHideMs = 0) {
  clearTimeout(bannerTimer);
  saveBanner.className = "save-banner " + type;
  saveBanner.textContent = text;
  if (autoHideMs > 0) {
    bannerTimer = setTimeout(() => {
      saveBanner.className = "save-banner";
      saveBanner.textContent = "";
    }, autoHideMs);
  }
}

function hideBanner() {
  clearTimeout(bannerTimer);
  saveBanner.className = "save-banner";
  saveBanner.textContent = "";
}

function updateLineNumbers() {
  const lines = editorArea.value.split("\n").length;
  let buf = [];
  for (let i = 1; i <= lines; i++) buf.push(i);
  editorGutter.textContent = buf.join("\n");
  editorGutter.scrollTop = editorArea.scrollTop;
}

function setDirty(dirty) {
  isDirty = dirty;
  dirtyBadge.classList.toggle("show", dirty);
  saveBtn.classList.toggle("save-dirty", dirty && canEditCurrent);
  saveBtn.disabled = !canEditCurrent || isSaving;
  if (typeof syncActiveTabDirty === "function") syncActiveTabDirty(dirty);
}

function renderMarkdown(md) {
  const codeBlocks = [];
  let text = String(md || "").replace(/```([\w-]*)\n([\s\S]*?)```/g, (_, lang, code) => {
    const idx = codeBlocks.length;
    codeBlocks.push(`<pre><code>${esc(code.replace(/\n$/,""))}</code></pre>`);
    return `@@CODEBLOCK_${idx}@@`;
  });
  const lines = text.split(/\r?\n/);
  let html = "";
  let inUl = false;
  for (const raw of lines) {
    const line = raw.trimEnd();
    if (/^@@CODEBLOCK_\d+@@$/.test(line.trim())) {
      if (inUl) { html += "</ul>"; inUl = false; }
      html += line.trim();
      continue;
    }
    const h = line.match(/^(#{1,3})\s+(.*)$/);
    if (h) {
      if (inUl) { html += "</ul>"; inUl = false; }
      const lvl = h[1].length;
      html += `<h${lvl}>${inlineMd(h[2])}</h${lvl}>`;
      continue;
    }
    const li = line.match(/^[-*]\s+(.*)$/);
    if (li) {
      if (!inUl) { html += "<ul>"; inUl = true; }
      html += `<li>${inlineMd(li[1])}</li>`;
      continue;
    }
    if (inUl) { html += "</ul>"; inUl = false; }
    if (line.trim() === "") continue;
    html += `<p>${inlineMd(line)}</p>`;
  }
  if (inUl) html += "</ul>";
  return html.replace(/@@CODEBLOCK_(\d+)@@/g, (_, i) => codeBlocks[Number(i)]);
}

function inlineMd(s) {
  let out = esc(s);
  out = out.replace(/`([^`]+)`/g, "<code>$1</code>");
  out = out.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  return out;
}

function countFiles(nodes) {
  let c = 0;
  for (const n of nodes) {
    if (n.type === "file") c++;
    else c += countFiles(n.children || []);
  }
  return c;
}

function renderTreeNodes(nodes) {
  const frag = document.createDocumentFragment();
  for (const n of nodes) {
    if (n.type === "dir") {
      const collapsed = collapsedDirs.has(n.path);
      const row = document.createElement("div");
      row.className = "tree-item";
      row.innerHTML = `<span>${collapsed ? "▸" : "▾"} 📁</span><span class="name" title="${esc(n.path)}">${esc(n.name)}</span>`;
      row.appendChild(makeTreeActions(n.path, true));
      row.onclick = () => {
        if (collapsedDirs.has(n.path)) collapsedDirs.delete(n.path);
        else collapsedDirs.add(n.path);
        loadTree();
      };
      frag.appendChild(row);
      if (!collapsed && n.children && n.children.length) {
        const box = document.createElement("div");
        box.className = "tree-children";
        box.appendChild(renderTreeNodes(n.children));
        frag.appendChild(box);
      }
    } else {
      const row = document.createElement("div");
      row.className = "tree-item" + (currentFile === n.path ? " active" : "");
      const mod = modifiedSet.has(n.path) ? `<span class="badge-mod">已更新</span>` : "";
      row.innerHTML = `<span>📄</span><span class="name" title="${esc(n.path)}">${esc(n.name)}</span>${mod}<span class="size">${fmtSize(n.size)}</span>`;
      row.appendChild(makeTreeActions(n.path, false));
      row.onclick = () => openFile(n.path, true, false);
      frag.appendChild(row);
    }
  }
  return frag;
}

function remapPathAfterRename(p, oldPath, newPath) {
  if (!p) return p;
  if (p === oldPath) return newPath;
  if (p.startsWith(oldPath + "/")) return newPath + p.slice(oldPath.length);
  return p;
}

function pathMatchesOrInside(p, rel) {
  return !!p && (p === rel || p.startsWith(rel + "/"));
}

function makeTreeActions(rel, isDir) {
  const wrap = document.createElement("span");
  wrap.className = "tree-actions";
  const ren = document.createElement("button");
  ren.type = "button";
  ren.className = "tree-act-btn";
  ren.textContent = "✎";
  ren.title = "重命名";
  ren.onclick = (ev) => { ev.stopPropagation(); renameTreeItem(rel, isDir); };
  const del = document.createElement("button");
  del.type = "button";
  del.className = "tree-act-btn danger";
  del.textContent = "🗑";
  del.title = "删除";
  del.onclick = (ev) => { ev.stopPropagation(); deleteTreeItem(rel, isDir); };
  wrap.appendChild(ren);
  wrap.appendChild(del);
  return wrap;
}

async function renameTreeItem(rel, isDir) {
  const oldName = tabBasename(rel);
  const input = prompt("输入新名称：", oldName);
  if (input === null) return;
  const newName = input.trim();
  if (!newName || newName === oldName) return;
  const res = await fetch("/api/file/rename", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ path: rel, new_name: newName }),
  });
  const data = await res.json();
  if (!res.ok) {
    alert("重命名失败：" + (data.error || "未知错误"));
    return;
  }
  const oldPath = data.old_path || rel;
  const newPath = data.new_path;
  if (currentFile) snapshotActiveTab();
  for (const tab of openTabs) tab.path = remapPathAfterRename(tab.path, oldPath, newPath);
  if (currentFile) currentFile = remapPathAfterRename(currentFile, oldPath, newPath);
  const newMod = new Set();
  for (const m of modifiedSet) newMod.add(remapPathAfterRename(m, oldPath, newPath));
  modifiedSet = newMod;
  if (isDir) {
    const newCollapsed = new Set();
    for (const d of collapsedDirs) newCollapsed.add(remapPathAfterRename(d, oldPath, newPath));
    collapsedDirs.clear();
    for (const d of newCollapsed) collapsedDirs.add(d);
  }
  renderTabs();
  if (currentFile) document.getElementById("previewTitle").textContent = currentFile;
  await loadTree();
}

async function deleteTreeItem(rel, isDir) {
  if (!confirm("确定删除「" + rel + "」吗？此操作不可撤销。")) return;
  const res = await fetch("/api/file/delete", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ path: rel }),
  });
  const data = await res.json();
  if (!res.ok) {
    alert("删除失败：" + (data.error || "未知错误"));
    return;
  }
  const hit = openTabs.filter((t) => pathMatchesOrInside(t.path, rel));
  const currentHit = pathMatchesOrInside(currentFile, rel);
  openTabs = openTabs.filter((t) => !pathMatchesOrInside(t.path, rel));
  for (const m of Array.from(modifiedSet)) if (pathMatchesOrInside(m, rel)) modifiedSet.delete(m);
  if (currentHit) {
    currentFile = null;
    if (openTabs.length) {
      activateTab(openTabs[openTabs.length - 1].path, false);
    } else {
      showEmptyEditor();
    }
  } else if (hit.length) {
    renderTabs();
  }
  await loadTree();
}

const NO_WORKSPACE_LABEL = "未选择工作文件夹（点击输入路径）";
let workspaceOpen = false;

function renderNoWorkspaceTree() {
  workspaceOpen = false;
  document.getElementById("rootPath").textContent = NO_WORKSPACE_LABEL;
  document.getElementById("fileCount").textContent = "未打开目录";
  const box = document.getElementById("fileTree");
  box.innerHTML = '<div class="ws-empty-state"><div class="ws-empty-icon">📂</div><div class="ws-empty-title">尚未打开工作文件夹</div><div class="ws-empty-desc">每次启动时工作区都是空的。<br>请输入要处理的文件夹路径，左侧会显示该文件夹中的文件。</div><button type="button" onclick="openWorkspaceModal()">输入文件夹路径</button></div>';
}

async function loadTree() {
  const res = await fetch("/api/tree");
  const data = await res.json();
  if (!data.root) {
    renderNoWorkspaceTree();
    renderSessionList([]);
    return;
  }
  workspaceOpen = true;
  document.getElementById("rootPath").textContent = data.root;
  // model dropdown managed by loadModels()
  document.getElementById("fileCount").textContent = countFiles(data.tree) + " 个文件";
  const box = document.getElementById("fileTree");
  box.innerHTML = "";
  box.appendChild(renderTreeNodes(data.tree));
}

let openTabs = [];
const tabsBar = document.getElementById("tabsBar");

function tabBasename(path) {
  const parts = String(path || "").split(/[\\/]/);
  return parts[parts.length - 1] || path;
}

function findTab(path) {
  return openTabs.find((t) => t.path === path) || null;
}

function syncActiveTabDirty(dirty) {
  const tab = findTab(currentFile);
  if (tab && tab.kind === "text") {
    tab.dirty = dirty;
    tab.content = editorArea.value;
    renderTabs();
  }
}

function snapshotActiveTab() {
  const tab = findTab(currentFile);
  if (!tab) return;
  if (tab.kind === "text") {
    tab.content = editorArea.value;
    tab.dirty = isDirty;
    tab.scrollTop = editorArea.scrollTop;
  } else if (tab.kind === "docx") {
    const c = document.getElementById("docxCanvas");
    if (c) tab.scrollTop = c.scrollTop;
  }
}

function renderTabs() {
  if (!tabsBar) return;
  tabsBar.innerHTML = "";
  if (!openTabs.length) {
    tabsBar.classList.remove("has-tabs");
    return;
  }
  tabsBar.classList.add("has-tabs");
  for (const tab of openTabs) {
    const el = document.createElement("div");
    el.className = "tab-item" + (tab.path === currentFile ? " active" : "") + (tab.dirty ? " dirty" : "");
    el.title = tab.path + "（可拖动调整标签位置）";
    el.dataset.path = tab.path;
    el.onclick = () => {
      if (tabDragSuppressClick) { tabDragSuppressClick = false; return; }
      activateTab(tab.path);
    };
    el.addEventListener("pointerdown", (ev) => onTabPointerDown(ev, tab.path));

    const icon = tab.kind === "pdf" ? "📕 " : (tab.kind === "image" ? "🖼 " : ((tab.kind === "docx" || tab.kind === "doclegacy") ? "📄 " : ""));
    const nameSpan = document.createElement("span");
    nameSpan.className = "tab-name";
    nameSpan.textContent = icon + tabBasename(tab.path);

    const dot = document.createElement("span");
    dot.className = "tab-dot";
    dot.title = "未保存修改";

    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "tab-close";
    closeBtn.textContent = "×";
    closeBtn.title = "关闭标签";
    closeBtn.onclick = (ev) => closeTab(tab.path, ev);

    el.appendChild(nameSpan);
    el.appendChild(dot);
    el.appendChild(closeBtn);
    tabsBar.appendChild(el);
  }
}

// ===== 拖动文件标签调整顺序 =====
// 按住标签左右拖动，放到另一个标签的左半边或右半边即可调整位置；单击仍然切换文件，× 仍然关闭标签。
let tabDragSuppressClick = false;
let tabDragState = null;

function clearTabDropMarks() {
  if (!tabsBar) return;
  tabsBar.querySelectorAll(".tab-drop-before, .tab-drop-after, .tab-dragging").forEach((x) => {
    x.classList.remove("tab-drop-before", "tab-drop-after", "tab-dragging");
  });
}

function tabDropTarget(clientX) {
  const items = [...tabsBar.querySelectorAll(".tab-item")];
  if (!items.length) return null;
  for (const it of items) {
    const r = it.getBoundingClientRect();
    if (clientX < r.left + r.width / 2) return { el: it, path: it.dataset.path, after: false };
    if (clientX <= r.right) return { el: it, path: it.dataset.path, after: true };
  }
  const last = items[items.length - 1];
  return { el: last, path: last.dataset.path, after: true };
}

function onTabPointerDown(ev, path) {
  if (ev.button !== 0) return;
  if (ev.target.closest && ev.target.closest(".tab-close")) return; // × 不启动拖动
  tabDragState = { path, startX: ev.clientX, startY: ev.clientY, active: false, pointerId: ev.pointerId, target: null };
}

function onTabPointerMove(ev) {
  const st = tabDragState;
  if (!st) return;
  if (!st.active) {
    if (Math.abs(ev.clientX - st.startX) < 6 && Math.abs(ev.clientY - st.startY) < 6) return;
    st.active = true;
    document.body.classList.add("tab-reordering");
  }
  ev.preventDefault();
  clearTabDropMarks();
  const src = [...tabsBar.querySelectorAll(".tab-item")].find((x) => x.dataset.path === st.path);
  if (src) src.classList.add("tab-dragging");
  const t = tabDropTarget(ev.clientX);
  st.target = t;
  if (t && t.path !== st.path) t.el.classList.add(t.after ? "tab-drop-after" : "tab-drop-before");
  // 靠近标签栏两端时自动横向滚动
  const br = tabsBar.getBoundingClientRect();
  if (ev.clientX < br.left + 24) tabsBar.scrollLeft -= 12;
  else if (ev.clientX > br.right - 24) tabsBar.scrollLeft += 12;
}

function onTabPointerUp(ev) {
  const st = tabDragState;
  tabDragState = null;
  if (!st || !st.active) return;
  document.body.classList.remove("tab-reordering");
  clearTabDropMarks();
  tabDragSuppressClick = true;
  setTimeout(() => { tabDragSuppressClick = false; }, 0);
  const t = st.target;
  if (!t || t.path === st.path) return;
  moveTabTo(st.path, t.path, t.after);
}

function moveTabTo(fromPath, toPath, after) {
  const from = openTabs.findIndex((t) => t.path === fromPath);
  if (from < 0 || fromPath === toPath) return;
  const [item] = openTabs.splice(from, 1);
  let to = openTabs.findIndex((t) => t.path === toPath);
  if (to < 0) { openTabs.splice(from, 0, item); return; }
  if (after) to += 1;
  openTabs.splice(to, 0, item);
  // 只重绘标签栏，不动编辑器内容，当前文件和未保存修改都保持不变
  renderTabs();
}

window.addEventListener("pointermove", onTabPointerMove);
window.addEventListener("pointerup", onTabPointerUp);
window.addEventListener("pointercancel", () => {
  tabDragState = null;
  document.body.classList.remove("tab-reordering");
  clearTabDropMarks();
});

function showEmptyEditor() {
  currentFile = null;
  currentMtime = 0;
  savedContent = "";
  canEditCurrent = false;
  editorShell.classList.remove("active");
  hidePdfShell();
  if (dataShell) dataShell.classList.remove("active");
  if (imgShell) imgShell.classList.remove("active");
  hideDocxShell();
  updateFeatureButtons(null);
  if (viewModeBtn) viewModeBtn.classList.remove("show");
  if (pdfTxtBtn) pdfTxtBtn.classList.remove("show");
  if (pdfAskBtn) pdfAskBtn.classList.remove("show");
  codeEmpty.style.display = "flex";
  codeEmpty.innerHTML = "点击左侧任意文件即可查看和直接编辑代码。<br/>支持 <strong>Ctrl+S</strong> 保存，保存前会自动备份原文件。";
  document.getElementById("previewTitle").textContent = "代码编辑区";
  document.getElementById("previewMeta").innerHTML = '<span class="live-dot"></span>实时同步';
  copyBtn.disabled = true;
  setDirty(false);
  hideBanner();
  updateAskAiButton();
  renderTabs();
  loadTree();
}

function activateTab(path, refreshTree = true) {
  if (currentFile && currentFile !== path) {
    snapshotActiveTab();
  }
  const tab = findTab(path);
  if (!tab) return;

  currentFile = tab.path;
  currentMtime = tab.mtime;
  if (imgShell) imgShell.classList.remove("active");
  hideDocxShell();
  updateFeatureButtons(tab);
  document.getElementById("previewTitle").textContent = tab.path;
  const ts = new Date(tab.mtime * 1000).toLocaleTimeString();
  document.getElementById("previewMeta").innerHTML = `<span class="live-dot"></span>${fmtSize(tab.size)} · 更新于 ${ts}`;

  if (dataShell) dataShell.classList.remove("active");
  if (viewModeBtn) {
    if (tab.kind === "text" && tab.tabular) {
      viewModeBtn.classList.add("show");
      viewModeBtn.textContent = tab.viewMode === "data" ? "切回文本" : "📊 表格与作图";
    } else {
      viewModeBtn.classList.remove("show");
    }
  }
  if (tab.kind === "excel" || (tab.kind === "text" && tab.tabular && tab.viewMode === "data")) {
    editorShell.classList.remove("active");
    hidePdfShell();
    codeEmpty.style.display = "none";
    dataShell.classList.add("active");
    savedContent = tab.savedContent || "";
    canEditCurrent = false;
    copyBtn.disabled = tab.kind === "excel";
    setDirty(!!tab.dirty);
    hideBanner();
    updateAskAiButton();
    renderTabs();
    if (refreshTree) loadTree();
    openTabDataView(tab);
    return;
  }
  if (pdfTxtBtn) pdfTxtBtn.classList.toggle("show", tab.kind === "pdf");
  if (pdfAskBtn) pdfAskBtn.classList.toggle("show", tab.kind === "pdf");
  if (tab.kind === "docx") {
    editorShell.classList.remove("active");
    hidePdfShell();
    codeEmpty.style.display = "none";
    showDocxTab(tab);
    savedContent = "";
    canEditCurrent = false;
    copyBtn.disabled = true;
    setDirty(!!tab.dirty);
    hideBanner();
    updateAskAiButton();
  } else if (tab.kind === "doclegacy") {
    editorShell.classList.remove("active");
    hidePdfShell();
    codeEmpty.style.display = "flex";
    codeEmpty.textContent = "旧版 .doc 格式暂不支持在此打开，请先在 Word 或 WPS 中将它「另存为」.docx 格式后再打开。";
    savedContent = "";
    canEditCurrent = false;
    copyBtn.disabled = true;
    setDirty(false);
    hideBanner();
    updateAskAiButton();
  } else if (tab.kind === "pdf") {
    editorShell.classList.remove("active");
    codeEmpty.style.display = "none";
    showPdfTab(tab);
    savedContent = "";
    canEditCurrent = false;
    copyBtn.disabled = true;
    setDirty(false);
    hideBanner();
    updateAskAiButton();
  } else if (tab.kind === "image") {
    editorShell.classList.remove("active");
    hidePdfShell();
    codeEmpty.style.display = "none";
    showImageTab(tab);
    savedContent = "";
    canEditCurrent = false;
    copyBtn.disabled = true;
    setDirty(false);
    hideBanner();
    updateAskAiButton();
  } else if (tab.kind === "binary") {
    editorShell.classList.remove("active");
    hidePdfShell();
    codeEmpty.style.display = "flex";
    codeEmpty.textContent = "这是一个二进制文件，不支持在网页中文本编辑。";
    savedContent = "";
    canEditCurrent = false;
    copyBtn.disabled = true;
    setDirty(false);
    hideBanner();
    updateAskAiButton();
  } else {
    hidePdfShell();
    codeEmpty.style.display = "none";
    editorShell.classList.add("active");
    savedContent = tab.savedContent || "";
    editorArea.value = tab.content != null ? tab.content : savedContent;
    canEditCurrent = !tab.truncated;
    editorArea.readOnly = !!tab.truncated;
    copyBtn.disabled = false;
    setDirty(!!tab.dirty);
    updateLineNumbers();
    editorArea.scrollTop = tab.scrollTop || 0;
    editorGutter.scrollTop = editorArea.scrollTop;
    updateAskAiButton();
    if (tab.truncated) {
      showBanner("warn", "文件超过 500 KB，为防止截断数据，当前仅支持只读预览。");
    } else {
      hideBanner();
    }
  }
  renderTabs();
  if (refreshTree) loadTree();
}

function closeTab(path, ev) {
  if (ev) ev.stopPropagation();
  const idx = openTabs.findIndex((t) => t.path === path);
  if (idx === -1) return;
  const tab = openTabs[idx];
  if (tab.path === currentFile) snapshotActiveTab();
  if (tab.dirty) {
    if (!confirm(`文件 ${tab.path} 有未保存的修改，确定关闭并放弃修改吗？`)) {
      return;
    }
  }
  openTabs.splice(idx, 1);
  if (tab.path === currentFile) {
    if (openTabs.length) {
      const nextTab = openTabs[Math.min(idx, openTabs.length - 1)];
      currentFile = null;
      activateTab(nextTab.path, true);
    } else {
      showEmptyEditor();
    }
  } else {
    renderTabs();
  }
}

async function openFile(path, highlight = false, force = false) {
  if (currentFile && currentFile !== path) {
    snapshotActiveTab();
  }
  if (/\.docx$/i.test(String(path || ""))) {
    await openDocxFile(path, force);
    return;
  }
  if (/\.doc$/i.test(String(path || ""))) {
    const ex = findTab(path);
    if (ex) { activateTab(path, highlight); return; }
    openTabs.push({ path, kind: "doclegacy", mtime: Date.now() / 1000, size: 0, dirty: false, savedContent: "", content: "" });
    activateTab(path, highlight);
    return;
  }
  const existing = findTab(path);
  if (existing && !force) {
    activateTab(path, highlight);
    return;
  }

  const res = await fetch("/api/file?path=" + encodeURIComponent(path));
  const data = await res.json();
  if (!res.ok) {
    showBanner("err", data.error || "读取文件失败", 4000);
    return;
  }

  const kind = data.pdf ? "pdf" : (data.image ? "image" : (data.excel ? "excel" : (data.binary ? "binary" : "text")));
  const tabObj = {
    path: data.path,
    kind,
    mtime: data.mtime,
    size: data.size,
    truncated: !!data.truncated,
    savedContent: kind === "text" ? (data.content || "") : "",
    content: kind === "text" ? (data.content || "") : "",
    dirty: false,
    tabular: !!data.tabular,
    hasBackup: !!data.has_backup,
    viewMode: data.excel ? "data" : (existing ? existing.viewMode : "text"),
    tableData: existing && !force ? existing.tableData : null,
    chartState: existing ? existing.chartState : null,
    scrollTop: existing ? existing.scrollTop : 0,
  };

  if (existing) {
    Object.assign(existing, tabObj);
  } else {
    openTabs.push(tabObj);
  }
  activateTab(data.path, highlight);
}

async function saveCurrentFile() {
  if (!currentFile || !canEditCurrent || isSaving) return;
  isSaving = true;
  saveBtn.disabled = true;
  saveBtn.textContent = "保存中...";
  try {
    const res = await fetch("/api/save", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: currentFile, content: editorArea.value }),
    });
    const data = await res.json();
    if (!res.ok) {
      showBanner("err", "保存失败：" + (data.error || "未知错误"));
      return;
    }
    savedContent = editorArea.value;
    currentMtime = data.mtime;
    const tab = findTab(currentFile);
    if (tab) {
      tab.savedContent = savedContent;
      tab.content = savedContent;
      tab.mtime = data.mtime;
      tab.size = data.size;
      tab.dirty = false;
      if (data.backup) tab.hasBackup = true;
    }
    updateFeatureButtons(tab);
    setDirty(false);
    const ts = new Date(data.mtime * 1000).toLocaleTimeString();
    document.getElementById("previewMeta").innerHTML = `<span class="live-dot"></span>${fmtSize(data.size)} · 保存于 ${ts}`;
    const bakMsg = data.backup ? `（原文件已自动备份为 ${data.backup}）` : "";
    showBanner("ok", `已保存 ${data.path}${bakMsg}`, 4000);
    modifiedSet.add(data.path);
    renderTabs();
    loadTree();
  } catch (e) {
    showBanner("err", "保存失败：本地服务连接异常（" + e.message + "）");
  } finally {
    isSaving = false;
    saveBtn.textContent = "保存 (Ctrl+S)";
    saveBtn.disabled = !canEditCurrent;
  }
}

async function pollCurrentFile() {
  if (!currentFile || isSaving) return;
  try {
    const res = await fetch("/api/file?path=" + encodeURIComponent(currentFile));
    if (!res.ok) return;
    const data = await res.json();
    const ptab = findTab(currentFile);
    if (ptab && !!data.has_backup !== !!ptab.hasBackup) {
      ptab.hasBackup = !!data.has_backup;
      if (ptab.path === currentFile) updateFeatureButtons(ptab);
    }
    if (data.mtime !== currentMtime) {
      if (isDirty || openTabs.some((t) => t.dirty)) {
        showBanner("warn", "磁盘上的文件已被外部或 AI 更新，你有未保存修改，已暂停自动覆盖。");
      } else {
        const scrollTop = editorArea.scrollTop;
        await openFile(currentFile, false, true);
        editorArea.scrollTop = scrollTop;
        editorGutter.scrollTop = scrollTop;
      }
    }
  } catch (_) {}
}

function copyPreview() {
  if (!currentFile) return;
  navigator.clipboard.writeText(editorArea.value).then(() => {
    copyBtn.textContent = "已复制";
    setTimeout(() => copyBtn.textContent = "复制", 1200);
  });
}

function appendMessage(role, html, extra = {}) {
  const log = document.getElementById("chatLog");
  const div = document.createElement("div");
  div.className = "msg " + role;
  if (extra.tools && extra.tools.length) {
    const bar = document.createElement("div");
    bar.className = "tools-bar";
    for (const t of extra.tools) {
      const chip = document.createElement("span");
      chip.className = "tool-chip" + (t.name === "write_file" ? " write" : "");
      const label = t.name === "read_file" ? "读取" : t.name === "write_file" ? "写入" : "列目录";
      chip.textContent = `${label}: ${t.target}`;
      if (t.name !== "list_files") {
        chip.onclick = () => openFile(t.target, true, false);
      }
      bar.appendChild(chip);
    }
    div.appendChild(bar);
  }
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  if (role === "user") bubble.textContent = html;
  else bubble.innerHTML = html;
  div.appendChild(bubble);
  if (extra.usage && extra.usage.total_tokens) {
    const u = document.createElement("div");
    u.className = "usage-line";
    u.textContent = `本轮 Token：输入 ${extra.usage.prompt_tokens} · 输出 ${extra.usage.completion_tokens} · 合计 ${extra.usage.total_tokens}`;
    div.appendChild(u);
  }
  log.appendChild(div);
  initMsgFoldObserver();
  updateMsgFold(div);
  log.scrollTop = log.scrollHeight;
  return div;
}

// ===== 长消息收起 / 展开 =====
// 超过约 11 行的提问或回答默认收起，只显示开头约 7 行（底部渐隐），点「展开 / 收起」切换。
const FOLD_SHOW_LINES = 7;     // 收起后显示的行数
const FOLD_LONG_LINES = 11;    // 超过这个行数才算“长消息”，才出现按钮
let foldRO = null;
let foldRORaf = 0;

function foldBubbleMetrics(bubble) {
  const cs = getComputedStyle(bubble);
  let lh = parseFloat(cs.lineHeight);
  if (!lh || isNaN(lh)) lh = (parseFloat(cs.fontSize) || 14) * 1.65;
  const pad = (parseFloat(cs.paddingTop) || 0) + (parseFloat(cs.paddingBottom) || 0)
    + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.borderBottomWidth) || 0);
  return { lh, pad };
}

function foldBubbleFullHeight(bubble) {
  if (!bubble.classList.contains("fold-collapsed")) return bubble.scrollHeight;
  // 收起状态下临时放开以测量完整高度（保留内部滚动位置）
  const prevMax = bubble.style.maxHeight;
  const prevTop = bubble.scrollTop;
  bubble.classList.remove("fold-collapsed");
  const h = bubble.scrollHeight;
  bubble.classList.add("fold-collapsed");
  bubble.style.maxHeight = prevMax;
  bubble.scrollTop = prevTop;
  return h;
}

function updateMsgFold(div) {
  const bubble = div.querySelector(":scope > .bubble");
  if (!bubble) return;
  if (!bubble.offsetParent && bubble.getClientRects().length === 0) return; // 面板隐藏时不测量
  const { lh, pad } = foldBubbleMetrics(bubble);
  const full = foldBubbleFullHeight(bubble);
  const isLong = full > lh * FOLD_LONG_LINES + pad + 2;
  let btn = div.querySelector(":scope > .msg-fold-btn");
  if (!isLong) {
    bubble.classList.remove("fold-collapsed", "fold-scrolled");
    bubble.style.maxHeight = "";
    if (btn) btn.remove();
    return;
  }
  if (!div.dataset.fold) div.dataset.fold = "collapsed"; // 默认收起
  const collapsed = div.dataset.fold === "collapsed";
  if (collapsed) {
    bubble.style.maxHeight = Math.round(lh * FOLD_SHOW_LINES + pad) + "px";
    bubble.classList.add("fold-collapsed");
    bindFoldInnerScroll(bubble);
    updateFoldScrollState(bubble);
  } else {
    bubble.classList.remove("fold-collapsed", "fold-scrolled");
    bubble.style.maxHeight = "";
  }
  if (!btn) {
    btn = document.createElement("button");
    btn.type = "button";
    btn.className = "msg-fold-btn";
    btn.innerHTML = '<span class="fold-label"></span><span class="fold-ico">▾</span>';
    btn.addEventListener("mousedown", (e) => { e.preventDefault(); }); // 不抢走已有的文字选择
    btn.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      toggleMsgFold(div);
    });
    bubble.insertAdjacentElement("afterend", btn);
  }
  btn.setAttribute("aria-expanded", collapsed ? "false" : "true");
  btn.title = collapsed ? "展开这条消息的全部内容（收起时也可在消息内滚动滚轮查看全文）" : "收起这条消息，只显示开头";
  btn.querySelector(".fold-label").textContent = collapsed ? "展开" : "收起";
}

function toggleMsgFold(div) {
  const log = document.getElementById("chatLog");
  const collapsing = div.dataset.fold !== "collapsed";
  const beforeTop = div.getBoundingClientRect().top;
  div.dataset.fold = collapsing ? "collapsed" : "expanded";
  updateMsgFold(div);
  const fb = div.querySelector(":scope > .bubble");
  if (fb) { fb.scrollTop = 0; updateFoldScrollState(fb); }
  if (collapsing && log) {
    // 收起后让这条消息的开头仍留在视野里，避免滚动位置乱跳
    const afterTop = div.getBoundingClientRect().top;
    const logTop = log.getBoundingClientRect().top;
    if (afterTop < logTop || beforeTop < logTop) {
      log.scrollTop += afterTop - logTop - 8;
    }
  }
}

// 收起状态下内部滚动：记录是否已离开顶部，用来控制底部渐隐
function updateFoldScrollState(bubble) {
  if (!bubble.classList.contains("fold-collapsed")) { bubble.classList.remove("fold-scrolled"); return; }
  bubble.classList.toggle("fold-scrolled", bubble.scrollTop > 2);
}

function bindFoldInnerScroll(bubble) {
  if (bubble.dataset.foldScrollBound) return;
  bubble.dataset.foldScrollBound = "1";
  bubble.addEventListener("scroll", () => updateFoldScrollState(bubble), { passive: true });
  // 到达顶部/底部后继续滚动时交给外层对话列表（原生滚动链在 Edge/Chrome 中默认生效，这里兜底）
  bubble.addEventListener("wheel", (e) => {
    if (!bubble.classList.contains("fold-collapsed")) return;
    if (e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
    const log = document.getElementById("chatLog");
    if (!log) return;
    let dy = e.deltaY;
    if (e.deltaMode === 1) dy *= 16; else if (e.deltaMode === 2) dy *= bubble.clientHeight;
    const atTop = bubble.scrollTop <= 0;
    const atBottom = bubble.scrollTop + bubble.clientHeight >= bubble.scrollHeight - 1;
    if ((dy < 0 && atTop) || (dy > 0 && atBottom)) {
      const before = log.scrollTop;
      log.scrollTop += dy;
      if (log.scrollTop !== before) e.preventDefault();
    }
  }, { passive: false });
}

function refreshAllMsgFolds() {
  const log = document.getElementById("chatLog");
  if (!log) return;
  log.querySelectorAll(":scope > .msg").forEach((d) => updateMsgFold(d));
}

function scheduleMsgFoldRefresh() {
  if (foldRORaf) return;
  foldRORaf = setTimeout(() => { foldRORaf = 0; refreshAllMsgFolds(); }, 30);
}

function initMsgFoldObserver() {
  const log = document.getElementById("chatLog");
  if (!log || foldRO || typeof ResizeObserver === "undefined") return;
  let lastW = log.clientWidth;
  foldRO = new ResizeObserver(() => {
    const w = log.clientWidth;
    if (w !== lastW) { lastW = w; scheduleMsgFoldRefresh(); }
  });
  foldRO.observe(log);
  window.addEventListener("resize", scheduleMsgFoldRefresh);
}

async function sendPrompt() {
  if (voiceRecording && voiceRec) { try { voiceRec.stop(); } catch (e) {} }
  if (sending) return;
  const ta = document.getElementById("promptInput");
  const text = ta.value.trim();
  if (!text) return;
  ta.value = "";
  appendMessage("user", text);
  sending = true;
  document.getElementById("sendBtn").disabled = true;
  document.getElementById("chatStatus").textContent = "AI 思考并处理中...";
  const loading = appendMessage("bot", "正在请求模型，请稍候...");

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt: text }),
    });
    const data = await res.json();
    loading.remove();
    if (!res.ok) {
      appendMessage("err", esc(data.error || "请求失败"));
    } else {
      appendMessage("bot", renderMarkdown(data.reply), {
        tools: data.tool_events,
        usage: data.turn_usage,
      });
      if (data.session_id) {
        currentSessionId = data.session_id;
      }
      if (data.sessions) {
        renderSessionList(data.sessions);
      }
      if (data.total_usage) {
        document.getElementById("totalTokens").textContent = data.total_usage.total_tokens;
      }
      updateSessionUsage(data.session_usage || data.total_usage);
      if (data.modified_files && data.modified_files.length) {
        for (const f of data.modified_files) modifiedSet.add(f);
        await loadTree();
        if (!isDirty) {
          await openFile(data.modified_files[data.modified_files.length - 1], true, true);
        }
      } else if (currentFile && !isDirty) {
        await pollCurrentFile();
      }
    }
  } catch (e) {
    loading.remove();
    appendMessage("err", esc("本地服务连接异常：" + e.message));
  } finally {
    sending = false;
    document.getElementById("sendBtn").disabled = false;
    document.getElementById("chatStatus").textContent = "就绪";
  }
}

let currentSessionId = "";

function renderWelcome() {
  const log = document.getElementById("chatLog");
  log.innerHTML = "";
  appendMessage("bot", "你好！我已经连接到当前文件夹，可以直接让我<strong>读文件、讲代码、改代码或写新文件</strong>。你也可以在中间直接编辑代码并按 <code>Ctrl+S</code> 保存，或选中代码按 <code>Ctrl+L</code> 发到这里。对话会自动保存在当前文件夹的 <code>sessions</code> 目录里。");
}

function renderSessionMessages(uiMessages, totalUsage) {
  const log = document.getElementById("chatLog");
  log.innerHTML = "";
  if (!uiMessages || !uiMessages.length) {
    renderWelcome();
  } else {
    for (const m of uiMessages) {
      if (m.role === "user") {
        appendMessage("user", m.text || "");
      } else {
        appendMessage("bot", renderMarkdown(m.text || ""), {
          tools: m.tools || [],
          usage: m.usage || null,
        });
      }
    }
  }
  document.getElementById("totalTokens").textContent = (totalUsage && totalUsage.total_tokens) ? totalUsage.total_tokens : 0;
  updateSessionUsage(totalUsage);
}

async function deleteSession(id, title) {
  if (!confirm(`确定删除历史对话「${title || id}」吗？此操作不可撤销。`)) return;
  const res = await fetch("/api/session/delete", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id }),
  });
  const data = await res.json();
  if (!res.ok) {
    alert("删除对话失败：" + (data.error || "未知错误"));
    return;
  }
  renderSessionList(data.sessions || []);
  if (data.was_current) {
    currentSessionId = data.current_id || "";
    renderSessionMessages([], { prompt_tokens: 0, completion_tokens: 0, total_tokens: 0 });
  }
}

async function renameSession(id, currentTitle) {
  const input = prompt("输入新的对话标题：", currentTitle || "");
  if (input === null) return;
  const title = input.trim();
  if (!title || title === currentTitle) return;
  const res = await fetch("/api/session/rename", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id, title }),
  });
  const data = await res.json();
  if (!res.ok) {
    alert("重命名对话失败：" + (data.error || "未知错误"));
    return;
  }
  const r2 = await fetch("/api/sessions");
  const d2 = await r2.json();
  renderSessionList(d2.sessions || []);
}

function renderSessionList(sessions) {
  const list = document.getElementById("sessionList");
  if (!workspaceOpen) {
    document.getElementById("sessionCount").textContent = "";
    list.innerHTML = '<div style="padding:12px 8px;font-size:12px;color:#656d76;text-align:center;">请先选择工作文件夹</div>';
    return;
  }
  document.getElementById("sessionCount").textContent = (sessions ? sessions.length : 0) + " 条";
  list.innerHTML = "";
  if (!sessions || !sessions.length) {
    list.innerHTML = `<div style="padding:10px 8px;font-size:12px;color:#656d76;">暂无已保存会话，发送第一条消息后会自动保存到 sessions 文件夹。</div>`;
    return;
  }
  for (const s of sessions) {
    const div = document.createElement("div");
    div.className = "session-item" + (s.id === currentSessionId ? " active" : "");
    const timeStr = (s.updated_at || s.created_at || "").slice(5, 16);
    div.innerHTML = `<div class="session-title" title="${esc(s.title)}">${esc(s.title)}</div><div class="session-meta">${esc(timeStr)} · ${s.turns || 0} 轮</div>`;
    const acts = document.createElement("div");
    acts.className = "session-actions";
    const renBtn = document.createElement("button");
    renBtn.type = "button";
    renBtn.textContent = "✎";
    renBtn.title = "重命名对话";
    renBtn.onclick = (ev) => { ev.stopPropagation(); renameSession(s.id, s.title || ""); };
    const delBtn = document.createElement("button");
    delBtn.type = "button";
    delBtn.className = "del";
    delBtn.textContent = "🗑";
    delBtn.title = "删除对话";
    delBtn.onclick = (ev) => { ev.stopPropagation(); deleteSession(s.id, s.title || ""); };
    acts.appendChild(renBtn);
    acts.appendChild(delBtn);
    div.appendChild(acts);
    div.onclick = () => loadSessionById(s.id);
    list.appendChild(div);
  }
}

async function loadCurrentSession() {
  const res = await fetch("/api/session/current");
  const data = await res.json();
  if ("root" in data) workspaceOpen = !!data.root;
  currentSessionId = data.id || "";
  renderSessionMessages(data.ui_messages || [], data.session_usage || data.total_usage || {});
  renderSessionList(data.sessions || []);
}

async function loadSessionById(id) {
  if (sending) return;
  const res = await fetch("/api/sessions/load", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ id }),
  });
  const data = await res.json();
  if (!res.ok) {
    appendMessage("err", esc(data.error || "加载历史会话失败"));
    return;
  }
  currentSessionId = data.id || id;
  renderSessionMessages(data.ui_messages || [], data.total_usage || {});
  renderSessionList(data.sessions || []);
}

async function resetChat() {
  const res = await fetch("/api/reset", { method: "POST" });
  const data = await res.json();
  currentSessionId = "";
  modifiedSet.clear();
  document.getElementById("totalTokens").textContent = "0";
  updateSessionUsage(null);
  document.getElementById("chatLog").innerHTML = "";
  appendMessage("bot", "已保存上一轮对话并开启新会话，可随时在左下角「历史会话」中切换回看。");
  renderSessionList(data.sessions || []);
  loadTree();
}

function getFileLang(path) {
  const m = String(path || "").toLowerCase().match(/\.([a-z0-9]+)$/);
  const map = { py: "python", r: "r", js: "javascript", ts: "typescript", md: "markdown", json: "json", csv: "csv", html: "html", css: "css", sh: "bash", sql: "sql", yml: "yaml", yaml: "yaml", toml: "toml" };
  return (m && map[m[1]]) ? map[m[1]] : "";
}

function getEditorSelection() {
  if (!currentFile || !editorShell.classList.contains("active")) return null;
  const start = editorArea.selectionStart;
  const end = editorArea.selectionEnd;
  if (typeof start !== "number" || typeof end !== "number" || end <= start) return null;
  const selected = editorArea.value.slice(start, end);
  if (!selected.trim()) return null;
  const startLine = editorArea.value.slice(0, start).split("\n").length;
  const endLine = editorArea.value.slice(0, end).split("\n").length;
  return { text: selected, startLine, endLine };
}

const selFloatBtn = document.getElementById("selFloatBtn");
let lastSelMouse = null;
let lastActiveSel = null;

function hideFloatAskBtn() {
  if (selFloatBtn) selFloatBtn.classList.remove("show");
}

function getDocxSelection() {
  if (!currentFile) return null;
  const ds = document.getElementById("docxShell");
  if (!ds || !ds.classList.contains("active")) return null;
  const ae = document.activeElement;
  if (ae && ae.tagName === "TEXTAREA" && ds.contains(ae)) {
    const s = ae.selectionStart;
    const e = ae.selectionEnd;
    if (s !== e) {
      const txt = ae.value.slice(s, e).trim();
      if (txt) {
        let ctx = "";
        const blk = ae.closest(".docx-block");
        if (blk) {
          if (blk.classList.contains("docx-table")) {
            const tn = blk.dataset.tNum || "";
            ctx = tn ? `表格 ${tn}` : "表格";
          } else if (blk.dataset.pNum) {
            ctx = `第 ${blk.dataset.pNum} 段`;
          }
        }
        return {
          kind: "docx",
          text: txt,
          ctx,
          label: ctx || "Word",
          rect: ae.getBoundingClientRect(),
          containerRect: ds.getBoundingClientRect(),
        };
      }
    }
  }
  const wsel = window.getSelection();
  if (wsel && !wsel.isCollapsed && wsel.rangeCount > 0) {
    const aNode = wsel.anchorNode;
    const fNode = wsel.focusNode;
    if (aNode && fNode && ds.contains(aNode) && ds.contains(fNode)) {
      const txt = wsel.toString().trim();
      if (txt) {
        const rng = wsel.getRangeAt(0);
        return {
          kind: "docx",
          text: txt,
          ctx: "",
          label: "Word",
          rect: rng.getBoundingClientRect(),
          containerRect: ds.getBoundingClientRect(),
        };
      }
    }
  }
  return null;
}

function getPdfSelection() {
  if (!currentFile) return null;
  const ps = document.getElementById("pdfShell");
  if (!ps || !ps.classList.contains("active")) return null;
  const wsel = window.getSelection();
  if (!wsel || wsel.isCollapsed || wsel.rangeCount === 0) return null;
  const aNode = wsel.anchorNode;
  const fNode = wsel.focusNode;
  if (!aNode || !fNode || !ps.contains(aNode) || !ps.contains(fNode)) return null;
  const aEl = aNode.nodeType === 1 ? aNode : aNode.parentElement;
  const fEl = fNode.nodeType === 1 ? fNode : fNode.parentElement;
  if (!aEl || !fEl || !aEl.closest(".pdf-text-layer") || !fEl.closest(".pdf-text-layer")) return null;
  const txt = wsel.toString()
    .replace(/\r\n/g, "\n")
    .replace(/[ \t]+\n/g, "\n")
    .replace(/\n{3,}/g, "\n\n")
    .trim();
  if (!txt) return null;
  const pWrap1 = aEl.closest(".pdf-page-wrap");
  const pWrap2 = fEl.closest(".pdf-page-wrap");
  const p1 = pWrap1 ? parseInt(pWrap1.dataset.page || "1", 10) : 1;
  const p2 = pWrap2 ? parseInt(pWrap2.dataset.page || String(p1), 10) : p1;
  const minP = Math.min(p1, p2);
  const maxP = Math.max(p1, p2);
  const pageInfo = minP === maxP ? `第 ${minP} 页` : `第 ${minP}-${maxP} 页`;
  const label = minP === maxP ? `P${minP}` : `P${minP}-${maxP}`;
  const rng = wsel.getRangeAt(0);
  return {
    kind: "pdf",
    text: txt,
    pageInfo,
    label,
    rect: rng.getBoundingClientRect(),
    containerRect: ps.getBoundingClientRect(),
  };
}

function getActiveSelection() {
  const codeSel = getEditorSelection();
  if (codeSel) {
    const range = codeSel.startLine === codeSel.endLine ? `L${codeSel.startLine}` : `L${codeSel.startLine}-${codeSel.endLine}`;
    return {
      kind: "code",
      text: codeSel.text,
      startLine: codeSel.startLine,
      endLine: codeSel.endLine,
      label: range,
      rect: editorArea ? editorArea.getBoundingClientRect() : null,
      containerRect: editorArea ? editorArea.getBoundingClientRect() : null,
    };
  }
  const docxSel = getDocxSelection();
  if (docxSel) return docxSel;
  const pdfSel = getPdfSelection();
  if (pdfSel) return pdfSel;
  return null;
}

function positionFloatAskBtn(sel) {
  if (!selFloatBtn || !sel) return;
  const tag = sel.label ? ` (${sel.label})` : "";
  selFloatBtn.textContent = `✦ 发送到对话框${tag} · Ctrl+L`;
  selFloatBtn.classList.add("show");
  const bw = selFloatBtn.offsetWidth || 180;
  const bh = selFloatBtn.offsetHeight || 30;
  const vw = window.innerWidth || 1200;
  const vh = window.innerHeight || 800;
  const cRect = sel.containerRect || { left: 8, top: 8, right: vw - 8, bottom: vh - 8 };
  const aRect = sel.rect && (sel.rect.width > 0 || sel.rect.height > 0) ? sel.rect : null;

  let x, y;
  if (sel.kind === "pdf" && aRect) {
    x = lastSelMouse ? lastSelMouse.x + 8 : (aRect.right - bw * 0.5);
    y = aRect.top - bh - 10;
    if (y < Math.max(8, cRect.top + 6)) y = aRect.bottom + 10;
  } else if (lastSelMouse) {
    x = lastSelMouse.x + 10;
    y = lastSelMouse.y - bh - 10;
    if (y < Math.max(8, cRect.top + 6)) y = lastSelMouse.y + 14;
  } else if (aRect) {
    x = aRect.left + Math.min(220, aRect.width / 2);
    y = aRect.top - bh - 10;
    if (y < Math.max(8, cRect.top + 6)) y = aRect.bottom + 10;
  } else {
    x = cRect.left + Math.min(220, cRect.width / 2);
    y = cRect.top + 16;
  }

  const minX = Math.max(8, cRect.left + 8);
  const maxX = Math.min(vw - bw - 8, cRect.right - bw - 8);
  const minY = Math.max(8, cRect.top + 6);
  const maxY = Math.min(vh - bh - 8, cRect.bottom - bh - 8);
  x = Math.max(minX, Math.min(x, Math.max(minX, maxX)));
  y = Math.max(minY, Math.min(y, Math.max(minY, maxY)));
  selFloatBtn.style.left = Math.round(x) + "px";
  selFloatBtn.style.top = Math.round(y) + "px";
}

function updateAskAiButton(ev) {
  if (ev && typeof ev.clientX === "number" && typeof ev.clientY === "number" && (ev.clientX || ev.clientY)) {
    lastSelMouse = { x: ev.clientX, y: ev.clientY };
  }
  const sel = getActiveSelection();
  if (sel) {
    lastActiveSel = sel;
    askAiBtn.disabled = false;
    askAiBtn.textContent = `发送到 AI (${sel.label})`;
    positionFloatAskBtn(sel);
  } else {
    lastActiveSel = null;
    askAiBtn.disabled = true;
    askAiBtn.textContent = "发送到 AI (Ctrl+L)";
    hideFloatAskBtn();
  }
}

function formatQuoteBlock(txt) {
  return String(txt || "")
    .split(/\r?\n/)
    .map((line) => "> " + line)
    .join("\n");
}

function sendSelectionToChat() {
  const sel = getActiveSelection() || lastActiveSel;
  if (!sel) return;
  let ref = "";
  if (sel.kind === "code") {
    const lineInfo = sel.startLine === sel.endLine
      ? `第 ${sel.startLine} 行`
      : `第 ${sel.startLine} 到 ${sel.endLine} 行`;
    ref = `请看 ${currentFile} ${lineInfo}：`;
  } else if (sel.kind === "docx") {
    const ctxPart = sel.ctx ? `（${sel.ctx}）` : "";
    ref = `关于 \`${currentFile}\`${ctxPart} 中选中的内容：\n${formatQuoteBlock(sel.text)}\n`;
  } else if (sel.kind === "pdf") {
    ref = `关于 \`${currentFile}\` ${sel.pageInfo}选中的内容：\n${formatQuoteBlock(sel.text)}\n`;
  } else {
    return;
  }
  const ta = document.getElementById("promptInput");
  const existing = ta.value;
  ta.value = existing ? (existing.replace(/\s*$/, "") + "\n" + ref) : ref;
  ta.focus();
  ta.selectionStart = ta.selectionEnd = ta.value.length;
  ta.scrollTop = ta.scrollHeight;
  lastActiveSel = null;
  hideFloatAskBtn();
}

["select", "mouseup", "keyup", "click"].forEach((ev) => {
  editorArea.addEventListener(ev, updateAskAiButton);
});

editorArea.addEventListener("input", () => {
  updateLineNumbers();
  if (canEditCurrent) {
    setDirty(editorArea.value !== savedContent);
  }
  updateAskAiButton();
});

editorArea.addEventListener("scroll", () => {
  editorGutter.scrollTop = editorArea.scrollTop;
  hideFloatAskBtn();
});
document.addEventListener("mousedown", (e) => {
  const t = e.target;
  if (t === selFloatBtn || t === askAiBtn || (selFloatBtn && selFloatBtn.contains(t))) return;
  const ds = document.getElementById("docxShell");
  const ps = document.getElementById("pdfShell");
  const insideEditor = t === editorArea;
  const insideDocx = ds && ds.contains(t);
  const insidePdf = ps && ps.contains(t);
  if (!insideEditor && !insideDocx && !insidePdf) {
    hideFloatAskBtn();
  }
});

let _selChangeTimer = null;
document.addEventListener("selectionchange", () => {
  const ds = document.getElementById("docxShell");
  const ps = document.getElementById("pdfShell");
  const activeDocx = ds && ds.classList.contains("active");
  const activePdf = ps && ps.classList.contains("active");
  if (!activeDocx && !activePdf) return;
  if (_selChangeTimer) clearTimeout(_selChangeTimer);
  _selChangeTimer = setTimeout(() => {
    _selChangeTimer = null;
    updateAskAiButton();
  }, 60);
});

["mouseup", "keyup"].forEach((ev) => {
  const ds = document.getElementById("docxShell");
  const ps = document.getElementById("pdfShell");
  if (ds) ds.addEventListener(ev, (e) => setTimeout(() => updateAskAiButton(e), 0));
  if (ps) ps.addEventListener(ev, (e) => setTimeout(() => updateAskAiButton(e), 0));
});

editorArea.addEventListener("keydown", (e) => {
  if (e.key === "Tab") {
    e.preventDefault();
    const start = editorArea.selectionStart;
    const end = editorArea.selectionEnd;
    editorArea.value = editorArea.value.slice(0, start) + "    " + editorArea.value.slice(end);
    editorArea.selectionStart = editorArea.selectionEnd = start + 4;
    updateLineNumbers();
    if (canEditCurrent) setDirty(editorArea.value !== savedContent);
  }
});

window.addEventListener("keydown", (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
    const dt = findTab(currentFile);
    if (dt && dt.kind === "docx") {
      e.preventDefault();
      saveDocxTab();
      return;
    }
    if (currentFile && canEditCurrent) {
      e.preventDefault();
      saveCurrentFile();
    }
  }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "l") {
    if (getActiveSelection()) {
      e.preventDefault();
      sendSelectionToChat();
    }
  }
});

window.addEventListener("beforeunload", (e) => {
  if (isDirty || openTabs.some((t) => t.dirty)) {
    e.preventDefault();
    e.returnValue = "";
  }
});

document.getElementById("promptInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !e.shiftKey && !e.isComposing && e.keyCode !== 229) {
    e.preventDefault();
    sendPrompt();
  }
});
document.getElementById("promptInput").addEventListener("focus", () => {
  clearShiftHoldTimer();
});

const DEFAULT_CONTACT = __DEFAULT_CONTACT__;
function initContact() {
  const saved = localStorage.getItem("kimi_web_contact");
  const text = (saved && saved.trim()) ? saved.trim() : DEFAULT_CONTACT;
  document.getElementById("contactText").textContent = text;
}
function editContact() {
  const cur = document.getElementById("contactText").textContent || DEFAULT_CONTACT;
  const next = window.prompt("编辑左上角联系方式（例如：your_email@example.com）：", cur);
  if (next === null) return;
  const cleaned = next.trim();
  if (cleaned) {
    localStorage.setItem("kimi_web_contact", cleaned);
    document.getElementById("contactText").textContent = cleaned;
  } else {
    localStorage.removeItem("kimi_web_contact");
    document.getElementById("contactText").textContent = DEFAULT_CONTACT;
  }
}
let voiceRec = null;
let voiceRecording = false;
let voiceBaseText = "";
let voiceFinalText = "";

function setComposerHint(msg) {
  const el = document.getElementById("composerHint");
  if (el) el.textContent = msg;
}

let shiftPushActive = false;
let shiftHoldTimer = null;
const SHIFT_HOLD_MS = 320;
let voiceStopPending = false;
let voicePushMode = false;

function updateVoiceBtn(recording) {
  const btn = document.getElementById("voiceBtn");
  if (!btn) return;
  btn.classList.toggle("recording", recording);
  btn.textContent = recording ? (voicePushMode ? "🎙 松开结束" : "⏹ 停止录音") : "🎙 语音输入";
}

function stopVoiceInput() {
  if (voiceRec) {
    if (voiceRecording) {
      try { voiceRec.stop(); } catch (_) {}
    } else {
      voiceStopPending = true;
    }
  }
}

function startVoiceInput(pushMode = false) {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (!SR) {
    setComposerHint("当前浏览器不支持网页语音识别，建议用 Edge 打开或直接按 Win+H 语音输入");
    return;
  }
  if (voiceRecording && voiceRec) return;

  const ta = document.getElementById("promptInput");
  voiceBaseText = ta.value;
  if (voiceBaseText && !/[\s\n]$/.test(voiceBaseText)) voiceBaseText += " ";
  voiceFinalText = "";
  voicePushMode = !!pushMode;
  voiceStopPending = false;

  const rec = new SR();
  rec.lang = "zh-CN";
  rec.continuous = true;
  rec.interimResults = true;
  voiceRec = rec;

  rec.onstart = () => {
    voiceRecording = true;
    updateVoiceBtn(true);
    if (voiceStopPending) {
      voiceStopPending = false;
      try { rec.stop(); } catch (_) {}
      return;
    }
    setComposerHint(voicePushMode ? "正在按住 Shift 录音… 松开 Shift 结束，按 Enter 可直接发送" : "正在听写… 说完再点「停止录音」或直接发送");
    if (!voicePushMode) ta.focus();
  };

  rec.onresult = (event) => {
    let interim = "";
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const piece = event.results[i][0].transcript;
      if (event.results[i].isFinal) {
        voiceFinalText += piece;
      } else {
        interim += piece;
      }
    }
    ta.value = voiceBaseText + voiceFinalText + interim;
    ta.scrollTop = ta.scrollHeight;
  };

  rec.onerror = (event) => {
    voiceRecording = false;
    shiftPushActive = false;
    voicePushMode = false;
    voiceStopPending = false;
    updateVoiceBtn(false);
    const errMap = {
      "not-allowed": "未获得麦克风权限，请在浏览器地址栏允许麦克风访问",
      "no-speech": "没有检测到声音，可以重新长按 Shift 或点击语音输入",
      "network": "语音识别服务连接失败（国内推荐用 Edge 浏览器，或直接按 Win+H 系统听写）",
      "audio-capture": "未检测到可用麦克风设备",
    };
    setComposerHint(errMap[event.error] || ("语音识别出错：" + event.error + "（也可按 Win+H）"));
  };

  rec.onend = () => {
    const wasPush = voicePushMode;
    voiceRecording = false;
    voicePushMode = false;
    voiceStopPending = false;
    updateVoiceBtn(false);
    if (voiceFinalText) {
      ta.value = voiceBaseText + voiceFinalText;
    }
    if (wasPush) ta.focus();
    setComposerHint("Enter 发送 · Shift+Enter 换行 · 长按 Shift 说话（松开结束）");
  };

  try {
    rec.start();
  } catch (e) {
    voiceRecording = false;
    shiftPushActive = false;
    voicePushMode = false;
    updateVoiceBtn(false);
    setComposerHint("启动语音输入失败：" + e.message);
  }
}

function toggleVoiceInput() {
  if (voiceRecording && voiceRec) {
    stopVoiceInput();
  } else {
    startVoiceInput(false);
  }
}

function isEditableElement(el) {
  if (!el) return false;
  const tag = (el.tagName || "").toUpperCase();
  if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return true;
  return !!el.isContentEditable;
}

function clearShiftHoldTimer() {
  if (shiftHoldTimer) {
    clearTimeout(shiftHoldTimer);
    shiftHoldTimer = null;
  }
}

window.addEventListener("keydown", (e) => {
  if (e.code === "Escape" && isEditableElement(document.activeElement)) {
    document.activeElement.blur();
    return;
  }
  if (e.isComposing || e.keyCode === 229) {
    clearShiftHoldTimer();
    return;
  }
  if (e.key !== "Shift") {
    // Shift 与其它键组合（Shift+Enter、Shift+字母、输入符号等）不触发语音；
    // 如果正在语音录音时用户开始手动打字，立即停止录音以免覆盖打字内容
    clearShiftHoldTimer();
    if (shiftPushActive && isEditableElement(document.activeElement)) {
      shiftPushActive = false;
      stopVoiceInput();
    }
    return;
  }
  if (e.repeat || shiftPushActive || shiftHoldTimer) return;
  if (e.ctrlKey || e.altKey || e.metaKey) return;
  shiftHoldTimer = setTimeout(() => {
    shiftHoldTimer = null;
    if (shiftPushActive) return;
    if (voiceRecording && voiceRec) return;
    shiftPushActive = true;
    startVoiceInput(true);
  }, Math.max(450, SHIFT_HOLD_MS));
});

window.addEventListener("keyup", (e) => {
  if (e.key !== "Shift") return;
  clearShiftHoldTimer();
  if (shiftPushActive) {
    shiftPushActive = false;
    stopVoiceInput();
  }
});

window.addEventListener("blur", () => {
  clearShiftHoldTimer();
  if (shiftPushActive) {
    shiftPushActive = false;
    stopVoiceInput();
  }
});

function initPaneResizers() {
  const ws = document.querySelector(".workspace");
  const left = document.getElementById("paneLeft");
  const right = document.getElementById("paneRight");
  const rLeft = document.getElementById("resizerLeft");
  const rRight = document.getElementById("resizerRight");
  if (!ws || !left || !right || !rLeft || !rRight) return;

  const MIN_LEFT = 150, MIN_MID = 220, MIN_RIGHT = 260;
  const DEF_LEFT = 248, DEF_RIGHT = 420;

  function applyWidths(lw, rw) {
    const total = ws.clientWidth || window.innerWidth;
    const maxLeft = Math.max(MIN_LEFT, total - MIN_MID - rw - 10);
    const clw = Math.max(MIN_LEFT, Math.min(lw, maxLeft));
    const maxRight = Math.max(MIN_RIGHT, total - MIN_MID - clw - 10);
    const crw = Math.max(MIN_RIGHT, Math.min(rw, maxRight));
    left.style.flex = `0 0 ${Math.round(clw)}px`;
    right.style.flex = `0 0 ${Math.round(crw)}px`;
  }

  function saveWidths() {
    try {
      const lwNow = ws.classList.contains("left-collapsed") ? paneIntendedLeftWidth() : left.getBoundingClientRect().width;
      localStorage.setItem("kimi_web_pane_widths", JSON.stringify({
        left: Math.round(lwNow),
        right: Math.round(right.getBoundingClientRect().width),
      }));
    } catch (e) {}
  }

  try {
    const saved = JSON.parse(localStorage.getItem("kimi_web_pane_widths") || "null");
    if (saved && saved.left && saved.right) {
      applyWidths(Number(saved.left), Number(saved.right));
    }
  } catch (e) {}

  function attach(handle, side) {
    handle.addEventListener("mousedown", (e) => {
      e.preventDefault();
      const startX = e.clientX;
      const startL = ws.classList.contains("left-collapsed") ? paneIntendedLeftWidth() : left.getBoundingClientRect().width;
      const startR = right.getBoundingClientRect().width;
      handle.classList.add("dragging");
      document.body.classList.add("is-resizing");

      function onMove(ev) {
        const dx = ev.clientX - startX;
        if (side === "left") {
          applyWidths(startL + dx, startR);
        } else {
          applyWidths(startL, startR - dx);
        }
      }
      function onUp() {
        handle.classList.remove("dragging");
        document.body.classList.remove("is-resizing");
        window.removeEventListener("mousemove", onMove);
        window.removeEventListener("mouseup", onUp);
        saveWidths();
      }
      window.addEventListener("mousemove", onMove);
      window.addEventListener("mouseup", onUp);
    });
    handle.addEventListener("dblclick", () => {
      if (side === "left") applyWidths(DEF_LEFT, right.getBoundingClientRect().width);
      else applyWidths(left.getBoundingClientRect().width, DEF_RIGHT);
      saveWidths();
    });
  }

  attach(rLeft, "left");
  attach(rRight, "right");
  window.addEventListener("resize", () => {
    const lwNow = ws.classList.contains("left-collapsed") ? paneIntendedLeftWidth() : left.getBoundingClientRect().width;
    applyWidths(lwNow, right.getBoundingClientRect().width);
  });
}

function paneIntendedLeftWidth() {
  const left = document.getElementById("paneLeft");
  const m = /([\d.]+)px/.exec((left && left.style.flex) || "");
  if (m) return Number(m[1]);
  const w = left ? left.getBoundingClientRect().width : 0;
  return w > 0 ? w : 248;
}

/* ===== Pane font sizes + left column collapse ===== */
const PANE_FONT = {
  left: { key: "aiws_left_font_px", def: 13, cssVar: "--lfs", pane: "paneLeft", label: "leftFontVal" },
  right: { key: "aiws_right_font_px", def: 14, cssVar: "--rfs", pane: "paneRight", label: "rightFontVal" },
};
const PANE_FONT_MIN = 11, PANE_FONT_MAX = 22;

function applyPaneFont(side, px) {
  const cfg = PANE_FONT[side];
  if (!cfg) return;
  px = Math.max(PANE_FONT_MIN, Math.min(PANE_FONT_MAX, Math.round(Number(px) || cfg.def)));
  const pane = document.getElementById(cfg.pane);
  if (pane) pane.style.setProperty(cfg.cssVar, px + "px");
  const lab = document.getElementById(cfg.label);
  if (lab) lab.textContent = String(px);
  cfg.current = px;
  if (side === "right" && typeof scheduleMsgFoldRefresh === "function") scheduleMsgFoldRefresh();
}

function changePaneFont(side, delta) {
  const cfg = PANE_FONT[side];
  if (!cfg) return;
  const next = (cfg.current || cfg.def) + delta;
  applyPaneFont(side, next);
  try { localStorage.setItem(cfg.key, String(cfg.current)); } catch (e) {}
}

function resetPaneFont(side) {
  const cfg = PANE_FONT[side];
  if (!cfg) return;
  applyPaneFont(side, cfg.def);
  try { localStorage.removeItem(cfg.key); } catch (e) {}
}

function setLeftCollapsed(collapsed) {
  const ws = document.querySelector(".workspace");
  if (!ws) return;
  ws.classList.toggle("left-collapsed", !!collapsed);
  try { localStorage.setItem("aiws_left_collapsed", collapsed ? "1" : "0"); } catch (e) {}
}

function toggleLeftSection(name) {
  const pane = document.getElementById("paneLeft");
  if (!pane) return;
  const cls = name === "sessions" ? "sessions-collapsed" : "files-collapsed";
  const on = pane.classList.toggle(cls);
  try { localStorage.setItem("aiws_left_" + name + "_collapsed", on ? "1" : "0"); } catch (e) {}
}

function initPaneLayoutPrefs() {
  for (const side of ["left", "right"]) {
    const cfg = PANE_FONT[side];
    let v = cfg.def;
    try { const s = localStorage.getItem(cfg.key); if (s) v = Number(s) || cfg.def; } catch (e) {}
    applyPaneFont(side, v);
  }
  const pane = document.getElementById("paneLeft");
  try {
    if (pane && localStorage.getItem("aiws_left_files_collapsed") === "1") pane.classList.add("files-collapsed");
    if (pane && localStorage.getItem("aiws_left_sessions_collapsed") === "1") pane.classList.add("sessions-collapsed");
    if (localStorage.getItem("aiws_left_collapsed") === "1") {
      const ws = document.querySelector(".workspace");
      if (ws) ws.classList.add("left-collapsed");
    }
  } catch (e) {}
}
initPaneLayoutPrefs();

initPaneResizers();

/* ===== 上下分区拖动调节高度 ===== */
// 左栏：文件目录 / 历史会话；中栏：图表 / 数据表（表格与作图视图）、编辑区 / 运行输出；右栏：对话记录 / 输入区。
// 高度记在 localStorage，刷新后恢复；双击分隔条恢复默认。
const VSPLIT_KEYS = {
  left: "aiws_vsplit_left_sessions_h",
  data: "aiws_vsplit_data_table_h",
  run: "aiws_vsplit_run_dock_h",
  right: "aiws_vsplit_right_composer_h",
};

function vsplitLoad(key) {
  try { const v = parseFloat(localStorage.getItem(key)); return isFinite(v) && v > 0 ? v : null; } catch (e) { return null; }
}
function vsplitSave(key, v) {
  try { if (v == null) localStorage.removeItem(key); else localStorage.setItem(key, String(Math.round(v))); } catch (e) {}
}
function vsplitVisible(el) {
  return !!el && el.getClientRects().length > 0 && getComputedStyle(el).display !== "none";
}
function vsplitClamp(v, lo, hi) { return Math.max(lo, Math.min(v, Math.max(lo, hi))); }

const VSplits = {};

// ---- 左栏：文件目录（或搜索结果） / 历史会话 ----
VSplits.left = {
  key: VSPLIT_KEYS.left,
  pane: () => document.getElementById("paneLeft"),
  sessions: () => document.querySelector("#paneLeft .sessions-section"),
  tops: () => [document.getElementById("fileTree"), document.getElementById("wsSearchResults")],
  available() {
    const p = this.pane();
    if (!p || !vsplitVisible(p)) return false;
    if (p.classList.contains("files-collapsed") || p.classList.contains("sessions-collapsed")) return false;
    return true;
  },
  bounds() {
    const p = this.pane();
    const total = p.clientHeight;
    let used = 0;
    for (const ch of p.children) {
      if (ch.classList.contains("sessions-section") || ch.classList.contains("vsplit")) continue;
      if (ch.id === "fileTree" || ch.id === "wsSearchResults") continue;
      if (vsplitVisible(ch)) used += ch.getBoundingClientRect().height;
    }
    return { total: total - used - 6, minTop: 80, minBottom: 90 };
  },
  current() { const s = this.sessions(); return s ? s.getBoundingClientRect().height : 0; },
  apply(h) {
    const s = this.sessions();
    if (!s) return;
    if (h == null) {
      s.style.flex = "";
      for (const t of this.tops()) if (t) t.style.flex = "";
      return;
    }
    const b = this.bounds();
    const v = vsplitClamp(h, b.minBottom, b.total - b.minTop);
    s.style.flex = "0 0 " + Math.round(v) + "px";
    for (const t of this.tops()) if (t) t.style.flex = "1 1 0";
  },
};

// ---- 中栏：表格与作图视图里的 图表 / 数据表 ----
VSplits.data = {
  key: VSPLIT_KEYS.data,
  shell: () => document.getElementById("dataShell"),
  table: () => document.getElementById("dataTableWrap"),
  chart: () => document.getElementById("chartBox"),
  available() { return vsplitVisible(this.shell()); },
  bounds() {
    const sh = this.shell();
    let used = 0;
    for (const ch of sh.children) {
      if (ch.id === "chartBox" || ch.id === "dataTableWrap" || ch.classList.contains("vsplit")) continue;
      if (vsplitVisible(ch)) used += ch.getBoundingClientRect().height;
    }
    return { total: sh.clientHeight - used - 6, minTop: 110, minBottom: 70 };
  },
  current() { const t = this.table(); return t ? t.getBoundingClientRect().height : 0; },
  apply(h) {
    const t = this.table(), c = this.chart();
    if (!t || !c) return;
    if (h == null) { t.style.flex = ""; c.style.flex = ""; c.style.minHeight = ""; }
    else {
      const b = this.bounds();
      const v = vsplitClamp(h, b.minBottom, b.total - b.minTop);
      t.style.flex = "0 0 " + Math.round(v) + "px";
      c.style.flex = "1 1 0";
      c.style.minHeight = "0";
    }
    if (this.available() && typeof renderDataChart === "function") { try { renderDataChart(); } catch (e) {} }
  },
};

// ---- 中栏：编辑区 / 运行输出（运行输出是贴在底部的面板） ----
VSplits.run = {
  key: VSPLIT_KEYS.run,
  dock: () => document.getElementById("runOutputDock"),
  wrap: () => document.querySelector("#paneMiddle .code-wrap"),
  available() {
    const d = this.dock();
    return vsplitVisible(d) && !d.classList.contains("collapsed");
  },
  bounds() {
    const w = this.wrap();
    return { total: w ? w.clientHeight : 400, minTop: 80, minBottom: 70 };
  },
  current() { const d = this.dock(); return d ? d.getBoundingClientRect().height : 0; },
  apply(h) {
    const d = this.dock();
    if (!d) return;
    if (h == null) { d.style.height = ""; d.style.maxHeight = ""; return; }
    const b = this.bounds();
    const v = vsplitClamp(h, b.minBottom, b.total - b.minTop);
    d.style.maxHeight = "none";
    d.style.height = Math.round(v) + "px";
  },
};

// ---- 右栏：对话记录 / 输入区 ----
VSplits.right = {
  key: VSPLIT_KEYS.right,
  pane: () => document.getElementById("paneRight"),
  composer: () => document.querySelector("#paneRight .composer"),
  log: () => document.getElementById("chatLog"),
  available() { return vsplitVisible(this.pane()); },
  bounds() {
    const p = this.pane();
    let used = 0;
    for (const ch of p.children) {
      if (ch.id === "chatLog" || ch.classList.contains("composer") || ch.classList.contains("vsplit")) continue;
      if (vsplitVisible(ch)) used += ch.getBoundingClientRect().height;
    }
    return { total: p.clientHeight - used - 6, minTop: 100, minBottom: 110 };
  },
  current() { const c = this.composer(); return c ? c.getBoundingClientRect().height : 0; },
  apply(h) {
    const c = this.composer();
    if (!c) return;
    const ta = c.querySelector("textarea");
    if (h == null) {
      c.style.flex = ""; c.style.height = "";
      if (ta) { ta.style.flex = ""; ta.style.maxHeight = ""; ta.style.minHeight = ""; ta.style.height = ""; }
      return;
    }
    const b = this.bounds();
    const v = vsplitClamp(h, b.minBottom, b.total - b.minTop);
    c.style.flex = "0 0 " + Math.round(v) + "px";
    if (ta) { ta.style.flex = "1 1 auto"; ta.style.minHeight = "40px"; ta.style.maxHeight = "none"; ta.style.height = "auto"; }
  },
};

function vsplitRefresh(name) {
  const s = VSplits[name];
  if (!s || !s.handle) return;
  const ok = s.available();
  s.handle.classList.toggle("hidden", !ok);
  if (ok) s.apply(vsplitLoad(s.key));
}

function vsplitRefreshAll() {
  for (const name of Object.keys(VSplits)) vsplitRefresh(name);
}

function vsplitMakeHandle(name, title) {
  const h = document.createElement("div");
  h.className = "vsplit";
  h.id = "vsplit_" + name;
  h.title = title || "上下拖动调整高度（双击恢复默认）";
  const s = VSplits[name];
  s.handle = h;
  h.addEventListener("mousedown", (e) => {
    if (e.button !== 0) return;
    e.preventDefault();
    const startY = e.clientY;
    const startH = s.current();
    h.classList.add("dragging");
    document.body.classList.add("is-vresizing");
    let latest = startH;
    function onMove(ev) {
      const dy = ev.clientY - startY;
      // 分隔条下方的区域：向上拖变高，向下拖变矮
      latest = startH - dy;
      s.apply(latest);
      latest = s.current();
    }
    function onUp() {
      h.classList.remove("dragging");
      document.body.classList.remove("is-vresizing");
      window.removeEventListener("mousemove", onMove);
      window.removeEventListener("mouseup", onUp);
      vsplitSave(s.key, s.current());
      if (name === "data") s.apply(vsplitLoad(s.key));
    }
    window.addEventListener("mousemove", onMove);
    window.addEventListener("mouseup", onUp);
  });
  h.addEventListener("dblclick", () => {
    vsplitSave(s.key, null);
    s.apply(null);
    if (name === "right") { const ta = s.composer().querySelector("textarea"); if (ta) ta.style.height = ""; }
  });
  return h;
}

function initVerticalSplits() {
  const left = document.getElementById("paneLeft");
  const sessions = document.querySelector("#paneLeft .sessions-section");
  if (left && sessions) left.insertBefore(vsplitMakeHandle("left"), sessions);

  const dataShell = document.getElementById("dataShell");
  const tableWrap = document.getElementById("dataTableWrap");
  if (dataShell && tableWrap) dataShell.insertBefore(vsplitMakeHandle("data"), tableWrap);

  const dock = document.getElementById("runOutputDock");
  if (dock) dock.insertBefore(vsplitMakeHandle("run", "上下拖动调整运行输出的高度（双击恢复默认）"), dock.firstChild);

  const right = document.getElementById("paneRight");
  const composer = document.querySelector("#paneRight .composer");
  if (right && composer) right.insertBefore(vsplitMakeHandle("right"), composer);

  vsplitRefreshAll();

  // 折叠、关闭、切换视图等导致分区显示状态变化时，更新分隔条显示
  if (typeof MutationObserver !== "undefined") {
    const mo = new MutationObserver(() => vsplitRefreshAll());
    const opts = { attributes: true, attributeFilter: ["class"] };
    [left, dock, dataShell, document.querySelector(".workspace")].forEach((el) => { if (el) mo.observe(el, opts); });
  }
  window.addEventListener("resize", () => setTimeout(vsplitRefreshAll, 40));
}

initVerticalSplits();
let cachedModels = [];
let activeModel = "Kimi-K3.1-Pro";

function getCustomModels() {
  try {
    const arr = JSON.parse(localStorage.getItem("kimi_web_custom_models") || "[]");
    return Array.isArray(arr) ? arr : [];
  } catch (e) { return []; }
}

function saveCustomModel(mid) {
  const list = getCustomModels();
  if (!list.includes(mid)) {
    list.push(mid);
    localStorage.setItem("kimi_web_custom_models", JSON.stringify(list));
  }
}

function renderModelSelect(models, current) {
  const sel = document.getElementById("modelSelect");
  if (!sel) return;
  const merged = [];
  for (const m of [...models, ...getCustomModels(), current]) {
    if (m && !merged.includes(m)) merged.push(m);
  }
  cachedModels = merged;
  activeModel = current || merged[0] || "Kimi-K3.1-Pro";
  sel.innerHTML = "";
  for (const m of merged) {
    const opt = document.createElement("option");
    opt.value = m;
    opt.textContent = m;
    if (m === activeModel) opt.selected = true;
    sel.appendChild(opt);
  }
  const customOpt = document.createElement("option");
  customOpt.value = "__custom__";
  customOpt.textContent = "+ 添加自定义模型 ID...";
  sel.appendChild(customOpt);
}

async function setBackendModel(mid) {
  const res = await fetch("/api/model", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ model: mid }),
  });
  const data = await res.json();
  if (data.ok) {
    activeModel = data.current;
    localStorage.setItem("kimi_web_selected_model", activeModel);
    document.getElementById("chatStatus").textContent = "已切换：" + activeModel;
  }
}

async function loadModels(showToast = false) {
  try {
    const res = await fetch("/api/models");
    const data = await res.json();
    const saved = localStorage.getItem("kimi_web_selected_model");
    const target = (saved && saved.trim()) ? saved.trim() : data.current;
    renderModelSelect(data.models || [], target);
    if (target && target !== data.current) {
      await setBackendModel(target);
    }
    if (showToast) {
      document.getElementById("chatStatus").textContent = data.live
        ? `已同步 ${cachedModels.length} 个模型`
        : `使用内置 ${cachedModels.length} 个模型`;
    }
  } catch (e) {}
}

async function onModelChange() {
  const sel = document.getElementById("modelSelect");
  const val = sel.value;
  if (val === "__custom__") {
    const entered = window.prompt("输入模型工厂的 Model ID（例如：DeepSeek-V4.1-Flash）：", "");
    const mid = (entered || "").trim();
    if (!mid) {
      sel.value = activeModel;
      return;
    }
    saveCustomModel(mid);
    renderModelSelect(cachedModels, mid);
    await setBackendModel(mid);
    return;
  }
  await setBackendModel(val);
}

function applyTheme(name) {
  const valid = ["warm", "dark", "academic", "almond"].includes(name) ? name : "warm";
  document.documentElement.setAttribute("data-theme", valid);
  const sel = document.getElementById("themeSelect");
  if (sel) sel.value = valid;
  if (typeof renderDataChart === "function" && dataShell && dataShell.classList.contains("active")) setTimeout(renderDataChart, 20);
}
function initTheme() {
  const saved = localStorage.getItem("kimi_web_theme") || "warm";
  applyTheme(saved);
}
function onThemeChange() {
  const sel = document.getElementById("themeSelect");
  if (!sel) return;
  localStorage.setItem("kimi_web_theme", sel.value);
  applyTheme(sel.value);
}

// ===== 可选的杏花背景：默认关闭，选择记在 localStorage =====
function applyAlmondBg(on) {
  document.documentElement.setAttribute("data-almond-bg", on ? "on" : "off");
  const box = document.getElementById("almondBgToggle");
  if (box) box.checked = !!on;
  const lab = document.getElementById("almondBgLabel");
  if (lab) lab.classList.toggle("on", !!on);
}
function initAlmondBg() {
  let on = false;
  try { on = localStorage.getItem("aiws_almond_bg") === "1"; } catch (e) {}
  applyAlmondBg(on);
}
function onAlmondBgChange() {
  const box = document.getElementById("almondBgToggle");
  const on = !!(box && box.checked);
  try { localStorage.setItem("aiws_almond_bg", on ? "1" : "0"); } catch (e) {}
  applyAlmondBg(on);
}
const CHART_COLORS = ["#c46b3b", "#1b4d7e", "#2d6a4f", "#8a4baf", "#d97706", "#0e7c7b", "#c92a2a", "#4b5563"];
let activeChartPoints = [];

function toggleDataViewMode() {
  const tab = findTab(currentFile);
  if (!tab || !tab.tabular || tab.kind === "excel") return;
  snapshotActiveTab();
  tab.viewMode = tab.viewMode === "data" ? "text" : "data";
  activateTab(tab.path, false);
}

async function openTabDataView(tab, sheetOverride = "") {
  const summary = document.getElementById("tableSummary");
  if (!tab.tableData || sheetOverride) {
    summary.textContent = "正在解析表格数据...";
    const url = "/api/table?path=" + encodeURIComponent(tab.path) + (sheetOverride ? "&sheet=" + encodeURIComponent(sheetOverride) : "");
    const res = await fetch(url);
    const data = await res.json();
    if (!res.ok) {
      summary.textContent = data.error || "解析失败";
      return;
    }
    tab.tableData = data;
    tab.chartState = null;
  }
  populateDataControls(tab);
  renderDataTable(tab.tableData);
  renderDataChart();
}

function onSheetChange() {
  const tab = findTab(currentFile);
  const sh = document.getElementById("chartSheet").value;
  if (tab) openTabDataView(tab, sh);
}

function populateDataControls(tab) {
  const td = tab.tableData;
  const shLabel = document.getElementById("sheetLabel");
  const shSel = document.getElementById("chartSheet");
  if (td.sheets && td.sheets.length > 1) {
    shLabel.style.display = "inline-flex";
    shSel.innerHTML = "";
    for (const s of td.sheets) {
      const opt = document.createElement("option");
      opt.value = s; opt.textContent = s;
      if (s === td.sheet) opt.selected = true;
      shSel.appendChild(opt);
    }
  } else {
    shLabel.style.display = "none";
  }

  const xSel = document.getElementById("chartX");
  xSel.innerHTML = "";
  const idxOpt = document.createElement("option");
  idxOpt.value = "__index__"; idxOpt.textContent = "行号 (1..N)";
  xSel.appendChild(idxOpt);
  for (const col of td.columns) {
    const opt = document.createElement("option");
    opt.value = col; opt.textContent = col;
    xSel.appendChild(opt);
  }

  if (!tab.chartState) {
    const defaultX = td.columns.length ? td.columns[0] : "__index__";
    const numCols = td.numeric_cols || [];
    const defaultYs = numCols.filter((c) => c !== defaultX).slice(0, 2);
    if (!defaultYs.length && numCols.length) defaultYs.push(numCols[0]);
    tab.chartState = { type: "line", x: defaultX, ys: defaultYs, revX: false };
  }
  document.getElementById("chartType").value = tab.chartState.type;
  xSel.value = tab.chartState.x;
  document.getElementById("chartRevX").checked = !!tab.chartState.revX;
  document.getElementById("tableSummary").textContent = `${td.total_rows} 行 × ${td.columns.length} 列` + (td.total_rows > td.rows.length ? `（已载入前 ${td.rows.length} 行）` : "");

  const yWrap = document.getElementById("yColsWrap");
  yWrap.innerHTML = '<span style="color:var(--muted);margin-right:4px;">Y 轴（点击多选）：</span>';
  const candidates = (td.numeric_cols && td.numeric_cols.length) ? td.numeric_cols : td.columns;
  candidates.forEach((col, idx) => {
    const on = tab.chartState.ys.includes(col);
    const pill = document.createElement("span");
    pill.className = "y-pill" + (on ? " on" : "");
    const color = CHART_COLORS[idx % CHART_COLORS.length];
    pill.innerHTML = `<span class="y-swatch" style="background:${color}"></span>${esc(col)}`;
    pill.onclick = () => {
      const i = tab.chartState.ys.indexOf(col);
      if (i >= 0) {
        if (tab.chartState.ys.length > 1) tab.chartState.ys.splice(i, 1);
      } else {
        tab.chartState.ys.push(col);
      }
      populateDataControls(tab);
      renderDataChart();
    };
    yWrap.appendChild(pill);
  });
}

function renderDataTable(td) {
  const wrap = document.getElementById("dataTableWrap");
  if (!td.columns.length) {
    wrap.innerHTML = '<div style="padding:14px;color:var(--muted);">表格为空</div>';
    return;
  }
  const limit = Math.min(td.rows.length, 200);
  let html = '<table class="data-table"><thead><tr><th>#</th>';
  for (const c of td.columns) html += `<th>${esc(c)}</th>`;
  html += '</tr></thead><tbody>';
  for (let i = 0; i < limit; i++) {
    html += `<tr><td style="color:var(--muted);">${i + 1}</td>`;
    const r = td.rows[i];
    for (let j = 0; j < td.columns.length; j++) {
      html += `<td>${esc(r[j] == null ? "" : r[j])}</td>`;
    }
    html += '</tr>';
  }
  html += '</tbody></table>';
  wrap.innerHTML = html;
}

function fmtAxisNum(v) {
  if (!Number.isFinite(v)) return "";
  const av = Math.abs(v);
  if (av === 0) return "0";
  if (av >= 1e5 || (av > 0 && av < 1e-3)) return v.toExponential(2);
  return Number(v.toPrecision(4)).toString();
}

function renderDataChart() {
  const tab = findTab(currentFile);
  if (!tab || !tab.tableData || !dataShell.classList.contains("active")) return;
  const td = tab.tableData;
  const st = tab.chartState;
  st.type = document.getElementById("chartType").value;
  st.x = document.getElementById("chartX").value;
  st.revX = document.getElementById("chartRevX").checked;

  const box = document.getElementById("chartBox");
  const canvas = document.getElementById("dataCanvas");
  const dpr = window.devicePixelRatio || 1;
  const W = Math.max(260, box.clientWidth - 24);
  const H = Math.max(180, box.clientHeight - 20);
  canvas.width = Math.round(W * dpr);
  canvas.height = Math.round(H * dpr);
  canvas.style.width = W + "px";
  canvas.style.height = H + "px";

  const ctx = canvas.getContext("2d");
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

  const cs = getComputedStyle(document.documentElement);
  const bgCol = cs.getPropertyValue("--editor-bg").trim() || "#faf8f3";
  const textCol = cs.getPropertyValue("--text").trim() || "#2c2925";
  const mutedCol = cs.getPropertyValue("--muted").trim() || "#7b746a";
  const borderCol = cs.getPropertyValue("--border").trim() || "#e4ded3";

  ctx.fillStyle = bgCol;
  ctx.fillRect(0, 0, W, H);
  activeChartPoints = [];

  if (!st.ys.length) {
    ctx.fillStyle = mutedCol;
    ctx.font = "13px sans-serif";
    ctx.textAlign = "center";
    ctx.fillText("请在上方点击至少一个数值列作为 Y 轴", W / 2, H / 2);
    return;
  }

  const pad = { top: 28, right: 20, bottom: 38, left: 62 };
  const pw = W - pad.left - pad.right;
  const ph = H - pad.top - pad.bottom;
  if (pw < 40 || ph < 40) return;

  const colIdx = (name) => td.columns.indexOf(name);
  const candidates = (td.numeric_cols && td.numeric_cols.length) ? td.numeric_cols : td.columns;
  const seriesColor = (name) => CHART_COLORS[Math.max(0, candidates.indexOf(name)) % CHART_COLORS.length];

  if (st.type === "hist") {
    const yName = st.ys[0];
    const yi = colIdx(yName);
    const vals = [];
    for (const r of td.rows) {
      const v = Number(r[yi]);
      if (r[yi] !== "" && Number.isFinite(v)) vals.push(v);
    }
    if (!vals.length) {
      ctx.fillStyle = mutedCol; ctx.textAlign = "center";
      ctx.fillText("所选列没有有效数值", W / 2, H / 2);
      return;
    }
    const vmin = Math.min(...vals), vmax = Math.max(...vals);
    const bins = Math.min(25, Math.max(6, Math.round(Math.sqrt(vals.length))));
    const span = (vmax - vmin) || 1;
    const counts = new Array(bins).fill(0);
    for (const v of vals) {
      let b = Math.floor(((v - vmin) / span) * bins);
      if (b >= bins) b = bins - 1;
      if (b < 0) b = 0;
      counts[b]++;
    }
    const maxC = Math.max(...counts, 1);
    ctx.strokeStyle = borderCol; ctx.lineWidth = 1;
    for (let k = 0; k <= 4; k++) {
      const y = pad.top + ph - (k / 4) * ph;
      ctx.beginPath(); ctx.moveTo(pad.left, y); ctx.lineTo(pad.left + pw, y); ctx.stroke();
      ctx.fillStyle = mutedCol; ctx.font = "11px Consolas, monospace"; ctx.textAlign = "right";
      ctx.fillText(String(Math.round((k / 4) * maxC)), pad.left - 8, y + 4);
    }
    const bw = pw / bins;
    const col = seriesColor(yName);
    for (let b = 0; b < bins; b++) {
      const bh = (counts[b] / maxC) * ph;
      const x = pad.left + b * bw + 1;
      const y = pad.top + ph - bh;
      ctx.fillStyle = col;
      ctx.globalAlpha = 0.85;
      ctx.fillRect(x, y, Math.max(2, bw - 2), bh);
      ctx.globalAlpha = 1;
      const lo = vmin + (b / bins) * span;
      const hi = vmin + ((b + 1) / bins) * span;
      activeChartPoints.push({ px: x + bw / 2, py: y, label: `${fmtAxisNum(lo)} ~ ${fmtAxisNum(hi)}`, val: `${counts[b]} 个`, series: yName, color: col });
    }
    ctx.fillStyle = mutedCol; ctx.font = "11px Consolas, monospace"; ctx.textAlign = "center";
    for (let k = 0; k <= 4; k++) {
      const v = vmin + (k / 4) * span;
      ctx.fillText(fmtAxisNum(v), pad.left + (k / 4) * pw, pad.top + ph + 16);
    }
    ctx.fillStyle = textCol; ctx.font = "12px sans-serif"; ctx.textAlign = "left";
    ctx.fillText(`直方图：${yName}（共 ${vals.length} 个数值）`, pad.left, 16);
    return;
  }

  const xi = st.x === "__index__" ? -1 : colIdx(st.x);
  const xIsNumeric = st.x === "__index__" || (td.numeric_cols || []).includes(st.x);
  const seriesData = [];
  let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;

  for (const yName of st.ys) {
    const yi = colIdx(yName);
    const pts = [];
    for (let ri = 0; ri < td.rows.length; ri++) {
      const r = td.rows[ri];
      const yv = Number(r[yi]);
      if (r[yi] === "" || !Number.isFinite(yv)) continue;
      const xRaw = xi < 0 ? (ri + 1) : r[xi];
      const xv = xIsNumeric ? Number(xRaw) : ri;
      if (xIsNumeric && (xRaw === "" || !Number.isFinite(xv))) continue;
      pts.push({ x: xv, y: yv, xLabel: String(xRaw) });
      if (xv < minX) minX = xv;
      if (xv > maxX) maxX = xv;
      if (yv < minY) minY = yv;
      if (yv > maxY) maxY = yv;
    }
    seriesData.push({ name: yName, color: seriesColor(yName), pts });
  }

  if (!Number.isFinite(minY)) {
    ctx.fillStyle = mutedCol; ctx.font = "13px sans-serif"; ctx.textAlign = "center";
    ctx.fillText("所选 X/Y 列没有可绘制的有效数值", W / 2, H / 2);
    return;
  }
  if (st.type === "bar") { minY = Math.min(0, minY); }
  if (minX === maxX) { minX -= 1; maxX += 1; }
  if (minY === maxY) { minY -= 1; maxY += 1; }
  const yPad = (maxY - minY) * 0.06;
  minY -= yPad; maxY += yPad;

  const mapX = (xv) => {
    const t = (xv - minX) / (maxX - minX);
    return pad.left + (st.revX ? (1 - t) : t) * pw;
  };
  const mapY = (yv) => pad.top + ph - ((yv - minY) / (maxY - minY)) * ph;

  ctx.strokeStyle = borderCol; ctx.lineWidth = 1;
  for (let k = 0; k <= 4; k++) {
    const yv = minY + (k / 4) * (maxY - minY);
    const py = mapY(yv);
    ctx.beginPath(); ctx.moveTo(pad.left, py); ctx.lineTo(pad.left + pw, py); ctx.stroke();
    ctx.fillStyle = mutedCol; ctx.font = "11px Consolas, monospace"; ctx.textAlign = "right";
    ctx.fillText(fmtAxisNum(yv), pad.left - 8, py + 4);
  }
  for (let k = 0; k <= 5; k++) {
    const t = k / 5;
    const xv = minX + (st.revX ? (1 - t) : t) * (maxX - minX);
    const px = pad.left + t * pw;
    ctx.beginPath(); ctx.moveTo(px, pad.top); ctx.lineTo(px, pad.top + ph); ctx.stroke();
    ctx.fillStyle = mutedCol; ctx.font = "11px Consolas, monospace"; ctx.textAlign = "center";
    let lbl = xIsNumeric ? fmtAxisNum(xv) : "";
    if (!xIsNumeric) {
      const idx = Math.min(td.rows.length - 1, Math.max(0, Math.round(xv)));
      lbl = String(td.rows[idx] ? td.rows[idx][xi] : "").slice(0, 10);
    }
    ctx.fillText(lbl, px, pad.top + ph + 16);
  }

  ctx.strokeStyle = mutedCol; ctx.lineWidth = 1;
  ctx.strokeRect(pad.left, pad.top, pw, ph);

  for (let si = 0; si < seriesData.length; si++) {
    const s = seriesData[si];
    ctx.strokeStyle = s.color;
    ctx.fillStyle = s.color;
    if (st.type === "line") {
      ctx.lineWidth = 2;
      ctx.beginPath();
      s.pts.forEach((pt, idx) => {
        const px = mapX(pt.x), py = mapY(pt.y);
        if (idx === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        if (s.pts.length <= 2000) activeChartPoints.push({ px, py, label: pt.xLabel, val: fmtAxisNum(pt.y), series: s.name, color: s.color });
      });
      ctx.stroke();
      if (s.pts.length <= 80) {
        for (const pt of s.pts) {
          ctx.beginPath(); ctx.arc(mapX(pt.x), mapY(pt.y), 3, 0, Math.PI * 2); ctx.fill();
        }
      }
    } else if (st.type === "scatter") {
      const r = s.pts.length > 500 ? 2.5 : 3.8;
      ctx.globalAlpha = 0.85;
      for (const pt of s.pts) {
        const px = mapX(pt.x), py = mapY(pt.y);
        ctx.beginPath(); ctx.arc(px, py, r, 0, Math.PI * 2); ctx.fill();
        if (s.pts.length <= 2000) activeChartPoints.push({ px, py, label: pt.xLabel, val: fmtAxisNum(pt.y), series: s.name, color: s.color });
      }
      ctx.globalAlpha = 1;
    } else if (st.type === "bar") {
      const groupW = Math.max(4, Math.min(28, pw / Math.max(1, s.pts.length) * 0.78));
      const bw = Math.max(2, groupW / seriesData.length);
      const y0 = mapY(0);
      ctx.globalAlpha = 0.85;
      for (const pt of s.pts) {
        const px = mapX(pt.x) - groupW / 2 + si * bw;
        const py = mapY(pt.y);
        ctx.fillRect(px, Math.min(py, y0), Math.max(1.5, bw - 1), Math.abs(y0 - py));
        if (s.pts.length <= 1000) activeChartPoints.push({ px: px + bw / 2, py, label: pt.xLabel, val: fmtAxisNum(pt.y), series: s.name, color: s.color });
      }
      ctx.globalAlpha = 1;
    }
  }

  let lx = pad.left;
  ctx.font = "11.5px sans-serif"; ctx.textAlign = "left";
  for (const s of seriesData) {
    ctx.fillStyle = s.color;
    ctx.fillRect(lx, 8, 10, 10);
    ctx.fillStyle = textCol;
    ctx.fillText(s.name, lx + 14, 17);
    lx += ctx.measureText(s.name).width + 28;
  }
  ctx.fillStyle = mutedCol; ctx.font = "11.5px sans-serif"; ctx.textAlign = "center";
  ctx.fillText(st.x === "__index__" ? "行号" : st.x, pad.left + pw / 2, H - 4);
}

function downloadChartPng() {
  const canvas = document.getElementById("dataCanvas");
  if (!canvas) return;
  const a = document.createElement("a");
  a.download = (tabBasename(currentFile || "chart").replace(/\.[^.]+$/, "")) + "_plot.png";
  a.href = canvas.toDataURL("image/png");
  a.click();
}

(function bindChartHover() {
  const canvas = document.getElementById("dataCanvas");
  const tip = document.getElementById("chartTip");
  if (!canvas || !tip) return;
  canvas.addEventListener("mousemove", (e) => {
    if (!activeChartPoints.length) { tip.style.display = "none"; return; }
    const rect = canvas.getBoundingClientRect();
    const mx = e.clientX - rect.left;
    const my = e.clientY - rect.top;
    let best = null, bestD = 26 * 26;
    for (const p of activeChartPoints) {
      const dx = p.px - mx, dy = p.py - my;
      const d = dx * dx + dy * dy;
      if (d < bestD) { bestD = d; best = p; }
    }
    if (!best) { tip.style.display = "none"; return; }
    tip.innerHTML = `<strong style="color:${best.color}">${esc(best.series)}</strong><br/>X: ${esc(best.label)}<br/>Y: ${esc(best.val)}`;
    tip.style.display = "block";
    const tx = Math.min(rect.width - tip.offsetWidth - 8, Math.max(8, best.px + 14));
    const ty = Math.max(8, best.py - tip.offsetHeight - 8);
    tip.style.left = Math.round(tx) + "px";
    tip.style.top = Math.round(ty) + "px";
  });
  canvas.addEventListener("mouseleave", () => { tip.style.display = "none"; });
  window.addEventListener("resize", () => { if (dataShell.classList.contains("active")) renderDataChart(); });
})();

async function extractCurrentPdfToTxt() {
  const tab = findTab(currentFile);
  if (!tab || tab.kind !== "pdf") return;
  if (pdfTxtBtn) { pdfTxtBtn.disabled = true; pdfTxtBtn.textContent = "提取中..."; }
  try {
    const res = await fetch("/api/pdf-to-txt", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: tab.path }),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "提取失败");
    await loadTree();
    showBanner(`已提取 ${data.pages} 页（${data.chars} 字符）-> ${data.txt_path}`, "ok");
    await openFile(data.txt_path, true, false);
  } catch (e) {
    showBanner("PDF 提取失败：" + e.message, "err");
  } finally {
    if (pdfTxtBtn) { pdfTxtBtn.disabled = false; pdfTxtBtn.textContent = "📄 提取 TXT"; }
  }
}

function askAiAboutCurrentPdf() {
  const tab = findTab(currentFile);
  if (!tab || tab.kind !== "pdf") return;
  const ta = document.getElementById("promptInput");
  const ref = `请阅读 PDF 文件 \`${tab.path}\`（可先读取前几页摘要与核心结论）：`;
  ta.value = ta.value.trim() ? (ta.value.trimEnd() + "\n" + ref + " ") : (ref + " ");
  ta.focus();
  ta.setSelectionRange(ta.value.length, ta.value.length);
}

// ===================== PDF 划词预览器（PyMuPDF 渲染 + 透明可选文字层） =====================
let pdfState = {
  path: null,
  mtime: 0,
  mode: "selectable",
  info: null,
  scale: 1.25,
  fitWidth: true,
  observer: null,
  currentPage: 1,
  loadSeq: 0,
};
const _pdfMeasureCanvas = document.createElement("canvas");
const _pdfMeasureCtx = _pdfMeasureCanvas.getContext("2d");

function hidePdfShell() {
  if (pdfState.observer) {
    try { pdfState.observer.disconnect(); } catch (_) {}
    pdfState.observer = null;
  }
  pdfState.loadSeq += 1;
  if (pdfShell) {
    pdfShell.classList.remove("active");
    pdfShell.innerHTML = "";
  }
}

function showPdfTab(tab) {
  if (!pdfShell || !tab) return;
  hidePdfShell();
  pdfShell.classList.add("active");
  pdfState.path = tab.path;
  pdfState.mtime = tab.mtime || 0;
  pdfState.info = null;
  pdfState.currentPage = tab.pdfPage || 1;
  pdfState.mode = tab.pdfMode || "selectable";
  if (typeof tab.pdfFitWidth === "boolean") pdfState.fitWidth = tab.pdfFitWidth;
  else pdfState.fitWidth = true;
  if (tab.pdfScale) pdfState.scale = tab.pdfScale;
  renderPdfShell(tab);
}

function renderPdfNativeView(tab, reason) {
  pdfState.mode = "native";
  if (tab) tab.pdfMode = "native";
  if (pdfState.observer) {
    try { pdfState.observer.disconnect(); } catch (_) {}
    pdfState.observer = null;
  }
  const pdfUrl = "/api/raw?path=" + encodeURIComponent(tab.path) + "&t=" + encodeURIComponent(tab.mtime || 0);
  pdfShell.innerHTML = "";
  const bar = document.createElement("div");
  bar.className = "pdf-toolbar";
  const tip = document.createElement("span");
  tip.className = "pdf-tip";
  tip.style.marginLeft = "0";
  tip.textContent = reason ? ("已自动切换为原生预览：" + reason) : "原生浏览器 PDF 预览（不支持划词发送）";
  const swBtn = document.createElement("button");
  swBtn.type = "button";
  swBtn.textContent = "✦ 切回划词模式";
  swBtn.style.marginLeft = "auto";
  swBtn.onclick = () => {
    tab.pdfMode = "selectable";
    pdfState.mode = "selectable";
    renderPdfShell(tab);
  };
  bar.appendChild(tip);
  bar.appendChild(swBtn);
  const emb = document.createElement("embed");
  emb.src = pdfUrl;
  emb.type = "application/pdf";
  emb.style.cssText = "flex:1;width:100%;height:100%;border:none;display:block;";
  pdfShell.appendChild(bar);
  pdfShell.appendChild(emb);
}

async function renderPdfShell(tab) {
  if (pdfState.mode === "native") {
    renderPdfNativeView(tab, "");
    return;
  }
  const seq = ++pdfState.loadSeq;
  pdfShell.innerHTML = '<div style="color:#ddd;padding:24px;text-align:center;font-size:13px;">正在加载 PDF 页面...</div>';
  let info = null;
  try {
    const res = await fetch("/api/pdf/info?path=" + encodeURIComponent(tab.path));
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || "无法读取 PDF 信息");
    info = data;
  } catch (e) {
    if (seq !== pdfState.loadSeq) return;
    renderPdfNativeView(tab, e.message);
    return;
  }
  if (seq !== pdfState.loadSeq) return;
  pdfState.info = info;
  const total = info.page_count || 0;
  if (!total) {
    renderPdfNativeView(tab, "PDF 无页面");
    return;
  }

  pdfShell.innerHTML = "";
  const bar = document.createElement("div");
  bar.className = "pdf-toolbar";

  const prevBtn = document.createElement("button");
  prevBtn.type = "button";
  prevBtn.textContent = "‹ 上一页";
  prevBtn.onclick = () => jumpPdfPage(pdfState.currentPage - 1);

  const pageInput = document.createElement("input");
  pageInput.type = "number";
  pageInput.id = "pdfPageInput";
  pageInput.className = "pdf-page-input";
  pageInput.min = "1";
  pageInput.max = String(total);
  pageInput.value = String(Math.min(Math.max(1, pdfState.currentPage), total));
  pageInput.addEventListener("change", () => {
    const v = parseInt(pageInput.value, 10);
    if (!isNaN(v)) jumpPdfPage(v);
  });
  pageInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      const v = parseInt(pageInput.value, 10);
      if (!isNaN(v)) jumpPdfPage(v);
    }
  });

  const totalSpan = document.createElement("span");
  totalSpan.textContent = "/ " + total + " 页";
  totalSpan.style.color = "var(--muted)";

  const nextBtn = document.createElement("button");
  nextBtn.type = "button";
  nextBtn.textContent = "下一页 ›";
  nextBtn.onclick = () => jumpPdfPage(pdfState.currentPage + 1);

  const sep1 = document.createElement("span");
  sep1.className = "pdf-sep";

  const zoomOutBtn = document.createElement("button");
  zoomOutBtn.type = "button";
  zoomOutBtn.textContent = "−";
  zoomOutBtn.title = "缩小";
  zoomOutBtn.onclick = () => setPdfZoom(pdfState.scale - 0.2, false);

  const zoomVal = document.createElement("span");
  zoomVal.id = "pdfZoomVal";
  zoomVal.className = "pdf-zoom-val";
  zoomVal.textContent = "100%";

  const zoomInBtn = document.createElement("button");
  zoomInBtn.type = "button";
  zoomInBtn.textContent = "+";
  zoomInBtn.title = "放大";
  zoomInBtn.onclick = () => setPdfZoom(pdfState.scale + 0.2, false);

  const fitBtn = document.createElement("button");
  fitBtn.type = "button";
  fitBtn.id = "pdfFitBtn";
  fitBtn.textContent = "适应宽度";
  fitBtn.onclick = () => setPdfZoom(null, true);

  const actualBtn = document.createElement("button");
  actualBtn.type = "button";
  actualBtn.textContent = "100%";
  actualBtn.onclick = () => setPdfZoom(1.25, false);

  const tip = document.createElement("span");
  tip.className = "pdf-tip";
  tip.textContent = "拖动划选文字 → 发送到对话框 (Ctrl+L)";

  const nativeBtn = document.createElement("button");
  nativeBtn.type = "button";
  nativeBtn.textContent = "原生预览";
  nativeBtn.title = "切换为浏览器自带 PDF 预览";
  nativeBtn.onclick = () => renderPdfNativeView(tab, "");

  [prevBtn, pageInput, totalSpan, nextBtn, sep1, zoomOutBtn, zoomVal, zoomInBtn, fitBtn, actualBtn, tip, nativeBtn].forEach((el) => bar.appendChild(el));
  pdfShell.appendChild(bar);

  const viewport = document.createElement("div");
  viewport.className = "pdf-viewport";
  viewport.id = "pdfViewport";
  const pagesEl = document.createElement("div");
  pagesEl.className = "pdf-pages";
  pagesEl.id = "pdfPages";
  viewport.appendChild(pagesEl);
  pdfShell.appendChild(viewport);

  const firstW = (info.pages[0] && info.pages[0].width) || 595;
  if (pdfState.fitWidth) {
    const availW = Math.max(320, (viewport.clientWidth || pdfShell.clientWidth || 760) - 48);
    pdfState.scale = Math.max(0.5, Math.min(2.6, availW / firstW));
  }
  updatePdfZoomLabel();

  info.pages.forEach((pg, idx) => {
    const pNum = idx + 1;
    const wrap = document.createElement("div");
    wrap.className = "pdf-page-wrap";
    wrap.dataset.page = String(pNum);
    wrap.dataset.w = String(pg.width);
    wrap.dataset.h = String(pg.height);
    wrap.dataset.loaded = "0";
    wrap.style.width = Math.round(pg.width * pdfState.scale) + "px";
    wrap.style.height = Math.round(pg.height * pdfState.scale) + "px";
    wrap.style.setProperty("--pdf-scale", String(pdfState.scale));

    const loading = document.createElement("div");
    loading.className = "pdf-page-loading";
    loading.textContent = "第 " + pNum + " 页加载中...";

    const img = document.createElement("img");
    img.className = "pdf-page-img";
    img.alt = "PDF 第 " + pNum + " 页";
    img.draggable = false;

    const textLayer = document.createElement("div");
    textLayer.className = "pdf-text-layer";

    const badge = document.createElement("div");
    badge.className = "pdf-page-badge";
    badge.textContent = pNum + " / " + total;

    wrap.appendChild(loading);
    wrap.appendChild(img);
    wrap.appendChild(textLayer);
    wrap.appendChild(badge);
    pagesEl.appendChild(wrap);
  });

  let scrollTick = null;
  viewport.addEventListener("scroll", () => {
    hideFloatAskBtn();
    if (scrollTick) return;
    scrollTick = requestAnimationFrame(() => {
      scrollTick = null;
      updatePdfCurrentPageFromScroll(tab);
    });
  });

  pdfState.observer = new IntersectionObserver((entries) => {
    for (const ent of entries) {
      if (ent.isIntersecting) {
        loadPdfPage(ent.target, seq);
      }
    }
  }, { root: viewport, rootMargin: "600px 0px" });

  pagesEl.querySelectorAll(".pdf-page-wrap").forEach((w) => pdfState.observer.observe(w));

  if (pdfState.currentPage > 1) {
    requestAnimationFrame(() => jumpPdfPage(pdfState.currentPage, true));
  }
}

function updatePdfZoomLabel() {
  const z = document.getElementById("pdfZoomVal");
  if (z) z.textContent = Math.round((pdfState.scale / 1.25) * 100) + "%";
  const fb = document.getElementById("pdfFitBtn");
  if (fb) fb.classList.toggle("active-mode", !!pdfState.fitWidth);
}

function setPdfZoom(newScale, fitWidth) {
  const viewport = document.getElementById("pdfViewport");
  const pagesEl = document.getElementById("pdfPages");
  if (!viewport || !pagesEl || !pdfState.info) return;
  const tab = findTab(pdfState.path);
  pdfState.fitWidth = !!fitWidth;
  if (fitWidth) {
    const firstW = (pdfState.info.pages[0] && pdfState.info.pages[0].width) || 595;
    const availW = Math.max(320, viewport.clientWidth - 48);
    pdfState.scale = Math.max(0.5, Math.min(2.6, availW / firstW));
  } else {
    pdfState.scale = Math.max(0.5, Math.min(3.0, Number(newScale) || 1.25));
  }
  if (tab) {
    tab.pdfScale = pdfState.scale;
    tab.pdfFitWidth = pdfState.fitWidth;
  }
  updatePdfZoomLabel();
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const desiredRenderScale = Math.min(3.0, Math.max(1.5, Math.round(pdfState.scale * dpr * 4) / 4));
  pagesEl.querySelectorAll(".pdf-page-wrap").forEach((wrap) => {
    const pw = parseFloat(wrap.dataset.w || "595");
    const ph = parseFloat(wrap.dataset.h || "842");
    wrap.style.width = Math.round(pw * pdfState.scale) + "px";
    wrap.style.height = Math.round(ph * pdfState.scale) + "px";
    wrap.style.setProperty("--pdf-scale", String(pdfState.scale));
    const prevRs = parseFloat(wrap.dataset.renderScale || "0");
    if (wrap.dataset.loaded === "1" && prevRs > 0 && desiredRenderScale > prevRs + 0.35) {
      const img = wrap.querySelector(".pdf-page-img");
      const pNum = parseInt(wrap.dataset.page || "1", 10);
      if (img) {
        wrap.dataset.renderScale = String(desiredRenderScale);
        img.src = "/api/pdf/page?path=" + encodeURIComponent(pdfState.path) + "&page=" + pNum + "&scale=" + desiredRenderScale + "&t=" + encodeURIComponent(pdfState.mtime);
      }
    }
  });
  hideFloatAskBtn();
}

function jumpPdfPage(pageNum, instant) {
  const pagesEl = document.getElementById("pdfPages");
  if (!pagesEl || !pdfState.info) return;
  const total = pdfState.info.page_count || 1;
  const p = Math.max(1, Math.min(total, pageNum));
  pdfState.currentPage = p;
  const tab = findTab(pdfState.path);
  if (tab) tab.pdfPage = p;
  const inp = document.getElementById("pdfPageInput");
  if (inp) inp.value = String(p);
  const wrap = pagesEl.querySelector('.pdf-page-wrap[data-page="' + p + '"]');
  if (wrap) {
    wrap.scrollIntoView({ behavior: instant ? "auto" : "smooth", block: "start" });
  }
}

function updatePdfCurrentPageFromScroll(tab) {
  const viewport = document.getElementById("pdfViewport");
  const pagesEl = document.getElementById("pdfPages");
  if (!viewport || !pagesEl) return;
  const vRect = viewport.getBoundingClientRect();
  const midY = vRect.top + vRect.height * 0.35;
  let best = pdfState.currentPage;
  let bestDist = Infinity;
  pagesEl.querySelectorAll(".pdf-page-wrap").forEach((w) => {
    const r = w.getBoundingClientRect();
    const d = (midY >= r.top && midY <= r.bottom) ? 0 : Math.min(Math.abs(r.top - midY), Math.abs(r.bottom - midY));
    if (d < bestDist) {
      bestDist = d;
      best = parseInt(w.dataset.page || "1", 10);
    }
  });
  if (best !== pdfState.currentPage) {
    pdfState.currentPage = best;
    if (tab) tab.pdfPage = best;
    const inp = document.getElementById("pdfPageInput");
    if (inp && document.activeElement !== inp) inp.value = String(best);
  }
}

async function loadPdfPage(wrap, seq) {
  if (!wrap || wrap.dataset.loaded === "1" || wrap.dataset.loaded === "loading") return;
  if (seq !== pdfState.loadSeq) return;
  wrap.dataset.loaded = "loading";
  const pNum = parseInt(wrap.dataset.page || "1", 10);
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const renderScale = Math.min(3.0, Math.max(1.5, Math.round(pdfState.scale * dpr * 4) / 4));
  wrap.dataset.renderScale = String(renderScale);

  const img = wrap.querySelector(".pdf-page-img");
  const loading = wrap.querySelector(".pdf-page-loading");
  const textLayer = wrap.querySelector(".pdf-text-layer");

  if (img) {
    img.onload = () => { if (loading) loading.style.display = "none"; };
    img.onerror = () => { if (loading) loading.textContent = "第 " + pNum + " 页渲染失败"; };
    img.src = "/api/pdf/page?path=" + encodeURIComponent(pdfState.path) + "&page=" + pNum + "&scale=" + renderScale + "&t=" + encodeURIComponent(pdfState.mtime);
  }

  try {
    const res = await fetch("/api/pdf/text?path=" + encodeURIComponent(pdfState.path) + "&page=" + pNum);
    if (!res.ok) throw new Error("text error");
    const data = await res.json();
    if (seq !== pdfState.loadSeq) return;
    if (textLayer) buildPdfTextLayer(textLayer, data);
    wrap.dataset.loaded = "1";
  } catch (_) {
    wrap.dataset.loaded = "1";
  }
}

function buildPdfTextLayer(layer, data) {
  layer.innerHTML = "";
  const pw = data.width || 595;
  const ph = data.height || 842;
  const spans = data.spans || [];
  if (!spans.length) return;
  const frag = document.createDocumentFragment();
  let curLineId = -1;
  let lineDiv = null;

  for (const sp of spans) {
    const lid = sp.line != null ? sp.line : 0;
    if (lid !== curLineId || !lineDiv) {
      curLineId = lid;
      lineDiv = document.createElement("div");
      lineDiv.className = "pdf-tline";
      frag.appendChild(lineDiv);
    }
    const bb = sp.bbox || [0, 0, 0, 0];
    const x0 = bb[0], y0 = bb[1], x1 = bb[2], y1 = bb[3];
    const boxW = Math.max(0.5, x1 - x0);
    const boxH = Math.max(1, y1 - y0);
    const sz = Math.max(1, sp.size || boxH);

    const el = document.createElement("span");
    el.textContent = sp.text;
    el.style.left = ((x0 / pw) * 100).toFixed(4) + "%";
    el.style.top = ((y0 / ph) * 100).toFixed(4) + "%";
    el.style.height = ((boxH / ph) * 100).toFixed(4) + "%";
    el.style.fontSize = "calc(" + sz.toFixed(2) + "px * var(--pdf-scale))";

    if (_pdfMeasureCtx) {
      _pdfMeasureCtx.font = sz.toFixed(2) + "px sans-serif";
      const mw = _pdfMeasureCtx.measureText(sp.text).width;
      if (mw > 0.5) {
        const sx = Math.max(0.25, Math.min(4.0, boxW / mw));
        el.style.transform = "scaleX(" + sx.toFixed(4) + ")";
      }
    }
    lineDiv.appendChild(el);
  }
  layer.appendChild(frag);
}


// ===================== 新增功能：运行 / Diff 撤销 / Token 压缩 / 全局搜索 / 图片 / 切换目录 =====================
const imgShell = document.getElementById("imgShell");
const runBtn = document.getElementById("runBtn");
const diffBtn = document.getElementById("diffBtn");
let lastRunResult = null;
let imgZoom = 0; // 0 = 适应窗口

function isPyPath(path) {
  return /\.py$/i.test(String(path || ""));
}

function updateFeatureButtons(tab) {
  if (runBtn) runBtn.classList.toggle("show", !!tab && isPyPath(tab.path));
  if (diffBtn) diffBtn.classList.toggle("show", !!tab && (tab.kind === "text" || tab.kind === "excel") && !!tab.hasBackup);
}

// ---------- 1. 运行 Python 脚本 ----------
function closeRunDock() {
  if (typeof stopLiveRun === "function") stopLiveRun();
  const dock = document.getElementById("runOutputDock");
  if (dock) { dock.classList.remove("show"); dock.classList.remove("collapsed"); }
}

function toggleRunDock() {
  const dock = document.getElementById("runOutputDock");
  const btn = document.getElementById("runCollapseBtn");
  if (!dock) return;
  dock.classList.toggle("collapsed");
  if (btn) btn.textContent = dock.classList.contains("collapsed") ? "展开" : "折叠";
}

// ---------- 实时运行输出（小型终端） ----------
let liveRunId = null;
let liveRunTimer = null;
let liveRunSeq = 0;

class TermScreen {
  constructor(cols, rows) {
    this.cols = Math.max(20, cols || 110);
    this.rows = Math.max(5, rows || 36);
    this.reset();
  }
  blank() { return { ch: " ", fg: "", bg: "", bold: false, dim: false }; }
  reset() {
    this.lines = [[]];
    this.r = 0; this.c = 0;
    this.fg = ""; this.bg = ""; this.bold = false; this.dim = false;
    this.pending = "";
    this.saved = null;
  }
  ensureRow(r) { while (this.lines.length <= r) this.lines.push([]); }
  put(ch) {
    if (this.c >= this.cols) { this.c = 0; this.r++; }
    this.ensureRow(this.r);
    const line = this.lines[this.r];
    while (line.length < this.c) line.push(this.blank());
    line[this.c] = { ch, fg: this.fg, bg: this.bg, bold: this.bold, dim: this.dim };
    this.c++;
  }
  sgr(params) {
    const ps = params.length ? params : [0];
    for (let i = 0; i < ps.length; i++) {
      const p = ps[i];
      if (p === 0) { this.fg = ""; this.bg = ""; this.bold = false; this.dim = false; }
      else if (p === 1) this.bold = true;
      else if (p === 2) this.dim = true;
      else if (p === 22) { this.bold = false; this.dim = false; }
      else if ((p >= 30 && p <= 37) || (p >= 90 && p <= 97)) this.fg = "c" + p;
      else if (p === 39) this.fg = "";
      else if ((p >= 40 && p <= 47) || (p >= 100 && p <= 107)) this.bg = "b" + p;
      else if (p === 49) this.bg = "";
      else if (p === 38 || p === 48) {
        if (ps[i + 1] === 5) { if (p === 38) this.fg = "c37"; i += 2; }
        else if (ps[i + 1] === 2) { if (p === 38) this.fg = "c37"; i += 4; }
      }
    }
  }
  eraseLine(mode) {
    this.ensureRow(this.r);
    const line = this.lines[this.r];
    if (mode === 2) { this.lines[this.r] = []; return; }
    if (mode === 1) { for (let i = 0; i <= this.c && i < line.length; i++) line[i] = this.blank(); return; }
    if (this.c < line.length) line.length = this.c;
  }
  eraseDisplay(mode) {
    if (mode === 2 || mode === 3) { this.lines = [[]]; return; }
    if (mode === 1) {
      for (let i = 0; i < this.r; i++) this.lines[i] = [];
      this.eraseLine(1);
      return;
    }
    this.eraseLine(0);
    this.lines.length = this.r + 1;
  }
  feed(text) {
    const s = this.pending + text;
    this.pending = "";
    let i = 0;
    while (i < s.length) {
      const ch = s[i];
      if (ch === "\x1b") {
        const rest = s.slice(i);
        let m = /^\x1b\[([0-9;?]*)([ -\/]*)([@-~])/.exec(rest);
        if (m) { this.csi(m[1], m[3]); i += m[0].length; continue; }
        m = /^\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)/.exec(rest);
        if (m) { i += m[0].length; continue; }
        m = /^\x1b[()][0-9A-Za-z]/.exec(rest);
        if (m) { i += m[0].length; continue; }
        if (/^\x1b[=>78DMEHc]/.test(rest)) {
          if (rest[1] === "7") this.saved = [this.r, this.c];
          if (rest[1] === "8" && this.saved) { this.r = this.saved[0]; this.c = this.saved[1]; }
          i += 2; continue;
        }
        if (rest.length < 24 && /^\x1b(\[[0-9;? -\/]*|\][^\x07\x1b]*|[()]?)$/.test(rest)) { this.pending = rest; return; }
        i += 1;
        continue;
      }
      if (ch === "\r") { this.c = 0; i++; continue; }
      if (ch === "\n") { this.r++; this.ensureRow(this.r); i++; continue; }
      if (ch === "\b") { this.c = Math.max(0, this.c - 1); i++; continue; }
      if (ch === "\t") { this.c = Math.min(this.cols - 1, (Math.floor(this.c / 8) + 1) * 8); i++; continue; }
      if (ch < " ") { i++; continue; }
      const cp = s.codePointAt(i);
      const str = String.fromCodePoint(cp);
      this.put(str);
      i += str.length;
    }
  }
  csi(rawParams, final) {
    const priv = rawParams.startsWith("?");
    const nums = rawParams.replace(/^\?/, "").split(";").map(x => (x === "" ? 0 : parseInt(x, 10) || 0));
    const n = (d) => (nums[0] ? nums[0] : d);
    if (priv) return;
    switch (final) {
      case "m": this.sgr(rawParams === "" ? [0] : nums); break;
      case "A": this.r = Math.max(0, this.r - n(1)); break;
      case "B": this.r += n(1); this.ensureRow(this.r); break;
      case "C": this.c = Math.min(this.cols - 1, this.c + n(1)); break;
      case "D": this.c = Math.max(0, this.c - n(1)); break;
      case "E": this.r += n(1); this.c = 0; this.ensureRow(this.r); break;
      case "F": this.r = Math.max(0, this.r - n(1)); this.c = 0; break;
      case "G": this.c = Math.max(0, n(1) - 1); break;
      case "d": this.r = Math.max(0, n(1) - 1); this.ensureRow(this.r); break;
      case "H": case "f":
        this.r = Math.max(0, (nums[0] || 1) - 1);
        this.c = Math.max(0, (nums[1] || 1) - 1);
        this.ensureRow(this.r);
        break;
      case "J": this.eraseDisplay(nums[0] || 0); break;
      case "K": this.eraseLine(nums[0] || 0); break;
      case "X": {
        this.ensureRow(this.r);
        const line = this.lines[this.r];
        for (let k = 0; k < n(1); k++) { if (this.c + k < line.length) line[this.c + k] = this.blank(); }
        break;
      }
      case "P": {
        const line = this.lines[this.r];
        if (line) line.splice(this.c, n(1));
        break;
      }
      case "@": {
        this.ensureRow(this.r);
        const line = this.lines[this.r];
        while (line.length < this.c) line.push(this.blank());
        line.splice(this.c, 0, ...Array.from({ length: n(1) }, () => this.blank()));
        break;
      }
      case "L": this.ensureRow(this.r); this.lines.splice(this.r, 0, ...Array.from({ length: n(1) }, () => [])); break;
      case "M": this.lines.splice(this.r, n(1)); this.ensureRow(this.r); break;
      case "s": this.saved = [this.r, this.c]; break;
      case "u": if (this.saved) { this.r = this.saved[0]; this.c = this.saved[1]; } break;
      default: break;
    }
  }
  renderHtml() {
    let end = this.lines.length;
    while (end > 0 && this.lines[end - 1].every(c => !c || c.ch === " ")) end--;
    const out = [];
    for (let y = 0; y < end; y++) {
      const line = this.lines[y];
      let last = line.length;
      while (last > 0 && (!line[last - 1] || (line[last - 1].ch === " " && !line[last - 1].bg))) last--;
      let html = "";
      let curKey = null;
      let buf = "";
      const flush = () => {
        if (!buf) return;
        const t = esc(buf);
        html += curKey ? '<span class="' + curKey + '">' + t + '</span>' : t;
        buf = "";
      };
      for (let x = 0; x < last; x++) {
        const cell = line[x] || this.blank();
        const cls = [];
        if (cell.fg) cls.push("t-" + cell.fg);
        if (cell.bg) cls.push("t-" + cell.bg);
        if (cell.bold) cls.push("t-bold");
        if (cell.dim) cls.push("t-dim");
        const key = cls.join(" ");
        if (key !== curKey) { flush(); curKey = key; }
        buf += cell.ch;
      }
      flush();
      out.push(html);
    }
    return out.join("\n");
  }
}

function stripAnsiPlain(s) {
  return String(s || "").replace(/\x1b\][^\x07\x1b]*(?:\x07|\x1b\\)/g, "").replace(/\x1b\[[0-9;?]*[ -\/]*[@-~]/g, "").replace(/\x1b[()][0-9A-Za-z]/g, "").replace(/\x1b[=>78DMEHc]/g, "").replace(/\r/g, "");
}

async function stopLiveRun() {
  const id = liveRunId;
  liveRunSeq++;
  if (liveRunTimer) { clearTimeout(liveRunTimer); liveRunTimer = null; }
  const stopBtn = document.getElementById("runStopBtn");
  if (stopBtn) stopBtn.style.display = "none";
  if (!id) return;
  liveRunId = null;
  try {
    await fetch("/api/run/stop", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ id }) });
  } catch (_) {}
}

async function runCurrentScript() {
  const tab = findTab(currentFile);
  if (!tab || !isPyPath(tab.path)) return;
  if (tab.kind === "text" && tab.dirty) {
    if (confirm("当前脚本有未保存的修改，运行的是磁盘上已保存的版本。是否先保存再运行？")) {
      await saveCurrentFile();
      if (isDirty) return;
    }
  }
  await stopLiveRun();
  const mySeq = ++liveRunSeq;
  const dock = document.getElementById("runOutputDock");
  const badge = document.getElementById("runBadge");
  const body = document.getElementById("runDockBody");
  const askBtn = document.getElementById("runAskAiBtn");
  const stopBtn = document.getElementById("runStopBtn");
  document.getElementById("runDockTitle").textContent = "运行输出 · " + tab.path;
  dock.classList.add("show");
  dock.classList.remove("collapsed");
  document.getElementById("runCollapseBtn").textContent = "折叠";
  badge.className = "run-badge busy";
  badge.textContent = "运行中...";
  body.innerHTML = '<pre class="run-term run-muted">正在运行 ' + esc(tab.path) + ' ...</pre>';
  askBtn.style.display = "none";
  if (stopBtn) stopBtn.style.display = "";
  const runPath = tab.path;
  let data;
  try {
    const res = await fetch("/api/run/start", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: runPath }),
    });
    data = await res.json();
    if (!res.ok) {
      badge.className = "run-badge err";
      badge.textContent = "无法运行";
      body.innerHTML = '<pre class="run-stderr">' + esc(data.error || "运行失败") + '</pre>';
      if (stopBtn) stopBtn.style.display = "none";
      return;
    }
  } catch (e) {
    badge.className = "run-badge err";
    badge.textContent = "连接异常";
    body.innerHTML = '<pre class="run-stderr">' + esc("本地服务连接异常：" + e.message) + '</pre>';
    if (stopBtn) stopBtn.style.display = "none";
    return;
  }
  if (mySeq !== liveRunSeq) {
    try { await fetch("/api/run/stop", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ id: data.id }) }); } catch (_) {}
    return;
  }
  liveRunId = data.id;
  const term = new TermScreen(data.cols, data.rows);
  let raw = "";
  let offset = 0;
  let pre = null;
  const draw = () => {
    const html = term.renderHtml();
    if (!pre || !pre.isConnected) {
      body.innerHTML = '<pre class="run-term"></pre>';
      pre = body.querySelector("pre.run-term");
    }
    pre.innerHTML = html || " ";
  };
  const poll = async () => {
    if (mySeq !== liveRunSeq) return;
    let p;
    try {
      const res = await fetch("/api/run/poll?id=" + encodeURIComponent(data.id) + "&from=" + offset);
      p = await res.json();
    } catch (e) {
      badge.className = "run-badge err";
      badge.textContent = "连接异常";
      if (stopBtn) stopBtn.style.display = "none";
      return;
    }
    if (mySeq !== liveRunSeq) return;
    if (p.chunk) {
      raw += p.chunk;
      term.feed(p.chunk);
      offset = p.next;
      draw();
    }
    if (!p.done) {
      liveRunTimer = setTimeout(poll, 80);
      return;
    }
    liveRunId = null;
    if (stopBtn) stopBtn.style.display = "none";
    const plain = stripAnsiPlain(raw).replace(/\n{3,}/g, "\n\n");
    const rc = p.returncode;
    badge.className = "run-badge " + (p.stopped ? "warn" : rc === 0 ? "ok" : "err");
    badge.textContent = (p.stopped ? (p.timed_out ? "已超时终止" : "已停止") : "退出码 " + rc) + " · " + p.duration_ms + " ms";
    lastRunResult = { path: p.path || runPath, returncode: rc, stdout: plain, stderr: "" };
    if (!raw.trim()) {
      body.innerHTML = '<pre class="run-muted">（没有输出）</pre>';
      pre = null;
    } else {
      draw();
    }
    if (p.note) {
      const nd = document.createElement("pre");
      nd.className = "run-muted";
      nd.textContent = p.note;
      body.appendChild(nd);
    }
    if (p.new_images && p.new_images.length) {
      const div = document.createElement("div");
      div.className = "run-imgs";
      div.innerHTML = '<span>生成/更新的图片：</span>' + p.new_images.map((x) =>
        '<span class="run-img-chip" data-path="' + esc(x) + '" onclick="openRunImage(this.getAttribute(\'data-path\'))">🖼 ' + esc(x) + '</span>').join("");
      body.appendChild(div);
      loadTree();
      for (const x of p.new_images) {
        const it = findTab(x);
        if (it && it.path !== currentFile) {
          try {
            const r2 = await fetch("/api/file?path=" + encodeURIComponent(x));
            if (r2.ok) { const d2 = await r2.json(); it.mtime = d2.mtime; it.size = d2.size; }
          } catch (_) {}
        } else if (it && it.path === currentFile && it.kind === "image") {
          await openFile(x, false, true);
        }
      }
    }
    askBtn.style.display = (!p.stopped && rc !== 0) ? "inline-block" : "none";
  };
  poll();
}

function openRunImage(path) {
  openFile(path, false, true);
}

function askAiAboutRunError() {
  if (!lastRunResult) return;
  const d = lastRunResult;
  let errText = "";
  if (d.stderr) errText += d.stderr;
  if (d.stdout) errText += (errText ? "\n" : "") + "[stdout]\n" + d.stdout;
  if (errText.length > 6000) errText = "...[前面省略]\n" + errText.slice(-6000);
  const ta = document.getElementById("promptInput");
  ta.value = `运行脚本 ${d.path} 时出错（退出码 ${d.returncode}），请帮我诊断原因并修复：\n\n-----\n${errText}\n----- `.trim();
  ta.focus();
}

// ---------- 2. Diff 对比与撤销 ----------
async function openDiffModal() {
  const tab = findTab(currentFile);
  if (!tab) return;
  const modal = document.getElementById("diffModal");
  const view = document.getElementById("diffView");
  document.getElementById("diffModalSub").textContent = tab.path + (tab.dirty ? "（有未保存修改，对比的是磁盘上的版本）" : "");
  document.getElementById("diffStats").innerHTML = "";
  view.textContent = "正在计算差异...";
  modal.classList.add("show");
  modal.dataset.path = tab.path;
  try {
    const res = await fetch("/api/diff?path=" + encodeURIComponent(tab.path));
    const data = await res.json();
    if (!res.ok) { view.textContent = data.error || "读取差异失败"; return; }
    if (!data.has_backup) {
      view.textContent = "没有找到备份文件（.bak-before-kimi）。";
      document.getElementById("revertBtn").disabled = true;
      return;
    }
    document.getElementById("revertBtn").disabled = false;
    document.getElementById("diffStats").innerHTML = `<span class="diff-stat-add">+${data.added}</span> <span class="diff-stat-del">-${data.removed}</span>`;
    if (!data.diff || !data.diff.length) {
      view.innerHTML = `<span class="dl file">当前文件与备份内容完全一致。</span>`;
      return;
    }
    view.innerHTML = data.diff.map((l) => {
      let cls = "dl";
      if (l.startsWith("@@")) cls += " hunk";
      else if (l.startsWith("+++") || l.startsWith("---")) cls += " file";
      else if (l.startsWith("+")) cls += " add";
      else if (l.startsWith("-")) cls += " del";
      return `<span class="${cls}">${esc(l) || " "}</span>`;
    }).join("");
  } catch (e) {
    view.textContent = "本地服务连接异常：" + e.message;
  }
}

function closeDiffModal() {
  document.getElementById("diffModal").classList.remove("show");
}

async function revertCurrentFile() {
  const modal = document.getElementById("diffModal");
  const path = modal.dataset.path || currentFile;
  if (!path) return;
  const tab = findTab(path);
  const warn = tab && tab.dirty ? "\n注意：该文件有未保存的修改，也会一起被放弃。" : "";
  if (!confirm(`确定把 ${path} 恢复为备份（修改前）的版本吗？` + warn)) return;
  try {
    const res = await fetch("/api/revert", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path }),
    });
    const data = await res.json();
    if (!res.ok) { alert("撤销失败：" + (data.error || "未知错误")); return; }
    closeDiffModal();
    if (tab) tab.dirty = false;
    if (path === currentFile) setDirty(false);
    await openFile(path, false, true);
    modifiedSet.delete(path);
    loadTree();
    showBanner("ok", `已恢复 ${path} 为备份版本`, 4000);
  } catch (e) {
    alert("撤销失败：本地服务连接异常（" + e.message + "）");
  }
}

// ---------- 3. 会话累计 Token + 压缩历史 ----------
function updateSessionUsage(u) {
  const el = document.getElementById("sessionUsageText");
  if (!el) return;
  const p = (u && u.prompt_tokens) || 0;
  const c = (u && u.completion_tokens) || 0;
  const t = (u && u.total_tokens) || (p + c);
  el.textContent = `累计 Token：${t}（输入 ${p} / 输出 ${c}）`;
}

let compressBannerTimer = null;
function showCompressBanner(type, text, autoHideMs = 0) {
  const b = document.getElementById("compressBanner");
  clearTimeout(compressBannerTimer);
  b.className = "compress-banner show " + type;
  b.textContent = text;
  if (autoHideMs > 0) compressBannerTimer = setTimeout(() => { b.className = "compress-banner"; }, autoHideMs);
}

async function compressHistory() {
  if (sending) { showCompressBanner("err", "AI 正在回复中，请稍后再压缩。", 3000); return; }
  const btn = document.getElementById("compressBtn");
  btn.disabled = true;
  showCompressBanner("busy", "正在让模型总结并压缩历史对话...");
  try {
    const res = await fetch("/api/compress", { method: "POST" });
    const data = await res.json();
    if (!res.ok) {
      showCompressBanner("err", data.error || "压缩失败", 4000);
      return;
    }
    updateSessionUsage(data.session_usage);
    if (data.total_usage) document.getElementById("totalTokens").textContent = data.total_usage.total_tokens;
    appendMessage("bot", `<em>🗜 已压缩历史上下文（模型记忆：${data.before_msgs} 条 → ${data.after_msgs} 条）</em>\n\n` + renderMarkdown(data.summary || ""));
    showCompressBanner("ok", `已压缩历史：上下文 ${data.before_msgs} 条 → ${data.after_msgs} 条，后续对话将基于摘要继续。`, 6000);
    try {
      const r2 = await fetch("/api/sessions");
      if (r2.ok) { const d2 = await r2.json(); renderSessionList(d2.sessions || []); }
    } catch (_) {}
  } catch (e) {
    showCompressBanner("err", "本地服务连接异常：" + e.message, 4000);
  } finally {
    btn.disabled = false;
  }
}

// ---------- 4. 全局搜索 ----------
let wsSearchTimer = null;
let wsSearchSeq = 0;

function highlightHit(text, q) {
  const t = String(text || "");
  const idx = t.toLowerCase().indexOf(q.toLowerCase());
  if (idx < 0 || !q) return esc(t);
  return esc(t.slice(0, idx)) + "<mark>" + esc(t.slice(idx, idx + q.length)) + "</mark>" + esc(t.slice(idx + q.length));
}

function clearWsSearch() {
  const box = document.getElementById("wsSearchResults");
  box.classList.remove("show");
  box.innerHTML = "";
  document.getElementById("fileTree").style.display = "";
}

async function doWsSearch(q) {
  const box = document.getElementById("wsSearchResults");
  const seq = ++wsSearchSeq;
  document.getElementById("fileTree").style.display = "none";
  box.classList.add("show");
  box.innerHTML = `<div class="ws-empty">搜索中...</div>`;
  try {
    const res = await fetch("/api/search?q=" + encodeURIComponent(q));
    const data = await res.json();
    if (seq !== wsSearchSeq) return;
    if (!res.ok) { box.innerHTML = `<div class="ws-empty">${esc(data.error || "搜索失败")}</div>`; return; }
    const names = data.name_matches || [];
    const contents = data.content_matches || [];
    if (!names.length && !contents.length) {
      box.innerHTML = `<div class="ws-empty">没有找到 “${esc(q)}”</div>`;
      return;
    }
    box.innerHTML = "";
    if (names.length) {
      const h = document.createElement("div");
      h.className = "ws-group-title";
      h.textContent = `文件名匹配（${names.length}${names.length >= 30 ? "+" : ""}）`;
      box.appendChild(h);
      for (const p of names) {
        const d = document.createElement("div");
        d.className = "ws-hit";
        d.title = p;
        d.innerHTML = `<span class="ws-path">${highlightHit(p, q)}</span>`;
        d.onclick = () => openFile(p, true, false);
        box.appendChild(d);
      }
    }
    if (contents.length) {
      const h = document.createElement("div");
      h.className = "ws-group-title";
      h.textContent = `内容匹配（${contents.length}${contents.length >= 60 ? "+" : ""}）`;
      box.appendChild(h);
      for (const m of contents) {
        const d = document.createElement("div");
        d.className = "ws-hit";
        d.title = m.path + ":" + m.line;
        d.innerHTML = `<div><span class="ws-path">${esc(m.path)}</span><span class="ws-line">第 ${m.line} 行</span></div><div class="ws-text">${highlightHit(m.text, q)}</div>`;
        d.onclick = () => openFileAtLine(m.path, m.line);
        box.appendChild(d);
      }
    }
  } catch (e) {
    if (seq === wsSearchSeq) box.innerHTML = `<div class="ws-empty">本地服务连接异常</div>`;
  }
}

async function openFileAtLine(path, line) {
  const existing = findTab(path);
  if (existing && existing.tabular && existing.kind === "text") existing.viewMode = "text";
  await openFile(path, false, false);
  const tab = findTab(path);
  if (!tab || tab.kind !== "text") return;
  if (tab.tabular && tab.viewMode === "data") { tab.viewMode = "text"; activateTab(path, false); }
  const value = editorArea.value;
  const lines = value.split("\n");
  const ln = Math.max(1, Math.min(line, lines.length));
  let start = 0;
  for (let i = 0; i < ln - 1; i++) start += lines[i].length + 1;
  const end = start + lines[ln - 1].length;
  editorArea.focus();
  editorArea.setSelectionRange(start, end);
  const lh = parseFloat(getComputedStyle(editorArea).lineHeight) || 20.8;
  editorArea.scrollTop = Math.max(0, (ln - 1) * lh - editorArea.clientHeight / 3);
  editorGutter.scrollTop = editorArea.scrollTop;
  tab.scrollTop = editorArea.scrollTop;
}

(function bindWsSearch() {
  const input = document.getElementById("wsSearchInput");
  if (!input) return;
  input.addEventListener("input", () => {
    clearTimeout(wsSearchTimer);
    const q = input.value.trim();
    if (!q) { wsSearchSeq++; clearWsSearch(); return; }
    wsSearchTimer = setTimeout(() => doWsSearch(q), 250);
  });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Escape") { input.value = ""; wsSearchSeq++; clearWsSearch(); input.blur(); }
  });
})();

// ---------- 5a. 图片预览 ----------
function showImageTab(tab) {
  imgShell.classList.add("active");
  const stage = document.getElementById("imgStage");
  const url = "/api/raw?path=" + encodeURIComponent(tab.path) + "&t=" + encodeURIComponent(tab.mtime);
  imgZoom = tab.imgZoom || 0;
  stage.innerHTML = `<img id="previewImg" src="${url}" alt="${esc(tab.path)}" onload="onPreviewImgLoad()" />`;
  document.getElementById("imgInfo").textContent = fmtSize(tab.size);
  applyImageZoom();
}

function onPreviewImgLoad() {
  const img = document.getElementById("previewImg");
  const tab = findTab(currentFile) || {};
  if (img) document.getElementById("imgInfo").textContent = `${img.naturalWidth} × ${img.naturalHeight} px · ${fmtSize(tab.size || 0)}`;
  applyImageZoom();
}

function applyImageZoom() {
  const stage = document.getElementById("imgStage");
  const img = document.getElementById("previewImg");
  const label = document.getElementById("imgZoomLabel");
  const tab = findTab(currentFile);
  if (tab && tab.kind === "image") tab.imgZoom = imgZoom;
  if (!stage || !img) return;
  if (!imgZoom) {
    stage.classList.add("fit");
    stage.classList.remove("zoomed");
    img.style.width = "";
    img.style.maxWidth = "";
    label.textContent = "适应窗口";
  } else {
    stage.classList.remove("fit");
    stage.classList.add("zoomed");
    img.style.maxWidth = "none";
    img.style.width = Math.round((img.naturalWidth || 100) * imgZoom) + "px";
    label.textContent = Math.round(imgZoom * 100) + "%";
  }
}

function zoomImage(delta) {
  const img = document.getElementById("previewImg");
  if (!img) return;
  if (!imgZoom && img.naturalWidth) {
    imgZoom = Math.min(1, img.clientWidth / img.naturalWidth) || 1;
  }
  const step = delta * (imgZoom >= 2 ? 2 : 1);
  imgZoom = Math.max(0.1, Math.min(8, Math.round((imgZoom + step) * 100) / 100));
  applyImageZoom();
}

function fitImage() { imgZoom = 0; applyImageZoom(); }
function actualImage() { imgZoom = 1; applyImageZoom(); }

// ---------- 5b. 切换工作文件夹 ----------
function getRecentWorkspaces() {
  try { return JSON.parse(localStorage.getItem("kimi_recent_workspaces") || "[]") || []; } catch (_) { return []; }
}

function rememberWorkspace(root) {
  if (!root) return;
  let list = getRecentWorkspaces().filter((p) => p && p.toLowerCase() !== root.toLowerCase());
  list.unshift(root);
  try { localStorage.setItem("kimi_recent_workspaces", JSON.stringify(list.slice(0, 8))); } catch (_) {}
}

function openWorkspaceModal() {
  const modal = document.getElementById("workspaceModal");
  const cur = document.getElementById("rootPath").textContent || "";
  const noWs = !workspaceOpen || cur === "加载中..." || cur === NO_WORKSPACE_LABEL;
  document.getElementById("wsCurrentRoot").textContent = noWs ? "（尚未选择）" : cur;
  const input = document.getElementById("wsPathInput");
  input.value = noWs ? "" : cur;
  document.getElementById("wsError").textContent = "";
  const list = document.getElementById("wsRecentList");
  const recents = getRecentWorkspaces();
  list.innerHTML = "";
  if (!recents.length) {
    list.innerHTML = `<div style="font-size:12px;color:var(--muted);">暂无记录</div>`;
  } else {
    for (const p of recents) {
      const d = document.createElement("div");
      d.className = "recent-item";
      d.textContent = p;
      d.onclick = () => { input.value = p; input.focus(); };
      d.ondblclick = () => { input.value = p; submitWorkspaceSwitch(); };
      list.appendChild(d);
    }
  }
  modal.classList.add("show");
  browseWorkspace(noWs ? "" : cur, false);
  setTimeout(() => { input.focus(); input.select(); }, 30);
}

function closeWorkspaceModal() {
  document.getElementById("workspaceModal").classList.remove("show");
}

async function submitWorkspaceSwitch() {
  const input = document.getElementById("wsPathInput");
  const errEl = document.getElementById("wsError");
  const path = input.value.trim();
  if (!path) { errEl.textContent = "请输入文件夹路径"; return; }
  if (openTabs.some((t) => t.dirty) || isDirty) {
    if (!confirm("有文件尚未保存，切换文件夹会关闭所有标签并丢失未保存修改。确定继续吗？")) return;
  }
  const btn = document.getElementById("wsSwitchBtn");
  btn.disabled = true;
  errEl.textContent = "";
  try {
    const prevRoot = document.getElementById("rootPath").textContent;
    const res = await fetch("/api/workspace", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path }),
    });
    const data = await res.json();
    if (!res.ok) { errEl.textContent = data.error || "切换失败"; return; }
    if (prevRoot && prevRoot !== "加载中..." && prevRoot !== NO_WORKSPACE_LABEL) rememberWorkspace(prevRoot);
    rememberWorkspace(data.root);
    openTabs = [];
    modifiedSet.clear();
    collapsedDirs.clear();
    isDirty = false;
    closeRunDock();
    closeDiffModal();
    const si = document.getElementById("wsSearchInput");
    if (si) si.value = "";
    wsSearchSeq++;
    clearWsSearch();
    showEmptyEditor();
    workspaceOpen = !!data.root;
    document.getElementById("rootPath").textContent = data.root;
    if (Array.isArray(data.tree)) {
      document.getElementById("fileCount").textContent = countFiles(data.tree) + " 个文件";
      const treeBox = document.getElementById("fileTree");
      treeBox.innerHTML = "";
      treeBox.appendChild(renderTreeNodes(data.tree));
    } else {
      await loadTree();
    }
    currentSessionId = data.current_id || "";
    renderSessionMessages(data.ui_messages || [], data.session_usage || data.total_usage || {});
    renderSessionList(data.sessions || []);
    closeWorkspaceModal();
    showBanner("ok", "已切换工作文件夹：" + data.root, 4000);
  } catch (e) {
    errEl.textContent = "本地服务连接异常：" + e.message;
  } finally {
    btn.disabled = false;
  }
}

// ---------- 5c. 浏览磁盘与文件夹 ----------
let wsBrowseCurrent = "";
let wsBrowseParent = "";
let wsBrowseSeq = 0;

function renderWorkspacePills(data) {
  const box = document.getElementById("wsPills");
  if (!box) return;
  box.innerHTML = "";
  const mk = (label, target, active, title) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "ws-pill" + (active ? " active" : "");
    b.textContent = label;
    if (title) b.title = title;
    b.onclick = () => browseWorkspace(target);
    box.appendChild(b);
  };
  mk("💻 磁盘列表", "", !wsBrowseCurrent, "显示所有磁盘");
  for (const d of (data.drives || [])) {
    const active = wsBrowseCurrent && wsBrowseCurrent.toLowerCase().startsWith(d.path.toLowerCase());
    mk("💽 " + d.name, d.path, !!active);
  }
  for (const s of (data.shortcuts || [])) {
    const active = wsBrowseCurrent && wsBrowseCurrent.toLowerCase() === String(s.path).toLowerCase();
    mk(s.name, s.path, !!active, s.path);
  }
}

function setWorkspaceCrumb() {
  const el = document.querySelector("#wsCrumbPath > span");
  if (el) el.textContent = wsBrowseCurrent || "此电脑（磁盘列表）";
  const up = document.getElementById("wsUpBtn");
  if (up) up.disabled = !wsBrowseCurrent;
  const use = document.getElementById("wsUseBtn");
  if (use) use.disabled = !wsBrowseCurrent;
}

async function browseWorkspace(path, fillInput) {
  const seq = ++wsBrowseSeq;
  const list = document.getElementById("wsDirList");
  if (list) list.innerHTML = '<div class="ws-dir-msg">正在读取...</div>';
  try {
    const res = await fetch("/api/browse?path=" + encodeURIComponent(path || ""));
    const data = await res.json();
    if (seq !== wsBrowseSeq) return;
    if (!res.ok) {
      if (list) {
        list.innerHTML = "";
        const m = document.createElement("div");
        m.className = "ws-dir-msg err";
        m.textContent = (data.error || "无法打开该文件夹") + "（可点击“⬆ 上一级”或上方磁盘返回）";
        list.appendChild(m);
      }
      return;
    }
    wsBrowseCurrent = data.current || "";
    wsBrowseParent = data.parent || "";
    renderWorkspacePills(data);
    setWorkspaceCrumb();
    if (fillInput !== false && wsBrowseCurrent) {
      document.getElementById("wsPathInput").value = wsBrowseCurrent;
      document.getElementById("wsError").textContent = "";
    }
    if (!list) return;
    list.innerHTML = "";
    const dirs = data.dirs || [];
    if (!wsBrowseCurrent) {
      const head = document.createElement("div");
      head.className = "ws-dir-msg";
      head.textContent = "请选择磁盘或常用文件夹：";
      list.appendChild(head);
      for (const d of (data.drives || [])) list.appendChild(makeWorkspaceDirItem("💽", d.name, d.path));
      for (const s of (data.shortcuts || [])) list.appendChild(makeWorkspaceDirItem("⭐", s.name, s.path, s.path));
      return;
    }
    const files = data.files || [];
    if (!dirs.length && !files.length) {
      list.innerHTML = '<div class="ws-dir-msg">此文件夹是空的。可直接点击“✓ 使用当前文件夹”。</div>';
      return;
    }
    for (const d of dirs) list.appendChild(makeWorkspaceDirItem("📁", d.name, d.path));
    for (const f of files) list.appendChild(makeWorkspaceFileItem(f.name, f.path));
    if (data.truncated) {
      const m = document.createElement("div");
      m.className = "ws-dir-msg";
      m.textContent = "子文件夹过多，仅显示前 " + dirs.length + " 个；可在上方直接输入完整路径。";
      list.appendChild(m);
    }
    list.scrollTop = 0;
  } catch (e) {
    if (seq !== wsBrowseSeq) return;
    if (list) {
      list.innerHTML = "";
      const m = document.createElement("div");
      m.className = "ws-dir-msg err";
      m.textContent = "本地服务连接异常：" + e.message;
      list.appendChild(m);
    }
  }
}


function makeWorkspaceFileItem(name, path) {
  const d = document.createElement("div");
  d.className = "ws-dir-item ws-file-item";
  d.title = path;
  const ic = document.createElement("span");
  ic.className = "ws-dir-icon";
  ic.textContent = "📄";
  const nm = document.createElement("span");
  nm.textContent = name;
  d.appendChild(ic);
  d.appendChild(nm);
  return d;
}

function makeWorkspaceDirItem(icon, name, path, hint) {
  const d = document.createElement("div");
  d.className = "ws-dir-item";
  d.title = (hint || path) + " (单击进入)";
  const ic = document.createElement("span");
  ic.className = "ws-dir-icon";
  ic.textContent = icon;
  const nm = document.createElement("span");
  nm.textContent = name;
  d.appendChild(ic);
  d.appendChild(nm);
  if (hint) {
    const h = document.createElement("span");
    h.style.cssText = "margin-left:auto;font-size:11.5px;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;";
    h.textContent = hint;
    d.appendChild(h);
  }
  d.onclick = () => {
    document.getElementById("wsPathInput").value = path;
    browseWorkspace(path);
  };
  return d;
}

function browseWorkspaceUp() {
  if (!wsBrowseCurrent) return;
  browseWorkspace(wsBrowseParent || "");
}

function useBrowsedWorkspace() {
  if (!wsBrowseCurrent) return;
  document.getElementById("wsPathInput").value = wsBrowseCurrent;
  submitWorkspaceSwitch();
}

async function pickWorkspaceNative() {
  const btn = document.getElementById("wsNativeBtn");
  const errEl = document.getElementById("wsError");
  const input = document.getElementById("wsPathInput");
  btn.disabled = true;
  const old = btn.textContent;
  btn.textContent = "请在弹出的窗口中选择...";
  errEl.textContent = "";
  try {
    const res = await fetch("/api/browse-native", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ initial: input.value.trim() || wsBrowseCurrent || "" }),
    });
    const data = await res.json();
    if (data.path) {
      input.value = data.path;
      browseWorkspace(data.path, false);
      input.focus();
    } else if (data.error) {
      errEl.textContent = data.error;
    }
  } catch (e) {
    errEl.textContent = "无法打开系统选择框：" + e.message;
  } finally {
    btn.disabled = false;
    btn.textContent = old;
  }
}

document.getElementById("wsPathInput").addEventListener("keydown", (e) => {
  if (e.key === "Enter") { e.preventDefault(); submitWorkspaceSwitch(); }
});

window.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    closeDiffModal();
    closeWorkspaceModal();
  }
});

initTheme();
initAlmondBg();
loadModels(false);
initContact();
loadTree();
loadCurrentSession();
setInterval(pollCurrentFile, 2000);
// ===================== Word (.docx) 文档查看与编辑 =====================
const docxShell = document.getElementById("docxShell");
let docxSaving = false;
const DOCX_STYLE_CHOICES = [
  ["Normal", "正文"],
  ["Title", "标题"],
  ["Heading 1", "标题1"],
  ["Heading 2", "标题2"],
  ["Heading 3", "标题3"],
  ["Heading 4", "标题4"],
];

function hideDocxShell() {
  if (docxShell) { docxShell.classList.remove("active"); docxShell.innerHTML = ""; }
}

function docxStyleKind(style) {
  const s = String(style || "").trim().toLowerCase().replace(/\s+/g, "");
  if (s === "title" || s === "标题") return "title";
  const m = s.match(/^(?:heading|标题)(\d)$/);
  if (m) return "h" + Math.min(parseInt(m[1], 10), 4);
  return "body";
}

function docxStyleLabel(style) {
  const hit = DOCX_STYLE_CHOICES.find((c) => c[0] === style);
  if (hit) return hit[1];
  const k = docxStyleKind(style);
  if (k === "title") return "标题";
  if (k === "body") return style && style !== "Normal" ? style : "正文";
  return "标题" + k.slice(1);
}

function docxAutoResize(ta) {
  if (!ta) return;
  ta.style.height = "auto";
  ta.style.height = Math.max(ta.scrollHeight, 20) + "px";
}

function docxPrepareBlocks(blocks) {
  return (blocks || []).map((b) => {
    const c = Object.assign({}, b);
    c.deleted = false;
    c.isNew = false;
    if (c.type === "table") {
      c.rows = (b.rows || []).map((r) => r.slice());
      c.origRows = (b.rows || []).map((r) => r.slice());
    } else {
      c.type = "p";
      c.text = b.text || "";
      c.style = b.style || "Normal";
      c.origText = c.text;
      c.origStyle = c.style;
    }
    return c;
  });
}

function docxIsDirtyBlocks(blocks) {
  for (const b of blocks || []) {
    if (b.type === "table") {
      if (JSON.stringify(b.rows) !== JSON.stringify(b.origRows)) return true;
    } else if (b.isNew) {
      if (!b.deleted && (b.text || "").length) return true;
      if (!b.deleted) return true;
    } else if (b.deleted) {
      return true;
    } else if (b.text !== b.origText || b.style !== b.origStyle) {
      return true;
    }
  }
  return false;
}

function markDocxDirty(tab) {
  if (!tab) return;
  tab.dirty = docxIsDirtyBlocks(tab.docxBlocks);
  if (tab.path === currentFile) setDirty(tab.dirty);
  const db = document.getElementById("docxDirtyBadge");
  if (db) db.classList.toggle("show", !!tab.dirty);
  renderTabs();
}

async function openDocxFile(path, force) {
  const existing = findTab(path);
  if (existing && !force) {
    activateTab(path, true);
    return;
  }
  if (existing && force && existing.dirty && existing.kind === "docx") {
    activateTab(path, true);
    return;
  }
  const res = await fetch("/api/docx?path=" + encodeURIComponent(path));
  let data = {};
  try { data = await res.json(); } catch (_) {}
  if (!res.ok) {
    showBanner("err", data.error || "读取 Word 文档失败", 8000);
    return;
  }
  const tabObj = {
    path: data.path,
    kind: "docx",
    mtime: data.mtime,
    size: data.size,
    truncated: false,
    savedContent: "",
    content: "",
    dirty: false,
    tabular: false,
    hasBackup: !!data.has_backup,
    docxBlocks: docxPrepareBlocks(data.blocks),
    docxStyles: data.styles || [],
    paragraphCount: data.paragraph_count || 0,
    tableCount: data.table_count || 0,
    scrollTop: existing ? existing.scrollTop : 0,
  };
  if (existing) Object.assign(existing, tabObj);
  else openTabs.push(tabObj);
  activateTab(data.path, true);
}

function docxMakeBtn(text, title, cls, fn) {
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = text;
  if (title) b.title = title;
  if (cls) b.className = cls;
  b.onclick = fn;
  return b;
}

function showDocxTab(tab) {
  if (!docxShell) return;
  docxShell.innerHTML = "";
  docxShell.classList.add("active");

  const bar = document.createElement("div");
  bar.className = "docx-toolbar";
  const name = document.createElement("span");
  name.className = "docx-name";
  name.textContent = "📄 " + tabBasename(tab.path);
  name.title = tab.path;
  const stats = document.createElement("span");
  stats.className = "docx-stats";
  stats.id = "docxStats";
  stats.textContent = tab.paragraphCount + " 段落 · " + tab.tableCount + " 表格";
  const saveB = docxMakeBtn("💾 保存 Word", "保存到原 .docx 文件（Ctrl+S）", "primary", () => saveDocxTab());
  saveB.id = "docxSaveBtn";
  const addB = docxMakeBtn("+ 末尾添加段落", "在文档末尾添加一个新段落", "", () => docxAppendParagraph(tab));
  const aiB = docxMakeBtn("✦ 让 AI 读此文档", "把阅读此 Word 文档的请求填入右侧对话框", "", () => askAiAboutCurrentDocx());
  const dirtyB = document.createElement("span");
  dirtyB.className = "docx-dirty" + (tab.dirty ? " show" : "");
  dirtyB.id = "docxDirtyBadge";
  dirtyB.textContent = "未保存";
  bar.appendChild(name);
  bar.appendChild(stats);
  bar.appendChild(saveB);
  bar.appendChild(addB);
  bar.appendChild(aiB);
  bar.appendChild(dirtyB);
  docxShell.appendChild(bar);

  const canvas = document.createElement("div");
  canvas.className = "docx-canvas";
  canvas.id = "docxCanvas";
  canvas.addEventListener("scroll", () => { tab.scrollTop = canvas.scrollTop; hideFloatAskBtn(); });
  const page = document.createElement("div");
  page.className = "docx-page";
  page.id = "docxPage";
  canvas.appendChild(page);
  docxShell.appendChild(canvas);
  renderDocxBlocks(tab);
  canvas.scrollTop = tab.scrollTop || 0;
}

function renderDocxBlocks(tab) {
  const page = document.getElementById("docxPage");
  if (!page) return;
  const canvas = document.getElementById("docxCanvas");
  const keepScroll = canvas ? canvas.scrollTop : 0;
  page.innerHTML = "";
  const blocks = tab.docxBlocks || [];
  const visible = blocks.filter((b) => !b.deleted);
  if (!visible.length) {
    const empty = document.createElement("div");
    empty.className = "docx-empty";
    empty.textContent = "文档为空，点击上方「+ 末尾添加段落」开始输入。";
    page.appendChild(empty);
  }
  let pSeq = 0;
  let tSeq = 0;
  blocks.forEach((b, idx) => {
    if (b.deleted) return;
    if (b.type === "table") {
      tSeq += 1;
      const el = renderDocxTable(tab, b, idx);
      el.dataset.tNum = String(b.t_index != null ? b.t_index + 1 : tSeq);
      page.appendChild(el);
    } else {
      pSeq += 1;
      const el = renderDocxParagraph(tab, b, idx);
      el.dataset.pNum = String(pSeq);
      page.appendChild(el);
    }
  });
  const tail = document.createElement("div");
  tail.className = "docx-tail";
  tail.textContent = "+ 在末尾添加段落";
  tail.onclick = () => docxAppendParagraph(tab);
  page.appendChild(tail);
  requestAnimationFrame(() => {
    page.querySelectorAll("textarea").forEach((ta) => docxAutoResize(ta));
    if (canvas) canvas.scrollTop = keepScroll;
  });
}

function docxBindSaveKey(ta) {
  ta.addEventListener("keydown", (e) => {
    if ((e.ctrlKey || e.metaKey) && String(e.key).toLowerCase() === "s") {
      e.preventDefault();
      e.stopPropagation();
      saveDocxTab();
    }
  });
  ta.addEventListener("select", (e) => updateAskAiButton(e));
  ta.addEventListener("mouseup", (e) => setTimeout(() => updateAskAiButton(e), 0));
  ta.addEventListener("keyup", (e) => setTimeout(() => updateAskAiButton(e), 0));
}

function docxCellImages(b, ri, ci) {
  const ciAll = b ? b.cell_images : null;
  if (!ciAll) return [];
  let hit = null;
  if (Array.isArray(ciAll)) {
    const row = ciAll[ri];
    hit = Array.isArray(row) ? row[ci] : null;
  } else if (typeof ciAll === "object") {
    hit = ciAll[ri + "," + ci];
  }
  return Array.isArray(hit) ? hit.filter((im) => im && im.url) : [];
}

let docxLightboxEl = null;
function closeDocxLightbox() {
  if (docxLightboxEl) {
    docxLightboxEl.remove();
    docxLightboxEl = null;
  }
}
function openDocxLightbox(url, name) {
  closeDocxLightbox();
  const ov = document.createElement("div");
  ov.className = "docx-lightbox";
  ov.setAttribute("role", "dialog");
  const img = document.createElement("img");
  img.src = url;
  img.alt = name || "图片";
  img.onclick = (e) => e.stopPropagation();
  const closeB = document.createElement("button");
  closeB.type = "button";
  closeB.className = "docx-lightbox-close";
  closeB.textContent = "×";
  closeB.title = "关闭（Esc）";
  closeB.onclick = (e) => { e.stopPropagation(); closeDocxLightbox(); };
  ov.appendChild(img);
  ov.appendChild(closeB);
  if (name) {
    const cap = document.createElement("div");
    cap.className = "docx-lightbox-name";
    cap.textContent = name;
    ov.appendChild(cap);
  }
  ov.onclick = () => closeDocxLightbox();
  document.body.appendChild(ov);
  docxLightboxEl = ov;
}
window.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && docxLightboxEl) {
    e.preventDefault();
    e.stopPropagation();
    closeDocxLightbox();
  }
}, true);

function docxMakeImageList(images, extraClass) {
  const list = document.createElement("div");
  list.className = "docx-img-list" + (extraClass ? " " + extraClass : "");
  for (const im of images || []) {
    if (!im || !im.url) continue;
    const img = document.createElement("img");
    img.src = im.url;
    img.alt = im.name || "图片";
    img.className = "docx-inline-img";
    img.loading = "lazy";
    img.title = (im.name ? im.name + " · " : "") + "点击查看大图";
    img.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      openDocxLightbox(im.url, im.name || "");
    });
    img.addEventListener("error", () => {
      const tip = document.createElement("span");
      tip.className = "docx-img-badge";
      tip.textContent = "🖼 " + (im.name || "图片") + "（此图片格式无法在此预览，文件中仍保留）";
      img.replaceWith(tip);
    });
    list.appendChild(img);
  }
  return list;
}

function renderDocxParagraph(tab, b, idx) {
  const cls = () => "docx-block docx-p kind-" + docxStyleKind(b.style) + (b.isNew ? " is-new" : "");
  const row = document.createElement("div");
  row.className = cls();
  row.dataset.idx = String(idx);

  const side = document.createElement("div");
  side.className = "docx-side";
  const sel = document.createElement("select");
  sel.className = "docx-style-sel";
  sel.title = "段落样式：" + (b.style || "Normal");
  const choices = DOCX_STYLE_CHOICES.slice();
  if (b.style && !choices.some((c) => c[0] === b.style)) choices.push([b.style, docxStyleLabel(b.style)]);
  for (const c of choices) {
    const o = document.createElement("option");
    o.value = c[0];
    o.textContent = c[1];
    if (c[0] === b.style) o.selected = true;
    sel.appendChild(o);
  }
  side.appendChild(sel);

  const main = document.createElement("div");
  main.className = "docx-main";
  const ta = document.createElement("textarea");
  ta.className = "docx-text";
  ta.rows = 1;
  ta.spellcheck = false;
  ta.value = b.text || "";
  ta.placeholder = b.isNew ? "输入新段落..." : "";
  ta.addEventListener("input", () => {
    b.text = ta.value;
    docxAutoResize(ta);
    markDocxDirty(tab);
  });
  docxBindSaveKey(ta);
  sel.onchange = () => {
    b.style = sel.value;
    row.className = cls();
    sel.title = "段落样式：" + b.style;
    docxAutoResize(ta);
    markDocxDirty(tab);
  };
  main.appendChild(ta);
  const pImgs = Array.isArray(b.images) ? b.images.filter((im) => im && im.url) : [];
  if (pImgs.length) {
    main.appendChild(docxMakeImageList(pImgs));
  } else if (b.has_image) {
    const badge = document.createElement("span");
    badge.className = "docx-img-badge";
    badge.textContent = "🖼 含内嵌图片或图形（保存时保留）";
    main.appendChild(badge);
  }

  const acts = document.createElement("div");
  acts.className = "docx-acts";
  acts.appendChild(docxMakeBtn("+ 下方插段", "在此段下方插入一个新段落", "", () => docxInsertParagraphAfter(tab, idx)));
  acts.appendChild(docxMakeBtn("🗑 删除", "删除此段", "danger", () => docxDeleteParagraph(tab, idx)));

  row.appendChild(side);
  row.appendChild(main);
  row.appendChild(acts);
  return row;
}

function renderDocxTable(tab, b, idx) {
  const wrap = document.createElement("div");
  wrap.className = "docx-block docx-table";
  wrap.dataset.idx = String(idx);
  const label = document.createElement("div");
  label.className = "docx-table-label";
  const ncols = (b.rows || []).reduce((m, r) => Math.max(m, r.length), 0);
  label.textContent = "表格 " + (b.t_index != null ? b.t_index + 1 : "") + " · " + (b.rows || []).length + " 行 × " + ncols + " 列";
  wrap.appendChild(label);
  const scroll = document.createElement("div");
  scroll.className = "docx-table-scroll";
  const table = document.createElement("table");
  (b.rows || []).forEach((r, ri) => {
    const tr = document.createElement("tr");
    r.forEach((cellText, ci) => {
      const td = document.createElement(ri === 0 ? "th" : "td");
      const ta = document.createElement("textarea");
      ta.className = "docx-cell";
      ta.rows = 1;
      ta.spellcheck = false;
      ta.value = cellText == null ? "" : String(cellText);
      ta.addEventListener("input", () => {
        b.rows[ri][ci] = ta.value;
        docxAutoResize(ta);
        markDocxDirty(tab);
      });
      docxBindSaveKey(ta);
      td.appendChild(ta);
      const cImgs = docxCellImages(b, ri, ci);
      if (cImgs.length) td.appendChild(docxMakeImageList(cImgs, "docx-cell-img-list"));
      tr.appendChild(td);
    });
    table.appendChild(tr);
  });
  scroll.appendChild(table);
  wrap.appendChild(scroll);
  return wrap;
}

function docxFocusBlock(idx) {
  requestAnimationFrame(() => {
    const page = document.getElementById("docxPage");
    if (!page) return;
    const el = page.querySelector('.docx-block[data-idx="' + idx + '"] textarea');
    if (el) { el.focus(); el.scrollIntoView({ block: "nearest" }); }
  });
}

function docxInsertParagraphAfter(tab, idx) {
  const blocks = tab.docxBlocks || (tab.docxBlocks = []);
  const ref = idx >= 0 ? blocks[idx] : null;
  const st = (ref && ref.type === "p" && docxStyleKind(ref.style) === "body") ? ref.style : "Normal";
  const nb = { type: "p", p_index: null, isNew: true, deleted: false, text: "", style: st, has_image: false, origText: "", origStyle: st };
  blocks.splice(idx + 1, 0, nb);
  renderDocxBlocks(tab);
  markDocxDirty(tab);
  docxFocusBlock(idx + 1);
}

function docxAppendParagraph(tab) {
  const blocks = tab.docxBlocks || (tab.docxBlocks = []);
  docxInsertParagraphAfter(tab, blocks.length - 1);
}

function docxDeleteParagraph(tab, idx) {
  const b = tab.docxBlocks[idx];
  if (!b || b.type !== "p") return;
  if (b.has_image && !confirm("这一段含有内嵌图片，删除该段会连同图片一起删除。确定删除吗？")) return;
  if (b.isNew) tab.docxBlocks.splice(idx, 1);
  else b.deleted = true;
  renderDocxBlocks(tab);
  markDocxDirty(tab);
}

function docxPayloadBlocks(tab) {
  return (tab.docxBlocks || []).map((b) => {
    if (b.type === "table") return { type: "table", t_index: b.t_index, rows: b.rows };
    if (b.isNew) return { type: "p", p_index: null, text: b.text || "", style: b.style || "Normal", deleted: !!b.deleted };
    return { type: "p", p_index: b.p_index, text: b.text || "", style: b.style || "Normal", deleted: !!b.deleted };
  });
}

async function saveDocxTab() {
  const tab = findTab(currentFile);
  if (!tab || tab.kind !== "docx" || docxSaving) return;
  docxSaving = true;
  const btn = document.getElementById("docxSaveBtn");
  if (btn) { btn.disabled = true; btn.textContent = "保存中..."; }
  try {
    const res = await fetch("/api/docx/save", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: tab.path, blocks: docxPayloadBlocks(tab) }),
    });
    let data = {};
    try { data = await res.json(); } catch (_) {}
    if (!res.ok) {
      showBanner("err", "保存 Word 失败：" + (data.error || "未知错误"), 8000);
      return;
    }
    const canvas = document.getElementById("docxCanvas");
    tab.scrollTop = canvas ? canvas.scrollTop : 0;
    tab.docxBlocks = docxPrepareBlocks(data.blocks);
    tab.paragraphCount = data.paragraph_count || 0;
    tab.tableCount = data.table_count || 0;
    tab.mtime = data.mtime;
    tab.size = data.size;
    tab.hasBackup = !!data.has_backup;
    tab.dirty = false;
    currentMtime = data.mtime;
    if (tab.path === currentFile) {
      setDirty(false);
      renderDocxBlocks(tab);
      const c2 = document.getElementById("docxCanvas");
      if (c2) c2.scrollTop = tab.scrollTop || 0;
      const st = document.getElementById("docxStats");
      if (st) st.textContent = tab.paragraphCount + " 段落 · " + tab.tableCount + " 表格";
      const db = document.getElementById("docxDirtyBadge");
      if (db) db.classList.remove("show");
      document.getElementById("previewMeta").innerHTML = '<span class="live-dot"></span>' + fmtSize(tab.size) + " · 更新于 " + new Date(tab.mtime * 1000).toLocaleTimeString();
    }
    renderTabs();
    loadTree();
    const s = data.stats || {};
    showBanner("ok", "已保存 " + tab.path + "（修改 " + (s.edited || 0) + " 段 · 新增 " + (s.inserted || 0) + " 段 · 删除 " + (s.deleted || 0) + " 段 · 表格单元格 " + (s.cells || 0) + " 处）", 4000);
  } catch (e) {
    showBanner("err", "保存 Word 失败：本地服务连接异常（" + e.message + "）", 6000);
  } finally {
    docxSaving = false;
    const b2 = document.getElementById("docxSaveBtn");
    if (b2) { b2.disabled = false; b2.textContent = "💾 保存 Word"; }
  }
}

function askAiAboutCurrentDocx() {
  const tab = findTab(currentFile);
  if (!tab || tab.kind !== "docx") return;
  const ta = document.getElementById("promptInput");
  const ref = "请阅读 Word 文档 `" + tab.path + "`，并概括它的主要内容：";
  ta.value = ta.value.trim() ? (ta.value.trimEnd() + "\n" + ref + " ") : (ref + " ");
  ta.focus();
  ta.setSelectionRange(ta.value.length, ta.value.length);
}

</script>
</body>
</html>
"""
