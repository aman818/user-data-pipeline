# User Data Pipeline (End-to-End Data Engineering Project)

## Overview

Built an end-to-end data pipeline to extract user data from an API, process semi-structured data, and load it into Snowflake for analysis.

This project demonstrates core data engineering concepts including data extraction, transformation, loading (ETL), and analytical querying.

---

## Architecture

```
API → Python → RAW Layer → Snowflake Stage → RAW Table → CLEAN Table → Analytics
```

---

## Tech Stack

* Python (requests, pandas)
* Snowflake (Data Warehouse)
* SQL
* Git & GitHub

---

## Pipeline Workflow

### 1. Data Extraction

* Extracted user data from REST API:
  https://jsonplaceholder.typicode.com/users
* Used Python (`requests`) to fetch JSON data

---

### 2. Raw Data Storage

* Stored raw API response into CSV (`data/raw/users_raw.csv`)
* Loaded into Snowflake `users_raw` table using:

  * Internal Stage
  * `COPY INTO` command

---

### 3. Data Transformation

* Handled semi-structured JSON data (`address` column)
* Extracted `city` using Snowflake:

```sql
PARSE_JSON(address):city::STRING
```

---

### 4. Clean Layer

* Created structured table: `users_clean`
* Selected only relevant fields:

  * id
  * name
  * email
  * city

---

### 5. Data Analysis

Performed analytical queries:

* Users per city
* Top city with highest users
* Email domain distribution

---

## Sample Queries

```sql
-- Users per city
SELECT city, COUNT(*) AS user_count
FROM users_clean
GROUP BY city
ORDER BY user_count DESC;

-- Top city
SELECT city, COUNT(*) AS user_count
FROM users_clean
GROUP BY city
ORDER BY user_count DESC
LIMIT 1;

-- Email domain analysis
SELECT 
    SPLIT_PART(email, '@', 2) AS domain,
    COUNT(*) AS user_count
FROM users_clean
GROUP BY domain
ORDER BY user_count DESC;
```

---

## Project Structure

```
data_engineering_project/
│── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── main.py
│
│── data/
│   ├── raw/
│   ├── processed/
│
│── requirements.txt
│── README.md
│── .gitignore
```

---

## Key Learnings

* Built modular data pipeline using Python
* Handled semi-structured JSON data in Snowflake
* Designed layered architecture (RAW → CLEAN)
* Performed transformations using SQL instead of Python
* Understood real-world data engineering workflow

---

## How to Run

```bash
pip install -r requirements.txt
cd src
python main.py
```

---

## Future Improvements

* Automate pipeline using Airflow
* Add incremental data loading
* Integrate cloud storage (AWS S3)
* Add data validation & logging

---

## Author

Aman Koli
Aspiring Data Engineer
