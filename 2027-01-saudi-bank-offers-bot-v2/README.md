# Saudi Bank Offers Automated Scraper & AI Formatter (v2 — Dual-Test Ready)

This single repository supports **both** **GitHub Actions (Serverless)** and **Docker Compose (Local PC / Saudi VPS)** out of the box, plus a `--dry-run` test mode and automatic geo-block diagnostics.

---

## How to Test Both Setups Side-by-Side

### Test 1: GitHub Actions (Serverless Cloud)
1. Push this folder to a **private** GitHub repository.
2. Add your secrets in **Settings → Secrets and variables → Actions**:
   - `GEMINI_API_KEY`
   - `SMTP_SERVER` = `smtp.gmail.com`
   - `SMTP_PORT` = `587`
   - `SMTP_USER` = your Gmail address
   - `SMTP_PASSWORD` = your 16-character Gmail App Password
   - `RECIPIENT_EMAIL` = destination email
   - `SAUDI_PROXY_URL` = *(optional)* leave blank unless needed
3. Go to **Actions → Saudi Bank Offers Scraper → Run workflow**, select `dry_run: true`, and click **Run workflow**.
4. Check your email: if any bank blocks GitHub's US/EU IP (`HTTP 403`), a yellow diagnostic box at the bottom of the email will tell you which bank blocked it.

### Test 2: Docker Compose (Local PC in Saudi Arabia or Saudi VPS)
1. Copy `.env.example` to `.env` and fill in your keys:
   ```bash
   cp .env.example .env
   ```
2. Run a **one-off test** (`--dry-run`) inside Docker without starting the background loop:
   ```bash
   docker compose run --rm saudi-offers-bot python main.py --dry-run
   ```
3. Once verified, start the **24/7 background container** (runs every 4 hours):
   ```bash
   docker compose up -d --build
   ```
4. View live logs anytime:
   ```bash
   docker logs -f saudi-bank-offers-bot
   ```
