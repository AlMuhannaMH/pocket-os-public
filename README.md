# PocketOS Public

> Open, zero-dependency micro-apps and shareable utilities built on the **PocketOS Two-Vault Architecture**.

## Directory Structure

```text
pocket-os-public/
├── index.html          # Public Launcher Dashboard (with 1-tap Copy Link buttons)
├── README.md           # This file
├── SPEC_TEMPLATE.md    # Standard specification template for new public apps
└── YYYY-MM-app-name/   # Self-contained mini-apps (zero personal data)
    ├── index.html
    └── SPEC.md
```

## Public Vault Rules
1. **Zero Personal Data:** Never commit flight numbers, hotel names, private schedules, or API keys here—those belong in `pocket-os-vault`.
2. **Zero External Dependencies:** Every app must run standalone with inline CSS/JS and zero third-party CDNs so links never rot over 10+ years.
3. **Register New Apps:** Add each new `YYYY-MM-app-name` entry to the `PROJECTS` array inside `index.html`.
