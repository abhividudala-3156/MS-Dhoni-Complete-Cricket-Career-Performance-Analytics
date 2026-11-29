# MS Dhoni Complete Cricket Career Performance Analytics Using Python ETL and PostgreSQL

A Python-based ETL and data analytics project that analyzes MS Dhoni's cricket career across Test, ODI, T20I, and T20 leagues. The project extracts career statistics from the Cricket Database API and match-level data from Cricsheet, transforms and validates the data using Pandas, stores structured datasets in PostgreSQL, performs SQL-based business analysis, and generates visualizations using Matplotlib.

## 1. Project Objectives

The main objective is to build an end-to-end ETL pipeline to analyze MS Dhoni's cricket performance across different formats.

The project focuses on:

- Extracting career statistics through a cricket API.
- Collecting available match-level data from Cricsheet archives.
- Cleaning, transforming, and validating cricket datasets.
- Loading structured data into PostgreSQL.
- Performing business analysis using SQL.
- Comparing performance across cricket formats.
- Generating statistical charts and reports.

## 2. Project Architecture

The following diagram illustrates the complete ETL workflow.

```mermaid
flowchart TD
    A[Cricket Database API] --> C[Data Extraction]
    B[Cricsheet JSON Archives] --> C
    C --> D[Raw Data Storage]
    D --> E[Data Transformation]
    E --> F[Data Cleaning and Validation]
    F --> G[Processed CSV Datasets]
    G --> H[(PostgreSQL Database)]
    H --> I[SQL Business Analysis]
    G --> J[Python Analytics]
    H --> J
    J --> K[Matplotlib Visualization]
    I --> L[Analysis Results]
    K --> M[PNG Charts]
```

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Requests | API communication |
| Pandas | Data manipulation and transformation |
| NumPy | Numerical calculations |
| PostgreSQL | Relational database |
| pgAdmin 4 | Database management |
| SQLAlchemy | Database connectivity |
| pg8000 | PostgreSQL Python driver |
| Matplotlib | Data visualization |
| python-dotenv | Environment configuration |
| Pytest | Automated testing |

## 4. Data Sources

### Cricket Database API

Website: https://cricketdatabase.com/documentation

The API is used to retrieve MS Dhoni's career statistics and available innings information.

Endpoints used:

- `GET /v1/players/{player}/stats`
- `GET /v1/players/{player}/innings`
- Player search endpoint to identify the player slug.

The player slug used is `ms-dhoni`.

Career aggregate data is collected for:

- Test
- ODI
- T20I
- T20 League

**Important:** The API's free plan may return only a limited sample of historical innings. The pipeline preserves the actual API response and does not assume that the returned innings represent the complete career.

### Cricsheet

Website: https://cricsheet.org/downloads/

Cricsheet provides downloadable match-level JSON archives.

The project uses the following archives:

- Test
- ODI
- T20
- IPL

These archives are processed to extract available match-level batting and bowling observations for MS Dhoni.

**Important:** Cricsheet does not provide a complete historical record of every match in MS Dhoni's career. Therefore, match-level analysis represents only the available records in the downloaded archives.

For detailed source information, refer to `docs/DATA_SOURCES.md`.

## 5. Project Setup – Windows

### Step 1: Install Python and PostgreSQL

Install:

- Python 3.12
- PostgreSQL
- pgAdmin 4

### Step 2: Open the project directory

Open PowerShell inside the project folder.

### Step 3: Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Configure environment variables

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Open `.env` in Notepad:

```powershell
notepad .env
```

Configure your own API key and PostgreSQL connection details.

Example database URL:

```env
DATABASE_URL=postgresql+pg8000://postgres:YOUR_PASSWORD@localhost:5432/dhoni_cricket_analytics
```

Replace `YOUR_PASSWORD` with your local PostgreSQL password.

If your password contains special characters, URL-encode them. For example, `@` becomes `%40`.

**Security:** Never commit `.env` or expose API keys and database passwords in GitHub. Keep `.env` in `.gitignore` and use `.env.example` to document the required variable names.

## 6. PostgreSQL Database Setup

Create the database using pgAdmin 4.

1. Open pgAdmin.
2. Connect to your local PostgreSQL server.
3. Right-click **Databases**.
4. Select **Create → Database**.
5. Enter the database name:

