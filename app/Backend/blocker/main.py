# app/main.py
from datetime import datetime, time, timedelta
from fastapi import FastAPI
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from apscheduler.triggers.cron import CronTrigger
from dotenv import load_dotenv

from .config import BLOCK_START_HOUR, BLOCK_START_MINUTE, BLOCK_END_HOUR, BLOCK_END_MINUTE
from .block import enable_blocking, disable_blocking, status_blocked, is_admin
from .notifier import send_sms
from .state import get_last_state, set_last_state

load_dotenv()

app = FastAPI(title="FocusShield (Local)")
scheduler = BackgroundScheduler()

def within_block_window(now: datetime) -> bool:
    start = time(BLOCK_START_HOUR, BLOCK_START_MINUTE)
    end = time(BLOCK_END_HOUR, BLOCK_END_MINUTE)
    return start <= now.time() < end  # (doesn't cross midnight)

def enforce_state_silently() -> None:
    """On startup: enforce correct state WITHOUT SMS to avoid reboot spam."""
    now = datetime.now()
    should_block = within_block_window(now)
    blocked = status_blocked()
    try:
        if should_block and not blocked:
            enable_blocking()
            set_last_state("blocked")
        elif (not should_block) and blocked:
            disable_blocking()
            set_last_state("unblocked")
        else:
            # Keep state file aligned
            set_last_state("blocked" if blocked else "unblocked")
    except PermissionError:
        # Not admin -> can't enforce
        pass

def block_job():
    enable_blocking()
    if get_last_state() != "blocked":
        send_sms("FocusShield: ON ✅ (blocked 8AM–10PM)")
        set_last_state("blocked")

def tick_enforce():
    try:
        now = datetime.now()
        should_block = within_block_window(now)
        blocked = status_blocked()

        if should_block and not blocked:
            enable_blocking()
            set_last_state("blocked")
        elif (not should_block) and blocked:
            disable_blocking()
            set_last_state("unblocked")
    except PermissionError:
        pass



def unblock_job():
    disable_blocking()
    if get_last_state() != "unblocked":
        send_sms("FocusShield: OFF 🌙 (unblocked)")
        set_last_state("unblocked")

@app.on_event("startup")
def startup():
    enforce_state_silently()

    scheduler.add_job(
        tick_enforce,
        IntervalTrigger(minutes=5),
        id="tick_enforce",
        replace_existing=True,
    )


    scheduler.add_job(
        block_job,
        CronTrigger(hour=BLOCK_START_HOUR, minute=BLOCK_START_MINUTE),
        id="focus_on",
        replace_existing=True,
    )
    scheduler.add_job(
        unblock_job,
        CronTrigger(hour=BLOCK_END_HOUR, minute=BLOCK_END_MINUTE),
        id="focus_off",
        replace_existing=True,
    )
    scheduler.start()

@app.get("/status")
def status():
    return {
        "blocked": status_blocked(),
        "admin": is_admin(),
        "schedule": "08:00-23:00",
    }
