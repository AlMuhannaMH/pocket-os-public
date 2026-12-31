# Saudi Bank Offers Automated Scraper & AI Formatter

Automatically scrapes promotional offers from Saudi banks & digital wallets (**SNB, Al Rajhi, Alinma, Riyad, BSF, Albilad, stc bank, barq, D360**), extracts terms from text and promotional banners using **Gemini 2.5 Flash**, formats them into a standardized Arabic post template, and delivers new offers via email.

## 1. Option A: Zero-Server Setup (GitHub Actions — Free & Serverless)
1. Push this repository to a **private** GitHub repository.
2. Get a free Gemini API Key from Google AI Studio (`https://aistudio.google.com`).
3. Create a Gmail App Password (Google Account -> Security -> 2-Step Verification -> App Passwords).
4. In your GitHub Repo -> **Settings -> Secrets and variables -> Actions**, add:
   - `GEMINI_API_KEY`
   - `SMTP_SERVER` = `smtp.gmail.com`
   - `SMTP_PORT` = `587`
   - `SMTP_USER` = your Gmail address
   - `SMTP_PASSWORD` = your 16-character App Password
   - `RECIPIENT_EMAIL` = destination email
5. Go to **Actions -> Saudi Bank Offers Scraper -> Run workflow** to test immediately.

## 2. Option B: Docker Compose Setup (Local PC or Saudi VPS — Bypasses Geo-Blocks)
1. Copy `.env.example` to `.env` and fill in your keys:
   ```bash
   cp .env.example .env
   ```
2. Start the container in the background:
   ```bash
   docker compose up -d --build
   ```
3. Check live logs:
   ```bash
   docker logs -f saudi-bank-offers-bot
   ```
