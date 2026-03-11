import smtplib
import os
from email.message import EmailMessage


def send_email(receiver_email, summary):

    smtp_server = os.getenv("SMTP_SERVER")
    smtp_port = int(os.getenv("SMTP_PORT", 587))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")

    msg = EmailMessage()

    msg["Subject"] = "AI Generated Sales Insights"
    msg["From"] = smtp_user
    msg["To"] = receiver_email

    msg.set_content(summary)

    try:
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(smtp_user, smtp_pass)
            server.send_message(msg)

    except Exception as e:
        print("Email sending failed:", e)