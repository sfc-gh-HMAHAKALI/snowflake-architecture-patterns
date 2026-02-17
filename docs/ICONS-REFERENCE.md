# Snowflake Icons & Logos Reference

> **Purpose:** Master catalog of all Snowflake-branded icons, logos, and architecture templates available for diagram generation. This file is the AI's reference when building architecture HTMLs.
>
> **Last Updated:** Feb 15, 2026

---

## Brand Colors

| Name | Hex | Usage |
|------|-----|-------|
| **Snowflake Blue** | `#29B5E8` | Primary brand color, icons, accents |
| **Midnight** | `#000000` | Titles |
| **Mid-Blue** | `#11567F` | Accent and sections |
| **Medium Gray** | `#585858` | Subheads and body copy |
| **Star Blue** | `#76C007` | Secondary (use sparingly) |
| **Valencia Orange** | `#FFF936` | Secondary (use sparingly) |
| **First Light** | `#D4dB98` | Secondary (use sparingly) |
| **Purple Moon** | `#724AA3` | Secondary (use sparingly) |

**Typography:** Arial Bold for titles, Arial for body. Fallback: Inter, sans-serif.

---

## Source Files

### SVG Files (Lucid Export — 18 slides)

| File | Content |
|------|---------|
| `1Copy of 2023-June Snowflake Logos & Icons.svg` | Change notes: new AI/ML icons, new Data Engineering icons |
| `2Copy of 2023-June Snowflake Logos & Icons.svg` | Snowflake Logo & Bug (blue on white, white on blue, clear space rules) |
| `3Copy of 2023-June Snowflake Logos & Icons.svg` | **General Icons** — 60+ icons: Desktop, App, Database, Search, Cloud, Management, etc. |
| `4Copy of 2023-June Snowflake Logos & Icons.svg` | **Industry Icons** — Healthcare, Public Sector, Financial, Retail/CPG, Manufacturing, Technology, Advertising/Media |
| `5Copy of 2023-June Snowflake Logos & Icons.svg` | **Workload Icons** — Data Warehouse, Unistore, AI/ML, Data Engineering, Data Lake, Collaboration, Cybersecurity, Applications (2 sets: highlighted + non-highlighted) |
| `1Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | Template Colors palette |
| `2Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | Typography guidelines |
| `3Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | Brand Do's |
| `4Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **AI Data Cloud** overview (Data Engineering, Analytics, AI, Apps & Collaboration) |
| `5Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **Snowflake Platform Architecture** — full layered view with all components |
| `6Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | Updated Snowflake Logo & Bug (2026) |
| `7Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **New Icons** — Product Categories (DE, Analytics, AI, Apps, Platform) + Messaging (Easy, Connected, Trusted) |
| `8Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **Industry Icons** (updated 2026) |
| `9Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **General Icons** — Document AI, Snowflake Marketplace, Dynamic Tables, External Tables, Hybrid Tables, Iceberg Tables, Snowpark Connector, etc. |
| `10Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **General Icons cont'd** — CSV, XML, JSON, SQL, IoT, Clockwork, Play, etc. |
| `11Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **General Icons cont'd** — Performance, Concurrency, Speed, Cost Savings, Pricing, Location, Enterprise, etc. |
| `12Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **Reference Architecture Icons** — Database, Snowflake Connector, Schema, Stream, Tag, Task, Volume, Virtual Warehouse, Pipe, Failover Group + sub-categories |
| `13Copy of SNOWFLAKE TEMPLATE JANUARY 2026.svg` | **Reference Architecture cont'd** — Functions (SCALE, CONSTRAINTS, RENAME, etc.), Table types, File types |

### PDF → SVG Conversions (10 pages)

Location: `pdf-pages-svg/`

