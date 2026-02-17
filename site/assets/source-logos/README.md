## Source logos (vendor icons)

This folder holds vendor/source logo SVGs and a compiled `<symbol>` library used by diagrams.

### Files
- **`*.svg`**: raw vendor SVGs (downloaded or manually added)
- **`source-logos-symbols.html`**: generated `<symbol>` definitions (include/copy into diagram `<defs>`)
- **`fetch_source_logos.py`**: helper to download vendor SVGs and rebuild `source-logos-symbols.html`

### Fetch new logos

```bash
python3 fetch_source_logos.py Oracle "SQL Server" MySQL PostgreSQL Salesforce --skip-missing
```

If you see SSL/certificate errors in a restricted sandbox, retry with:

```bash
python3 fetch_source_logos.py Tableau Kafka S3 --skip-missing --insecure
```

### Diagram usage

In your diagram `<defs>`, include the generated symbols (or copy/paste them), then reference with:

```svg
<use href="#logo-oracle" x="..." y="..." width="..." height="..."/>
```

