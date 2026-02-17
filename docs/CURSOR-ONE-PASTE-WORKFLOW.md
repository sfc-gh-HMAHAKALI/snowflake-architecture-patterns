# Cursor one‑paste workflow (generate everything)

Use this when you want: **paste Raven output once → Cursor generates the rest** (customer profile, portal, customer landing, diagrams, logos).

## What you need to provide

- Customer name
- Raven output (paste as text)
- Optional: customer logo URL (preferred)  
  If you don’t have a URL, just say “logo not available” and you’ll be prompted to add `site/assets/customer-logos/[customer].png` later.

## One‑paste prompt (copy/paste into Cursor chat)

```
New customer architecture: [CUSTOMER NAME]

Inputs:
- Raven output:
[PASTE RAVEN OUTPUT HERE]

- Any SE notes/corrections:
[OPTIONAL BULLETS]

- Customer logo:
Either use this logo URL: [LOGO_URL]
OR if not available, tell me what you need from me.

Requirements:
- Create `customer_profiles/[customer]/customer_profile.md` (auditable source-of-truth) with:
  - Customer summary (public)
  - Current state (sources → ingestion → Snowflake → consumption)
  - Future state (Snowflake-native) with explicit “X → Y” replaces mapping
  - Exact vendor/system list extracted from Raven (used for logos)
  - Internal-only fields clearly marked for Insider overlay

- Create/Update the site in `site/`:
  - Add customer to `site/index.html` (customer list)
  - Create `site/customers/[customer].html` (customer landing page: About + highlights + buttons)
  - Generate `site/[customer]-current-state.html`
  - Generate `site/[customer]-future-state.html`

- Navigation rules:
  - `site/index.html` → `site/customers/[customer].html`
  - Customer landing buttons → current/future
  - Back arrows in current/future → customer landing (not portal)

- Logos/icons:
  - Use Snowflake product icons from `site/assets/icons-2026/`
  - Use vendor logos from `site/assets/source-logos/source-logos-symbols.html` (catalog of `<symbol id="logo-...">`).
    - Copy the needed `<symbol ...>` blocks into your diagram SVG `<defs>` and place them with `<use href="#logo-...">`.
  - If a vendor logo is missing, fetch/add it and regenerate the vendor symbol library so diagrams can reference it
  - Download the customer logo into `site/assets/customer-logos/[customer].png` (if URL provided)

- Presentation behavior:
  - Insider overlays OFF by default; toggle shows ACV/stage on boxes
  - Arrows/particles animation should be subtle (not distracting)
  - Tooltips must be presentation-ready (no internal/dev commentary)

After generating, give me a short checklist of what changed and where.
```

