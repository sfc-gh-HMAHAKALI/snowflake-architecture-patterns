# Snowflake Architecture Patterns

## What to do after cloning

- Open `START-HERE.md` for the workflow and updated Raven prompts.
- Open `site/index.html` in your browser to use the portal (customer list → customer landing → current/future).

## Fast path (recommended)

- If you want “paste Raven output once → everything generated”, use:
  - `docs/CURSOR-ONE-PASTE-WORKFLOW.md`

## Quick local preview

- No build step required.
- Double-click `site/index.html` (or open it via your browser).

## Where things live

- **Site (portal + customer pages + diagrams + assets)**: `site/`
- **Prompts/templates**: `docs/`
- **Snowflake brand assets**: `brand/`
- **Customer profiles (source-of-truth)**: `customer_profiles/`
- **Examples/templates**: `examples/`

## Add a new customer (high level)

- Add logo to `site/assets/customer-logos/[customer].png`
- Add a customer card to `site/index.html` (link it to `customers/[customer].html`)
- Create:
  - `site/customers/[customer].html`
  - `site/[customer]-current-state.html`
  - `site/[customer]-future-state.html`
- If a vendor logo is missing, update the vendor logo symbol library in `site/assets/source-logos/` so diagrams can reference `<use href="#logo-...">`.

## Model guidance (Cursor)

- You do not need a specific LLM.
- For best results on diagram generation + layout, use the strongest model you have available in Cursor (e.g., a high-reasoning GPT or Claude-tier model).
