# Guangzhou Baiyun International Airport Flight Scraper

A Python script for scraping flight arrival and departure information from Guangzhou Baiyun International Airport (CAN/ZGGG).

## Features

- ✈️ Scrapes both **arrivals** and **departures**
- 📅 Collects data for **yesterday, today, and tomorrow**
- 🔄 Multiple data source support (FlightAware, Flightradar24)
- 🛡️ Robust error handling and retry logic
- 📊 Exports data to **CSV** and **JSON** formats
- 📝 Comprehensive logging and reporting

## Data Fields

Each flight record includes:
- Flight number
- Airline name
- Origin/Destination airport
- Scheduled time
- Actual time (if available)
- Flight status (On Time, Delayed, Cancelled, etc.)
- Flight type (arrival/departure)
- Date

## Installation

1. **Clone the repository** (if not already done):
   ```bash
   cd flight_data
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Run the scraper:
```bash
python baiyun_scraper.py
```

This will:
- Fetch flight data for 3 days (yesterday, today, tomorrow)
- Generate CSV files for each date
- Create a combined JSON file with all data
- Display a summary report

### Output Files

The script generates:
- `baiyun_flights_YYYY-MM-DD.csv` - One CSV file per date
- `baiyun_flights_all.json` - All flights in a single JSON file

### Configuration

Edit `baiyun_scraper.py` to customize:

```python
# In main() function
use_sample_data = True  # Set to False for actual web scraping

# In __init__() method
self.timeout = 30        # Request timeout in seconds
self.max_retries = 3     # Number of retry attempts
self.retry_delay = 2     # Delay between retries
```

## Sample Data Mode

By default, the script runs in **sample data mode** because:
- Flight websites often use JavaScript for dynamic content
- Anti-bot protection may block automated requests
- API access may require authentication

To attempt actual web scraping, change:
```python
use_sample_data = False
```

## Example Output

```
================================================================================
GUANGZHOU BAIYUN INTERNATIONAL AIRPORT (CAN) - FLIGHT DATA SUMMARY
================================================================================

📅 Date: 2025-10-20
   ✈️  Arrivals:   18 flights
   🛫 Departures: 22 flights
   📊 Total:      40 flights

📅 Date: 2025-10-21
   ✈️  Arrivals:   20 flights
   🛫 Departures: 19 flights
   📊 Total:      39 flights

--------------------------------------------------------------------------------
OVERALL TOTALS
--------------------------------------------------------------------------------
Total Flights: 117
Total Arrivals: 55
Total Departures: 62
```

## Production Use

For production applications, consider:

1. **Official APIs**: Use commercial flight data APIs
   - FlightAware API
   - FlightStats API
   - Aviation Edge API
   - AeroDataBox API

2. **JavaScript Rendering**: Use Selenium or Playwright for sites requiring JavaScript

3. **Rate Limiting**: Implement proper delays and respect robots.txt

4. **Legal Compliance**: Check terms of service before scraping

## Architecture

```
BaiyunAirportScraper
├── get_dates()              # Generate date range
├── fetch_with_retry()       # HTTP request with retry logic
├── scrape_flightaware()     # FlightAware scraper
├── scrape_flightradar24()   # Flightradar24 scraper
├── generate_sample_data()   # Sample data generator
├── scrape_all_flights()     # Main orchestration
├── save_to_csv()            # CSV export
├── save_to_json()           # JSON export
└── print_summary()          # Summary report
```

## Extending the Scraper

Add new data sources by implementing a new method:

```python
def scrape_new_source(self, date: str, flight_type: str) -> List[Dict]:
    """Scrape from a new source."""
    flights = []
    # Your scraping logic here
    return flights
```

Then add it to the scraping chain in `scrape_all_flights()`.

## Troubleshooting

**No data returned?**
- Check your internet connection
- Verify the target website is accessible
- Try using sample data mode first
- Check the logs for error messages

**Import errors?**
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Use Python 3.8 or higher

**CSV files not created?**
- Check write permissions in the output directory
- Verify the script completed without errors

## License

This is a demonstration script for educational purposes.

## Disclaimer

- Always respect website terms of service
- Use reasonable request rates
- Consider using official APIs for commercial applications
- Sample data is for demonstration only
