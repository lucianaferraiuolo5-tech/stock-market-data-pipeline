Stock Market Data Pipeline

 Overview

This project is an end-to-end data pipeline that extracts, processes, and stores stock market data using Python and PostgreSQL.

The pipeline fetches real-time stock data, calculates key metrics, and stores both raw and aggregated data in a relational database.



 Tech Stack

* Python 
* Pandas
* yFinance
* SQLAlchemy
* PostgreSQL



 Pipeline Workflow

1. **Extract**

   * Fetch stock data for selected tickers (AAPL, MSFT, GOOGL) using yFinance.

2. **Transform**

   * Clean and structure the data into a tidy format.
   * Calculate daily returns per ticker.
   * Generate aggregated statistics:

     * Average price
     * Maximum price
     * Minimum price

3. **Load**

   * Store processed data into PostgreSQL:

     * `stock_prices` → detailed time-series data
     * `stock_stats` → aggregated metrics



 Project Structure


stock_market_data_pipeline/
│
├── main.py
├── src/
│   ├── fetch_data.py
│   ├── process_data.py
│   ├── save_to_db.py
│
├── requirements.txt
└── README.md




How to Run

1. Clone the repository:


git clone <your-repo-url>
cd stock_market_data_pipeline


2. Create virtual environment:


python -m venv .venv
.venv\Scripts\activate


3. Install dependencies:

pip install -r requirements.txt

4. Run the pipeline:


python main.py




 Database Tables

`stock_prices`

| Column       | Description    |
| ------------ | -------------- |
| Datetime     | Timestamp      |
| ticker       | Stock symbol   |
| Open         | Opening price  |
| High         | Highest price  |
| Low          | Lowest price   |
| Close        | Closing price  |
| Volume       | Trading volume |
| daily_return | % change       |



 `stock_stats`

| Column    | Description           |
| --------- | --------------------- |
| ticker    | Stock symbol          |
| avg_price | Average closing price |
| max_price | Maximum closing price |
| min_price | Minimum closing price |

Example SQL Queries

```sql
-- View data
SELECT * FROM stock_prices LIMIT 10;

-- Average price per stock
SELECT ticker, AVG("Close")
FROM stock_prices
GROUP BY ticker;

-- Stats table
SELECT * FROM stock_stats;



 Key Features

* End-to-end data pipeline
* Multi-ticker data ingestion
* Data transformation using Pandas
* PostgreSQL integration
* Logging and error handling
* Scalable structure for future improvements



Future Improvements

* Add scheduling (Airflow / Cron)
* Implement deduplication
* Use environment variables (.env)
* Add data visualization (Power BI / dashboards)
* Extend to real-time streaming



Author

Luciana Ferraiuolo

Aspiring Data Engineer / Data Analyst with strong foundations in Python, SQL, and data pipelines.
