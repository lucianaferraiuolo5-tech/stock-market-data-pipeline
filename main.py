import logging
from src.fetch_data import fetch_data
from src.process_data import process_data
from src.save_to_db import save_to_db


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    try:
        logging.info("Starting pipeline...")

        tickers = ["AAPL", "MSFT", "GOOGL"]

        # 1. Fetch
        logging.info("Fetching data...")
        raw_data = fetch_data(tickers)

        # 2. Process
        logging.info("Processing data...")
        processed_data, stats = process_data(raw_data)

        # 3. Save
        logging.info("Saving stock prices...")
        save_to_db(processed_data, "stock_prices")

        logging.info("Saving stats...")
        save_to_db(stats, "stock_stats")

        logging.info("Pipeline finished successfully!")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")


if __name__ == "__main__":
    run_pipeline()