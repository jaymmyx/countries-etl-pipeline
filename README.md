# Global Countries ETL Pipeline

A Python-based Extract, Transform, Load (ETL) pipeline that fetches country data from the REST Countries API, processes and cleans the data using Pandas, and loads it into a local PostgreSQL database.

## Project Structure

- `extract.py`: Extracts raw JSON data from the [REST Countries API](https://restcountries.com/).
- `transform.py`: Flattens nested JSON, filters necessary columns, renames fields for database compatibility, and handles missing values.
- `load.py`: Connects to a local PostgreSQL database using SQLAlchemy and loads the transformed data into a target table.
- `requirements.txt`: Lists all Python dependencies required to run the pipeline.

## Prerequisites

- **Python 3.x**
- **PostgreSQL**: A local instance of PostgreSQL running on port `5432`.
- A database named `countries_db` created in your local PostgreSQL instance.

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd global-countries-etl
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

Before running the pipeline, ensure your local PostgreSQL database is configured correctly. Update the connection string in `load.py` if your database credentials differ from the defaults:

```python
# In load.py
db_string = "postgresql://postgres:password@localhost:5432/countries_db"
```
*(Change `postgres`, `password`, and `countries_db` to match your local setup.)*

## Usage

To run the full ETL process, you would typically execute a main script that calls the functions defined in the files. Since the logic is modularly separated, you can build a `main.py` entry point like this:

```python
from extract import extract_country_data
from transform import transform_country_data
from load import load_data_to_postgres

def run_pipeline():
    # 1. Extract
    raw_data = extract_country_data()
    
    # 2. Transform
    df = transform_country_data(raw_data)
    
    # 3. Load
    load_data_to_postgres(df, table_name='countries')

if __name__ == "__main__":
    run_pipeline()
```

Run the pipeline:
```bash
python main.py
```

## Data Transformation Rules

- **Flattening**: Nested JSON (e.g., `name.common`) is flattened into distinct columns.
- **Selection**: Only keeps `name.common`, `region`, `subregion`, `population`, and `area`.
- **Renaming**: `name.common` is renamed to `country_name` for PostgreSQL snake_case compatibility.
- **Null Handling**: Missing subregions are filled with `'Unknown'` and missing areas are filled with `'0.0'`.
