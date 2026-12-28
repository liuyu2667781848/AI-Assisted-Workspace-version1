# -*- coding: utf-8 -*-
"""
AI-Assisted Workspace 桌面软件启动器（无黑框 + 独立应用窗口）
只连接本目录启动的服务，不会误开其他文件夹里的同名工作台。
"""
import json
import os
import sys
import time
import subprocess
import urllib.request
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
SERVER_SCRIPT = APP_DIR / "AI-Assisted Workspace.py"
PORT_FILE = APP_DIR / ".aiws_port"
PROFILE_DIR = Path(os.environ.get("LOCALAPPDATA", str(APP_DIR))) / "AI_Assisted_Workspace_App_new_soft"
APP_ID = "AI-Assisted-Workspace"


def _opener():
    return urllib.request.build_opener(urllib.request.ProxyHandler({}))


def fetch_identity(port: int):
    try:
        with _opener().open(f"http://127.0.0.1:{port}/api/identity", timeout=0.7) as r:
            if r.status != 200:
                return None
            return json.loads(r.read().decode("utf-8", "replace"))
    except Exception:
        return None


def is_our_server(port: int) -> bool:
    info = fetch_identity(port)
    if not info:
        return False
    if info.get("app_id") != APP_ID:
        return False
    try:
        return Path(info.get("app_dir") or "").resolve() == APP_DIR.resolve()
    except Exception:
        return False


def detect_running_port():
    ports = []
    if PORT_FILE.is_file():
        try:
            ports.append(int(PORT_FILE.read_text(encoding="utf-8").strip()))
        except Exception:
            pass
    for p in range(8765, 8795):
        if p not in ports:
            ports.append(p)
    for p in ports:
        if is_our_server(p):
            return p
    return None


def find_browser():
    candidates = [
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    ]
    for c in candidates:
        if c.is_file():
            return str(c)
    return None


def start_server():
    pyw = Path(sys.executable).with_name("pythonw.exe")
    exe = str(pyw) if pyw.is_file() else sys.executable
    env = os.environ.copy()
    env["AIWS_NO_BROWSER"] = "1"
    flags = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    subprocess.Popen(
        [exe, str(SERVER_SCRIPT)],
        cwd=str(APP_DIR),
        env=env,
        creationflags=flags,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    deadline = time.time() + 12.0
    while time.time() < deadline:
        p = detect_running_port()
        if p:
            return p
        time.sleep(0.25)
    # 兜底：读本目录端口文件
    if PORT_FILE.is_file():
        try:
            return int(PORT_FILE.read_text(encoding="utf-8").strip())
        except Exception:
            pass
    return None


def main():
    port = detect_running_port()
    if port is None:
        port = start_server()
    if port is None:
        raise SystemExit("无法启动 AI-Assisted Workspace 服务")
    url = f"http://127.0.0.1:{port}"
    browser = find_browser()
    if browser:
        PROFILE_DIR.mkdir(parents=True, exist_ok=True)
        subprocess.Popen(
            [
                browser,
                f"--app={url}",
                f"--user-data-dir={PROFILE_DIR}",
                "--window-size=1420,900",
                "--no-first-run",
                "--no-default-browser-check",
            ],
            cwd=str(APP_DIR),
        )
    else:
        import webbrowser
        webbrowser.open(url)


if __name__ == "__main__":
    main()
