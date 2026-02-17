# Demo runbook (10–15 minutes)

## 🔔 Reminder (do before you log off)

- Keep the demo/customer example **sanitized**: no real customer names, no proprietary device/app names, no internal opportunity details.

---

## Demo goals (what the audience should leave with)

- “This is presentation-ready”: smooth UX, subtle motion, tooltips, presenter mode, insider toggle (off by default).
- “This is repeatable”: clear folder structure + a simple workflow to add a new customer.
- “This is fast”: show how Raven output can be pasted into Cursor to generate the new pages.

---

## Pre-demo checklist (do tonight)

### Browser / pages
- Open `site/index.html` in a browser tab and keep it pinned.
- Open Snowflake Customer pages in separate tabs:
  - `site/customers/snowflake-customer.html`
  - `site/snowflake-customer-current-state.html`
  - `site/snowflake-customer-future-state.html`
- Make sure the pages load locally (no server required).

### Cursor / docs tabs
- Open these files in Cursor:
  - `START-HERE.md`
  - `README.md`
  - `docs/CURSOR-ONE-PASTE-WORKFLOW.md`

### Raven “new customer” segment (pre-run required)
- **Pre-run Raven** for your demo customer and save the output somewhere you can paste fast.
- Create a new folder for demo artifacts so nothing mixes with your main talk:
  - `demo_runs/YYYY-MM-DD-demo/`
  - Put the pre-run Raven output in: `demo_runs/YYYY-MM-DD-demo/raven_output.txt`
  - (Optional) Put a prepared “one paste” prompt in: `demo_runs/YYYY-MM-DD-demo/one_paste_prompt.txt`

### Cursor generation rehearsal (quick dry run)
- Do a dry run once so you know:
  - Which files will be created
  - How long it takes
  - What you’ll say while it runs
- For the **live demo**, you can re-run the same steps but keep output isolated under `demo_runs/...` (or generate diagrams without adding them to the main `site/index.html`).

---

## Run-of-show (time-boxed)

### 0:00–0:45 — Set context
- “This is a static, presentation-ready architecture portal.”
- “No build step; open `site/index.html`.”

### 0:45–6:30 — Product demo (focus the example customer)
1) On `site/index.html`
   - Show customer cards.
   - Click **Snowflake Customer** (goes to customer overview).

2) On `site/customers/snowflake-customer.html`
   - Show “About this customer” + highlights quickly.
   - Click **Open Current State**.

3) On `site/snowflake-customer-current-state.html`
   - Hover a few boxes to show **tooltips** are clean/presenter-ready.
   - Toggle **Theme** (quick).
   - Toggle **Presenter mode** and use → once or twice (don’t overdo).
   - Mention **Insider overlay exists** but keep it OFF unless your audience is internal-only.
   - Click **Future State** (nav button).

4) On `site/snowflake-customer-future-state.html`
   - Highlight the “consolidation” storyline (replaces mapping).
   - Show 1–2 tooltips + presenter step.
   - Use “Current” nav briefly if needed, then back to **Customers**.

### 6:30–10:00 — “How to create this yourself” (repo tour)
1) Open `START-HERE.md`
   - Explain the simplified structure:
     - `site/` = landing + diagrams + assets
     - `customer_profiles/` = source of truth
     - `docs/` = prompts/workflow
2) Open `docs/CURSOR-ONE-PASTE-WORKFLOW.md`
   - Point to the one-paste prompt and explain “Raven output in → files out.”

### 10:00–14:00 — Raven → Cursor generation (show the output; paste fast)
1) **Do not run Raven live.** Say: “I pre-ran Raven and here is the output.”
2) Open `demo_runs/.../raven_output.txt` and copy it.
3) Paste into Cursor with the one-paste format.
4) While Cursor generates:
   - Narrate what’s being created:
     - `customer_profiles/<new>/customer_profile.md`
     - `site/<new>-current-state.html`
     - `site/<new>-future-state.html`
   - If you want to keep the main landing page “clean” during the talk, don’t add the new customer to `site/index.html` live—just open the generated HTML directly.

### 14:00–15:00 — Close
- Re-state: “Presentation-ready, repeatable, fast.”
- “Next: we’ll add a generic ‘Snowflake Customer’ example for onboarding.”

---

## Contingencies (if anything goes sideways)

- If animations lag: don’t toggle presenter; just show tooltips and layouts.
- If generation takes too long: open the pre-generated files under `demo_runs/...` and show them as “the output.”
- If a logo is missing: say “icons are extensible via the vendor symbol library; missing ones are easy to add.”

