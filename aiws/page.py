# -*- coding: utf-8 -*-
"""Frontend HTML/CSS/JS served by the local server."""
from __future__ import annotations

import runpy
from pathlib import Path

# Reuse the complete page that was protected before the icon update.  The base
# template is intentionally not modified: only the requested sorting control
# and its script are added to the final HTML string.
_TEMPLATE = Path(__file__).resolve().with_name("page.before-icon.py")
_base = runpy.run_path(str(_TEMPLATE))
_HTML_PAGE = _base["HTML_PAGE"]

_SEARCH_INPUT = '<input type="search" id="wsSearchInput" placeholder="搜索文件名或代码内容..." autocomplete="off" spellcheck="false" />'
_SORT_BUTTON = _SEARCH_INPUT + '''
        <button type="button" class="file-sort-btn" id="fileTypeSortBtn" onclick="toggleFileTypeSort()"
                title="一键把每个文件夹里相同扩展名的文件归拢到一起（文件夹仍在前面，同类型内按名称排序）；顺序会保存，之后仍可拖动文件微调">按类型分组</button>'''
if _SEARCH_INPUT not in _HTML_PAGE:
    raise RuntimeError("文件目录搜索框不存在，无法接入按类型排序按钮")

_HTML_PAGE = _HTML_PAGE.replace(_SEARCH_INPUT, _SORT_BUTTON, 1)
_HTML_PAGE = _HTML_PAGE.replace(
    '<div class="ws-search-wrap">',
    '<div class="ws-search-wrap has-file-sort">',
    1,
)

_SORT_CSS = r'''
  /* 文件类型排序：仅调整目录显示，不移动磁盘文件。 */
  .file-sort-btn {
    flex: 0 0 auto; white-space: nowrap; font-family: inherit; font-size: 11px;
    line-height: 1.4; padding: 4px 7px; border-radius: 7px; cursor: pointer;
    border: 1px solid var(--border); background: var(--panel); color: var(--muted);
  }
  .file-sort-btn:hover, .file-sort-btn.active {
    color: var(--accent-fg); border-color: var(--accent-border); background: var(--accent-soft);
  }
  .file-sort-btn.active { font-weight: 600; }
  #paneLeft .ws-search-wrap.has-file-sort { display: flex; align-items: center; gap: 5px; }
  #paneLeft .ws-search-wrap.has-file-sort input { flex: 1; min-width: 0; }
'''
_HTML_PAGE = _HTML_PAGE.replace("</head>", "<style>" + _SORT_CSS + "</style>\n</head>", 1)

from aiws.file_type_sort import FILE_SORT_JS
HTML_PAGE = _HTML_PAGE.replace("</body>", "<script>" + FILE_SORT_JS + "</script>\n</body>", 1)

# ---------------------------------------------------------------------------
# 右栏整体收起 / 展开：与左栏的 setLeftCollapsed + left-rail 做法对称。
# 基础模板 page.before-icon.py 不改动，只在最终 HTML 字符串上接入。
# ---------------------------------------------------------------------------
def _aiws_inject_once(html: str, old: str, new: str) -> str:
    if html.count(old) != 1:
        raise RuntimeError("右栏伸缩接入失败，页面结构与预期不符：" + old[:60])
    return html.replace(old, new, 1)


_RIGHT_FONT_BTN = '<button type="button" class="fs-btn" onclick="changePaneFont(\'right\', 1)" title="放大右栏字体">A+</button>'
HTML_PAGE = _aiws_inject_once(
    HTML_PAGE,
    _RIGHT_FONT_BTN,
    _RIGHT_FONT_BTN + '\n          <button type="button" class="pane-collapse-btn" id="rightCollapseBtn" onclick="setRightCollapsed(true)" title="弹下：收起整个右栏">▶</button>',
)

HTML_PAGE = _aiws_inject_once(
    HTML_PAGE,
    '    </section>\n  </div>\n\n  <div class="modal-overlay" id="diffModal"',
    '    </section>\n\n    <div class="right-rail" id="rightRail" onclick="setRightCollapsed(false)" title="弹出：展开右栏">\n      <button type="button" tabindex="-1">◀ 展开右栏</button>\n    </div>\n  </div>\n\n  <div class="modal-overlay" id="diffModal"',
)

