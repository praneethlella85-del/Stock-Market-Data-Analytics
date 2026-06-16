import requests
from google.cloud import bigquery
from datetime import datetime

# --- CONFIGURATION ---
API_KEY = "70CIK67PBEP8YKN1"  # Your active Alpha Vantage Key
SYMBOL = "AAPL"
PROJECT_ID = "public-data-analytics-498914"
DATASET_ID = "stock_data"
TABLE_ID = "daily_stock_prices"

# --- STEP 3: API EXTRACTION ---
URL = f"https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={SYMBOL}&apikey={API_KEY}"
print(f"Connecting to Alpha Vantage to fetch data for {SYMBOL}...")

response = requests.get(URL)
if response.status_code != 200:
    print(f"API Connection Failed. Status code: {response.status_code}")
    exit()

raw_data = response.json()

# Check for API limits or missing data structures
if "Time Series (Daily)" not in raw_data:
    print("Error: Could not find stock data in API response.")
    print("API Response details:", raw_data)
    exit()

time_series = raw_data["Time Series (Daily)"]

# --- STEP 5: DATA VALIDATION & TRANSFORMATION ---
client = bigquery.Client(project=PROJECT_ID)
table_ref = f"{PROJECT_ID}.{DATASET_ID}.{TABLE_ID}"

rows_to_insert = []
invalid_rows_count = 0

print("Validating data quality...")
for date_str, metrics in time_series.items():
    try:
        # Convert text values from API into correct numeric data types
        open_p = float(metrics["1. open"])
        high_p = float(metrics["2. high"])
        low_p = float(metrics["3. low"])
        close_p = float(metrics["4. close"])
        vol = int(metrics["5. volume"])
        
        # Data Quality Check: Filter out bad data patterns
        if open_p <= 0 or close_p <= 0 or low_p > high_p:
            invalid_rows_count += 1
            continue  # Drop this row and skip to next
            
        # Structure the payload to exactly match your BigQuery table layout
        row = {
            "ticker": SYMBOL,
            "trade_date": date_str,
            "open_price": open_p,
            "high_price": high_p,
            "low_price": low_p,
            "close_price": close_p,
            "volume": vol,
            "ingested_at": datetime.utcnow().isoformat()
        }
        rows_to_insert.append(row)
        
    except (ValueError, KeyError) as e:
        invalid_rows_count += 1

print(f"Validation Finished: {len(rows_to_insert)} rows valid. {invalid_rows_count} rows rejected.")

# --- STEP 4: LOAD TO BIGQUERY (Sandbox Batch Method) ---
if rows_to_insert:
    print(f"Packaging data for a free-tier batch load job...")
    
    job_config = bigquery.LoadJobConfig(
        write_disposition="WRITE_APPEND",
        source_format=bigquery.SourceFormat.NEWLINE_DELIMITED_JSON,
    )

    try:
        # Initializing the batch load configuration
        load_job = client.load_table_from_json(
            rows_to_insert, 
            table_ref, 
            job_config=job_config
        )
        
        print("Job started. Processing data chunks into BigQuery...")
        load_job.result()  # Wait for the load operation to finish
        
        print("🎉 SUCCESS! Data loaded cleanly into your BigQuery Sandbox table.")
        
    except Exception as e:
        print("An error occurred during execution:")
        print(e)
else:
    print("No clean data points remaining to send.")
