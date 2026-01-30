import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
from typing import List, Dict, Optional
import time


class CampaignEvent:
    """Represents a single campaign event"""
    def __init__(self, politician: str, title: str, date: str, time_str: str, 
                 location: str, source: str, url: str, description: str = ""):
        self.politician = politician
        self.title = title
        self.date = date
        self.time = time_str
        self.location = location
        self.source = source
        self.url = url
        self.description = description
    
    def to_dict(self) -> Dict:
        return {
            'politician': self.politician,
            'title': self.title,
            'date': self.date,
            'time': self.time,
            'location': self.location,
            'source': self.source,
            'url': self.url,
            'description': self.description
        }


class MobilizeScraper:
    """Scraper for Mobilize.us events"""
    
    def __init__(self):
        self.base_url = "https://www.mobilize.us"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def search_events(self, politician_name: str) -> List[CampaignEvent]:
        """Search for events for a specific politician"""
        events = []
        try:
            search_url = f"{self.base_url}/api/v1/events"
            params = {'q': politician_name, 'per_page': 50}
            
            response = requests.get(search_url, headers=self.headers, params=params, timeout=10)
            if response.status_code == 200:
                data = response.json()
                events = self._parse_mobilize_events(data, politician_name)
        except Exception as e:
            print(f"Error scraping Mobilize for {politician_name}: {str(e)}")
        
        return events
    
    def _parse_mobilize_events(self, data: Dict, politician: str) -> List[CampaignEvent]:
        """Parse Mobilize API response into CampaignEvent objects"""
        events = []
        if 'data' in data:
            for item in data['data']:
                try:
                    event = CampaignEvent(
                        politician=politician,
                        title=item.get('title', 'Untitled Event'),
                        date=item.get('timeslots', [{}])[0].get('start_date', ''),
                        time_str=item.get('timeslots', [{}])[0].get('start_time', ''),
                        location=self._format_location(item.get('location', {})),
                        source='Mobilize.us',
                        url=item.get('browser_url', ''),
                        description=item.get('description', '')
                    )
                    events.append(event)
                except Exception as e:
                    continue
        return events
    
    def _format_location(self, location: Dict) -> str:
        """Format location dictionary into readable string"""
        if not location:
            return "Virtual Event"
        
        parts = []
        if location.get('venue'):
            parts.append(location['venue'])
        if location.get('address_lines'):
            parts.extend(location['address_lines'])
        if location.get('locality'):
            parts.append(location['locality'])
        if location.get('region'):
            parts.append(location['region'])
        
        return ', '.join(filter(None, parts)) or "Location TBA"


class FacebookScraper:
    """Scraper for Facebook Events (note: requires auth in production)"""
    
    def search_events(self, politician_name: str) -> List[CampaignEvent]:
        """Search for Facebook events - placeholder for actual implementation"""
        # Note: Facebook Graph API requires authentication and app credentials
        # This is a simplified version that would need to be expanded with proper OAuth
        events = []
        print(f"Facebook scraping requires authentication. Placeholder for {politician_name}")
        return events


class MaineSecretaryOfStateScraper:
    """Scraper for Maine Secretary of State / Ethics Commission"""
    
    def __init__(self):
        self.base_url = "https://www.maine.gov/ethics"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def search_filings(self, politician_name: str) -> List[CampaignEvent]:
        """Search for campaign finance filings and related events"""
        events = []
        # Placeholder - actual implementation would parse specific pages
        print(f"Maine SOS scraping for {politician_name} - requires page structure analysis")
        return events


class CampaignScraper:
    """Main orchestrator for all campaign event scraping"""
    
    def __init__(self):
        self.mobilize = MobilizeScraper()
        self.facebook = FacebookScraper()
        self.maine_sos = MaineSecretaryOfStateScraper()
        self.politicians = ['Janet Mills', 'Graham Platner', 'Susan Collins']
    
    def scrape_all(self) -> List[CampaignEvent]:
        """Scrape events for all politicians from all sources"""
        all_events = []
        
        for politician in self.politicians:
            print(f"Scraping events for {politician}...")
            
            # Mobilize.us
            all_events.extend(self.mobilize.search_events(politician))
            time.sleep(1)  # Rate limiting
            
            # Facebook (placeholder)
            all_events.extend(self.facebook.search_events(politician))
            
            # Maine SOS (placeholder)
            all_events.extend(self.maine_sos.search_filings(politician))
        
        return all_events
    
    def to_spreadsheet_data(self, events: List[CampaignEvent]) -> List[Dict]:
        """Convert events to spreadsheet-ready format"""
        return [event.to_dict() for event in events]
