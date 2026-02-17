# Snowflake Customer Architecture Diagram Generator

## 🎯 Purpose
This template enables you to create professional, Snowflake-branded architecture diagrams for customer engagements. The output will be self-contained HTML files with embedded SVG graphics.

---

## 📋 PROMPT TEMPLATE

Copy and paste the following prompt into Cursor, then fill in the customer details:

---

```
Create a professional Snowflake customer architecture diagram in HTML/SVG format for [CUSTOMER NAME].

## Design Requirements

### Visual Style
- Clean, modern enterprise aesthetic
- Light background (#f8fafc) with white cards
- Snowflake brand color (#29B5E8) as primary accent
- Color-coded layers:
  - Data Sources: Orange/Amber (#fef3c7 bg, #f59e0b border)
  - ETL/Ingestion: Green (#dcfce7 bg, #22c55e border)
  - Snowflake Platform: Light Blue (#eff6ff bg, #29B5E8 border)
  - BI/Analytics: Purple (#faf5ff bg, #a855f7 border)
  - AI/ML: Pink (#fdf2f8 bg, #ec4899 border)

### Layout Structure
- Header with customer logo, title, subtitle, and "Powered by Snowflake" badge
- Color-coded legend bar
- Main SVG architecture diagram (min 2200px wide, 950px tall)
- Stats bar with 6 key metrics
- Benefits grid (3x2) highlighting value

### Technology Logos
Use these exact SVG definitions for technology icons (include ALL in <defs>):

**Database Logos:**
- SQL Server: #CC2927 red with "SQL" text
- Oracle: #F80000 red with "ORACLE" text
- MySQL: #00758F teal with "MySQL" text
- PostgreSQL: #336791 blue with "PgSQL" text
- MongoDB: #47A248 green with leaf icon
- Redshift: #8C4FFF purple with hexagon
- BigQuery: #4285F4 blue with grid icon
- Teradata: #F37440 orange with "TD" text

**Cloud Platform Logos:**
- AWS: #FF9900 orange with smile arrow
- Azure: #0078D4 blue with window icon
- GCP: #4285F4 blue with cloud icon

**ETL/Data Engineering Logos:**
- Apache Spark: #E25A1C orange with star/spark
- Databricks: #FF3621 red with diamond layers
- Fivetran: #0073FF blue with "F" icon
- Kafka: #231F20 black with "K" icon
- Snowpipe: #29B5E8 with pipe/flow icon
- Airflow: #017CEE blue with wind icon

**Healthcare-Specific Logos:**
- Epic: #E31837 red with "EPIC" text
- Cerner: #1E3A5F navy with "C" icon
- Health Catalyst: #00A3E0 cyan with cross

**BI/Analytics Logos:**
- Tableau: #E97627 orange with cross pattern
- Power BI: #F2C811 yellow with chart
- Looker: #4285F4 blue with eye icon
- Streamlit: #FF4B4B red with "S" icon

**AI/ML Logos:**
- SageMaker: #FF9900 orange with neural network
- TensorFlow: #FF6F00 orange with "TF"
- PyTorch: #EE4C2C red with flame
- OpenAI: #412991 purple with spiral
- Cortex: #8b5cf6 purple with brain icon
- Mosaic ML: #6366f1 indigo with grid

**Snowflake-Specific Icons:**
- Snowflake logo: #29B5E8 with 6-pointed snowflake
- Virtual Warehouse: 3D cube in Snowflake blue
- EDW cylinder: Database cylinder in Snowflake blue
- Native Connector: Snowflake with connection lines

### Required SVG Symbol Definitions
Include this complete <defs> block in your SVG:

```svg
<defs>
    <!-- Gradients -->
    <linearGradient id="snowflakeBlue" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:#29B5E8"/>
        <stop offset="100%" style="stop-color:#1d9cc9"/>
    </linearGradient>
    
    <!-- Arrow markers -->
    <marker id="arrowGray" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#94a3b8"/>
    </marker>
    <marker id="arrowBlue" markerWidth="10" markerHeight="10" refX="9" refY="3" orient="auto">
        <path d="M0,0 L0,6 L9,3 z" fill="#29B5E8"/>
    </marker>
    
    <!-- Epic EHR -->
    <symbol id="epic-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#E31837"/>
        <text x="20" y="26" text-anchor="middle" font-family="Inter" font-size="10" font-weight="700" fill="white">EPIC</text>
    </symbol>
    
    <!-- SQL Server -->
    <symbol id="sql-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#CC2927"/>
        <text x="20" y="26" text-anchor="middle" font-family="Inter" font-size="10" font-weight="700" fill="white">SQL</text>
    </symbol>
    
    <!-- Oracle -->
    <symbol id="oracle-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#F80000"/>
        <text x="20" y="26" text-anchor="middle" font-family="Inter" font-size="8" font-weight="700" fill="white">ORACLE</text>
    </symbol>
    
    <!-- MySQL -->
    <symbol id="mysql-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#00758F"/>
        <text x="20" y="26" text-anchor="middle" font-family="Inter" font-size="7" font-weight="600" fill="white">MySQL</text>
    </symbol>
    
    <!-- PostgreSQL -->
    <symbol id="postgres-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#336791"/>
        <text x="20" y="26" text-anchor="middle" font-family="Inter" font-size="6" font-weight="600" fill="white">PgSQL</text>
    </symbol>
    
    <!-- Redshift -->
    <symbol id="redshift-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#8C4FFF"/>
        <polygon points="20,10 28,16 28,26 20,32 12,26 12,16" fill="none" stroke="white" stroke-width="2"/>
        <circle cx="20" cy="21" r="4" fill="white"/>
    </symbol>
    
    <!-- BigQuery -->
    <symbol id="bigquery-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#4285F4"/>
        <path d="M14 14H26V26H14V14Z" fill="white" opacity="0.3"/>
        <path d="M18 18V22H22V18H18Z" fill="white"/>
        <circle cx="26" cy="26" r="4" fill="white"/>
    </symbol>
    
    <!-- Teradata -->
    <symbol id="teradata-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#F37440"/>
        <text x="20" y="26" text-anchor="middle" font-family="Inter" font-size="10" font-weight="700" fill="white">TD</text>
    </symbol>
    
    <!-- Amazon/AWS -->
    <symbol id="amazon-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#FF9900"/>
        <path d="M12 22C12 22 16 26 20 26C24 26 28 22 28 22" stroke="white" stroke-width="2" fill="none" stroke-linecap="round"/>
        <path d="M26 22L28 24" stroke="white" stroke-width="2" fill="none" stroke-linecap="round"/>
    </symbol>
    
    <!-- SageMaker -->
    <symbol id="sagemaker-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#FF9900"/>
        <circle cx="20" cy="16" r="4" fill="white"/>
        <path d="M12 28C12 24 15 22 20 22C25 22 28 24 28 28" stroke="white" stroke-width="2" fill="none"/>
        <circle cx="14" cy="26" r="2" fill="white"/>
        <circle cx="26" cy="26" r="2" fill="white"/>
    </symbol>
    
    <!-- Azure -->
    <symbol id="azure-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#0078D4"/>
        <path d="M12 28L20 12L24 20L32 20L18 28H12Z" fill="white"/>
    </symbol>
    
    <!-- GCP -->
    <symbol id="gcp-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#4285F4"/>
        <path d="M14 24C14 20 17 17 21 17H26L28 14H21C15 14 10 19 10 25C10 28 12 30 14 31" stroke="white" stroke-width="2" fill="none"/>
        <circle cx="26" cy="20" r="4" fill="#EA4335"/>
        <circle cx="20" cy="28" r="4" fill="#34A853"/>
    </symbol>
    
    <!-- Apache Spark -->
    <symbol id="spark-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#E25A1C"/>
        <path d="M20 10L22 18L30 18L24 23L26 31L20 26L14 31L16 23L10 18L18 18L20 10Z" fill="white"/>
    </symbol>
    
    <!-- Databricks -->
    <symbol id="databricks-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#FF3621"/>
        <path d="M12 20L20 14L28 20L20 26L12 20Z" fill="white"/>
        <path d="M12 24L20 18L28 24" stroke="white" stroke-width="2" fill="none"/>
    </symbol>
    
    <!-- Fivetran -->
    <symbol id="fivetran-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#0073FF"/>
        <text x="20" y="27" text-anchor="middle" font-family="Inter" font-size="16" font-weight="700" fill="white">F</text>
    </symbol>
    
    <!-- Kafka -->
    <symbol id="kafka-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#231F20"/>
        <circle cx="20" cy="14" r="4" fill="white"/>
        <circle cx="14" cy="26" r="3" fill="white"/>
        <circle cx="26" cy="26" r="3" fill="white"/>
        <line x1="20" y1="18" x2="14" y2="23" stroke="white" stroke-width="2"/>
        <line x1="20" y1="18" x2="26" y2="23" stroke="white" stroke-width="2"/>
    </symbol>
    
    <!-- Tableau -->
    <symbol id="tableau-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#E97627"/>
        <rect x="18" y="10" width="4" height="8" fill="white"/>
        <rect x="10" y="18" width="8" height="4" fill="white"/>
        <rect x="22" y="18" width="8" height="4" fill="white"/>
        <rect x="18" y="22" width="4" height="8" fill="white"/>
    </symbol>
    
    <!-- Power BI -->
    <symbol id="powerbi-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#F2C811"/>
        <rect x="12" y="20" width="5" height="10" fill="white"/>
        <rect x="18" y="16" width="5" height="14" fill="white"/>
        <rect x="24" y="12" width="5" height="18" fill="white"/>
    </symbol>
    
    <!-- Streamlit -->
    <symbol id="streamlit-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#FF4B4B"/>
        <text x="20" y="27" text-anchor="middle" font-family="Inter" font-size="16" font-weight="700" fill="white">S</text>
    </symbol>
    
    <!-- TensorFlow -->
    <symbol id="tensorflow-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#FF6F00"/>
        <text x="20" y="25" text-anchor="middle" font-family="Inter" font-size="10" font-weight="600" fill="white">TF</text>
    </symbol>
    
    <!-- PyTorch -->
    <symbol id="pytorch-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#EE4C2C"/>
        <path d="M20 10L20 22L28 26" stroke="white" stroke-width="2" fill="none" stroke-linecap="round"/>
        <circle cx="14" cy="26" r="4" fill="white"/>
    </symbol>
    
    <!-- Mosaic ML -->
    <symbol id="mosaic-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#6366f1"/>
        <rect x="12" y="12" width="6" height="6" fill="white"/>
        <rect x="22" y="12" width="6" height="6" fill="white"/>
        <rect x="12" y="22" width="6" height="6" fill="white"/>
        <rect x="22" y="22" width="6" height="6" fill="white"/>
    </symbol>
    
    <!-- OpenAI -->
    <symbol id="openai-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#412991"/>
        <path d="M20 10C15 10 12 14 12 18C12 22 15 25 18 26L22 26C25 25 28 22 28 18C28 14 25 10 20 10Z" stroke="white" stroke-width="2" fill="none"/>
        <circle cx="20" cy="18" r="3" fill="white"/>
    </symbol>
    
    <!-- Cortex AI -->
    <symbol id="cortex-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#8b5cf6"/>
        <circle cx="20" cy="20" r="6" fill="white"/>
        <circle cx="20" cy="20" r="3" fill="#8b5cf6"/>
        <path d="M20 8V14M20 26V32M8 20H14M26 20H32" stroke="white" stroke-width="2"/>
    </symbol>
    
    <!-- Snowflake Connector -->
    <symbol id="snowflake-connector" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#29B5E8"/>
        <line x1="20" y1="10" x2="20" y2="30" stroke="white" stroke-width="2"/>
        <line x1="10" y1="20" x2="30" y2="20" stroke="white" stroke-width="2"/>
        <line x1="12" y1="12" x2="28" y2="28" stroke="white" stroke-width="2"/>
        <line x1="28" y1="12" x2="12" y2="28" stroke="white" stroke-width="2"/>
        <circle cx="20" cy="20" r="3" fill="white"/>
    </symbol>
    
    <!-- Virtual Warehouse -->
    <symbol id="warehouse-icon" viewBox="0 0 40 40">
        <path d="M8 24L20 18L32 24L20 30L8 24Z" fill="#29B5E8"/>
        <path d="M8 24L8 16L20 10L20 18L8 24Z" fill="#1d9cc9"/>
        <path d="M20 18L20 10L32 16L32 24L20 18Z" fill="#5bc5ed"/>
    </symbol>
    
    <!-- EDW Cylinder -->
    <symbol id="edw-icon" viewBox="0 0 40 50">
        <ellipse cx="20" cy="8" rx="16" ry="6" fill="#1d9cc9"/>
        <path d="M4 8V42C4 45.31 11.16 48 20 48C28.84 48 36 45.31 36 42V8" fill="#29B5E8"/>
        <ellipse cx="20" cy="8" rx="16" ry="6" fill="#1d9cc9"/>
        <ellipse cx="20" cy="18" rx="16" ry="4" fill="none" stroke="#1d9cc9" stroke-width="1"/>
        <ellipse cx="20" cy="28" rx="16" ry="4" fill="none" stroke="#1d9cc9" stroke-width="1"/>
        <ellipse cx="20" cy="38" rx="16" ry="4" fill="none" stroke="#1d9cc9" stroke-width="1"/>
    </symbol>
    
    <!-- Health Catalyst -->
    <symbol id="healthcatalyst-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#00A3E0"/>
        <path d="M14 20H26M20 14V26" stroke="white" stroke-width="3" stroke-linecap="round"/>
    </symbol>
    
    <!-- Salesforce -->
    <symbol id="salesforce-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#00A1E0"/>
        <path d="M12 24C12 20 15 18 18 18C20 16 23 16 26 18C29 18 32 21 32 24C32 28 29 30 26 30H14C11 30 8 27 12 24Z" fill="white"/>
    </symbol>
    
    <!-- Airflow -->
    <symbol id="airflow-logo" viewBox="0 0 40 40">
        <rect x="4" y="4" width="32" height="32" rx="4" fill="#017CEE"/>
        <path d="M10 20C14 16 18 20 22 16C26 12 30 16 30 20C30 24 26 28 22 24C18 20 14 24 10 20Z" stroke="white" stroke-width="2" fill="none"/>
    </symbol>
