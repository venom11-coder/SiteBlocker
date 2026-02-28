# app/blocker.py
from pathlib import Path
import ctypes
from .config import HOSTS_PATH, BLOCKLIST, MARKER_BEGIN, MARKER_END

REDIRECT_IP = "0.0.0.0"

def is_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False

def _read_hosts() -> str:
    return Path(HOSTS_PATH).read_text(encoding="utf-8", errors="ignore")

def _write_hosts(content: str) -> None:
    Path(HOSTS_PATH).write_text(content, encoding="utf-8", errors="ignore")

def status_blocked() -> bool:
    txt = _read_hosts()
    return (MARKER_BEGIN in txt) and (MARKER_END in txt)

def _remove_section(txt: str) -> str:
    start = txt.find(MARKER_BEGIN)
    end = txt.find(MARKER_END)
    if start == -1 or end == -1 or end < start:
        # Ensure file ends with newline
        return txt if txt.endswith("\n") else txt + "\n"

    end_idx = end + len(MARKER_END)
    before = txt[:start].rstrip("\n")
    after = txt[end_idx:].lstrip("\n")
    new_txt = (before + "\n" if before else "") + after
    return new_txt if new_txt.endswith("\n") else new_txt + "\n"

def enable_blocking() -> None:
    if not is_admin():
        raise PermissionError("Run as Administrator to edit hosts file.")

    txt = _read_hosts()
    txt = _remove_section(txt)

    section_lines = [MARKER_BEGIN]
    section_lines += [f"{REDIRECT_IP} {d}" for d in BLOCKLIST]
    section_lines += [MARKER_END, ""]
    section = "\n".join(section_lines)

    if not txt.endswith("\n"):
        txt += "\n"
    _write_hosts(txt + "\n" + section)

def disable_blocking() -> None:
    if not is_admin():
        raise PermissionError("Run as Administrator to edit hosts file.")

    txt = _read_hosts()
    txt = _remove_section(txt)
    _write_hosts(txt)
