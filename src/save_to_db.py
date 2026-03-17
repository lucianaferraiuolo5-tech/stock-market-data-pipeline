from sqlalchemy import create_engine
import logging

def save_to_db(df, table_name):
    try:
        if df.empty:
            raise ValueError("No data to save")

        
        engine = create_engine("postgresql://postgres:luciana1527@localhost:5432/stock_db")

        logging.info(f"Saving data to table: {table_name}...")

        df.to_sql(table_name, engine, if_exists="append", index=False)

        logging.info("Data saved successfully")

    except Exception as e:
        raise Exception(f"Error saving to database: {e}")

    