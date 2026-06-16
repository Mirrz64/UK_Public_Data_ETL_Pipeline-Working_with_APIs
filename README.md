# UK Public Data ETL Pipeline (Working with APIs)
An enterprise-grade data platform designed to orchestrate, ingest, and transform regional health and public statistics. This architecture shifts data processing away from brittle, manual scripts into a scalable **Modern Data Stack** environment using Apache Airflow, Docker, dbt, and PostgreSQL.

## 🏗️ Architecture & Data Lineage
The system utilizes a structured **Medallion Lakehouse Architecture**, securely transforming raw API responses into staging views, and cleanly joining them down into a final gold-tier analytical semantic layer.

![Data Lineage Graph](./images/linear_graph.png)

* **Bronze Tier (Ingestion):** Independent Apache Airflow tasks call external REST APIs, pulling raw JSON strings and loading them cleanly into atomic staging tables.
* **Silver Tier (Staging):** `dbt` isolates and materializes individual endpoints as decoupled database views (`stg_gov_stats`, `stg_hospital_wait_times`), casting types and renaming fields seamlessly.
* **Gold Tier (Semantic Analytics):** Data streams converge into `fct_regional_health_metrics`, a business-ready incremental fact table optimized for quick dashboard queries.

## 🛠️ Infrastructure & Orchestration
The infrastructure layer is completely isolated and managed via a multi-service **Docker Compose** cluster, splitting execution tracks into distinct component tracks for the Airflow worker, scheduler, webserver, and backend database engine.

![Airflow DAG View](./images/Airflow_DAG_View.png)

Dependencies are strictly enforced to handle data failures gracefully:
1. Parallel API extraction (`extract_nhs` & `extract_gov`) runs concurrently.
2. Intermediary staging transformations trigger automatically.
3. Cleaned relational metrics load into local storage targets.
4. Downstream `dbt build` processes handle final transformation execution and continuous testing.

## 🚀 Performance Optimization (Incremental Processing)
To prevent expensive `CREATE TABLE AS SELECT` (CTAS) operations that drop and rewrite entire storage structures daily, the production layer implements an **Incremental Loading Strategy**.

![Incremental Run Proof](./images/The_Incremental_Strategy_Proof%20(The_Optimization_Highlight).png)

By utilizing target row delta identification hashes, dbt processes incoming records, executing a lightweight delta query:
* **Performance Result:** Dynamic `INSERT` mutations process new snapshots efficiently inside `0.20s`, reducing system memory load exponentially as dataset volume scales over time.

## 🛡️ Defensive Data Engineering & Quality Assurance
To ensure business reliability, data structure checks are combined with **Custom Jinja Macro Validation Contracts**. A custom validation macro test (`assert_positive_value`) guarantees that no business logic anomalies leak to reporting tiers.

![Data Quality Check Logs](./images/DBT_build(data_quality_check).png)

The complete data validation suite runs **18 distinct tests** covering:
* `unique` constraints and composite hash tracking.
* `not_null` validation parameters on critical dimension tracks.
* `accepted_values` enforcement on regional name attributes.
* Custom macro business assertions confirming metrics (like average wait times) remain structurally non-negative.

## 💻 Tech Stack & Tooling
* **Orchestration & Workflow:** Apache Airflow (Python-based DAG execution structures)
* **Data Transformation Engine:** dbt (Data Build Tool v1.11+)
* **Database Target Engine:** PostgreSQL
* **Container Infrastructure Layer:** Docker & Docker Compose
* **Development Scripting Environment:** Python (with custom `venv` virtual environment separation)

## 🏁 Getting Started & Local Setup

### 1. Prerequisites
Ensure you have Docker Desktop and Git installed locally on your system.

### 2. Clone the Repository
```bash
git clone [https://github.com/Mirrz64/UK_Public_Data_ETL_Pipeline-Working_with_APIs.git](https://github.com/Mirrz64/UK_Public_Data_ETL_Pipeline-Working_with_APIs.git)
cd UK_Public_Data_ETL_Pipeline-Working_with_APIs