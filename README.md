# 📊 Customer Intelligence & Revenue Analytics Platform

An **end-to-end, scalable data analytics pipeline** designed to transform raw customer, transaction, and marketing data into **actionable business insights**.

This project simulates a **real-world production analytics system**, covering data ingestion, validation, warehousing, KPI analytics, cohort analysis, and automated dashboard generation.

---

## 🔹 Project Overview

The **Customer Intelligence & Revenue Analytics Platform** is built to demonstrate how modern analytics teams design and operate scalable data pipelines.

The system follows a **modular architecture**, allowing new data sources, business metrics, and analytical models to be added without disrupting existing workflows.  
It enables data-driven decision-making by providing insights into **revenue trends, customer behavior, acquisition channels, and retention patterns**.

---

## 🔹 Architecture Flow

# 📊 Customer Intelligence & Revenue Analytics Platform

An **end-to-end, scalable data analytics pipeline** designed to transform raw customer, transaction, and marketing data into **actionable business insights**.

This project simulates a **real-world production analytics system**, covering data ingestion, validation, warehousing, KPI analytics, cohort analysis, and automated dashboard generation.

---

## 🔹 Project Overview

The **Customer Intelligence & Revenue Analytics Platform** is built to demonstrate how modern analytics teams design and operate scalable data pipelines.

The system follows a **modular architecture**, allowing new data sources, business metrics, and analytical models to be added without disrupting existing workflows.  
It enables data-driven decision-making by providing insights into **revenue trends, customer behavior, acquisition channels, and retention patterns**.

---

## 🔹 Architecture Flow
 # 📊 Customer Intelligence & Revenue Analytics Platform

An **end-to-end, scalable data analytics pipeline** designed to transform raw customer, transaction, and marketing data into **actionable business insights**.

This project simulates a **real-world production analytics system**, covering data ingestion, validation, warehousing, KPI analytics, cohort analysis, and automated dashboard generation.

---

## 🔹 Project Overview

The **Customer Intelligence & Revenue Analytics Platform** is built to demonstrate how modern analytics teams design and operate scalable data pipelines.

The system follows a **modular architecture**, allowing new data sources, business metrics, and analytical models to be added without disrupting existing workflows.  
It enables data-driven decision-making by providing insights into **revenue trends, customer behavior, acquisition channels, and retention patterns**.

---

## 🔹 Architecture Flow

Raw CSV Data
↓
Python ETL (Incremental + Validation)
↓
PostgreSQL Data Warehouse (Star Schema)
↓
SQL-Based KPIs & Cohort Analytics
↓
Python Analytics Layer
↓
Automated Dashboard Images


---

## 🔹 Key Features & Capabilities

- Scalable **ETL pipeline** built using Python
- **Incremental data loading** using ETL metadata tracking
- **Data validation layer** to ensure data quality before loading
- PostgreSQL **data warehouse** using star schema modeling
- SQL-driven **business KPI calculations**
- Customer **cohort analysis** for retention insights
- Automated **dashboard image generation** via Python
- Modular and extensible architecture for future analytics

---

## 🔹 Business Metrics Analyzed

- Revenue growth & trends
- Customer acquisition
- Channel performance
- Cohort-based revenue behavior
- Retention & customer activity patterns
- Foundation for CLV & churn analysis

---

## 🔹 Tech Stack

- **Database:** PostgreSQL  
- **ETL & Data Processing:** Python (Pandas, SQLAlchemy)  
- **Data Validation:** Python  
- **Analytics:** SQL, Python  
- **Data Modeling:** Star Schema (Fact & Dimension tables)  
- **Visualization:** Python (Matplotlib, Seaborn)  
- **Version Control:** Git & GitHub  

---

## 🔹 Repository Structure

customer-intelligence-analytics/
├── analysis/
│ └── generate_dashboards.py
├── dashboards/
│ └── screenshots/
├── data/
│ ├── raw/
│ └── processed/
├── etl/
│ └── scripts/
│ ├── etl_pipeline.py
│ └── data_validation.py
├── sql/
│ ├── schema/
│ │ ├── create_tables.sql
│ │ └── etl_metadata.sql
│ └── kpi_queries/
│ ├── revenue_kpi.sql
│ └── channel_performance.sql
├── README.md
├── requirements.txt
└── .gitignore


---

## 🔹 Dashboards & Visual Insights

### 📈 Monthly Revenue Trend
![Monthly Revenue Trend](dashboards/screenshots/revenue_trend.png)

### 📊 Customer Acquisition by Channel
![Customer Acquisition by Channel](dashboards/screenshots/channel_performance.png)

### 🔥 Customer Cohort Revenue Analysis
![Customer Cohort Analysis](dashboards/screenshots/cohort_analysis.png)

---

## 🔹 Data Pipeline Highlights

### Incremental Loading
- Tracks last successful load date
- Loads only new transaction records
- Prevents duplicate data ingestion
- Mimics production-grade ETL behavior

### Data Validation
- Null checks on critical fields
- Duplicate record detection
- Business rule validation (e.g., negative revenue)
- Pipeline stops on validation failure

---

## 🔹 Learning Outcomes

- Designed and implemented a **production-style analytics pipeline**
- Applied **data warehouse modeling** techniques
- Built **scalable ETL workflows** with validation and incremental loads
- Performed **SQL-based business analytics**
- Generated **automated dashboards** from real data
- Strengthened understanding of analytics engineering concepts

---

## 🔹 Use Case Alignment

This project is aligned with the responsibilities of:

- Data Analyst  
- Product Analyst  
- Analytics Engineer  

It demonstrates **end-to-end ownership** of data — from ingestion to insight delivery.

---

## 🔹 Future Enhancements

- Customer Lifetime Value (CLV) modeling
- Churn prediction
- Forecasting & trend analysis
- Scheduling with Airflow
- Migration to cloud data warehouses

---

## 👤 Author

**Aishwarya Priydarshni**  
Data Analytics & Engineering Enthusiast

---

## ⭐ If you found this project useful

Give the repository a ⭐ to show your support !!