_RIGHT_COLLAPSE_CSS = r'''
  /* 右栏整体收起 / 展开（与左栏 left-rail 对称） */
  .right-rail {
    display: none; flex: 0 0 26px; flex-direction: column; align-items: center;
    padding-top: 8px; gap: 8px; background: var(--panel); border-left: 1px solid var(--border);
    cursor: pointer; user-select: none;
  }
  .right-rail:hover { background: var(--hover-bg); }
  .right-rail button {
    writing-mode: vertical-rl; font-size: 12px; padding: 8px 2px; border: none; background: transparent;
    color: var(--muted); cursor: pointer; letter-spacing: 2px;
  }
  .right-rail:hover button { color: var(--accent-fg); }
  .workspace.right-collapsed #paneRight, .workspace.right-collapsed #resizerRight { display: none !important; }
  .workspace.right-collapsed .right-rail { display: flex; }
'''
HTML_PAGE = _aiws_inject_once(HTML_PAGE, "</head>", "<style>" + _RIGHT_COLLAPSE_CSS + "</style>\n</head>")

# 右栏收起时 paneRight 为 display:none，量到的宽度是 0；与左栏一样改用样式里记下的宽度，
# 这样拖动左分隔条、双击复位、窗口缩放或保存宽度时，都不会把右栏原来的宽度丢掉。
for _old, _new in [
    (
        'right: Math.round(right.getBoundingClientRect().width),',
        'right: Math.round(ws.classList.contains("right-collapsed") ? paneIntendedRightWidth() : right.getBoundingClientRect().width),',
    ),
    (
        '      const startR = right.getBoundingClientRect().width;',
        '      const startR = ws.classList.contains("right-collapsed") ? paneIntendedRightWidth() : right.getBoundingClientRect().width;',
    ),
    (
        '      if (side === "left") applyWidths(DEF_LEFT, right.getBoundingClientRect().width);\n      else applyWidths(left.getBoundingClientRect().width, DEF_RIGHT);',
        '      if (side === "left") applyWidths(DEF_LEFT, ws.classList.contains("right-collapsed") ? paneIntendedRightWidth() : right.getBoundingClientRect().width);\n      else applyWidths(ws.classList.contains("left-collapsed") ? paneIntendedLeftWidth() : left.getBoundingClientRect().width, DEF_RIGHT);',
    ),
    (
        '    applyWidths(lwNow, right.getBoundingClientRect().width);',
        '    applyWidths(lwNow, ws.classList.contains("right-collapsed") ? paneIntendedRightWidth() : right.getBoundingClientRect().width);',
    ),
]:
    HTML_PAGE = _aiws_inject_once(HTML_PAGE, _old, _new)

_RIGHT_COLLAPSE_JS = r'''
/* ===== 右栏整体收起 / 展开（与左栏 setLeftCollapsed 对称） ===== */
function paneIntendedRightWidth() {
  const right = document.getElementById("paneRight");
  const m = /([\d.]+)px/.exec((right && right.style.flex) || "");
  if (m) return Number(m[1]);
  const w = right ? right.getBoundingClientRect().width : 0;
  return w > 0 ? w : 420;
}

function setRightCollapsed(collapsed) {
  const ws = document.querySelector(".workspace");
  if (!ws) return;
  ws.classList.toggle("right-collapsed", !!collapsed);
  try { localStorage.setItem("aiws_right_collapsed", collapsed ? "1" : "0"); } catch (e) {}
}

(function restoreRightCollapsed() {
  try {
    if (localStorage.getItem("aiws_right_collapsed") === "1") {
      const ws = document.querySelector(".workspace");
      if (ws) ws.classList.add("right-collapsed");
    }
  } catch (e) {}
})();
'''
HTML_PAGE = _aiws_inject_once(HTML_PAGE, "</body>", "<script>" + _RIGHT_COLLAPSE_JS + "</script>\n</body>")


# ---------------------------------------------------------------------------
# 单条对话消息删除：每条用户消息和 AI 回复下方加“✕ 删除”按钮。
# 后端接口 /api/message/delete 同步更新会话文件中的界面记录和模型记忆。
# ---------------------------------------------------------------------------
_MSG_DELETE_CSS = r'''
  /* 单条对话消息删除按钮 */
  .msg-delete-btn {
    font-family: inherit; font-size: 11px; line-height: 1.4;
    padding: 0 7px; border-radius: 999px; cursor: pointer;
    background: transparent; color: var(--muted); border: 1px solid transparent;
    opacity: 0.55; user-select: none;
  }
  .msg:hover > .msg-delete-btn, .msg-delete-btn:focus-visible { opacity: 1; }
  .msg-delete-btn:hover { color: var(--err); border-color: var(--err-border); background: var(--err-soft); opacity: 1; }
  .msg-delete-btn:disabled { opacity: 0.3; cursor: not-allowed; }
  .msg.user > .msg-delete-btn { align-self: flex-end; }
  .msg.bot > .msg-delete-btn, .msg.err > .msg-delete-btn { align-self: flex-start; margin-left: 4px; }
  #paneRight .msg-delete-btn { font-size: calc(var(--rfs) - 3px); }
'''
HTML_PAGE = _aiws_inject_once(HTML_PAGE, "</head>", "<style>" + _MSG_DELETE_CSS + "</style>\n</head>")