| File | Content |
|------|---------|
| `page-01.svg` | **Full Snowflake Architecture Template** — Traditional Sources, Modern Sources, ELT/ETL Tools (Python, Spark, AWS Glue/EMR, Stitch, Matillion), Snowflake Account (EDW, Staging, Dev/Test, Clones, Time Travel, External Tables), Data Lake (JSON, XML, CSV, AVRO, Parquet, RAW), Consumption (External, Data Science, Ad hoc, BI & Analytics) |
| `page-02.svg` | **Data Loading Patterns** — JSON files, Lambda/Python/Azure Functions, API gateway, Spark Streaming, Kafka, Airflow + Copy Command flows |
| `page-03.svg` | **Continuous ELT (Streams & Tasks)** — Staging Tables → Table Defined Stream → Defined Task → Hub/Link/Satellite → Core EDW with Scheduled Tasks |
| `page-04.svg` | **Streams & Tasks Detail** — Snowpipe/Spark/Kafka → Staging Table → Table Stream → Task 1/2 → Multiple Tables → Refined/Curated/Staging EDW layers |
| `page-05.svg` | **Aggregation & Analytics** — RAW → Views/Materialized Views → Secure UDF, Secure View → Marketing/Sales data marts → BI Users, Third Party, Data Science |
| `page-06.svg` | **Data Lake Architecture** — GCS/S3/Azure Blob → Snowpipe/External Table → Snowflake Tables (Streams & Tasks) → Output Materialized Views → Data Lake export, Spark/JDBC connectors |
| `page-07.svg` | **Full Ecosystem Architecture** — Source→Lake→Stage→Warehouse→Mart→Semantic→Presentation layers + Partner logos: BI (Qlik, MicroStrategy, Yellowfin, Power BI, GoodData, Looker, Tableau), Data Science (Pyramid, Spark, R, Databricks, Dubole, Dataiku), ETL (Airflow, Lyft, Spark, Ab Initio, Fivetran, Matillion, Talend, Informatica, IBM, Alooma, Rivery, Stitch) |
| `page-08.svg` | **Empty Architecture Template** — Layered skeleton: Presentation/Analytic → Semantic/Federated → Mart/Aggregation → Warehouse → Stage → Lake/Raw → Source, with Access Control and Orchestration sidebars |
| `page-09.svg` | **Data Pipeline Alt 2** — Complex pipeline with medallion architecture: Event Data/Traditional → Kafka/Kinesis → S3/Blob → External Stage → Snowpipe → Multiple EDW cylinders (Staging, RAW, Curated, Refined, Sandbox, Active Archive, Errors) |
| `page-10.svg` | **Data Pipeline A** — Simplified: Event/Traditional → Kafka/Kinesis → External Stage → Snowpipe → Snowflake (Refined, Curated, Dev & Sandbox, Staging, RAW, Errors, Active Archive) with consumption personas |

### Jan 2026 Template PDF (official icon sheets)

Source: `Copy of SNOWFLAKE TEMPLATE JANUARY 2026.pdf` (71 pages) at repo root.

Converted subsets:
- `template-2026-pdf-pages-svg/` (SVG exports of key pages: 66, 67, 69, 70)
- `template-2026-pdf-pages-png/` (PNG previews of the same pages)

Extracted icons (cleaned for dark backgrounds):
- `template-2026-extracted-icons-alpha/` (transparent-background PNGs)

---

## Icon Catalog by Category

### Snowflake Product Icons (Jan 2026)

| Icon Name | Category | Description | Source File |
|-----------|----------|-------------|-------------|
| Data Engineering | Product | Gear/pipeline icon | Template 2026 - slide 7 |
| Analytics | Product | Bar chart icon | Template 2026 - slide 7 |
| AI | Product | Brain/neural icon | Template 2026 - slide 7 |
| Applications & Collaboration | Product | App grid icon | Template 2026 - slide 7 |
| Platform | Product | Layered platform icon | Template 2026 - slide 7 |
| Easy | Messaging | Simple gear | Template 2026 - slide 7 |
| Connected | Messaging | Network nodes | Template 2026 - slide 7 |
| Trusted | Messaging | Shield/badge | Template 2026 - slide 7 |

### Workload Icons (2 variants each: highlighted + non-highlighted)

| Icon Name | Color Hint | Source File |
|-----------|-----------|-------------|
| Data Warehouse | Blue | 2023 Icons - slide 5 |
| Unistore | Blue | 2023 Icons - slide 5 |
| AI/ML | Blue | 2023 Icons - slide 5 |
| Data Engineering | Blue | 2023 Icons - slide 5 |
| Data Lake | Blue | 2023 Icons - slide 5 |
| Collaboration | Blue | 2023 Icons - slide 5 |
| Cybersecurity | Blue | 2023 Icons - slide 5 |
| Applications | Blue | 2023 Icons - slide 5 |

### Industry Icons

| Icon Name | Source |
|-----------|--------|
| Public Sector (Education, Higher Ed, Federal, State/Local, Transport) | Template 2026 - slide 8 |
| Healthcare (Pharma, Provider, Payer, Patient Data, Life Science, Digital Health) | Template 2026 - slide 8 |
| Financial (Banking, Insurance, Fin Tech, Investments) | Template 2026 - slide 8 |
| Retail/CPG (eCommerce, CPG, Fulfillment, Data Providers) | Template 2026 - slide 8 |
| Manufacturing (Auto, Mining, Industry) | Template 2026 - slide 8 |
| Technology (Software, Hardware/Semi-conductors) | Template 2026 - slide 8 |
| Advertising/Media (Media Platforms, Gaming, Gambling, Telecom, Sports, Media Publishers) | Template 2026 - slide 8 |

### General Icons (comprehensive list from Template 2026 slides 9-11)

**Data & Storage:** Database, Data Lake, Snowflake Connector, Snowflake Marketplace, Dynamic Tables, External Tables, Hybrid Tables, Iceberg Tables, Unstructured Data, Semi-structured Data, Structured Data, Data Warehouse, Data Mesh, Data Lakehouse

**Compute & Processing:** Virtual Warehouse, Snowpark, Snowpark Connector, Containers, Apache Spark, CPU, GPU

**Governance:** Snowflake Horizon Catalog, Document AI, Security, Access, Tag, Schema

**Architecture Components:** Stream, Task, Volume, Pipe, Failover Group, Table (many variants), File (many variants), Functions (SCALE, CONSTRAINTS, RENAME, etc.)

