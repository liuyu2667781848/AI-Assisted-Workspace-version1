# -*- coding: utf-8 -*-
"""Backend: files, chat, sessions, PDF, Word, runner, browse."""

# 会自动打开浏览器：左栏目录树、中栏可编辑代码区（带行号与 Ctrl+S 保存）、右栏 Kimi 对话与 token 统计。

import json
import re
import time
import difflib
import subprocess
import csv
import os
import socket
import sys
import threading
import shutil
from datetime import datetime
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# 程序所在文件夹（.aiws_port 等写在这里）
APP_DIR = Path(__file__).resolve().parent.parent  # folder that contains aiws/
APP_ID = "AI-Assisted-Workspace"
APP_NAME = "AI-Assisted Workspace"
# 启动时不自动打开任何工作文件夹：ROOT 为 None，只有用户手动输入路径后才加载
ROOT = None
NO_WORKSPACE_MSG = "请先点击顶部栏选择或输入一个工作文件夹"
NO_WORKSPACE_AI_MSG = (
    "当前还没有打开任何工作文件夹，无法列出、读取或写入文件。"
    "请告诉用户：先点击界面顶部栏的路径或「📁 切换目录」，输入要处理的文件夹路径后再继续。"
)
# API 接口地址：填写 OpenAI 兼容的 /chat/completions 接口 URL（例如 https://api.example.com/v1/chat/completions）。
# 可通过环境变量 AIWS_API_URL 设置，也可以直接把下面的默认值 "" 改成接口地址。
API = os.environ.get("AIWS_API_URL", "").strip()
MODEL = "Kimi-K3.1-Pro"
AVAILABLE_MODELS = [
    "Kimi-K3.1-Pro",
    "DeepSeek-V4.1-Flash",
    "Qwen4-35B-A3B",
    "MiniMax-M3.1-Flash",
    "GLM-5.3",
    "GLM-5.3-Flash",
    "MiMo-V2.6-Pro",
    "MiMo-V2.6-Flash",
    "Qwen3.8-Flash-Next",
    "Qwen3.8-27B",
    "Qwen3.8-Max",
]
CURRENT_MODEL = MODEL

# 单个文件最多读入的字符数上限：
# - 调大：长代码或长文档能一次读全不截断，但单次消耗的 token 更多
# - 调小：更省积分，但文件超出部分会被截断，Kimi 看不全容易漏改
# 提示：连续对话里读多个大文件时 token 会累加，换新任务建议点右上角「新建对话」
MAX_CHARS = 100000

# 一次任务里 Kimi 最多连续调用工具的轮数（列目录、读文件、写文件各算一轮）：
# - 调大：适合连续读写多个文件的复杂任务，不容易中途停掉，但卡住试错时更费积分
# - 调小：花销更可控，但步骤多的任务可能没做完就提前结束（一般 10~20 较合适）
MAX_ROUNDS = 20

IGNORE_NAMES = {"__pycache__", ".git", "node_modules", ".venv", "venv", "aiws", ".aiws_file_order.json"}

SYSTEM = (
    "你是一个可以读写本地文件的助手。工作文件夹是: " + str(ROOT) + "。"
    "需要了解文件时，先用 list_files 或 read_file 查看，不要编造文件内容。"
    "用户要求修改文件或生成新文件时，用 write_file 写入完整内容。"
    "修改已有文件时，只改用户要求的部分，其余内容原样保留。"
    "只能访问工作文件夹及其子文件夹。完成后用中文清晰、有重点地说明做了什么。"
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "列出当前工作文件夹（或其子文件夹）里的文件和子文件夹。",
            "parameters": {
                "type": "object",
                "properties": {
                    "directory": {
                        "type": "string",
                        "description": "相对当前文件夹的目录，默认 .",
                    }
                },
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "读取一个文本文件、PDF 文件或 Word（.docx）文件的内容。读取 PDF 时支持用 start_page、end_page（从 1 开始）按页分段读取，节省 Token。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "文件路径，相对当前文件夹"},
                    "start_page": {"type": "integer", "description": "可选，仅 PDF 有效：起始页码（从 1 开始）"},
                    "end_page": {"type": "integer", "description": "可选，仅 PDF 有效：结束页码（含该页）"},
                },
                "required": ["path"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "把文本写入文件（新建或覆盖）。覆盖已有文件前会自动备份原文件。",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "文件路径，相对当前文件夹"},
                    "content": {"type": "string", "description": "要写入的完整内容"},
                },
                "required": ["path", "content"],
            },
        },
    },
]

SESSIONS_DIR = None  # 打开工作文件夹后为 ROOT / "sessions"
STATE_LOCK = threading.Lock()
MESSAGES = [{"role": "system", "content": SYSTEM}]
UI_MESSAGES = []
TOTAL_USAGE = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
CURRENT_SESSION_ID = ""
CURRENT_CREATED_AT = ""
CUSTOM_SESSION_TITLE = ""  # 用户手动改名后的会话标题（为空表示按首条消息自动命名）
SESSION_USAGE = TOTAL_USAGE  # 当前会话累计 Token（与 TOTAL_USAGE 为同一对象，随会话保存/恢复/重置）


def now_iso() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def make_session_id() -> str:
    base = "session_" + datetime.now().strftime("%Y%m%d_%H%M%S")
    if SESSIONS_DIR is None:
        return base
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    sid = base
    idx = 1
    while (SESSIONS_DIR / f"{sid}.json").exists():
        sid = f"{base}_{idx}"
        idx += 1
    return sid


def session_title_from_ui(ui_msgs) -> str:
    for m in ui_msgs:
        if m.get("role") == "user" and (m.get("text") or "").strip():
            first = " ".join(m["text"].strip().split())
            return first[:26] + ("..." if len(first) > 26 else "")
    return "新对话"


def save_current_session_locked(force: bool = False):
    global CURRENT_SESSION_ID, CURRENT_CREATED_AT
    if ROOT is None or SESSIONS_DIR is None:
        return None
    if not force and not UI_MESSAGES:
        return None
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    if not CURRENT_SESSION_ID:
        CURRENT_SESSION_ID = make_session_id()
    if not CURRENT_CREATED_AT:
        CURRENT_CREATED_AT = now_iso()
    payload = {
        "id": CURRENT_SESSION_ID,
        "title": CUSTOM_SESSION_TITLE or session_title_from_ui(UI_MESSAGES),
        "model": CURRENT_MODEL,
        "created_at": CURRENT_CREATED_AT,
        "updated_at": now_iso(),
        "total_usage": dict(TOTAL_USAGE),
        "usage": dict(SESSION_USAGE),
        "messages": MESSAGES,
        "ui_messages": UI_MESSAGES,
    }
    if CUSTOM_SESSION_TITLE:
        payload["custom_title"] = True
    target = SESSIONS_DIR / f"{CURRENT_SESSION_ID}.json"
    target.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return CURRENT_SESSION_ID


