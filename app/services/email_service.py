"""
Email Service — Development Mode
===================================
Emails are printed to the console instead of being sent.
To switch to real emails, set SMTP_HOST, SMTP_USER, SMTP_PASS in .env
and the service will automatically use SMTP.
"""

import smtplib
import random
import string
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from ..core.config import settings


def _send_smtp(to: str, subject: str, html_body: str) -> bool:
    """Send via SMTP if credentials exist, otherwise print to console."""
    if not settings.smtp_host or not settings.smtp_user:
        # ── DEV MODE ─────────────────────────────────────────────────────────
        print("\n" + "=" * 60)
        print(f"  📧  [DEV EMAIL] To: {to}")
        print(f"  Subject: {subject}")
        print("-" * 60)
        # Strip HTML tags for console readability
        import re
        plain = re.sub(r"<[^>]+>", "", html_body).strip()
        print(plain)
        print("=" * 60 + "\n")
        return True

    # ── REAL SMTP ─────────────────────────────────────────────────────────────
    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = settings.smtp_user
        msg["To"] = to
        msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP_SSL(settings.smtp_host, settings.smtp_port) as server:
            server.login(settings.smtp_user, settings.smtp_pass)
            server.sendmail(settings.smtp_user, to, msg.as_string())
        return True
    except Exception as e:
        print(f"[EMAIL ERROR] {e}")
        return False


def generate_otp(length: int = 6) -> str:
    return "".join(random.choices(string.digits, k=length))


# ── Email templates ────────────────────────────────────────────────────────────

def send_verification_otp(to: str, name: str, otp: str) -> bool:
    html = f"""
    <div style="font-family:sans-serif;max-width:480px;margin:auto;padding:32px;">
      <h2 style="color:#0f172a;">Welcome to GlobalPathways 🌍</h2>
      <p style="color:#334155;">Hi <b>{name}</b>, please verify your email address to activate your account.</p>
      <div style="text-align:center;margin:32px 0;">
        <div style="display:inline-block;background:#0f172a;color:#fff;font-size:32px;
                    font-weight:900;letter-spacing:12px;padding:18px 32px;border-radius:12px;">
          {otp}
        </div>
      </div>
      <p style="color:#64748b;font-size:13px;">This code expires in <b>15 minutes</b>. If you didn't create an account, please ignore this email.</p>
    </div>
    """
    return _send_smtp(to, "Verify your GlobalPathways account", html)


def send_password_reset(to: str, name: str, otp: str) -> bool:
    html = f"""
    <div style="font-family:sans-serif;max-width:480px;margin:auto;padding:32px;">
      <h2 style="color:#0f172a;">Password Reset 🔑</h2>
      <p style="color:#334155;">Hi <b>{name}</b>, use the code below to reset your password.</p>
      <div style="text-align:center;margin:32px 0;">
        <div style="display:inline-block;background:#0f172a;color:#fff;font-size:32px;
                    font-weight:900;letter-spacing:12px;padding:18px 32px;border-radius:12px;">
          {otp}
        </div>
      </div>
      <p style="color:#64748b;font-size:13px;">This code expires in <b>15 minutes</b>. If you didn't request a reset, please ignore this.</p>
    </div>
    """
    return _send_smtp(to, "Reset your GlobalPathways password", html)


def send_application_confirmation(to: str, name: str, job_title: str, company: str) -> bool:
    html = f"""
    <div style="font-family:sans-serif;max-width:480px;margin:auto;padding:32px;">
      <h2 style="color:#0f172a;">Application Received ✅</h2>
      <p style="color:#334155;">Hi <b>{name}</b>, your application has been successfully submitted!</p>
      <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:20px;margin:24px 0;">
        <p style="margin:0;color:#0f172a;font-weight:700;">{job_title}</p>
        <p style="margin:4px 0 0;color:#64748b;font-size:13px;">{company}</p>
      </div>
      <p style="color:#64748b;font-size:13px;">We will review your application and get back to you. Good luck! 🚀</p>
    </div>
    """
    return _send_smtp(to, f"Application submitted — {job_title} at {company}", html)
