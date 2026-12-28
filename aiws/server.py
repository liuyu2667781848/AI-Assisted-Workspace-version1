# -*- coding: utf-8 -*-
"""HTTP server handlers for AI-Assisted Workspace."""
from __future__ import annotations
import json
import urllib.parse
from http.server import BaseHTTPRequestHandler
from aiws.backend import *
import aiws.backend as backend
from aiws.page import HTML_PAGE

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        return

    def send_json(self, obj, status=200):
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def send_bytes(self, raw, ctype, cache="no-cache"):
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", cache)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        route, qs = parsed.path, urllib.parse.parse_qs(parsed.query)
        rel = (qs.get("path") or [""])[0]
        if route == "/api/identity":
            return self.send_json({"app_id": APP_ID, "app_name": APP_NAME, "app_dir": str(APP_DIR), "port": int(self.server.server_address[1])})
        if route == "/":
            raw = HTML_PAGE.encode("utf-8")
            return self.send_bytes(raw, "text/html; charset=utf-8", "no-store")
        if route == "/favicon.ico":
            try:
                return self.send_bytes((APP_DIR / "app_icon.ico").read_bytes(), "image/x-icon")
            except OSError:
                return self.send_error(404, "icon not found")
        if route == "/api/tree":
            return self.send_json({"root": str(backend.ROOT) if backend.ROOT else "", "model": backend.CURRENT_MODEL, "tree": build_tree(backend.ROOT) if backend.ROOT else []})
        if route == "/api/file-order":
            if backend.ROOT is None:
                return self.send_json({"dirs": {}})
            return self.send_json({"dirs": load_file_order()})
        if route == "/api/models":
            return self.send_json(fetch_available_models())
        if route in ("/api/sessions", "/api/state", "/api/session/current"):
            with STATE_LOCK:
                if route == "/api/session/current" and UI_MESSAGES and backend.ROOT is not None:
                    save_current_session_locked(force=True)
                return self.send_json({"root": str(backend.ROOT) if backend.ROOT else "", "model": backend.CURRENT_MODEL, "id": backend.CURRENT_SESSION_ID, "ui_messages": list(UI_MESSAGES), "total_usage": dict(TOTAL_USAGE), "session_usage": dict(SESSION_USAGE), "sessions": list_sessions_summary(), "current_id": backend.CURRENT_SESSION_ID})
        if route == "/api/run/poll":
            try: start = int((qs.get("from") or ["0"])[0])
            except ValueError: start = 0
            return self.send_json(live_run_poll((qs.get("id") or [""])[0], start))
        if route == "/api/browse":
            try: return self.send_json(browse_directory((qs.get("path") or [""])[0]))
            except Exception as e: return self.send_json({"error": str(e)}, 400)
        if route == "/api/raw":
            try:
                target = safe_path(rel)
                if not target.is_file(): raise FileNotFoundError(f"文件不存在: {rel}")
                suffix = target.suffix.lower()
                ctype = "application/pdf" if suffix == ".pdf" else IMAGE_EXTS.get(suffix, "application/octet-stream")
                return self.send_bytes(target.read_bytes(), ctype)
            except Exception as e: return self.send_json({"error": str(e)}, 400)
        if route == "/api/pdf/page":
            try:
                png = render_pdf_page_png(rel, int((qs.get("page") or ["1"])[0]), float((qs.get("scale") or ["1.75"])[0]))
                return self.send_bytes(png, "image/png", "private, max-age=300")
            except Exception as e: return self.send_json({"error": str(e)}, 400)
        if route == "/api/docx-image":
            try:
                blob, ctype, _ = read_docx_image(rel, (qs.get("rid") or [""])[0])
                return self.send_bytes(blob, ctype)
            except Exception as e: return self.send_json({"error": str(e)}, 400)
        if backend.ROOT is None:
            return self.send_json({"error": NO_WORKSPACE_MSG}, 400)
        try:
            if route == "/api/file":
                data = read_file_for_preview(rel)
            elif route == "/api/docx":
                data = read_docx_blocks(rel)
            elif route == "/api/table":
                data = read_tabular_file(rel, (qs.get("sheet") or [""])[0])
            elif route == "/api/pdf/info":
                data = get_pdf_info(rel)
            elif route == "/api/pdf/text":
                data = extract_pdf_page_text_spans(rel, int((qs.get("page") or ["1"])[0]))
            elif route == "/api/diff":
                data = diff_against_backup(rel)
            elif route == "/api/search":
                data = search_workspace((qs.get("q") or [""])[0])
            else:
                return self.send_json({"error": "Not found"}, 404)
            return self.send_json(data)
        except Exception as e:
            return self.send_json({"error": str(e)}, 400)

    def do_POST(self):
        route = urllib.parse.urlparse(self.path).path
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length else b"{}"
        try:
            try: req = json.loads(body.decode("utf-8"))
            except Exception: req = {}
            rel = str(req.get("path") or "")
            if route == "/api/browse-native":
                return self.send_json(browse_native_dialog(str(req.get("initial") or "")))
            if route == "/api/workspace":
                return self.send_json(switch_workspace(rel))
            if route == "/api/run/start":
                return self.send_json(live_run_start(rel))
            if route == "/api/run/stop":
                return self.send_json(live_run_stop(str(req.get("id") or "")))
            if route == "/api/model":
                with STATE_LOCK:
                    backend.CURRENT_MODEL = str(req.get("model") or CURRENT_MODEL)
                return self.send_json({"ok": True})
            if route == "/api/chat":
                return self.send_json(handle_chat((req.get("prompt") or "").strip()))
            if route == "/api/reset":
                with STATE_LOCK: start_new_session_locked()
                return self.send_json({"ok": True})
            if route == "/api/sessions/load":
                with STATE_LOCK: data = load_session_locked(str(req.get("id") or ""))
                return self.send_json(data)
            if route == "/api/compress":
                return self.send_json(compress_history())
            if backend.ROOT is None: return self.send_json({"error": NO_WORKSPACE_MSG}, 400)
            if route == "/api/save":
                return self.send_json({"ok": True, **write_file_with_backup(rel, req.get("content"))})
            if route == "/api/docx/save":
                return self.send_json(save_docx_blocks(rel, req.get("blocks")))
            if route == "/api/run":
                return self.send_json(run_python_script(rel))
            if route == "/api/revert":
                return self.send_json(revert_to_backup(rel))
            if route == "/api/file-order":
                return self.send_json(set_file_order(req.get("dir"), req.get("files")))
            if route == "/api/file-order/group":
                return self.send_json(group_files_by_type())
            if route == "/api/file/rename":
                return self.send_json(rename_workspace_item(rel, str(req.get("new_name") or "")))
            if route == "/api/file/delete":
                return self.send_json(delete_workspace_item(rel))
            if route == "/api/session/rename":
                return self.send_json(rename_session_title(str(req.get("id") or ""), str(req.get("title") or "")))
            if route == "/api/message/delete":
                return self.send_json(delete_chat_message(req.get("index"), req.get("role"), req.get("session_id")))
            if route == "/api/session/delete":
                return self.send_json(delete_session_by_id(str(req.get("id") or "")))
            if route == "/api/pdf-to-txt":
                target = safe_path(rel)
                text, total, _, engine = extract_pdf_text_pages(target)
                txt = target.with_suffix(".txt")
                txt.write_text(text, encoding="utf-8")
                return self.send_json({"ok": True, "txt_path": txt.relative_to(backend.ROOT).as_posix(), "pages": total, "chars": len(text), "engine": engine})
            return self.send_json({"error": "Not found"}, 404)
        except Exception as e:
            return self.send_json({"error": str(e)}, 400)
