import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Email Settings (SMTP - works with Gmail App Passwords, Outlook, etc.)
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")
RECIPIENT_EMAIL = os.getenv("RECIPIENT_EMAIL")

DB_PATH = os.getenv("DB_PATH", "data/offers.db")

# Target Saudi Banks & Digital Wallets
BANK_TARGETS = [
    {
        "id": "snb",
        "name_ar": "بنك الأهلي SNB",
        "url": "https://www.alahli.com/ar/pages/offers",
    },
    {
        "id": "alrajhi",
        "name_ar": "مصرف الراجحي",
        "url": "https://www.alrajhibank.com.sa/Personal/Offers",
    },
    {
        "id": "alinma",
        "name_ar": "مصرف الإنماء",
        "url": "https://www.alinma.com/ar/personal/offers",
    },
    {
        "id": "riyad",
        "name_ar": "بنك الرياض",
        "url": "https://www.riyadbank.com/personal-banking/offers",
    },
    {
        "id": "bsf",
        "name_ar": "البنك السعودي الفرنسي BSF",
        "url": "https://www.bsf.sa/arabic/personal/offers",
    },
    {
        "id": "albilad",
        "name_ar": "بنك البلاد",
        "url": "https://www.bankalbilad.com/ar/personal/offers",
    },
    {
        "id": "stc",
        "name_ar": "stc pay / stc bank",
        "url": "https://stcpay.com.sa/offers/",
    },
    {
        "id": "barq",
        "name_ar": "تطبيق برق barq",
        "url": "https://barq.app/offers",
    },
    {
        "id": "d360",
        "name_ar": "بنك دال 360 (D360)",
        "url": "https://d360.com/ar/offers",
    },
]