_MSG_DELETE_JS = r'''
/* ===== 单条对话消息删除（用户消息和 AI 回复都可以删） ===== */
// 对话记录不存在 localStorage：界面记录 UI_MESSAGES 和模型记忆 MESSAGES 都由后端保存在
// 当前工作文件夹 sessions/<会话>.json 里。删除已保存的消息时调用 /api/message/delete，
// 后端同时更新两份记录并写回会话文件，所以刷新页面和下一轮对话都会反映删除。
// 欢迎语、出错提示、压缩提示这类没有保存的消息，只从界面上移除。
(function () {
  var knownUiCount = 0;
  var deleting = false;

  function chatLogEl() { return document.getElementById("chatLog"); }
  function chatMsgs() {
    var log = chatLogEl();
    return log ? Array.prototype.slice.call(log.querySelectorAll(":scope > .msg")) : [];
  }
  function isBusy() {
    if (typeof sending !== "undefined" && sending) return true;
    var cb = document.getElementById("compressBtn");
    return !!(cb && cb.disabled) || deleting;
  }
  function setStatus(text) {
    var el = document.getElementById("chatStatus");
    if (el) el.textContent = text;
  }

  function ensureDeleteButton(div) {
    if (!div || div.nodeType !== 1 || !div.classList.contains("msg")) return;
    if (div.querySelector(":scope > .msg-delete-btn")) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "msg-delete-btn";
    btn.textContent = "✕ 删除";
    btn.title = "删除这条消息";
    btn.setAttribute("aria-label", "删除这条消息");
    btn.addEventListener("mousedown", function (e) { e.preventDefault(); });
    btn.addEventListener("click", function (e) {
      e.preventDefault();
      e.stopPropagation();
      deleteChatMessageEl(div);
    });
    div.appendChild(btn);
  }

  function refreshDeleteButtons() {
    var busy = isBusy();
    chatMsgs().forEach(function (div) {
      ensureDeleteButton(div);
      var btn = div.querySelector(":scope > .msg-delete-btn");
      if (!btn) return;
      var loading = div.classList.contains("bot") && (div.textContent || "").indexOf("正在请求模型") !== -1
        && !div.dataset.uiIndex;
      btn.disabled = busy || loading;
      btn.title = (busy || loading) ? "AI 正在回复中，请稍后再删除" : "删除这条消息";
    });
  }

  function stampRendered(uiMessages) {
    var list = uiMessages || [];
    knownUiCount = list.length;
    if (!list.length) { refreshDeleteButtons(); return; }
    var msgs = chatMsgs();
    for (var i = 0; i < msgs.length && i < list.length; i++) {
      msgs[i].dataset.uiIndex = String(i);
      msgs[i].dataset.uiRole = list[i].role === "user" ? "user" : "bot";
    }
    refreshDeleteButtons();
  }

  // 发送完成后，把新保存的一问一答对应到界面上的消息
  function stampAfterSend(before) {
    fetch("/api/session/current").then(function (r) { return r.json(); }).then(function (data) {
      var ui = data.ui_messages || [];
      if (data.id) currentSessionId = data.id;
      if (ui.length === before + 2) {
        var msgs = chatMsgs();
        var botEl = null, userEl = null;
        for (var i = msgs.length - 1; i >= 0; i--) {
          var d = msgs[i];
          if (d.dataset.uiIndex !== undefined) continue;
          if (!botEl && d.classList.contains("bot")) { botEl = d; continue; }
          if (botEl && !userEl && d.classList.contains("user")) { userEl = d; break; }
        }
        if (userEl && botEl && ui[before] && ui[before].role === "user") {
          userEl.dataset.uiIndex = String(before);
          userEl.dataset.uiRole = "user";
          botEl.dataset.uiIndex = String(before + 1);
          botEl.dataset.uiRole = "bot";
        }
      }
      knownUiCount = ui.length;
      refreshDeleteButtons();
    }).catch(function () { refreshDeleteButtons(); });
  }

  function showEmptyIfNeeded() {
    var log = chatLogEl();
    if (log && !log.querySelector(":scope > .msg") && typeof renderWelcome === "function") {
      renderWelcome();
    }
  }

  function deleteChatMessageEl(div) {
    if (!div || !div.parentNode) return;
    if (isBusy()) { setStatus("AI 正在回复中，请稍后再删除"); return; }
    var idx = div.dataset.uiIndex;
    if (idx === undefined) {
      div.remove();
      showEmptyIfNeeded();
      refreshDeleteButtons();
      return;
    }
    deleting = true;
    refreshDeleteButtons();
    fetch("/api/message/delete", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        index: Number(idx),
        role: div.dataset.uiRole || "",
        session_id: (typeof currentSessionId !== "undefined" && currentSessionId) ? currentSessionId : ""
      })
    }).then(function (res) {
      return res.json().then(function (data) { return { ok: res.ok, data: data }; });
    }).then(function (r) {
      if (!r.ok) {
        setStatus((r.data && r.data.error) || "删除失败");
        return;
      }
      if (r.data.id !== undefined) currentSessionId = r.data.id || "";
      renderSessionMessages(r.data.ui_messages || [], r.data.session_usage || r.data.total_usage || {});
      if (r.data.sessions && typeof renderSessionList === "function") renderSessionList(r.data.sessions);
      setStatus("已删除这条消息");
    }).catch(function (e) {
      setStatus("删除失败：本地服务连接异常");
    }).then(function () {
      deleting = false;
      refreshDeleteButtons();
    });
  }
  window.deleteChatMessageEl = deleteChatMessageEl;

  if (typeof renderSessionMessages === "function") {
    var origRender = renderSessionMessages;
    renderSessionMessages = function (uiMessages, totalUsage) {
      var ret = origRender.apply(this, arguments);
      stampRendered(uiMessages);
      return ret;
    };
  }
  if (typeof sendPrompt === "function") {
    var origSend = sendPrompt;
    sendPrompt = async function () {
      var before = knownUiCount;
      try {
        return await origSend.apply(this, arguments);
      } finally {
        stampAfterSend(before);
      }
    };
  }
  if (typeof resetChat === "function") {
    var origReset = resetChat;
    resetChat = async function () {
      var ret = await origReset.apply(this, arguments);
      knownUiCount = 0;
      chatMsgs().forEach(function (d) { delete d.dataset.uiIndex; delete d.dataset.uiRole; });
      refreshDeleteButtons();
      return ret;
    };
  }

  var log = chatLogEl();
  if (log && typeof MutationObserver !== "undefined") {
    new MutationObserver(function () { refreshDeleteButtons(); }).observe(log, { childList: true });
  }
  var sendBtn = document.getElementById("sendBtn");
  if (sendBtn && typeof MutationObserver !== "undefined") {
    new MutationObserver(function () { refreshDeleteButtons(); }).observe(sendBtn, { attributes: true, attributeFilter: ["disabled"] });
  }
  // 页面启动时已经渲染过当前会话，这里补上序号
  fetch("/api/session/current").then(function (r) { return r.json(); }).then(function (data) {
    var ui = data.ui_messages || [];
    var msgs = chatMsgs();
    var already = msgs.some(function (d) { return d.dataset.uiIndex !== undefined; });
    if (!already) stampRendered(ui);
    else refreshDeleteButtons();
  }).catch(function () { refreshDeleteButtons(); });
})();
'''
HTML_PAGE = _aiws_inject_once(HTML_PAGE, "</body>", "<script>" + _MSG_DELETE_JS + "</script>\n</body>")


