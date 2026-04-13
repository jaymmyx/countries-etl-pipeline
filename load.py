from sqlalchemy import create_engine
import pandas as pd
import logging

def load_data_to_postgres(df: pd.DataFrame, table_name: str):
    """
    Writes the Pandas Dataframe to a local PostreSQL database
    """
    logging.info(f"Connecting to database to load table {table_name} ...")

    # Connection String Breakdown
    # dialect+driver://username:password@host:port/database
    # IMPORTANT: Change 'your_password' to your actual postgres user password
    db_string = "postgresql://postgres:password@localhost:5432/countries_db"

    try:
        engine = create_engine(db_string)

        # Write the Dataframe to SQL
        # if_exists='replace' drops the table if it exists and creates a new one
        # index=False prevents pandas from writing the row numbers as a database column.
        df.to_sql(table_name, engine, if_exists='replace', index=False)

        logging.info("load phase complete. Data successfully written to postgreSQL")
    
    except Exception as e:
        logging.error(f"Failed to load data into database: {e}")
        raise