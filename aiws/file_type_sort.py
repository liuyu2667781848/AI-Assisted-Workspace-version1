# -*- coding: utf-8 -*-
"""左侧文件栏：拖拽调整文件显示顺序、一键按类型分组；顺序保存在后端（按工作文件夹）。"""

FILE_SORT_JS = r'''
// 只调整文件栏里的显示顺序，不移动、重命名或修改磁盘上的文件。
// 顺序按文件夹分别保存到后端：<工作文件夹>/sessions/.aiws_file_order.json
(function () {
  var drag = null;
  var suppressClickUntil = 0;
  var saveQueue = Promise.resolve();

  function treeEl() { return document.getElementById("fileTree"); }

  function rowOf(node) {
    return node && node.classList && node.classList.contains("tree-item") ? node : null;
  }
  function isDirRow(row) {
    var first = row && row.firstElementChild;
    return !!first && (first.textContent || "").indexOf("📁") !== -1;
  }
  function rowPath(row) {
    var label = row && row.querySelector(".name");
    return label ? (label.getAttribute("title") || label.textContent.trim()) : "";
  }
  function rowName(row) {
    var label = row && row.querySelector(".name");
    return label ? label.textContent.trim() : "";
  }
  function parentDirOf(path) {
    var i = path.lastIndexOf("/");
    return i < 0 ? "" : path.slice(0, i);
  }
  function fileRowsIn(container) {
    var out = [];
    if (!container) return out;
    for (var i = 0; i < container.children.length; i++) {
      var row = rowOf(container.children[i]);
      if (row && !isDirRow(row)) out.push(row);
    }
    return out;
  }

  function clearMarks() {
    var tree = treeEl();
    if (!tree) return;
    tree.querySelectorAll(".file-drop-before, .file-drop-after, .file-dragging").forEach(function (x) {
      x.classList.remove("file-drop-before", "file-drop-after", "file-dragging");
    });
  }

  function dropTarget(container, clientY, srcRow) {
    var rows = fileRowsIn(container);
    if (!rows.length) return null;
    for (var i = 0; i < rows.length; i++) {
      var r = rows[i].getBoundingClientRect();
      if (clientY < r.top + r.height / 2) return { el: rows[i], after: false };
    }
    return { el: rows[rows.length - 1], after: true };
  }

  function postJSON(url, body) {
    return fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body || {})
    }).then(function (res) {
      return res.json().then(function (data) {
        if (!res.ok) throw new Error((data && data.error) || "保存失败");
        return data;
      });
    });
  }

  function saveContainerOrder(container) {
    var rows = fileRowsIn(container);
    if (!rows.length) return Promise.resolve();
    var dir = parentDirOf(rowPath(rows[0]));
    var names = rows.map(rowName);
    saveQueue = saveQueue.then(function () {
      return postJSON("/api/file-order", { dir: dir, files: names });
    }).catch(function (e) {
      console.warn("保存文件顺序失败", e);
    });
    return saveQueue;
  }

  function onPointerDown(ev) {
    if (ev.button !== 0 || !ev.isPrimary) return;
    if (ev.target.closest && ev.target.closest(".tree-actions")) return;
    var row = ev.target.closest ? ev.target.closest(".tree-item") : null;
    var tree = treeEl();
    if (!row || !tree || !tree.contains(row) || isDirRow(row)) return;
    drag = {
      row: row,
      container: row.parentElement,
      pointerId: ev.pointerId,
      startX: ev.clientX,
      startY: ev.clientY,
      active: false,
      target: null
    };
  }

  function onPointerMove(ev) {
    if (!drag || ev.pointerId !== drag.pointerId) return;
    if (!drag.active) {
      if (Math.abs(ev.clientX - drag.startX) < 5 && Math.abs(ev.clientY - drag.startY) < 5) return;
      drag.active = true;
      document.body.classList.add("file-reordering");
      drag.row.classList.add("file-dragging");
    }
    ev.preventDefault();
    clearMarks();
    drag.row.classList.add("file-dragging");
    var t = dropTarget(drag.container, ev.clientY, drag.row);
    drag.target = t;
    if (t && t.el !== drag.row) t.el.classList.add(t.after ? "file-drop-after" : "file-drop-before");
    var tree = treeEl();
    if (tree) {
      var box = tree.getBoundingClientRect();
      if (ev.clientY < box.top + 22) tree.scrollTop -= 10;
      else if (ev.clientY > box.bottom - 22) tree.scrollTop += 10;
    }
  }

  function finishDrag(ev, cancelled) {
    var st = drag;
    drag = null;
    if (!st || !st.active) return;
    document.body.classList.remove("file-reordering");
    clearMarks();
    suppressClickUntil = Date.now() + 300;
    if (cancelled) return;
    var t = st.target;
    if (!t || t.el === st.row) return;
    if (t.el.parentElement !== st.container || st.row.parentElement !== st.container) return;
    if (t.after) t.el.insertAdjacentElement("afterend", st.row);
    else t.el.insertAdjacentElement("beforebegin", st.row);
    saveContainerOrder(st.container);
  }

  function onClickCapture(ev) {
    if (Date.now() < suppressClickUntil) {
      var tree = treeEl();
      if (tree && tree.contains(ev.target)) {
        ev.stopPropagation();
        ev.preventDefault();
      }
    }
  }

  // 一键按类型分组：后端对每个文件夹按扩展名分组并保存，然后刷新文件栏
  window.toggleFileTypeSort = function () {
    var button = document.getElementById("fileTypeSortBtn");
    if (button) button.disabled = true;
    saveQueue = saveQueue.then(function () {
      return postJSON("/api/file-order/group", {});
    }).then(function () {
      try { localStorage.removeItem("aiws-file-tree-sort"); } catch (e) {}
      if (typeof loadTree === "function") return loadTree();
    }).catch(function (e) {
      console.warn("按类型分组失败", e);
    }).then(function () {
      if (button) button.disabled = false;
    });
  };

  function init() {
    var tree = treeEl();
    if (!tree) return;
    var button = document.getElementById("fileTypeSortBtn");
    if (button) {
      button.textContent = "按类型分组";
      button.classList.remove("active");
      button.removeAttribute("aria-pressed");
      button.title = "一键把每个文件夹里相同扩展名的文件归拢到一起（文件夹仍在前面，同类型内按名称排序）；顺序会保存，之后仍可拖动文件微调";
    }
    try { localStorage.removeItem("aiws-file-tree-sort"); } catch (e) {}
    tree.addEventListener("pointerdown", onPointerDown);
    window.addEventListener("pointermove", onPointerMove, { passive: false });
    window.addEventListener("pointerup", function (ev) { finishDrag(ev, false); });
    window.addEventListener("pointercancel", function (ev) { finishDrag(ev, true); });
    window.addEventListener("click", onClickCapture, true);
    tree.addEventListener("dragstart", function (ev) {
      if (ev.target.closest && ev.target.closest(".tree-item")) ev.preventDefault();
    });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, { once: true });
  else init();
})();
'''