# ---------------------------------------------------------------------------
# 左侧文件栏拖拽排序的视觉反馈（插入位置指示线、正在拖动的文件）
# ---------------------------------------------------------------------------
_FILE_DRAG_CSS = r'''
  .tree-item.file-dragging { opacity: 0.45; }
  .tree-item.file-drop-before, .tree-item.file-drop-after { position: relative; }
  .tree-item.file-drop-before::before, .tree-item.file-drop-after::after {
    content: ""; position: absolute; left: 6px; right: 6px; height: 2px;
    background: var(--accent); border-radius: 2px; pointer-events: none;
    box-shadow: 0 0 0 1px var(--accent-soft);
  }
  .tree-item.file-drop-before::before { top: -1px; }
  .tree-item.file-drop-after::after { bottom: -1px; }
  body.file-reordering { cursor: grabbing !important; user-select: none !important; }
  body.file-reordering .tree-item { cursor: grabbing !important; }
  #fileTree .tree-item { -webkit-user-drag: none; }
'''
HTML_PAGE = _aiws_inject_once(HTML_PAGE, "</head>", "<style>" + _FILE_DRAG_CSS + "</style>\n</head>")


# ---------------------------------------------------------------------------
# 去除杏花主题和杏花背景：基础模板 page.before-icon.py 不改动，只在最终 HTML 字符串上移除。
# 之前保存过“杏花”主题或打开过“杏花背景”的浏览器，会自动回到默认的暖纸主题、普通背景。
# ---------------------------------------------------------------------------
def _aiws_remove_block(html: str, start: str, end: str) -> str:
    if html.count(start) != 1:
        raise RuntimeError("去除杏花样式失败，页面结构与预期不符：" + start[:60])
    i = html.index(start)
    j = html.find(end, i)
    if j < 0:
        raise RuntimeError("去除杏花样式失败，找不到结束位置：" + end[:60])
    return html[:i] + html[j:]


HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    "  /* ===== 杏花主题（梵高《杏花》",
    "  * { box-sizing: border-box; }",
)
HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    "  /* ===== 可选的梵高《杏花》背景",
    "</style>",
)
HTML_PAGE = _aiws_inject_once(HTML_PAGE, '          <option value="almond">杏花</option>\n', "")
HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    '      <label class="theme-picker almond-bg-toggle" id="almondBgLabel"',
    '      <div class="model-picker"',
)
HTML_PAGE = _aiws_inject_once(
    HTML_PAGE,
    'const valid = ["warm", "dark", "academic", "almond"].includes(name) ? name : "warm";',
    'const valid = ["warm", "dark", "academic"].includes(name) ? name : "warm";\n'
    '  try { if (localStorage.getItem("kimi_web_theme") === "almond") localStorage.setItem("kimi_web_theme", "warm"); } catch (e) {}',
)
HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    "// ===== 可选的杏花背景：默认关闭，选择记在 localStorage =====",
    "const CHART_COLORS =",
)
HTML_PAGE = _aiws_inject_once(HTML_PAGE, "\ninitAlmondBg();", "")
HTML_PAGE = _aiws_inject_once(
    HTML_PAGE,
    "</body>",
    "<script>try { localStorage.removeItem(\"aiws_almond_bg\"); } catch (e) {}</script>\n</body>",
)



# ---------------------------------------------------------------------------
# 去除左上角联系方式（邮箱）入口：基础模板 page.before-icon.py 不改动，只在最终 HTML 字符串上移除。
# ---------------------------------------------------------------------------
def _aiws_drop_once(html: str, old: str, new: str = "") -> str:
    if html.count(old) != 1:
        raise RuntimeError("去除联系方式入口失败，页面结构与预期不符：" + old[:60])
    return html.replace(old, new, 1)


HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    "  .contact-pill {\n",
    "  .root-path {\n",
)
HTML_PAGE = _aiws_drop_once(
    HTML_PAGE,
    ':root[data-theme="academic"] .topbar button:not(.refresh-models):not(.contact-pill) {',
    ':root[data-theme="academic"] .topbar button:not(.refresh-models) {',
)
HTML_PAGE = _aiws_drop_once(
    HTML_PAGE,
    ':root[data-theme="academic"] .topbar button:not(.refresh-models):not(.contact-pill):hover {',
    ':root[data-theme="academic"] .topbar button:not(.refresh-models):hover {',
)
HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    '      <button type="button" class="contact-pill" id="contactPill"',
    '      <span class="root-path" id="rootPath"',
)
HTML_PAGE = _aiws_remove_block(
    HTML_PAGE,
    "const DEFAULT_CONTACT = __DEFAULT_CONTACT__;",
    "let voiceRec = null;",
)
HTML_PAGE = _aiws_drop_once(HTML_PAGE, "\ninitContact();", "")
HTML_PAGE = _aiws_drop_once(
    HTML_PAGE,
    "</body>",
    "<script>try { localStorage.removeItem(\"kimi_web_contact\"); } catch (e) {}</script>\n</body>",
)