```text
dhoni_cricket_analytics
```

6. Save the database.

The ETL pipeline connects to this database using SQLAlchemy and the `pg8000` driver.

<text>**Database loading verification:** The load stage completed successfully, with 741 batting performance rows reported after loading.</text>

## 7. Running the ETL Pipeline

Run the complete pipeline:

```powershell
python main.py
```

The pipeline executes the extraction, transformation, database loading, and available analysis/visualization stages.

### Run individual stages

**Extraction:**

```powershell
python main.py --stage extract
```

**Transformation:**

```powershell
python main.py --stage transform
```

**Database loading:**

```powershell
python main.py --stage load
```

The extraction process attempts the API and Cricsheet sources independently. If one source is unavailable, the other source can still be processed where supported.

If PostgreSQL is unavailable, the pipeline reports the database failure while retaining extracted and transformed files on disk.

## 8. Data Processing Results

The project processes multiple datasets from the available sources.

### Cricsheet archive observations

The downloaded archives contain approximately 11,325 JSON files across the selected formats.

The available player roster appearance counts are:

| Format | Roster appearances |
|---|---:|
| Test | 86 |
| ODI | 331 |
| T20I | 95 |
| IPL | 277 |
| **Total** | **789** |

These are roster appearances, not batting innings or bowling innings.

### Processed datasets

| Dataset | Rows |
|---|---:|
| `batting_performance.csv` | 741 |
| `bowling_performance.csv` | 9 |
| `career_statistics.csv` | 4 |
| `rejected_records.csv` | 0 |

The exact contents depend on the data returned by the sources and the downloaded archives.

### Career aggregate statistics

The API provides separate career aggregate records for four categories:

| Format | Matches | Runs | Average | Strike Rate |
|---|---:|---:|---:|---:|
| Test | 88 | 4,807 | 38.15 | 59.20 |
| ODI | 292 | 10,654 | 50.98 | 87.32 |
| T20I | 85 | 1,617 | 37.60 | 126.13 |
| T20 League | 242 | 5,439 | 38.30 | 137.45 |

These values are API-supplied career aggregates. They should not be confused with totals calculated from the available Cricsheet match subset.

## 9. PostgreSQL Database Tables

The database contains the following main tables:

| Table | Description |
|---|---|
| `players` | Player information |
| `formats` | Cricket format information |
| `matches` | Available match details |
| `batting_performance` | Match-level batting observations |
| `bowling_performance` | Match-level bowling observations |
| `career_statistics` | API-supplied career aggregate statistics |

The database schema is documented in:

`docs/DATABASE_SCHEMA.md`

## 10. SQL Business Analysis

The project includes an expanded SQL business analysis collection in:

`sql/business_queries.sql`

The queries cover basic database inspection as well as advanced analytical operations.

### Basic SQL queries

- Display all Test career statistics.
- Display all ODI career statistics.
- Display all T20I career statistics.
- Display all T20 League career statistics.
- View batting performance records by format.
- View match records by format.
- Display top-scoring innings.

### Advanced SQL queries

- Total career runs by format.
- Batting average and strike-rate analysis.
- Highest individual scores.
- Number of centuries and half-centuries.
- Boundary analysis.
- Runs scored against different opponents.
- Match and format aggregation.
- JOIN operations across relational tables.
- GROUP BY and aggregate functions.
- Common Table Expressions (CTEs).
- Window functions using `RANK()` and `ROW_NUMBER()`.
- Bowling performance analysis.
- Comparison of API career aggregates with available Cricsheet observations.

### Execute SQL queries using pgAdmin

1. Open pgAdmin 4.
2. Select the `dhoni_cricket_analytics` database.
3. Open **Query Tool**.
4. Open `sql/business_queries.sql`.
5. Execute individual queries or the complete script.
6. View the query results in the output panel.

The SQL analysis keeps API career aggregates separate from match-level observations to avoid misleading comparisons.

## 11. Data Visualization

The project generates static charts using Matplotlib.

Generated chart files are stored in:

`outputs/charts/`

### Chart 1: Career Runs by Format

![Career Runs by Format](outputs/charts/career_runs_by_format.png)

Compares API-supplied career runs across Test, ODI, T20I, and T20 League formats.

