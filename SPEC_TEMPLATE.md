# Project Specification: [YYYY-MM-Project-Name]

> **Archive & Usage:** Copy this template into every new mini-app folder as `SPEC.md` alongside `index.html` (and `sw.js` if PWA). Filling this out preserves all ground-truth domain rules, verified texts/formulas, and the exact builder prompt so any human or AI can audit, maintain, or rebuild the tool 10 years from now without guesswork.

---

## 1. Metadata & Access Level
* **Project Name:** `[Human-Readable App Title]`
* **Project Slug:** `YYYY-MM-project-name`
* **Created Date:** `YYYY-MM-DD`
* **Active Window / Schedule:** `[ ] Evergreen` | `[ ] Time-Bound: [Start Date – End Date, Timezone]`
* **Vault Destination:** `[ ] pocket-os-public (Open)` | `[ ] pocket-os-vault / private-vault (Cloudflare Access Locked)`
* **Offline Requirement:** `[ ] Single index.html only` | `[ ] PWA (index.html + sw.js)`
* **Data Persistence:** `[ ] Stateless` | `[ ] localStorage + JSON Export/Import` | `[ ] AES-GCM Encrypted Payload`

---

## 2. Core Problem & User Goal
* **What this tool does (2–3 sentences):**
  *(Describe the core problem solved, primary features, and why this micro-app exists.)*
* **Primary Device Context:** `[ ] Mobile One-Handed (iOS Safari / Android Chrome)` | `[ ] Desktop` | `[ ] Both`

---

## 3. Hard Constraints & Ground-Truth Rules
*(List immutable facts, technical guardrails, timezones, formulas, or domain rules that an AI must never alter or hallucinate.)*
1. **Zero External Dependencies:** 100% self-contained HTML/CSS/JS/SVG. Zero external CDNs, fonts, icon libraries, or third-party scripts. (If PWA, split `./sw.js` to avoid mobile Blob registration blocks.)
2. **Mobile UI & Text Rendering:** `16px` minimum input font size (prevents iOS Safari auto-zoom). Set explicit `dir="rtl"` and `lang="ar"` on any Arabic text blocks.
3. **Timezone & Units:** *(e.g., `Asia/Riyadh (UTC+3)`, currency in `SAR`)*
4. **Domain Rule 1:** *(e.g., Hard transit cutoffs, schedules, or calculation formulas)*
5. **Domain Rule 2:** *(e.g., Required sequential steps, edge-case fallbacks, or validation logic)*

---

## 4. Verified Domain Corpus / Reference Data *(Optional — Delete if N/A)*
*(Paste exact verified texts, vowelized Arabic duas, lookup tables, or immutable constants here so future edits never rely on LLM memory.)*
* **Item / Text 1:**
  `[Exact verified string, formula, or text]`

---

## 5. Exact Master Prompt Used to Build This App
```markdown
[Paste the exact final prompt used to generate index.html (and sw.js) here so any future AI can reproduce or upgrade it cleanly.]
```

---

## 6. Companion Artifacts, Verification & Audit Log
* **Web App Files:** `index.html` *(+ `sw.js`, current cache string: `v1` — bump whenever `index.html` changes)*
* **Companion Files *(if any)*:** *(e.g., `.ics` calendar alarms, offline `.pdf` backup cards, sample `.json` backup)*
* **Audit Checklist:**
  - `[ ]` Tested on mobile viewport (iOS Safari / Android Chrome, `>=16px` inputs).
  - `[ ]` Tested offline in Airplane Mode (if PWA).
  - `[ ]` Zero personal secrets, tokens, or API keys hardcoded.
  - `[ ]` Verified all domain rules and hardcoded texts match Section 3 & 4.
* **Known Limitations / Notes:**
  *(Document any browser quirks, manual steps, or future upgrade ideas.)*
