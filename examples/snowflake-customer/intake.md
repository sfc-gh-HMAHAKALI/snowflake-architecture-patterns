# Snowflake Customer — Customer Profile (Sanitized Example)

> **Status:** ✅ Example (sanitized)
> **Purpose:** Demonstrate the intake/profile structure without using any real customer names, products, or internal data.

---

## 1) Customer summary (public)

- **Customer:** Snowflake Customer (Example)
- **Industry:** Regulated analytics + connected devices (example)
- **Summary (public):** A representative enterprise that operates connected devices and regulated workflows. The data platform unifies device telemetry, enterprise applications, and analytics/ML to enable real-time insights with strong governance and auditability.

---

## 2) Current state (sources → ingestion/ETL → Snowflake → consumption)

### 2.1 Data sources

- **Operational databases:** SQL Server / Oracle / PostgreSQL / MySQL (example mix)
- **Connected device telemetry:** Continuous time-series events from field devices (example)
- **Enterprise apps:** CRM + ERP + billing platform (generic)
- **Security:** Vulnerability and audit event feeds (generic)

### 2.2 Ingestion / ETL

- **Batch + streaming:** Mixture of scheduled jobs and near-real-time ingestion (generic)
- **Transformations:** External Spark-style processing plus custom pipelines (generic)

### 2.3 Snowflake usage

- **Primary use cases:** EDW + data lake patterns + data engineering + ML-ready datasets
- **Governance:** Role-based controls, auditing, and regulated data handling

### 2.4 Consumption

- **BI:** Dashboards connected to Snowflake (generic)
- **Apps:** Internal portals and operational dashboards (generic)
- **AI/ML:** External ML tools today; roadmap to Snowflake-native ML (generic)

---

## 3) Future state (Snowflake-native) with explicit “X → Y” replaces mapping

### Snowflake products/features to introduce

- **Dynamic Tables** — simplify pipeline orchestration; auto-refresh analytics datasets
- **Snowpark** — run transformations close to governed data
- **Snowpark ML** — consolidate ML workflows into Snowflake-native patterns
- **Cortex (LLMs + Document AI)** — governed AI for unstructured documents
- **Horizon** — unified governance, lineage, and compliance reporting
- **Streamlit** — rapid operational and analytical apps
- **Secure Sharing + Clean Rooms** — privacy-preserving collaboration
- **Iceberg Tables** — open-format retention for large time-series datasets

### Explicit REPLACES mapping

- **Spark clusters → Snowpark**
- **Custom ETL pipelines → Dynamic Tables**
- **External ML platform → Snowpark ML**
- **External LLM APIs → Cortex**
- **Manual governance/audit workflows → Horizon**
- **Custom dashboards → Streamlit**
- **Ad-hoc partner exchanges → Clean Rooms + Secure Sharing**

---

## 4) Exact vendor/system list (for logos) — example only

> This is intentionally generic; replace with the real vendor list for an actual customer.

- Snowflake
- AWS / S3
- SQL Server, Oracle, PostgreSQL, MySQL
- Spark, Kafka (optional)
- Tableau / Power BI (optional)

---

## 5) 🔒 Internal-only fields

> **Empty in the sanitized example.** Do not put ACV/stage/opportunity details in shared materials.

