#!/usr/bin/env python3
"""
Fetch vendor/source logos as SVGs and update `source-logos-symbols.html` as <symbol> defs.

Preferred source: https://cdn.simpleicons.org

Usage:
  python3 fetch_source_logos.py Tableau Kafka S3 --skip-missing

Behavior:
- Keeps existing symbols in `source-logos-symbols.html` and only adds/replaces the requested ones.
- Writes raw downloaded SVGs into this folder (by Simple Icons slug) for traceability/reuse.
"""

from __future__ import annotations

from pathlib import Path
import argparse
import re
import ssl
import sys
from urllib.request import urlopen, Request


DIR = Path(__file__).resolve().parent
OUT_SYMBOLS = DIR / "source-logos-symbols.html"

# Aliases -> (canonical_id, simpleicons_slug)
# canonical_id becomes the symbol id: `logo-{canonical_id}`
ALIASES: dict[str, tuple[str, str]] = {
    # Databases / systems
    "sqlserver": ("sqlserver", "microsoftsqlserver"),
    "sql server": ("sqlserver", "microsoftsqlserver"),
    "mssql": ("sqlserver", "microsoftsqlserver"),
    "microsoft sql server": ("sqlserver", "microsoftsqlserver"),
    "oracle": ("oracle", "oracle"),
    "mysql": ("mysql", "mysql"),
    "postgres": ("postgresql", "postgresql"),
    "postgresql": ("postgresql", "postgresql"),
    "salesforce": ("salesforce", "salesforce"),
    "tableau": ("tableau", "tableau"),
    "aws": ("aws", "amazonaws"),
    "amazon web services": ("aws", "amazonaws"),
    "amazonaws": ("aws", "amazonaws"),
    "apache spark": ("spark", "apachespark"),
    "spark": ("spark", "apachespark"),
    # Pipelines / infra
    "kafka": ("kafka", "apachekafka"),
    "apache kafka": ("kafka", "apachekafka"),
    "s3": ("s3", "amazons3"),
    "amazon s3": ("s3", "amazons3"),
    # Misc (extend as needed)
    "servicenow": ("servicenow", "servicenow"),
    "workday": ("workday", "workday"),
    "sap": ("sap", "sap"),
    "jira": ("jira", "jira"),
    "confluence": ("confluence", "confluence"),
    "splunk": ("splunk", "splunk"),
    "databricks": ("databricks", "databricks"),
    # Marketing / apps
    "marketo": ("marketo", "marketo"),
    # Cloud analytics
    "bigquery": ("bigquery", "googlebigquery"),
    "google bigquery": ("bigquery", "googlebigquery"),
    "redshift": ("redshift", "amazonredshift"),
    "amazon redshift": ("redshift", "amazonredshift"),
    "sagemaker": ("sagemaker", "amazonsagemaker"),
    "amazon sagemaker": ("sagemaker", "amazonsagemaker"),
    # Infra / virtualization
    "vmware": ("vmware", "vmware"),
    "vmware vsphere": ("vmware", "vmware"),
    "vcenter": ("vmware", "vmware"),
    "vmware vcenter": ("vmware", "vmware"),
    "vmware esx": ("vmware", "vmware"),
    "vmware esxi": ("vmware", "vmware"),
    # ETL / integration
    "matillion": ("matillion", "matillion"),
    "azure data factory": ("azuredatafactory", "azuredatafactory"),
    # AI/ML
    "anthropic": ("anthropic", "anthropic"),
    "pytorch": ("pytorch", "pytorch"),
    "tensorflow": ("tensorflow", "tensorflow"),
    # Workflow
    "nextflow": ("nextflow", "nextflow"),
}


def normalize_vendor(name: str) -> tuple[str, str]:
    key = re.sub(r"\s+", " ", name.strip().lower())
    if key in ALIASES:
        return ALIASES[key]
    # fallback: infer slug, use same value for canonical id
    slug = re.sub(r"[^a-z0-9]+", "", key)
    return slug, slug


def symbol_id(canonical: str) -> str:
    return f"logo-{canonical}"


def svg_path(canonical: str) -> Path:
    # Keep filenames stable even if we change upstream providers/slugs
    return DIR / f"{canonical}.svg"


def fetch_url(url: str, user_agent: str, *, insecure: bool) -> str:
    req = Request(url, headers={"User-Agent": user_agent})
    ctx = ssl._create_unverified_context() if insecure else ssl.create_default_context()
    with urlopen(req, timeout=20, context=ctx) as resp:
        data = resp.read()
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("utf-8", errors="replace")