def list_sessions_summary():
    if SESSIONS_DIR is None or not SESSIONS_DIR.is_dir():
        return []
    items = []
    for f in sorted(SESSIONS_DIR.glob("*.json"), key=lambda x: x.stat().st_mtime, reverse=True):
        if f.name.startswith(".") or f.name == FILE_ORDER_FILENAME:
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
            items.append({
                "id": data.get("id") or f.stem,
                "title": data.get("title") or f.stem,
                "model": data.get("model") or MODEL,
                "created_at": data.get("created_at") or "",
                "updated_at": data.get("updated_at") or "",
                "turns": sum(1 for m in (data.get("ui_messages") or []) if m.get("role") == "user"),
                "total_tokens": int((data.get("total_usage") or {}).get("total_tokens") or 0),
            })
        except Exception:
            continue
    return items


def load_session_locked(session_id: str):
    global CURRENT_SESSION_ID, CURRENT_CREATED_AT, CUSTOM_SESSION_TITLE
    if SESSIONS_DIR is None:
        raise ValueError(NO_WORKSPACE_MSG)
    if "/" in session_id or chr(92) in session_id or ".." in session_id:
        raise ValueError("无效的会话 ID")
    target = SESSIONS_DIR / f"{session_id}.json"
    if not target.is_file():
        raise FileNotFoundError(f"找不到会话文件: {session_id}")
    data = json.loads(target.read_text(encoding="utf-8"))
    msgs = data.get("messages") or [{"role": "system", "content": SYSTEM}]
    if not msgs or msgs[0].get("role") != "system":
        msgs = [{"role": "system", "content": SYSTEM}] + msgs
    MESSAGES.clear()
    MESSAGES.extend(msgs)
    UI_MESSAGES.clear()
    UI_MESSAGES.extend(data.get("ui_messages") or [])
    usage = data.get("total_usage") or data.get("usage") or {}
    for k in TOTAL_USAGE:
        TOTAL_USAGE[k] = int(usage.get(k) or 0)
    CURRENT_SESSION_ID = data.get("id") or session_id
    CURRENT_CREATED_AT = data.get("created_at") or now_iso()
    CUSTOM_SESSION_TITLE = (data.get("title") or "") if data.get("custom_title") else ""
    return {
        "id": CURRENT_SESSION_ID,
        "title": data.get("title") or session_title_from_ui(UI_MESSAGES),
        "created_at": CURRENT_CREATED_AT,
        "ui_messages": list(UI_MESSAGES),
        "total_usage": dict(TOTAL_USAGE),
    }


def start_new_session_locked():
    global CURRENT_SESSION_ID, CURRENT_CREATED_AT, CUSTOM_SESSION_TITLE
    save_current_session_locked(force=False)
    CUSTOM_SESSION_TITLE = ""
    MESSAGES.clear()
    MESSAGES.append({"role": "system", "content": SYSTEM})
    UI_MESSAGES.clear()
    for k in TOTAL_USAGE:
        TOTAL_USAGE[k] = 0
    CURRENT_SESSION_ID = ""
    CURRENT_CREATED_AT = now_iso()


def init_latest_session():
    if ROOT is None or SESSIONS_DIR is None:
        return
    with STATE_LOCK:
        summaries = list_sessions_summary()
        if summaries:
            try:
                load_session_locked(summaries[0]["id"])
                return
            except Exception:
                pass
        start_new_session_locked()


def rename_workspace_item(rel: str, new_name: str):
    rel = (rel or "").strip()
    if not rel:
        raise ValueError("缺少路径")
    old_target = safe_path(rel)
    if old_target == ROOT:
        raise ValueError("不能重命名工作区根目录")
    if not old_target.exists():
        raise FileNotFoundError(f"找不到: {rel}")
    new_name = (new_name or "").strip()
    if not new_name:
        raise ValueError("新名称不能为空")
    if "/" in new_name or chr(92) in new_name or ".." in new_name:
        raise ValueError("新名称不能包含 / 、\\ 或 ..")
    if any(ch in new_name for ch in '<>:"|?*') or new_name.endswith("."):
        raise ValueError("新名称包含无效字符")
    new_target = old_target.parent / new_name
    resolved = new_target.resolve()
    if resolved != ROOT and ROOT not in resolved.parents:
        raise ValueError("目标路径超出当前文件夹")
    if new_target == old_target:
        return {"ok": True, "old_path": old_target.relative_to(ROOT).as_posix(), "new_path": new_target.relative_to(ROOT).as_posix()}
    if new_target.exists():
        try:
            same = new_target.samefile(old_target)
        except OSError:
            same = False
        if not same:
            raise FileExistsError(f"已存在同名文件或文件夹: {new_name}")
        tmp = old_target.parent / (old_target.name + ".rename-tmp-" + str(int(time.time() * 1000)))
        old_target.rename(tmp)
        tmp.rename(new_target)
    else:
        old_target.rename(new_target)
    return {
        "ok": True,
        "old_path": old_target.relative_to(ROOT).as_posix(),
        "new_path": new_target.relative_to(ROOT).as_posix(),
    }


def delete_workspace_item(rel: str):
    rel = (rel or "").strip()
    if not rel:
        raise ValueError("缺少路径")
    target = safe_path(rel)
    if target == ROOT:
        raise ValueError("不能删除工作区根目录")
    if target == SESSIONS_DIR.resolve():
        raise ValueError("不能删除 sessions 会话文件夹")
    if not target.exists():
        raise FileNotFoundError(f"找不到: {rel}")
    if target.is_dir():
        shutil.rmtree(target)
    else:
        target.unlink()
    return {"ok": True, "path": target.relative_to(ROOT).as_posix()}


