# -*- coding: utf-8 -*-
"""Application entry: start the local HTTP server."""
from __future__ import annotations

import os
import socket
import sys
import threading
import webbrowser
from http.server import ThreadingHTTPServer

from aiws.backend import APP_DIR, APP_NAME, ROOT, init_latest_session
from aiws.server import Handler



def find_port(preferred=8765):
    for port in range(preferred, preferred + 30):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return port
            except OSError:
                continue
    return 0


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    init_latest_session()
    port = find_port(8765)
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    actual_port = server.server_address[1]
    url = f"http://127.0.0.1:{actual_port}"
    print(f"AI-Assisted Workspace 已启动: {url}")
    print(f"工作文件夹: {ROOT if ROOT is not None else '(未选择，请在界面中输入文件夹路径)'}")
    print("按 Ctrl+C 可停止服务。")
    try:
        (APP_DIR / ".aiws_port").write_text(str(actual_port), encoding="utf-8")
    except Exception:
        pass
    if os.environ.get("AIWS_NO_BROWSER") != "1":
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n已停止。")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