def fetch_svg(canonical: str, slug: str, user_agent: str, *, insecure: bool) -> str:
    # Try Simple Icons CDN first; if the icon isn't available, fall back to Iconify's logos set.
    iconify_name = {
        "tableau": "tableau-icon",
        "s3": "aws-s3",  # Iconify naming
    }.get(canonical, canonical)

    candidates = [
        f"https://cdn.simpleicons.org/{slug}",
        f"https://api.iconify.design/simple-icons:{slug}.svg",
        f"https://api.iconify.design/logos:{iconify_name}.svg",
    ]

    last_err: Exception | None = None
    for url in candidates:
        try:
            return fetch_url(url, user_agent=user_agent, insecure=insecure)
        except Exception as e:
            last_err = e
            continue
    raise RuntimeError(f"all providers failed for {canonical} ({slug}): {last_err}")


def infer_viewbox(svg_text: str) -> str:
    m = re.search(r'viewBox="([^"]+)"', svg_text)
    if m:
        return m.group(1)
    wm = re.search(r'\bwidth="([0-9.]+)"', svg_text)
    hm = re.search(r'\bheight="([0-9.]+)"', svg_text)
    if wm and hm:
        w = float(wm.group(1))
        h = float(hm.group(1))
        w = int(w) if w.is_integer() else w
        h = int(h) if h.is_integer() else h
        return f"0 0 {w} {h}"
    return "0 0 24 24"


def make_symbol(sym_id: str, svg_text: str) -> str:
    view = infer_viewbox(svg_text)
    inner = re.sub(r"^.*?<svg[^>]*>", "", svg_text, flags=re.S | re.I)
    inner = re.sub(r"</svg>\s*$", "", inner, flags=re.S | re.I).strip()
    inner = re.sub(r"<\?xml[^>]*\?>", "", inner).strip()
    inner = re.sub(r"<!DOCTYPE[^>]*>", "", inner, flags=re.I).strip()
    inner = re.sub(r"<title>.*?</title>", "", inner, flags=re.S | re.I)
    inner = re.sub(r"<desc>.*?</desc>", "", inner, flags=re.S | re.I)
    # Simple Icons often ships unstyled paths; make them colorable via `currentColor`.
    if "fill=" not in inner:
        inner = f'<g fill="currentColor">{inner}</g>'
    return f'<symbol id="{sym_id}" viewBox="{view}">{inner}</symbol>'

def load_existing_symbols() -> dict[str, str]:
    if not OUT_SYMBOLS.exists():
        return {}
    txt = OUT_SYMBOLS.read_text(encoding="utf-8", errors="replace")
    found = re.findall(r'(<symbol\s+[^>]*id="([^"]+)"[^>]*>.*?</symbol>)', txt, flags=re.S | re.I)
    return {sym_id: block for (block, sym_id) in found}


def write_symbols(symbols_by_id: dict[str, str]) -> None:
    ordered = [symbols_by_id[k] for k in sorted(symbols_by_id.keys())]
    OUT_SYMBOLS.write_text("\n".join(ordered) + "\n", encoding="utf-8")


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("vendors", nargs="+", help="Vendor/source names, e.g. Oracle, SQL Server, Workday")
    ap.add_argument("--skip-missing", action="store_true", help="If fetch fails, skip instead of failing")
    ap.add_argument("--user-agent", default="ArchitectureDiagramGenerator/1.0", help="HTTP User-Agent header")
    ap.add_argument("--insecure", action="store_true", help="Disable SSL cert verification (useful in restricted sandboxes)")
    args = ap.parse_args(argv)

    reqs = [(n, *normalize_vendor(n)) for n in args.vendors]  # (name, canonical, slug)
    symbols = load_existing_symbols()

    for name, canonical, slug in reqs:
        p = svg_path(canonical)
        if p.exists():
            continue
        try:
            svg = fetch_svg(canonical, slug, user_agent=args.user_agent, insecure=args.insecure)
            if "<svg" not in svg.lower():
                raise RuntimeError("response did not look like SVG")
            p.write_text(svg, encoding="utf-8")
            print(f"saved {p.name}")
        except Exception as e:
            msg = f"failed to fetch {name} ({slug}): {e}"
            if args.skip_missing:
                print(msg, file=sys.stderr)
                continue
            raise RuntimeError(msg) from e

    updated: list[str] = []
    for _name, canonical, slug in reqs:
        p = svg_path(canonical)
        if not p.exists():
            continue
        raw = p.read_text(encoding="utf-8", errors="replace")
        sym = make_symbol(symbol_id(canonical), raw)
        symbols[symbol_id(canonical)] = sym
        updated.append(symbol_id(canonical))

    write_symbols(symbols)
    print(f"wrote {OUT_SYMBOLS.name}")
    print("updated:", ", ".join(updated))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