def rename_session_title(sid: str, new_title: str):
    global CUSTOM_SESSION_TITLE
    sid = (sid or "").strip()
    if not sid:
        raise ValueError("缺少会话 ID")
    if "/" in sid or chr(92) in sid or ".." in sid:
        raise ValueError("无效的会话 ID")
    new_title = " ".join((new_title or "").split())
    if not new_title:
        raise ValueError("标题不能为空")
    new_title = new_title[:120]
    if SESSIONS_DIR is None:
        raise ValueError(NO_WORKSPACE_MSG)
    with STATE_LOCK:
        target = SESSIONS_DIR / f"{sid}.json"
        if target.resolve().parent != SESSIONS_DIR.resolve() or not target.is_file():
            raise FileNotFoundError(f"找不到会话文件: {sid}")
        data = json.loads(target.read_text(encoding="utf-8"))
        data["title"] = new_title
        data["custom_title"] = True
        target.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        if sid == CURRENT_SESSION_ID or (data.get("id") and data.get("id") == CURRENT_SESSION_ID):
            CUSTOM_SESSION_TITLE = new_title
    return {"ok": True, "id": sid, "title": new_title}


def delete_session_by_id(sid: str):
    global CURRENT_SESSION_ID, CURRENT_CREATED_AT, CUSTOM_SESSION_TITLE, SESSION_USAGE
    sid = (sid or "").strip()
    if not sid:
        raise ValueError("缺少会话 ID")
    if "/" in sid or chr(92) in sid or ".." in sid:
        raise ValueError("无效的会话 ID")
    was_current = False
    if SESSIONS_DIR is None:
        raise ValueError(NO_WORKSPACE_MSG)
    with STATE_LOCK:
        target = SESSIONS_DIR / f"{sid}.json"
        if target.resolve().parent != SESSIONS_DIR.resolve() or not target.is_file():
            raise FileNotFoundError(f"找不到会话文件: {sid}")
        target.unlink()
        if sid == CURRENT_SESSION_ID:
            was_current = True
            MESSAGES.clear()
            MESSAGES.append({"role": "system", "content": SYSTEM_PROMPT})
            UI_MESSAGES.clear()
            TOTAL_USAGE["prompt_tokens"] = 0
            TOTAL_USAGE["completion_tokens"] = 0
            TOTAL_USAGE["total_tokens"] = 0
            SESSION_USAGE["prompt_tokens"] = 0
            SESSION_USAGE["completion_tokens"] = 0
            SESSION_USAGE["total_tokens"] = 0
            CUSTOM_SESSION_TITLE = ""
            CURRENT_SESSION_ID = new_session_id()
            CURRENT_CREATED_AT = now_iso()
    return {
        "ok": True,
        "deleted_id": sid,
        "was_current": was_current,
        "current_id": CURRENT_SESSION_ID,
        "sessions": list_sessions_summary(),
    }


def safe_path(p: str) -> Path:
    if ROOT is None:
        raise ValueError(NO_WORKSPACE_MSG)
    path = Path(p)
    if not path.is_absolute():
        path = ROOT / path
    path = path.resolve()
    if path != ROOT and ROOT not in path.parents:
        raise ValueError(f"只能访问当前文件夹及其子文件夹: {p}")
    return path


def decode_bytes(data: bytes):
    for enc in ("utf-8-sig", "utf-8", "gbk"):
        try:
            return data.decode(enc)
        except UnicodeDecodeError:
            continue
    return None


def list_files(directory=".") -> str:
    if ROOT is None:
        return NO_WORKSPACE_AI_MSG
    d = safe_path(directory)
    if not d.is_dir():
        return f"不是文件夹: {directory}"
    lines = []
    for item in sorted(d.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower())):
        if item.name in IGNORE_NAMES:
            continue
        rel = item.relative_to(ROOT).as_posix()
        if item.is_dir():
            lines.append(f"[文件夹] {rel}")
        else:
            lines.append(f"[文件]   {rel}  {item.stat().st_size} 字节")
    return "\n".join(lines) or "(空)"


def read_file_for_model(path: str, start_page=None, end_page=None) -> str:
    if ROOT is None:
        return NO_WORKSPACE_AI_MSG
    p = safe_path(path)
    if not p.is_file():
        return f"文件不存在: {path}"
    if p.suffix.lower() == ".pdf":
        body, total, (sp, ep), engine = extract_pdf_text_pages(p, start_page, end_page)
        pure_chars = len(re.sub(r"\s+", "", re.sub(r"=+ \[第 \d+ / \d+ 页\] =+", "", body)))
        if pure_chars < 30:
            return f"[PDF 共 {total} 页，已尝试第 {sp}-{ep} 页（{engine}），但几乎未提取到文字，该 PDF 可能是扫描图片版，需要 OCR。]"
        header = f"[PDF 共 {total} 页，当前返回第 {sp}-{ep} 页（{engine} 提取）]\n"
        out = header + body
        if len(out) > MAX_CHARS:
            return out[:MAX_CHARS] + f"\n\n[已截断，当前区间共 {len(out)} 个字符；建议用 start_page/end_page 分页读取以节省 Token]"
        return out
    if p.suffix.lower() == ".docx":
        try:
            out = docx_to_text_for_model(p)
        except DocxDependencyError as e:
            return f"无法读取 Word 文档 {path}：{e}"
        except Exception as e:
            return f"无法读取 Word 文档 {path}：{e}"
        if len(out) > MAX_CHARS:
            return out[:MAX_CHARS] + f"\n\n[已截断，原文共 {len(out)} 个字符]"
        return out
    if p.suffix.lower() == ".doc":
        return DOC_LEGACY_MSG
    text = decode_bytes(p.read_bytes())
    if text is None:
        return f"无法按文本读取（可能是二进制文件）: {path}"
    if len(text) > MAX_CHARS:
        return text[:MAX_CHARS] + f"\n\n[已截断，原文共 {len(text)} 个字符]"
    return text


def write_file_with_backup(path: str, content: str):
    p = safe_path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    backup_rel = None
    p.write_text(content, encoding="utf-8")
    st = p.stat()
    rel = p.relative_to(ROOT).as_posix()
    return {
        "path": rel,
        "size": st.st_size,
        "mtime": st.st_mtime,
        "backup": backup_rel,
    }


def write_file_for_model(path: str, content: str):
    if ROOT is None:
        return NO_WORKSPACE_AI_MSG, None
    info = write_file_with_backup(path, content)
    msg = f"已写入 {info['path']}（{len(content)} 个字符）"
    if info["backup"]:
        msg += f"；原文件已备份为 {info['backup']}"
    return msg, info["path"]