</defs>
```

### HTML/CSS Structure
Use Inter or Plus Jakarta Sans font from Google Fonts. Structure:
1. Container with 40px padding
2. Header flex row with logo and Snowflake badge
3. Legend bar with color-coded items
4. Architecture wrapper with SVG viewBox="0 0 2200 950"
5. Stats bar grid (6 columns)
6. Benefits grid (3 columns, 2 rows)

### Data Flow Arrows
Add animated flow paths between layers:
```css
@keyframes flowPulse {
    0%, 100% { stroke-opacity: 0.4; }
    50% { stroke-opacity: 1; }
}
.flow-animated { animation: flowPulse 2s ease-in-out infinite; }
```

---

## Customer Information

### Company Overview
[COMPANY NAME]
- Industry: [e.g., Healthcare, Pharmacy, Medical Devices]
- Headquarters: [City, State]
- Key Facts: [e.g., Founded 2015, Acquired by X in 2023, 26 locations]

### Data Sources
**Core Databases:**
- [List databases: SQL Server, Oracle, MySQL, PostgreSQL, etc.]

**Cloud Platforms:**
- [AWS, GCP, Azure - note which is primary]

**Healthcare/Industry Systems:**
- [Epic EHR, Cerner, Salesforce, etc.]

**Other Systems:**
- [Contact centers, manufacturing systems, etc.]

### ETL & Data Engineering
- [Apache Spark, Databricks, Fivetran, Kafka, etc.]
- [Custom pipelines, SFTP transfers, etc.]
- [Note any Snowflake-native tools: Snowpipe, native connectors]

### Snowflake Platform Usage
**Use Cases:**
- [List key use cases without internal status info]

**Data Domains:**
- [Clinical, Financial, Operational, etc.]

**Virtual Warehouses:**
- [List warehouse purposes: Analytics, Clinical, ETL, etc.]

### Consumption Layer
**BI Tools:**
- [Tableau, Power BI, Streamlit, custom dashboards]

**AI/ML:**
- [SageMaker, TensorFlow, PyTorch, Cortex AI, etc.]

### Key Stats (for stats bar)
- [Stat 1]: [Value] (e.g., "26" California Locations)
- [Stat 2]: [Value]
- [Stat 3]: [Value]
- [Stat 4]: [Value]
- [Stat 5]: [Value]
- [Stat 6]: [Value]

### Key Benefits (for benefits grid)
1. [Benefit title]: [Description]
2. [Benefit title]: [Description]
3. [Benefit title]: [Description]
4. [Benefit title]: [Description]
5. [Benefit title]: [Description]
6. [Benefit title]: [Description]

---

Generate a complete, self-contained HTML file with all SVG graphics inline. Do not use external images or dependencies other than Google Fonts.
```

