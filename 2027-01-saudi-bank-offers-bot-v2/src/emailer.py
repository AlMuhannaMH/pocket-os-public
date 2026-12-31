import smtplib
from datetime import datetime
from zoneinfo import ZoneInfo
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from config import SMTP_SERVER, SMTP_PORT, SMTP_USER, SMTP_PASSWORD, RECIPIENT_EMAIL


def send_offers_email(new_offers: list[dict], health_report: list[str] | None = None):
    if not new_offers and not health_report:
        print("No new offers to email.")
        return

    if not all([SMTP_USER, SMTP_PASSWORD, RECIPIENT_EMAIL]):
        raise ValueError("SMTP_USER, SMTP_PASSWORD, or RECIPIENT_EMAIL is missing.")

    riyadh_now = datetime.now(ZoneInfo("Asia/Riyadh")).strftime("%Y-%m-%d %H:%M")
    subject = f"عروض البنوك الجديدة ({len(new_offers)} عرض) - {riyadh_now}"

    cards_html = ""
    for item in new_offers:
        formatted_html = item["formatted_post"].replace("\n", "<br>")
        cards_html += f"""
        <div style="background:#f9f9f9; border:1px solid #e0e0e0; border-radius:8px; padding:16px; margin-bottom:16px; font-family:Tahoma, Arial, sans-serif; line-height:1.8; direction:rtl; text-align:right;">
            <div style="font-size:12px; color:#666; margin-bottom:8px;">المصدر: {item['bank_name']}</div>
            <div style="font-size:15px; color:#111;">{formatted_html}</div>
        </div>
        """

    diag_html = ""
    if health_report:
        rows = "".join(f"<li>{line}</li>" for line in health_report)
        diag_html = f"""
        <div style="background:#fff3cd; border:1px solid #ffeeba; border-radius:8px; padding:14px; margin-top:20px; font-size:13px; color:#664d03; direction:ltr; text-align:left;">
            <strong>Scraper Diagnostic Report (IP / Geo-Block Check):</strong>
            <ul>{rows}</ul>
        </div>
        """

    html_body = f"""
    <html dir="rtl" lang="ar">
    <body style="direction:rtl; text-align:right; font-family:Tahoma, Arial, sans-serif; padding:20px;">
        <h2 style="color:#0f5132;">تم رصد {len(new_offers)} عروض بنكية جديدة</h2>
        {cards_html}
        {diag_html}
    </body>
    </html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = SMTP_USER
    msg["To"] = RECIPIENT_EMAIL
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASSWORD)
        server.sendmail(SMTP_USER, RECIPIENT_EMAIL, msg.as_string())

    print(f"Successfully emailed {len(new_offers)} new offers to {RECIPIENT_EMAIL}.")