### Chart 2: Batting Average by Format

![Batting Average by Format](outputs/charts/batting_average_by_format.png)

Compares batting averages across the available career aggregate categories.

### Chart 3: Fours vs Sixes

![Fours vs Sixes](outputs/charts/fours_vs_sixes.png)

Compares the number of fours and sixes across cricket formats.

### Chart 4: Runs by Opponent

![Runs by Opponent](outputs/charts/runs_by_opponent.png)

Shows runs against different opponents using available match-level observations.

### Chart 5: Season-wise Runs

![Season Runs](outputs/charts/season_runs.png)

Visualizes runs across available seasons in the downloaded match data.

### Chart 6: Year-wise Runs

![Yearly Runs](outputs/charts/yearly_runs.png)

Shows the year-wise run distribution based on available match-level observations.

**Note:** These are static PNG visualizations generated by Matplotlib, not an interactive dashboard. Season-wise, year-wise, and opponent-based charts depend on the available Cricsheet match subset.

## 12. Output Files

| Directory | Contents |
|---|---|
| `data/raw/api/` | Raw API JSON responses |
| `data/raw/cricsheet/` | Downloaded ZIP archives and extracted JSON files |
| `data/processed/` | Cleaned CSV datasets |
| `outputs/reports/` | Pipeline summaries and data quality reports |
| `outputs/charts/` | Generated Matplotlib charts |
| `sql/` | SQL business analysis queries |
| `tests/` | Automated test cases |
| `docs/` | Data source and database documentation |

## 13. Testing

Run the automated test suite:

```powershell
python -m pytest -q
```

The project includes tests for pipeline components using mocked API responses and local test data.

Tests do not require a live API key or a running PostgreSQL server unless a particular integration test explicitly requires them.

## 14. Academic Marking Alignment

The project is designed to address the three main components of the ETL assignment.

| Assessment component | Marks | Implementation |
|---|---:|---|
| Data Extraction | 3 | API integration, raw JSON storage, Cricsheet downloads, error handling |
| Data Transformation | 7 | Data cleaning, duplicate handling, missing-value handling, validation, calculations, processed CSV files |
| PostgreSQL and SQL | 5 | Relational database, table relationships, JOIN, GROUP BY, aggregates, CTEs, window functions |
| **Total** | **15** | **Complete ETL implementation** |

### Extraction – 3 Marks

- REST API integration.
- Career statistics extraction.
- Cricsheet archive downloads.
- Raw data storage.
- Request timeout and error handling.
- Extraction status reporting.

### Transformation – 7 Marks

- JSON parsing.
- Data cleaning.
- Duplicate handling.
- Missing-value-aware calculations.
- Data type conversion.
- Data validation.
- Rejected-record tracking.
- Processed CSV generation.
- Summary and data quality reports.

### PostgreSQL and SQL – 5 Marks

- PostgreSQL database integration.
- Relational database schema.
- Primary and foreign key relationships.
- JOIN operations.
- GROUP BY and aggregate functions.
- CTEs.
- Window functions.
- Cricket performance business analysis.

## 15. Project Limitations

- API access depends on the provider's availability, API key, and subscription limits.
- The free API plan may provide only a sample of historical innings.
- Cricsheet archives do not contain every historical match from MS Dhoni's career.
- Match-level analysis represents only the records available in the downloaded archives.
- API career aggregates and Cricsheet match-level observations have different coverage and should not be treated as equivalent datasets.
- Bowling calculations depend on the availability and interpretation of ball-by-ball dismissal information.
- The generated charts are static Matplotlib images.

## 16. Final Project Outcome

This project demonstrates a complete Python ETL workflow using real cricket data sources and PostgreSQL.

It integrates API-based career statistics with available match-level cricket observations, applies data cleaning and validation, stores structured datasets in a relational database, performs SQL-based business analysis, and generates visual reports.

The project demonstrates practical skills in:

- Python programming.
- REST API integration.
- ETL pipeline development.
- Data cleaning and transformation.
- PostgreSQL database management.
- SQL business analysis.
- Data visualization.
- Automated testing.

---

**Project:** MS Dhoni Complete Cricket Career Performance Analytics Using Python ETL and PostgreSQL

**Database:** PostgreSQL

**Visualization:** Matplotlib

**Language:** Python