---

## 🎨 EXAMPLE: One Medical Input

Here's an example of well-structured input:

```
## Customer Information

### Company Overview
One Medical
- Industry: Primary Care / Digital Health
- Headquarters: San Francisco, CA
- Key Facts: Founded 2015, Acquired by Amazon Feb 2023 (~$3.9B), 26 California locations

### Data Sources
**Core Databases:**
- Microsoft SQL Server (legacy operational)
- Oracle, MySQL, PostgreSQL (supporting apps)
- Redshift (legacy AWS warehouse)
- BigQuery (legacy GCP analytics)

**Healthcare Systems:**
- Epic EHR (primary clinical documentation)
- Contact Center systems (Cx1 Analytics)
- Tasking systems (EMR task management)
- Digital health platforms (appointments, virtual visits, Rx)

### ETL & Data Engineering
- Apache Spark (data processing)
- SFTP transfers (contact center data)
- Native Snowflake connectors
- Custom replication tools
- Databricks, Mosaic ML (ML platforms)
- PyTorch, TensorFlow (deep learning)

### Snowflake Platform Usage
**Use Cases:**
- Clinical Data Warehouse (consolidated from Redshift)
- Predictive Analytics & ML
- Data Security & Governance

**Data Domains:**
- Clinical (Epic EHR records)
- Contact Center (Cx1 Analytics)
- Tasking (EMR event tables)
- Appointments (scheduling)
- Prescriptions (Rx management)
- Iora Health (legacy clinical data)

**Virtual Warehouses:**
- Clinical, Analytics, Contact Center, Tasking, Clinical EDW

### Consumption Layer
**BI Tools:**
- Internal dashboards (built on Snowflake)
- Amazon Analytics (ecosystem integration)
- Task Analytics (EMR workflow reporting)

**AI/ML:**
- Amazon SageMaker (ML development)
- Contact Center AI (CX optimization)
- Clinical Task Optimization (workflow ML)
- Databricks, Mosaic ML

### Key Stats
- $3.9B: Amazon Acquisition
- 26: California Locations
- 2015: Founded
- Epic: EHR Platform
- 6: Data Domains
- SF HQ: San Francisco Based

### Key Benefits
1. Unified Clinical Data Warehouse: Consolidated clinical database including Iora Health integration
2. Amazon Ecosystem: Part of Amazon Health Services with SageMaker integration
3. Epic EHR Foundation: Primary care workflows across 26 locations
4. Contact Center Analytics: Cx1 data enabling CX optimization
5. Digital Health Platform: Online appointments, virtual visits, Rx management
6. Task Management: EMR task management for workflow optimization
```