def build_tree(directory: Path, depth: int = 0, max_depth: int = 5):
    nodes = []
    if ROOT is None or directory is None:
        return nodes
    if depth > max_depth:
        return nodes
    try:
        items = sorted(directory.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except OSError:
        return nodes
    for item in items:
        if item.name in IGNORE_NAMES:
            continue
        rel = item.relative_to(ROOT).as_posix()
        if item.is_dir():
            nodes.append({
                "name": item.name,
                "path": rel,
                "type": "dir",
                "children": build_tree(item, depth + 1, max_depth),
            })
        else:
            try:
                st = item.stat()
                size, mtime = st.st_size, st.st_mtime
            except OSError:
                size, mtime = 0, 0
            nodes.append({
                "name": item.name,
                "path": rel,
                "type": "file",
                "size": size,
                "mtime": mtime,
            })
    rel_dir = "" if depth == 0 else directory.relative_to(ROOT).as_posix()
    return _apply_saved_file_order(nodes, rel_dir, load_file_order())


def read_file_for_preview(path: str):
    p = safe_path(path)
    if not p.is_file():
        raise FileNotFoundError(f"文件不存在: {path}")
    st = p.stat()
    if p.suffix.lower() in IMAGE_EXTS:
        return {
            "path": p.relative_to(ROOT).as_posix(),
            "image": True,
            "binary": True,
            "content": "",
            "size": st.st_size,
            "mtime": st.st_mtime,
            "truncated": False,
            "has_backup": has_backup_file(p),
        }
    if p.suffix.lower() == ".pdf":
        return {
            "path": p.relative_to(ROOT).as_posix(),
            "pdf": True,
            "binary": True,
            "content": "",
            "size": st.st_size,
            "mtime": st.st_mtime,
            "truncated": False,
            "has_backup": has_backup_file(p),
        }
    if p.suffix.lower() in (".docx", ".doc"):
        return {
            "path": p.relative_to(ROOT).as_posix(),
            "docx": p.suffix.lower() == ".docx",
            "doc_legacy": p.suffix.lower() == ".doc",
            "binary": True,
            "content": "",
            "size": st.st_size,
            "mtime": st.st_mtime,
            "truncated": False,
            "has_backup": has_backup_file(p),
        }
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        return {
            "path": p.relative_to(ROOT).as_posix(),
            "excel": True,
            "tabular": True,
            "binary": False,
            "content": "",
            "size": st.st_size,
            "mtime": st.st_mtime,
            "truncated": False,
            "has_backup": has_backup_file(p),
        }
    raw = p.read_bytes()
    preview_limit = 500_000
    truncated = len(raw) > preview_limit
    text = decode_bytes(raw[:preview_limit])
    if text is None:
        return {
            "path": p.relative_to(ROOT).as_posix(),
            "binary": True,
            "content": "",
            "size": st.st_size,
            "mtime": st.st_mtime,
            "truncated": False,
            "has_backup": has_backup_file(p),
        }
    return {
        "path": p.relative_to(ROOT).as_posix(),
        "binary": False,
        "tabular": p.suffix.lower() in (".csv", ".tsv"),
        "content": text,
        "size": st.st_size,
        "mtime": st.st_mtime,
        "truncated": truncated,
        "has_backup": has_backup_file(p),
    }


TABULAR_EXTS = {".csv", ".tsv", ".xlsx", ".xlsm"}

def _is_num(val):
    if val is None or isinstance(val, bool):
        return False
    if isinstance(val, (int, float)):
        return val == val
    s = str(val).strip()
    if not s:
        return False
    try:
        v = float(s)
        return v == v
    except Exception:
        return False

def read_tabular_file(rel_path: str, sheet_name: str = "", max_rows: int = 5000):
    target = safe_path(rel_path)
    if not target.is_file():
        raise ValueError("文件不存在")
    ext = target.suffix.lower()
    sheets = []
    active_sheet = ""
    raw_rows = []
    total_rows = 0

    if ext in (".csv", ".tsv"):
        delim = "	" if ext == ".tsv" else ","
        text = None
        for enc in ("utf-8-sig", "utf-8", "gb18030", "latin-1"):
            try:
                text = target.read_text(encoding=enc)
                break
            except Exception:
                continue
        if text is None:
            raise ValueError("无法解码该 CSV 文件")
        reader = csv.reader(text.splitlines(), delimiter=delim)
        all_rows = [r for r in reader if any(str(c).strip() for c in r)]
        if not all_rows:
            return {"path": rel_path, "sheets": [], "sheet": "", "columns": [], "rows": [], "total_rows": 0, "numeric_cols": []}
        columns = [str(c).strip() or f"Col_{i+1}" for i, c in enumerate(all_rows[0])]
        data_rows = all_rows[1:]
        total_rows = len(data_rows)
        ncols = len(columns)
        for r in data_rows[:max_rows]:
            row = [(r[i] if i < len(r) else "") for i in range(ncols)]
            raw_rows.append(row)
    elif ext in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError as e:
            raise ValueError("读取 Excel 需要安装 openpyxl（pip install openpyxl）") from e
        wb = openpyxl.load_workbook(target, read_only=True, data_only=True)
        try:
            sheets = list(wb.sheetnames)
            if not sheets:
                return {"path": rel_path, "sheets": [], "sheet": "", "columns": [], "rows": [], "total_rows": 0, "numeric_cols": []}
            active_sheet = sheet_name if (sheet_name and sheet_name in sheets) else sheets[0]
            ws = wb[active_sheet]
            it = ws.iter_rows(values_only=True)
            header = None
            for r in it:
                if r and any(c is not None and str(c).strip() != "" for c in r):
                    header = list(r)
                    break
            if not header:
                return {"path": rel_path, "sheets": sheets, "sheet": active_sheet, "columns": [], "rows": [], "total_rows": 0, "numeric_cols": []}
            while len(header) > 1 and (header[-1] is None or str(header[-1]).strip() == ""):
                header.pop()
            columns = [str(c).strip() if (c is not None and str(c).strip()) else f"Col_{i+1}" for i, c in enumerate(header)]
            ncols = len(columns)
            for r in it:
                if not r or not any(c is not None and str(c).strip() != "" for c in r[:ncols]):
                    continue
                total_rows += 1
                if len(raw_rows) < max_rows:
                    row = []
                    for i in range(ncols):
                        v = r[i] if i < len(r) else None
                        if v is None:
                            row.append("")
                        elif isinstance(v, (int, float)):
                            row.append(v)
                        else:
                            row.append(str(v))
                    raw_rows.append(row)
        finally:
            wb.close()
    else:
        raise ValueError("仅支持 CSV / TSV / XLSX 文件")

    numeric_cols = []
    sample = raw_rows[:200]
    for ci, col in enumerate(columns):
        non_empty = [r[ci] for r in sample if r[ci] != "" and r[ci] is not None]
        if non_empty:
            num_cnt = sum(1 for v in non_empty if _is_num(v))
            if num_cnt >= max(1, int(len(non_empty) * 0.6)):
                numeric_cols.append(col)

    return {
        "path": rel_path,
        "sheets": sheets,
        "sheet": active_sheet,
        "columns": columns,
        "rows": raw_rows,
        "total_rows": total_rows,
        "numeric_cols": numeric_cols,
    }


def _require_api_url():
    """返回已配置的 API 接口地址；未配置时给出清晰的中文提示。"""
    url = (API or "").strip()
    if not url:
        raise RuntimeError(
            "尚未配置 API 接口地址。请设置环境变量 AIWS_API_URL，"
            "或在 aiws/backend.py 中直接填写 API（OpenAI 兼容的 /chat/completions 接口地址，"
            "例如 https://api.example.com/v1/chat/completions）。"
        )
    return url


def fetch_available_models():
    models = list(AVAILABLE_MODELS)
    if CURRENT_MODEL and CURRENT_MODEL not in models:
        models.insert(0, CURRENT_MODEL)
    live = False
    key = os.environ.get("MOONSHOT_API_KEY")
    if key:
        models_url = _require_api_url().rsplit("/chat/completions", 1)[0].rstrip("/") + "/models"
        req = urllib.request.Request(
            models_url,
            headers={"Authorization": "Bearer " + key, "User-Agent": "Mozilla/5.0"},
        )
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        try:
            with opener.open(req, timeout=4) as resp:
                data = json.load(resp)
                for item in data.get("data") or []:
                    mid = item.get("id") if isinstance(item, dict) else None
                    if mid and mid not in models:
                        models.append(mid)
                live = True
        except Exception:
            pass
    return {"current": CURRENT_MODEL, "models": models, "live": live}


def call_model(messages, use_tools: bool = True):
    key = os.environ.get("MOONSHOT_API_KEY")
    if not key:
        raise RuntimeError("没有找到环境变量 MOONSHOT_API_KEY，请先在系统环境变量里配置。")
    api_url = _require_api_url()
    body = {"model": CURRENT_MODEL, "messages": messages}
    if use_tools:
        body["tools"] = TOOLS
    req = urllib.request.Request(
        api_url,
        data=json.dumps(body, ensure_ascii=False).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(req, timeout=600) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        raise RuntimeError(f"接口返回 HTTP {e.code}: {detail[:400]}") from e
    except urllib.error.URLError as e:
        raise RuntimeError(f"网络连接失败: {e.reason}") from e


def handle_chat(user_text: str):
    with STATE_LOCK:
        MESSAGES.append({"role": "user", "content": user_text})
        tool_events = []
        modified_files = []
        turn_usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        reply_text = ""

        for _ in range(MAX_ROUNDS):
            data = call_model(MESSAGES)
            usage = data.get("usage") or {}
            for k in turn_usage:
                val = int(usage.get(k) or 0)
                turn_usage[k] += val
                TOTAL_USAGE[k] += val

            msg = data["choices"][0]["message"]
            tool_calls = msg.get("tool_calls") or []
            kept = {"role": "assistant", "content": msg.get("content") or ""}
            if msg.get("reasoning_content"):
                kept["reasoning_content"] = msg["reasoning_content"]
            if tool_calls:
                kept["tool_calls"] = tool_calls
            MESSAGES.append(kept)

            if tool_calls:
                for tc in tool_calls:
                    name = tc["function"]["name"]
                    raw = tc["function"].get("arguments") or "{}"
                    try:
                        args = json.loads(raw) if isinstance(raw, str) else raw
                    except json.JSONDecodeError:
                        args = {}
                    target = args.get("path") or args.get("directory") or "."
                    try:
                        if name == "list_files":
                            out = list_files(args.get("directory", "."))
                        elif name == "read_file":
                            out = read_file_for_model(args["path"], args.get("start_page"), args.get("end_page"))
                        elif name == "write_file":
                            out, rel = write_file_for_model(args["path"], args.get("content", ""))
                            if rel and rel not in modified_files:
                                modified_files.append(rel)
                        else:
                            out = f"未知工具: {name}"
                    except Exception as e:
                        out = f"出错: {type(e).__name__}: {e}"
                    tool_events.append({"name": name, "target": target})
                    MESSAGES.append({
                        "role": "tool",
                        "tool_call_id": tc.get("id", ""),
                        "content": out,
                    })
                continue

            reply_text = msg.get("content") or ""
            break
        else:
            reply_text = "工具调用轮数达到上限（MAX_ROUNDS），已自动停止。"

        UI_MESSAGES.append({"role": "user", "text": user_text})
        UI_MESSAGES.append({
            "role": "bot",
            "text": reply_text,
            "tools": tool_events,
            "usage": turn_usage,
        })
        saved_id = save_current_session_locked(force=True)
        return {
            "session_id": saved_id,
            "reply": reply_text,
            "tool_events": tool_events,
            "modified_files": modified_files,
            "turn_usage": turn_usage,
            "total_usage": dict(TOTAL_USAGE),
            "session_usage": dict(SESSION_USAGE),
            "sessions": list_sessions_summary(),
        }


# ================= 新增功能：运行脚本 / Diff 撤销 / 压缩历史 / 全局搜索 / 图片预览 / 切换目录 =================

IMAGE_EXTS = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp", ".svg": "image/svg+xml", ".bmp": "image/bmp"}
RUN_IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".svg", ".webp", ".gif"}
RUN_TIMEOUT = 60


def _read_text_loose(p: Path) -> str:
    raw = p.read_bytes()
    text = decode_bytes(raw)
    if text is None:
        text = raw.decode("utf-8", "replace")
    return text


def diff_against_backup(rel: str):
    p = safe_path(rel)
    if not p.is_file():
        raise FileNotFoundError(f"文件不存在: {rel}")
    backup = p.with_name(p.name + ".bak-before-kimi")
    rel_posix = p.relative_to(ROOT).as_posix()
    if not backup.is_file():
        return {"has_backup": False, "backup_path": None, "added": 0, "removed": 0, "diff": [], "path": rel_posix}
    old = _read_text_loose(backup).splitlines()
    new = _read_text_loose(p).splitlines()
    try:
        bak_rel = backup.relative_to(ROOT).as_posix()
    except ValueError:
        bak_rel = backup.name
    lines = list(difflib.unified_diff(old, new, fromfile=bak_rel + " (备份)", tofile=rel_posix + " (当前)", lineterm="", n=3))
    added = sum(1 for l in lines if l.startswith("+") and not l.startswith("+++"))
    removed = sum(1 for l in lines if l.startswith("-") and not l.startswith("---"))
    truncated = len(lines) > 5000
    if truncated:
        lines = lines[:5000] + ["... [Diff 过长，仅显示前 5000 行]"]
    return {
        "has_backup": True,
        "backup_path": bak_rel,
        "path": rel_posix,
        "added": added,
        "removed": removed,
        "diff": lines,
        "truncated": truncated,
        "identical": not lines,
    }


def revert_to_backup(rel: str):
    p = safe_path(rel)
    if not p.is_file():
        raise FileNotFoundError(f"文件不存在: {rel}")
    backup = p.with_name(p.name + ".bak-before-kimi")
    if not backup.is_file():
        raise FileNotFoundError("没有找到该文件的备份（.bak-before-kimi），无法撤销")
    p.write_bytes(backup.read_bytes())
    st = p.stat()
    return {"ok": True, "path": p.relative_to(ROOT).as_posix(), "mtime": st.st_mtime, "size": st.st_size}


def _msg_text(m) -> str:
    c = m.get("content")
    if isinstance(c, list):
        c = " ".join(str(x.get("text", "")) if isinstance(x, dict) else str(x) for x in c)
    c = "" if c is None else str(c)
    for tc in m.get("tool_calls") or []:
        fn = tc.get("function") or {}
        c += f"\n[调用工具 {fn.get('name', '')}] {str(fn.get('arguments', ''))[:600]}"
    return c


def compress_history():
    with STATE_LOCK:
        if len(MESSAGES) <= 3:
            raise ValueError("当前对话较短，无需压缩")
        before_msgs = len(MESSAGES)
        chunks = []
        for m in MESSAGES[1:]:
            txt = _msg_text(m)
            if len(txt) > 6000:
                txt = txt[:4000] + "\n...[中间内容省略]...\n" + txt[-1500:]
            chunks.append(f"【{m.get('role', '')}】\n{txt}")
        transcript = "\n\n".join(chunks)
        if len(transcript) > 60000:
            transcript = transcript[:20000] + "\n\n...[中间内容省略]...\n\n" + transcript[-40000:]
        root_at_start = ROOT
        prompt = [
            {"role": "system", "content": "你是一个对话整理助手。请把用户与 AI 助手之间的历史对话压缩成一份简洁、结构化的中文摘要，供后续对话继续使用。必须保留：1) 用户的目标与需求；2) 关键决定与结论；3) 读取或修改过的文件路径及修改要点；4) 当前进展状态与尚未完成的事项。不要编造内容，不要调用任何工具。"},
            {"role": "user", "content": "请压缩以下历史对话：\n\n" + transcript},
        ]
    data = call_model(prompt, use_tools=False)
    summary = ((data.get("choices") or [{}])[0].get("message") or {}).get("content") or ""
    summary = summary.strip()
    if not summary:
        raise RuntimeError("模型没有返回摘要内容，未进行压缩")
    with STATE_LOCK:
        usage = data.get("usage") or {}
        for k in SESSION_USAGE:
            SESSION_USAGE[k] += int(usage.get(k) or 0)
        if ROOT != root_at_start:
            raise RuntimeError("压缩期间工作目录已切换，已放弃本次压缩结果")
        MESSAGES[:] = [
            MESSAGES[0],
            {"role": "user", "content": "[历史对话压缩摘要]\n" + summary},
            {"role": "assistant", "content": "已收到之前的上下文摘要，请继续。"},
        ]
        save_current_session_locked(force=True)
        return {
            "ok": True,
            "before_msgs": before_msgs,
            "after_msgs": len(MESSAGES),
            "summary": summary,
            "session_usage": dict(SESSION_USAGE),
            "total_usage": dict(TOTAL_USAGE),
        }


SEARCH_SKIP_SUFFIX = {".pdf", ".xlsx", ".xlsm", ".xls", ".doc", ".docx", ".zip", ".rar", ".7z", ".exe", ".dll", ".pyc", ".nc", ".grd", ".rds", ".rda"}


def search_workspace(q: str):
    if ROOT is None:
        raise ValueError(NO_WORKSPACE_MSG)
    ql = q.lower()
    name_matches = []
    content_matches = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted([d for d in dirnames if d not in IGNORE_NAMES], key=str.lower)
        for fn in sorted(filenames, key=str.lower):
            if fn in IGNORE_NAMES:
                continue
            fp = Path(dirpath) / fn
            try:
                rel = fp.relative_to(ROOT).as_posix()
            except ValueError:
                continue
            if ql in fn.lower() and len(name_matches) < 30:
                name_matches.append(rel)
            if len(content_matches) >= 60:
                continue
            suf = fp.suffix.lower()
            if suf in IMAGE_EXTS or suf in SEARCH_SKIP_SUFFIX:
                continue
            try:
                if fp.stat().st_size > 1_000_000:
                    continue
                raw = fp.read_bytes()
            except OSError:
                continue
            if b"\x00" in raw[:8192]:
                continue
            text = decode_bytes(raw)
            if text is None:
                continue
            for i, line in enumerate(text.splitlines(), 1):
                if ql in line.lower():
                    content_matches.append({"path": rel, "line": i, "text": line.strip()[:240]})
                    if len(content_matches) >= 60:
                        break
        if len(name_matches) >= 30 and len(content_matches) >= 60:
            break
    return {"query": q, "name_matches": name_matches, "content_matches": content_matches}


def _rebuild_system_locked():
    global SYSTEM
    if ROOT is None:
        SYSTEM = (
            "你是一个可以读写本地文件的助手。目前用户还没有打开任何工作文件夹，所以暂时无法列出、读取或写入文件。"
            "如果用户询问或要求处理文件，请友好地提醒用户：先点击界面顶部栏显示的路径或「📁 切换目录」，输入要处理的文件夹路径。"
            "不涉及文件的普通问题可以正常回答。不要编造文件内容。完成后用中文清晰、有重点地说明。"
        )
        return
    SYSTEM = (
        "你是一个可以读写本地文件的助手。工作文件夹是: " + str(ROOT) + "。"
        "需要了解文件时，先用 list_files 或 read_file 查看，不要编造文件内容。"
        "用户要求修改文件或生成新文件时，用 write_file 写入完整内容。"
        "修改已有文件时，只改用户要求的部分，其余内容原样保留。"
        "只能访问工作文件夹及其子文件夹。完成后用中文清晰、有重点地说明做了什么。"
    )


_rebuild_system_locked()
MESSAGES[0]["content"] = SYSTEM


def switch_workspace(new_dir: str):
    global ROOT, SESSIONS_DIR, CURRENT_SESSION_ID, CURRENT_CREATED_AT
    new_dir = (new_dir or "").strip().strip('"').strip("'")
    if not new_dir:
        raise ValueError("请输入文件夹路径")
    p = Path(new_dir).expanduser().resolve()
    if not p.is_dir():
        raise ValueError(f"文件夹不存在或不是目录: {new_dir}")
    with STATE_LOCK:
        if p != ROOT:
            save_current_session_locked(force=False)
            ROOT = p
            SESSIONS_DIR = ROOT / "sessions"
            SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
            _rebuild_system_locked()
            CURRENT_SESSION_ID = ""
            CURRENT_CREATED_AT = ""
            MESSAGES.clear()
            MESSAGES.append({"role": "system", "content": SYSTEM})
            UI_MESSAGES.clear()
            for k in TOTAL_USAGE:
                TOTAL_USAGE[k] = 0
    init_latest_session()
    with STATE_LOCK:
        if MESSAGES and MESSAGES[0].get("role") == "system":
            MESSAGES[0]["content"] = SYSTEM
        return {
            "ok": True,
            "root": str(ROOT),
            "tree": build_tree(ROOT),
            "sessions": list_sessions_summary(),
            "current_id": CURRENT_SESSION_ID,
            "ui_messages": list(UI_MESSAGES),
            "total_usage": dict(TOTAL_USAGE),
            "session_usage": dict(SESSION_USAGE),
            "model": CURRENT_MODEL,
        }

# Install split feature modules into this namespace
def _aiws_model_text(m) -> str:
    c = m.get("content")
    if isinstance(c, list):
        return " ".join(str(x.get("text", "")) if isinstance(x, dict) else str(x) for x in c)
    return "" if c is None else str(c)


def _aiws_history_is_compressed() -> bool:
    for m in MESSAGES[1:]:
        if m.get("role") == "user" and _aiws_model_text(m).startswith("[历史对话压缩摘要]"):
            return True
    return False


def _aiws_rebuild_model_history_from_ui_locked():
    """压缩过的上下文无法逐条对应，按剩余的界面消息重建模型记忆。"""
    system = MESSAGES[0] if MESSAGES and MESSAGES[0].get("role") == "system" else {"role": "system", "content": SYSTEM}
    rebuilt = [system]
    for m in UI_MESSAGES:
        if m.get("role") == "user":
            rebuilt.append({"role": "user", "content": m.get("text") or ""})
        else:
            rebuilt.append({"role": "assistant", "content": m.get("text") or ""})
    MESSAGES[:] = rebuilt


def _aiws_map_ui_users_locked(ui_before):
    """把界面上的每条用户消息对应到模型记忆 MESSAGES 里的用户消息。
    请求失败时用户消息可能只进了 MESSAGES 而没进界面记录，这类消息按文字不一致跳过。"""
    model_users = [i for i in range(1, len(MESSAGES)) if MESSAGES[i].get("role") == "user"]
    mapping = {}
    j = 0
    for ui_i, um in enumerate(ui_before):
        if um.get("role") != "user":
            continue
        text = um.get("text") or ""
        found = None
        while j < len(model_users):
            mi = model_users[j]
            j += 1
            if _aiws_model_text(MESSAGES[mi]) == text:
                found = mi
                break
        mapping[ui_i] = found
    return mapping, model_users


def delete_chat_message(index, role=None, session_id=None):
    """删除当前会话中的一条界面消息，并同步删除模型记忆中对应的内容，然后保存会话文件。"""
    with STATE_LOCK:
        if session_id and CURRENT_SESSION_ID and str(session_id) != str(CURRENT_SESSION_ID):
            raise ValueError("当前会话已切换，请刷新后再删除")
        try:
            index = int(index)
        except (TypeError, ValueError):
            raise ValueError("消息序号无效")
        if index < 0 or index >= len(UI_MESSAGES):
            raise ValueError("这条消息不在当前会话记录中，请刷新后再试")
        target = UI_MESSAGES[index]
        target_role = "user" if target.get("role") == "user" else "bot"
        if role and str(role) != target_role:
            raise ValueError("消息位置已变化，请刷新后再删除")

        ui_before = list(UI_MESSAGES)
        context_mode = "kept"
        if not MESSAGES or _aiws_history_is_compressed():
            del UI_MESSAGES[index]
            _aiws_rebuild_model_history_from_ui_locked()
            context_mode = "rebuilt"
        else:
            mapping, model_users = _aiws_map_ui_users_locked(ui_before)
            remove = set()
            if target_role == "user":
                mi = mapping.get(index)
                if mi is None:
                    context_mode = "rebuilt"
                else:
                    remove.add(mi)
            else:
                prev_user = None
                for k in range(index - 1, -1, -1):
                    if ui_before[k].get("role") == "user":
                        prev_user = k
                        break
                next_user = None
                for k in range(index + 1, len(ui_before)):
                    if ui_before[k].get("role") == "user":
                        next_user = k
                        break
                if prev_user is not None:
                    start_user = mapping.get(prev_user)
                    if start_user is None:
                        context_mode = "rebuilt"
                        start = end = None
                    else:
                        start = start_user + 1
                        later = [u for u in model_users if u > start_user]
                        end = later[0] if later else len(MESSAGES)
                else:
                    # 这条回答前面的提问已被删除：从对话开头（或上一条界面对应的提问之后）算起
                    start = 1
                    if next_user is not None:
                        end = mapping.get(next_user)
                        if end is None:
                            context_mode = "rebuilt"
                    else:
                        end = len(MESSAGES)
                if context_mode != "rebuilt":
                    # 这一段里可能有多条回答（中间的提问已被删除）。按界面上仍保留的回答顺序，
                    # 把模型记忆切成若干组：每组以一条不带工具调用的 assistant 消息结束。
                    groups = []
                    cur = []
                    for i in range(start, end):
                        if MESSAGES[i].get("role") == "user":
                            continue
                        cur.append(i)
                        if MESSAGES[i].get("role") == "assistant" and not MESSAGES[i].get("tool_calls"):
                            groups.append(cur)
                            cur = []
                    if cur:
                        groups.append(cur)
                    slice_start = (prev_user + 1) if prev_user is not None else 0
                    slice_end = next_user if next_user is not None else len(ui_before)
                    bots_in_slice = [k for k in range(slice_start, slice_end) if ui_before[k].get("role") != "user"]
                    if len(groups) == len(bots_in_slice) and index in bots_in_slice:
                        remove.update(groups[bots_in_slice.index(index)])
                    elif len(bots_in_slice) == 1:
                        for g in groups:
                            remove.update(g)
                    else:
                        context_mode = "rebuilt"
            del UI_MESSAGES[index]
            if context_mode == "rebuilt":
                _aiws_rebuild_model_history_from_ui_locked()
            elif remove:
                MESSAGES[:] = [m for i, m in enumerate(MESSAGES) if i not in remove]
                context_mode = "removed"
        if not UI_MESSAGES:
            system = MESSAGES[0] if MESSAGES and MESSAGES[0].get("role") == "system" else {"role": "system", "content": SYSTEM}
            MESSAGES[:] = [system]
        save_current_session_locked(force=True)
        return {
            "ok": True,
            "id": CURRENT_SESSION_ID,
            "deleted_index": index,
            "context_mode": context_mode,
            "ui_messages": list(UI_MESSAGES),
            "session_usage": dict(SESSION_USAGE),
            "total_usage": dict(TOTAL_USAGE),
            "sessions": list_sessions_summary(),
        }


# ================= 左侧文件栏：自定义文件显示顺序（拖拽排序 / 按类型分组） =================
# 只记录显示顺序，不移动、不重命名磁盘上的文件。
# 保存在当前工作文件夹 sessions 目录下的 .aiws_file_order.json（sessions 文件夹不显示在文件栏里）。
FILE_ORDER_FILENAME = ".aiws_file_order.json"


def _file_order_path():
    if ROOT is None:
        return None
    base = SESSIONS_DIR if SESSIONS_DIR is not None else (ROOT / "sessions")
    return base / FILE_ORDER_FILENAME


def load_file_order() -> dict:
    p = _file_order_path()
    if p is None or not p.is_file():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return {}
    dirs = data.get("dirs") if isinstance(data, dict) else None
    if not isinstance(dirs, dict):
        return {}
    out = {}
    for k, v in dirs.items():
        if isinstance(k, str) and isinstance(v, list):
            out[k] = [str(x) for x in v if isinstance(x, str)]
    return out


def save_file_order(dirs: dict):
    p = _file_order_path()
    if p is None:
        raise ValueError(NO_WORKSPACE_MSG)
    p.parent.mkdir(parents=True, exist_ok=True)
    payload = {"version": 1, "dirs": {k: list(v) for k, v in sorted(dirs.items()) if v}}
    tmp = p.with_name(p.name + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(p)


def _file_order_dir_key(rel) -> str:
    key = str(rel or "").replace(chr(92), "/").strip().strip("/")
    if key in (".", ""):
        return ""
    parts = [x for x in key.split("/") if x not in ("", ".")]
    if any(x == ".." for x in parts):
        raise ValueError("无效的文件夹路径")
    return "/".join(parts)


def _apply_saved_file_order(nodes, rel_dir: str, orders: dict):
    saved = orders.get(rel_dir)
    if not saved:
        return nodes
    dirs = [n for n in nodes if n.get("type") == "dir"]
    files = [n for n in nodes if n.get("type") != "dir"]
    by_name = {n.get("name"): n for n in files}
    ordered = []
    seen = set()
    for name in saved:
        if name in by_name and name not in seen:
            ordered.append(by_name[name])
            seen.add(name)
    # 新出现的文件按默认（名称）顺序排在已保存顺序的后面；已删除的文件自动忽略
    for n in files:
        if n.get("name") not in seen:
            ordered.append(n)
    return dirs + ordered


def set_file_order(rel_dir, files):
    if ROOT is None:
        raise ValueError(NO_WORKSPACE_MSG)
    key = _file_order_dir_key(rel_dir)
    if not isinstance(files, list):
        raise ValueError("文件顺序格式无效")
    names = []
    for f in files:
        name = str(f)
        if not name or "/" in name or chr(92) in name or name in (".", ".."):
            raise ValueError("文件名无效: " + name)
        if name not in names:
            names.append(name)
    with STATE_LOCK:
        orders = load_file_order()
        orders[key] = names
        save_file_order(orders)
    return {"ok": True, "dir": key, "files": names}


def _file_ext_key(name: str):
    dot = name.rfind(".")
    ext = name[dot + 1:].lower() if 0 < dot < len(name) - 1 else ""
    return (1 if ext == "" else 0, ext, name.lower(), name)


def group_files_by_type():
    """每个文件夹内：文件夹保持在前，文件按扩展名分组，同类型内按名称排序。结果保存为自定义顺序。"""
    if ROOT is None:
        raise ValueError(NO_WORKSPACE_MSG)
    with STATE_LOCK:
        orders = load_file_order()
        count = 0
        for dirpath, dirnames, filenames in os.walk(ROOT):
            dirnames[:] = [d for d in dirnames if d not in IGNORE_NAMES and d != "sessions"]
            here = Path(dirpath)
            try:
                rel = here.relative_to(ROOT).as_posix()
            except ValueError:
                continue
            key = "" if rel == "." else rel
            files = [fn for fn in filenames if fn not in IGNORE_NAMES and not (here / fn).is_symlink()]
            # 普通文件才参与；符号链接也按文件处理，保持与文件树一致
            files = [fn for fn in filenames if fn not in IGNORE_NAMES and (here / fn).is_file()]
            if files:
                orders[key] = sorted(files, key=_file_ext_key)
                count += 1
        save_file_order(orders)
    return {"ok": True, "dirs": count, "tree": build_tree(ROOT)}


from aiws import pdf_ops, runner, browse, docx_ops
pdf_ops._install(globals())
runner._install(globals())
browse._install(globals())
docx_ops._install(globals())
