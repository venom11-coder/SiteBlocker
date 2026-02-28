# app/state.py
from pathlib import Path

STATE_FILE = Path("focusshield_state.txt")

def get_last_state() -> str:
    return STATE_FILE.read_text(encoding="utf-8").strip() if STATE_FILE.exists() else "unknown"

def set_last_state(state: str) -> None:
    STATE_FILE.write_text(state, encoding="utf-8")
