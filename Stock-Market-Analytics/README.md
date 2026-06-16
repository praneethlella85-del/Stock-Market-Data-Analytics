# Stock Market Analytics

A comprehensive stock market data pipeline that fetches real-time stock data from Alpha Vantage API, validates data quality, and loads it into Google BigQuery for analytics.

## Project Overview

This project automates the collection, validation, and analysis of stock market data. It integrates with:
- **Alpha Vantage API** - Real-time stock data
- **Google BigQuery** - Data warehouse and analytics platform
- **Custom Analytics** - Volatility analysis and trading insights

## Project Structure

```
Stock-Market-Analytics/
├── data/                          # Sample data files
│   └── sample_stock_data.csv
├── screenshots/                   # Project documentation visuals
│   ├── architecture.png
│   ├── dashboard.png
│   └── bigquery.png
├── sql/                           # Analytical SQL queries
│   └── analytical_queries.sql
├── src/                           # Python source code
│   ├── main.py                    # Main data pipeline
│   └── data_validation.py         # Data validation utilities
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
├── .gitignore                     # Git ignore rules
└── architecture.drawio            # System architecture diagram
```

## Features

- **Data Ingestion**: Fetches daily stock data via Alpha Vantage API
- **Data Validation**: Comprehensive quality checks on all data points
- **Data Transformation**: Converts API responses into BigQuery-compatible format
- **Analytics**: SQL queries for volatility analysis and trading insights
- **Error Handling**: Robust error handling with detailed logging

## Getting Started

### Prerequisites

- Python 3.8+
- Google Cloud Project with BigQuery enabled
- Alpha Vantage API key
- Google Cloud credentials (gcp-key.json)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd Stock-Market-Analytics
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up Google Cloud credentials:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="./gcp-key.json"
   ```

### Usage

Run the main data pipeline:

```bash
python src/main.py
```

## Data Pipeline

### Step 1: API Extraction
Fetches daily stock data from Alpha Vantage for specified ticker symbols.

### Step 2: Data Validation
Validates data quality:
- Checks for required fields
- Validates numeric data types
- Ensures logical consistency (low < high, prices > 0)
- Filters out invalid records

### Step 3: Data Transformation
Transforms API responses into BigQuery-compatible format with metadata.

### Step 4: BigQuery Load
Batch loads validated data into BigQuery using NEWLINE_DELIMITED_JSON format.

## SQL Queries

### Query 1: Daily Volatility Analysis
Calculates daily price volatility as percentage swing:
```sql
ROUND(((high_price - low_price) / open_price) * 100, 2) AS daily_percentage_swing
```

### Query 2: Volume Analysis
Identifies top trading volume days for trend detection.

## Configuration

Update configuration in `src/main.py`:

```python
API_KEY = "your-alpha-vantage-key"
SYMBOL = "AAPL"  # Ticker symbol
PROJECT_ID = "your-gcp-project-id"
DATASET_ID = "stock_data"
TABLE_ID = "daily_stock_prices"
```

## BigQuery Schema

Expected table schema:
```
- ticker (STRING)
- trade_date (DATE)
- open_price (FLOAT64)
- high_price (FLOAT64)
- low_price (FLOAT64)
- close_price (FLOAT64)
- volume (INT64)
- ingested_at (TIMESTAMP)
```

## Error Handling

The pipeline includes comprehensive error handling:
- API connection failures
- Missing or malformed API responses
- Data validation failures
- BigQuery load errors

## Troubleshooting

### API Connection Issues
- Verify API key is valid
- Check daily API rate limits (5 calls/min free tier)
- Review Alpha Vantage documentation

### BigQuery Load Failures
- Ensure BigQuery dataset and table exist
- Verify GCP credentials are valid
- Check table schema matches expected format

### Data Validation Errors
- Review rejected rows count
- Check data_validation.py for specific validation rules

## Future Enhancements

- [ ] Multiple ticker symbol support
- [ ] Real-time data streaming
- [ ] Machine learning predictions
- [ ] Automated alerts and notifications
- [ ] Web dashboard for data visualization
- [ ] Advanced technical indicators

## License

This project is licensed under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit pull requests or issues.

## Contact

For questions or support, please open an issue in the repository.
