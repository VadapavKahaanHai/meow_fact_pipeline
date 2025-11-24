# Cat Fact Loader

An ETL pipeline built with Apache Airflow that extracts cat facts from an API, transforms the data, and loads it into PostgreSQL. This project demonstrates core data engineering concepts including workflow orchestration, API integration, and database operations.

**API Source:** https://meowfacts.herokuapp.com/

---

## Prerequisites

- [Docker Desktop](https://www.docker.com/products/docker-desktop)
- [Astro CLI](https://www.astronomer.io/docs/astro/cli/install-cli)

---

## Installation

1. Clone this repository
```bash
   git clone https://github.com/VadapavKahaanHai/meow_fact_pipeline.git
   cd meow_fact_pipeline
```

2. Start the Airflow environment
```bash
   astro dev start
```

3. Access the Airflow UI at http://localhost:8080
   - Username: `admin`
   - Password: `admin`

---

## Configuration

### HTTP Connection (Cat Facts API)

1. Navigate to **Admin** → **Connections** in the Airflow UI
2. Click the **+** button to add a new connection
3. Configure with the following details:
   - **Connection Id**: `cat_facts_api`
   - **Connection Type**: `HTTP`
   - **Host**: `https://meowfacts.herokuapp.com/`
4. Save the connection

### PostgreSQL Connection

The PostgreSQL connection should be automatically configured. If it's missing:

1. Go to **Admin** → **Connections**
2. Add a new connection with these settings:
   - **Connection Id**: `postgres_default`
   - **Connection Type**: `Postgres`
   - **Host**: `postgres`
   - **Schema**: `airflow`
   - **Login**: `airflow`
   - **Password**: `airflow`
   - **Port**: `5432`

---

## Running the Pipeline

1. In the Airflow UI, locate the `meow` DAG in the DAGs list
2. Toggle the DAG to **ON** using the switch on the left
3. Click the **Play** button to trigger a manual run
4. Monitor execution in the **Grid** view

---

## Customization

### Adjust Schedule Frequency

The DAG is configured to run every 30 seconds by default. To modify the schedule:

1. Open `dags/etlmeow.py`
2. Locate the line: `schedule = timedelta(seconds=30)`
3. Change the interval as needed (e.g., `timedelta(minutes=5)` for every 5 minutes)
4. Save the file and Airflow will automatically reload the DAG

---

## Database Access

To query the loaded data using a database client like DBeaver:

**Connection Details:**
- **Host**: `localhost`
- **Port**: `5432`
- **Database**: `postgres`
- **Username**: `postgres`
- **Password**: `postgres`

**Query Example:**
```sql
SELECT * FROM meow_fact ORDER BY fact_id DESC LIMIT 10;
```

---


## Pipeline Overview

**Extract:** Fetch cat facts from the API endpoint  
**Transform:** Structure and validate the data  
**Load:** Insert records into PostgreSQL database

---

## Troubleshooting

**Port conflicts:** If port 8080 is already in use, stop other containers:
```bash
docker stop $(docker ps -aq)
astro dev start
```

**Port conflicts:** If port 5432 is already in use, Kill PostgreSQL from Background using Task Manager


**DAG not appearing:** Wait 10-20 seconds for Airflow to scan the dags folder, or check **Browse** → **DAG Import Errors** for syntax issues.

**Connection failures:** Verify all containers are running:
```bash
docker ps
```

---

## Stopping the Project
```bash
astro dev stop
```