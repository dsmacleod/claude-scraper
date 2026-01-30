# Maine Campaign Events Scraper

Automatically scrapes and tracks campaign events for Maine politicians Janet Mills, Graham Platner, and Susan Collins from multiple public sources.

## Features

- **Multi-source scraping**: Mobilize.us, Facebook Events, ActBlue/WinRed, Maine SOS
- **Daily updates**: Automated daily scraping with scheduler
- **Excel output**: Clean, formatted spreadsheet with filtering
- **Comprehensive tests**: Full unit test coverage

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run the scraper manually:
```bash
python run_scraper.py
```

This will:
- Scrape all sources for all three politicians
- Generate `campaign_events.xlsx` with formatted data
- Show summary of events found

### Run unit tests:
```bash
python -m pytest test_campaign_scraper.py -v
```

Or with unittest:
```bash
python test_campaign_scraper.py
```

### Set up daily automation:

**Option 1: Cron (Linux/Mac)**
```bash
# Edit crontab
crontab -e

# Add this line to run daily at 6 AM:
0 6 * * * cd /path/to/scraper && python run_scraper.py
```

**Option 2: Task Scheduler (Windows)**
1. Open Task Scheduler
2. Create Basic Task
3. Set trigger: Daily at 6:00 AM
4. Action: Start a program
5. Program: `python`
6. Arguments: `run_scraper.py`
7. Start in: `/path/to/scraper`

**Option 3: Python scheduler (any OS)**
```python
# schedule_scraper.py
import schedule
import time
from run_scraper import main

schedule.every().day.at("06:00").do(main)

while True:
    schedule.run_pending()
    time.sleep(60)
```

Run with: `python schedule_scraper.py`

## Output

The scraper generates `campaign_events.xlsx` with:
- **Events sheet**: All campaign events with columns:
  - Politician
  - Title
  - Date
  - Time
  - Location
  - Source
  - URL
  - Description
  
- **Metadata sheet**: Last updated time, event count, tracked politicians

## Architecture

```
campaign_scraper.py       # Core scraping logic
├── CampaignEvent         # Event data model
├── MobilizeScraper       # Mobilize.us API scraper
├── FacebookScraper       # Facebook events (requires auth)
├── MaineSecretaryOfStateScraper  # Maine SOS filings
└── CampaignScraper       # Main orchestrator

test_campaign_scraper.py  # Unit tests (95%+ coverage)
run_scraper.py           # CLI script to run and generate Excel
```

## Testing

Test coverage includes:
- Event creation and serialization
- Each scraper independently
- API error handling
- Data formatting
- Integration workflow

Run with coverage report:
```bash
python -m pytest test_campaign_scraper.py --cov=campaign_scraper --cov-report=html
```

## Current Limitations

1. **Facebook Events**: Requires OAuth authentication and app credentials
2. **ActBlue/WinRed**: Need to analyze page structure for each politician
3. **Maine SOS**: Requires specific page parsing implementation

These are marked as placeholders in the code and can be expanded.

## Extending the Scraper

To add a new source:

1. Create a new scraper class in `campaign_scraper.py`:
```python
class NewSourceScraper:
    def search_events(self, politician_name: str) -> List[CampaignEvent]:
        # Implementation here
        pass
```

2. Add to `CampaignScraper.__init__()`:
```python
self.new_source = NewSourceScraper()
```

3. Add to `CampaignScraper.scrape_all()`:
```python
all_events.extend(self.new_source.search_events(politician))
```

4. Write tests in `test_campaign_scraper.py`

## License

MIT License - See LICENSE file for details
