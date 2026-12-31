# Project Specification: 2026-12-saudi-bank-offers-bot

**Archive & Usage:** Ground-truth architectural specification following the Pocket-OS `SPEC_TEMPLATE.md` format so any human or AI can audit, maintain, or rebuild the tool cleanly.

## 1. Metadata & Access Level

- **Project Name:** Saudi Bank Offers Automated Scraper & AI Formatter (Dual-Mode: GitHub Actions + Docker)
- **Project Slug:** 2026-12-saudi-bank-offers-bot
- **Created Date:** 2026-12-31
- **Active Window / Schedule:** [x] Evergreen (Runs every 4 hours via Cron / Docker loop)
- **Vault Destination:** [x] Private GitHub Repository (Secrets isolated via `.env` / GitHub Actions Secrets)
- **Offline Requirement:** [ ] Single index.html | [x] Headless Python Worker + Playwright Chromium
- **Data Persistence:** [x] SQLite (`data/offers.db` with SHA-256 deduplication hashes)

## 2. Core Problem & User Goal

- **What this tool does (2–3 sentences):** Automatically monitors promotional offer pages across 9 Saudi banks and digital wallets, extracts both text and promotional banner imagery, and converts them into a standardized Arabic social/copy-paste post format using Gemini 2.5 Flash. Newly discovered offers are deduplicated via SQLite and emailed in an RTL Arabic digest, with built-in HTTP WAF detection and `--dry-run` testing for both GitHub Actions and Docker.
- **Primary Device Context:** [x] Server / Cloud Runner (GitHub Actions or Docker VPS) -> Delivered to Mobile/Desktop Email

## 3. Hard Constraints & Ground-Truth Rules

1. **Zero Hardcoded Secrets:** All API keys (`GEMINI_API_KEY`) and SMTP credentials must strictly reside in environment variables or `.env` (never committed).
2. **Arabic RTL & Currency Standard:** Every formatted offer must use `dir="rtl"`, `lang="ar"`, the Saudi Riyal symbol `⃁` immediately after monetary numbers (e.g., `100⃁`), and the exact emoji markers (`🗓️` and `◾️`).
3. **Timezone & Units:** `Asia/Riyadh` (`UTC+3`), currency in `SAR (⃁)`.
4. **Multimodal Fallback Rule:** Because Saudi banks frequently publish offer conditions inside promotional images/banners rather than plain HTML text, the scraper passes both cleaned DOM text and a rendered viewport screenshot to `gemini-2.5-flash`.
5. **Dual-Runtime & Geo-Block Diagnostics:** HTTP `403`/`429`/`503` responses are flagged explicitly in console logs and email diagnostic cards so you immediately see if a bank blocks GitHub's US/EU IP and requires Docker on a Saudi IP or `SAUDI_PROXY_URL`.

## 4. Verified Domain Corpus / Reference Data

- **Canonical Output Template:**
```text
[اسم المتجر] | [نوع العرض ونسبة الخصم أو الكاش باك] مع بطاقات [اسم البنك ونوع البطاقة إن وجد]

🗓️ من [تاريخ البداية] إلى [تاريخ النهاية] 

الشروط : 
◾️[الشرط الأول: الحد الأقصى للخصم إن وجد، استخدم رمز ⃁ للريال السعودي]
◾️[الشرط الثاني: الحد الأدنى للطلب إن وجد]
◾️[الشرط الثالث: قنوات الشراء المتاحة أونلاين أو الفروع]
◾️[بقية الشروط المهمة باختصار ووضوح]
```
- **Initial Target Institutions (9):** `snb`, `alrajhi`, `alinma`, `riyad`, `bsf`, `albilad`, `stc`, `barq`, `d360`.

## 5. Exact Master Prompt Used to Build This App

Build a complete, modular Python 3.11+ repository (`saudi-bank-offers-bot`) using `playwright`, `beautifulsoup4`, and `google-genai` (`gemini-2.5-flash`) to scrape promotional offers from 9 Saudi banks/wallets (SNB, Al Rajhi, Alinma, Riyad, BSF, Albilad, stc, barq, D360), extract terms from both HTML and screenshots into an exact Arabic template using `⃁`, deduplicate via SQLite (`data/offers.db`), send RTL HTML digest emails with WAF/geo-block diagnostics via SMTP, support `--dry-run` testing, and include both GitHub Actions automation and Docker/Docker Compose deployment files.

## 6. Companion Artifacts, Verification & Audit Log

- **Core Files:** `main.py`, `config.py`, `src/scraper.py`, `src/ai_formatter.py`, `src/database.py`, `src/emailer.py`, `requirements.txt`
- **Deployment & Spec Artifacts:** `Dockerfile`, `docker-compose.yml`, `.github/workflows/scrape.yml`, `.env.example`, `SPEC.md`, `README.md`
- **Audit Checklist:**
  - [x] Verified Python syntax compilation (`py_compile`) across all `.py` modules.
  - [x] Added `--dry-run` CLI flag & GitHub Actions dropdown input to test both runtimes without polluting `data/offers.db`.
  - [x] Added HTTP 403/429/503 geo-block detection & email diagnostic summary.
  - [x] Zero personal secrets, tokens, or API keys hardcoded.