**General Purpose:** Desktop, Application, 3rd Party, Search, Optimize, Communicate, Cloud, Management, Process, Security, IoT, Web App, Refresh, No, Back Up, Metadata, Alert, Monitor/Insights, Tools, Services, Mobile, Enterprise, Users, Code, Clockwork, Play, Documentation, Generic File, Blog, Webinar, Video, Case Study

**Metrics & Business:** Performance, Concurrency, Speed, Results, Cost Savings, Pricing, Location, Industry, Corporate, Target, Capacity, Consolidate, Time, Event

### Reference Architecture Icons (Template 2026 slides 12-13)

**Core:** Database, Snowflake Connector, Schema, Stream, Tag, Task, Volume, Virtual Warehouse, Pipe, Failover Group

**Sub-categories (variable text labels):** DISCOVERY, ACCOUNTING, SECURITY/ADMIN, HEALTHCARE, RESEARCH, PUBLIC, Policy (READ-ONLY, READ-ACCESS, DESIGN, NETWORK, MONITORING, ROLE), Storage, View, Materialization

**Functions:** SCALE, CONSTRAINTS, RENAME, INPUT, DELETE, AUTOMATION, TRANSFORM, AGGREGATE, DUPLICATE, JAVASCRIPT, PYTHON

**Tables:** Multiple table icon variants for different contexts

**Files:** Multiple file icon variants

### Partner/Ecosystem Logos (from PDF page 7)

**BI & Reporting:** Qlik, Amazon QuickSight, MicroStrategy, Yellowfin, Power BI, GoodData, Looker, Tableau

**Data Science & ML:** Pyramid Analytics, Spark, R, Databricks, Dubole, Dataiku

**ETL/Orchestration:** Airflow, Lyft, Spark, Ab Initio, Fivetran, Matillion, Talend, Informatica, IBM, Alooma, Rivery, Stitch

**Cloud Providers (from PDF page 1):** AWS, Microsoft Azure, Google Cloud

**Streaming:** Kafka, Amazon Kinesis

**Storage:** Amazon S3, GCS, Azure Blob

---

## Architecture Templates Available

| Template | Source | Description |
|----------|--------|-------------|
| Full Snowflake Architecture | PDF page 1 | Sources → ETL → Snowflake Account (EDW/Staging/Dev) → Data Lake → Consumption |
| Data Loading Patterns | PDF page 2 | 4 loading patterns: API, Spark Streaming, Kafka, Batch/Airflow |
| Streams & Tasks (Simple) | PDF page 3 | Hub/Link/Satellite pattern with Core EDW |
| Streams & Tasks (Detailed) | PDF page 4 | Multi-table with Snowpipe/Spark/Kafka input |
| Aggregation & Analytics | PDF page 5 | Views, Secure UDF, Data Sharing, BI Users |
| Data Lake Architecture | PDF page 6 | Full round-trip: ingest → process → export |
| Full Ecosystem + Partners | PDF page 7 | All layers + all partner logos (most comprehensive) |
| Empty Skeleton Template | PDF page 8 | Blank layered architecture for filling in |
| Medallion Pipeline (Complex) | PDF page 9 | Multiple EDW cylinders, full medallion |
| Medallion Pipeline (Simple) | PDF page 10 | Streamlined pipeline with consumption personas |
| AI Data Cloud Overview | Template 2026 - slide 4 | 4-pillar overview diagram |
| Platform Architecture | Template 2026 - slide 5 | Full platform layers with Horizon Catalog |

---

## How to Use in Diagram Generation

When generating HTML architecture diagrams:

1. **Icon style:** Use Snowflake Blue (#29B5E8) outline icons, matching the line-art style from the icon library
2. **Workload badges:** Use highlighted workload icons when a specific workload is the focus
3. **Industry icons:** Use Healthcare icons for healthcare customers, Manufacturing for manufacturing, etc.
4. **Architecture layers:** Follow the Source → Stage → Lake → Warehouse → Mart → Semantic → Presentation layer pattern from the templates
5. **Partner logos:** Use correct brand colors for partner tech (see ARCHITECTURE_DIAGRAM_TEMPLATE.md for hex codes)
6. **Data flow patterns:** Reference PDF pages 2-6, 9-10 for standard Snowflake data flow patterns

### SVG Source Files

The original SVG files in this folder contain the vector paths for every icon. To extract a specific icon:
1. Open the relevant SVG in a browser
2. Use browser DevTools to inspect and copy the specific `<path>` / `<g>` element
3. Wrap in a `<symbol>` definition for reuse in architecture HTMLs

The `pdf-pages-svg/` folder contains SVG conversions of the reference architecture slides — these can be used as starting-point templates.

---

## Git Notes

When sharing/publishing, include:
- ✅ This `ICONS-REFERENCE.md` file
- ✅ All `.svg` files (the icon source files)
- ✅ `pdf-pages-svg/` folder (converted architecture templates)
- ✅ `Reference & Example Slides.pdf` (original PDF)
- ❌ `pdf-pages-png/` folder (temporary — can be regenerated)
- ❌ `svg-previews/` folder (temporary — can be regenerated)
