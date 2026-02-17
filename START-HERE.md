# Snowflake Architecture Patterns — Start Here

This repository contains a **repeatable pattern** for customer-specific Snowflake architecture pages (static HTML + SVG, presentation-ready):

- `site/index.html` → customer list
- `site/customers/[customer].html` → customer landing page (About + highlights + buttons)
- `site/[customer]-current-state.html` + `site/[customer]-future-state.html` → diagrams

---

## External vs internal usage

- **Customer-facing**: keep **Insider** OFF (default).
- **Internal**: toggle **Insider** ON to show ACV/stage overlays.

---

## Repository structure

```
Snowflake Architecture Patterns/
  START-HERE.md                  (this file)
  docs/                          (prompts + reference templates)
  brand/                         (official Snowflake logo pack)
  site/                          (static site: portal + customer pages + diagrams + assets)
  customer_profiles/             (auditable customer profiles used as source-of-truth)
  examples/                      (optional examples / templates)
```

---

## Workflow (per customer)

### 1) Gather inputs
Paste what you have (Raven output, notes, Lucid text, screenshots).

### Fast path (Cursor does everything)
If you want “paste Raven output once → generate the rest”, use:

- `docs/CURSOR-ONE-PASTE-WORKFLOW.md`

### 2) Create an intake (source of truth)
Create `customer_profiles/[customer]/customer_profile.md` that contains:
- **Customer basics**: what they do, key systems
- **Current state**: sources, ingestion, platform, consumption
- **Future state**: Snowflake product positioning + “replaces” mapping
- **Vendor/source list** (exact names) — used to fetch logos per customer
- **Internal-only fields** (ACV, stages, dates) explicitly marked for Insider overlay

### 3) Vendor logos (optional)
- Prefer using the existing vendor symbol library at `site/assets/source-logos/source-logos-symbols.html`.
  - Think of this file as a **catalog** of vendor SVG `<symbol id="logo-...">...</symbol>` definitions.
  - To use a vendor logo in a diagram, **copy** the needed `<symbol ...>` block(s) from that catalog into your diagram page’s SVG `<defs>`, then render it with `<use href="#logo-...">`.
  - We inline only the subset we need so each diagram page stays self-contained.
- If a vendor logo is missing, add it and regenerate the symbol library (keep icons consistent across customers).

### 4) Create the pages (deliverables you generate)
- Add the customer card to `site/index.html`
- Create `site/customers/[customer].html` (About + highlights + buttons)
- Create:
  - `site/[customer]-current-state.html`
  - `site/[customer]-future-state.html`

### 5) Navigation rules
- `site/index.html` → `site/customers/[customer].html`
- Customer landing → current / future
- Back arrow in current/future → `site/customers/[customer].html` (not the portal)

---

## Updated Raven prompts (copy/paste)

### A) Current state + vendor/source list (required)
```
Give me a detailed CURRENT STATE architecture for [CUSTOMER NAME].

Output as plain text (no tables).

Include:
- Customer summary (what they do)
- Data sources by category (and list the EXACT vendor/system names)
- Ingestion/ETL tools
- Snowflake usage (databases, schemas, warehouses, governance/security)
- Consumption (BI tools, apps, ML/AI tools)

CRITICAL:
- Provide the exact vendor/system list for ALL sources + pipelines + BI/AI tools (e.g., Oracle, SQL Server, SAP, Epic, Workday, S3, Kafka, Splunk, ServiceNow).
Each customer is different and we use this list to fetch logos.
```

### B) Salesforce / internal engagement (for Insider overlay)
```
For [CUSTOMER NAME], list internal Salesforce engagement details in plain text (no tables):

- Active opportunities (name, ACV, stage, close date)
- Active use-cases (name, ACV, stage/status, deployment date)
- Recently closed opportunities (won/lost + ACV)
```

### C) Future state positioning + explicit “replaces” mapping
```
Given the CURRENT STATE for [CUSTOMER NAME], propose a FUTURE STATE architecture on Snowflake.

Output as plain text (no tables).

Include:
- Which Snowflake products/features to introduce (Dynamic Tables, Snowpark, Snowpark ML, Cortex, Horizon, Streamlit, Sharing/Clean Rooms, Iceberg, etc.)
- For each, provide: why it matters + target users/personas + phased rollout (FY26/FY27/FY28)
- Provide an explicit REPLACES mapping in the form:
  "External thing → Snowflake capability"
  Example: "Apache Spark clusters → Snowpark"
```

---

## How to add a new customer (copy the pattern)

1. Add customer logo:
   - Add logo to `site/assets/customer-logos/[customer].png`

2. Add the customer to the portal:
   - Edit `site/index.html`
   - Link the customer card to `customers/[customer].html`

3. Create the two diagram pages:
   - `site/[customer]-current-state.html`
   - `site/[customer]-future-state.html`

---

## Icon guidance

- Prefer Snowflake official assets in `site/assets/icons-2026/` for Snowflake-native products.
- Prefer vendor logos as `<use href="#logo-...">` from `site/assets/source-logos/source-logos-symbols.html`
- If a vendor logo is missing, add it and regenerate the symbol library (keep it presentation-ready and consistent).

---

## Model guidance (Cursor)

- You do not need a specific LLM.
- For best results on diagram generation + layout, use the strongest model you have available in Cursor (high-reasoning models tend to do better).
