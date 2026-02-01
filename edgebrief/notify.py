"""Optional notification delivery: email and Telegram."""

from __future__ import annotations

import logging
import os
import smtplib
import urllib.request
import urllib.parse
import json
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from .config import Config

logger = logging.getLogger(__name__)


def send_email(subject: str, body_md: str, body_html: str | None = None) -> bool:
    """Send email via SMTP if credentials exist in env."""
    host = os.getenv("SMTP_HOST")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASS")
    to_addr = os.getenv("EMAIL_TO")

    if not all([host, user, password, to_addr]):
        logger.info("SMTP credentials not found — skipping email delivery")
        return False

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = user
        msg["To"] = to_addr

        msg.attach(MIMEText(body_md, "plain", "utf-8"))
        if body_html:
            msg.attach(MIMEText(body_html, "html", "utf-8"))

        with smtplib.SMTP(host, port) as server:
            server.starttls()
            server.login(user, password)  # type: ignore[arg-type]
            server.send_message(msg)

        logger.info("Email sent to %s", to_addr)
        return True
    except Exception as exc:
        logger.warning("Email delivery failed: %s", exc)
        return False


def send_telegram(text: str, max_length: int = 4096) -> bool:
    """Send a Telegram message if bot token and chat ID exist in env."""
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        logger.info("Telegram credentials not found — skipping")
        return False

    # Truncate to Telegram's limit
    if len(text) > max_length:
        text = text[: max_length - 20] + "\n\n... [truncated]"

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = json.dumps(
        {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "Markdown",
            "disable_web_page_preview": True,
        }
    ).encode("utf-8")

    try:
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = json.loads(resp.read())
            if result.get("ok"):
                logger.info("Telegram message sent to chat %s", chat_id)
                return True
            else:
                logger.warning("Telegram API error: %s", result)
                return False
    except Exception as exc:
        logger.warning("Telegram delivery failed: %s", exc)
        return False


def deliver(
    cfg: Config,
    subject: str,
    body_md: str,
    body_html: str | None = None,
) -> None:
    """Attempt all configured delivery channels."""
    if cfg.email_enabled:
        send_email(subject, body_md, body_html)

    if cfg.telegram_enabled:
        # Send a condensed version — just the TL;DR section
        tldr_section = _extract_tldr(body_md)
        send_telegram(f"*{subject}*\n\n{tldr_section}")


def _extract_tldr(md: str) -> str:
    """Pull just the TL;DR section from the full markdown report."""
    lines = md.split("\n")
    capture = False
    tldr_lines = []
    for line in lines:
        if line.startswith("## TL;DR"):
            capture = True
            continue
        if capture and line.startswith("## "):
            break
        if capture:
            tldr_lines.append(line)
    return "\n".join(tldr_lines).strip() or md[:2000]