---

## 📁 Output Files

The AI should generate:
1. **`[customer]-current-state.html`** - Detailed SVG architecture (v1 style)
2. **`[customer]-current-state-v2.html`** - Clean grid layout (v2 style, dark theme)
3. **`[customer]-future-state.html`** - Snowflake-native vision showing tool consolidation

---

## ✅ Quality Checklist

Before finalizing, verify:
- [ ] All technology logos use correct brand colors
- [ ] Snowflake brand color (#29B5E8) is consistent
- [ ] Data flows left-to-right (Sources → ETL → Snowflake → Consumption)
- [ ] All layers are color-coded consistently
- [ ] Stats bar has 6 meaningful metrics
- [ ] Benefits grid has 6 value propositions
- [ ] No internal Snowflake engagement info (ACV, status, dates)
- [ ] File is self-contained (no external dependencies except Google Fonts)
- [ ] SVG viewBox is large enough (2200x950 minimum)
- [ ] Animated data flow arrows are included

---

## 🔧 Troubleshooting

**Issue: Logos look wrong**
→ Ensure all `<symbol>` definitions are inside `<defs>` and use `<use href="#symbol-id">`

**Issue: Layout is cramped**
→ Increase SVG viewBox dimensions and adjust transform translations

**Issue: Colors don't match**
→ Reference the exact hex codes in this template

**Issue: Text is cut off**
→ Adjust text positioning or reduce font sizes for long labels

---

## 📚 Reference

### Snowflake Brand Colors
- Primary Blue: #29B5E8
- Dark Blue: #1d9cc9
- Light Blue: #5bc5ed

### Layer Color Scheme
| Layer | Background | Border | Text |
|-------|-----------|--------|------|
| Data Sources | #fef3c7 | #f59e0b | #d97706 |
| ETL | #dcfce7 | #22c55e | #16a34a |
| Snowflake | #eff6ff | #29B5E8 | #29B5E8 |
| BI | #faf5ff | #a855f7 | #9333ea |
| AI/ML | #fdf2f8 | #ec4899 | #db2777 |

### Common Technology Colors
| Technology | Color |
|-----------|-------|
| Epic | #E31837 |
| SQL Server | #CC2927 |
| Oracle | #F80000 |
| MySQL | #00758F |
| PostgreSQL | #336791 |
| AWS/Amazon | #FF9900 |
| Azure | #0078D4 |
| GCP | #4285F4 |
| Spark | #E25A1C |
| Databricks | #FF3621 |
| Kafka | #231F20 |
| Tableau | #E97627 |
| Snowflake | #29B5E8 |
