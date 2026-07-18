import os
import smtplib
from email.message import EmailMessage
from typing import Optional


def test_smtp_connection(
    from_email: Optional[str] = None,
    smtp_server: Optional[str] = None,
    smtp_port: int = 587,
    username: Optional[str] = None,
    password: Optional[str] = None,
):
    """Verify SMTP credentials by opening a connection without sending a message."""
    from_email = from_email or os.getenv("SMTP_FROM_EMAIL")
    smtp_server = smtp_server or os.getenv("SMTP_SERVER", "smtp.gmail.com")
    username = username or os.getenv("SMTP_USERNAME") or from_email
    password = password or os.getenv("SMTP_PASSWORD")

    if not from_email or not username:
        raise ValueError("SMTP_FROM_EMAIL and SMTP_USERNAME must be set")

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(username, password)

    return {"status": "connected", "server": smtp_server, "port": smtp_port}


def send_email(
    to_email: str,
    subject: str,
    body: str,
    from_email: Optional[str] = None,
    smtp_server: Optional[str] = None,
    smtp_port: int = 587,
    username: Optional[str] = None,
    password: Optional[str] = None,
):
    """Send a simple email using SMTP."""
    from_email = from_email or os.getenv("SMTP_FROM_EMAIL")
    smtp_server = smtp_server or os.getenv("SMTP_SERVER", "smtp.gmail.com")
    username = username or os.getenv("SMTP_USERNAME") or from_email
    password = password or os.getenv("SMTP_PASSWORD")

    if not from_email or not username or not password:
        raise ValueError("SMTP_FROM_EMAIL, SMTP_USERNAME, and SMTP_PASSWORD must be set")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email
    msg.set_content(body)

    with smtplib.SMTP(smtp_server, smtp_port) as server:
        server.starttls()
        server.login(username, password)
        server.send_message(msg)

    return {"status": "sent", "to": to_email, "subject": subject}
