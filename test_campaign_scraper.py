import unittest
from unittest.mock import Mock, patch, MagicMock
import json
from datetime import datetime
from campaign_scraper import (
    CampaignEvent, 
    MobilizeScraper, 
    FacebookScraper,
    MaineSecretaryOfStateScraper,
    CampaignScraper
)


class TestCampaignEvent(unittest.TestCase):
    """Test cases for CampaignEvent class"""
    
    def setUp(self):
        """Set up test event"""
        self.event = CampaignEvent(
            politician="Janet Mills",
            title="Town Hall Meeting",
            date="2026-02-15",
            time_str="18:00",
            location="Portland City Hall",
            source="Mobilize.us",
            url="https://example.com/event",
            description="Community discussion"
        )
    
    def test_event_creation(self):
        """Test that event is created with correct attributes"""
        self.assertEqual(self.event.politician, "Janet Mills")
        self.assertEqual(self.event.title, "Town Hall Meeting")
        self.assertEqual(self.event.date, "2026-02-15")
        self.assertEqual(self.event.time, "18:00")
        self.assertEqual(self.event.location, "Portland City Hall")
        self.assertEqual(self.event.source, "Mobilize.us")
        self.assertEqual(self.event.url, "https://example.com/event")
        self.assertEqual(self.event.description, "Community discussion")
    
    def test_to_dict(self):
        """Test conversion to dictionary"""
        event_dict = self.event.to_dict()
        self.assertIsInstance(event_dict, dict)
        self.assertEqual(event_dict['politician'], "Janet Mills")
        self.assertEqual(event_dict['title'], "Town Hall Meeting")
        self.assertEqual(len(event_dict), 8)  # All fields present
    
    def test_event_with_empty_description(self):
        """Test event creation with default empty description"""
        event = CampaignEvent(
            politician="Susan Collins",
            title="Rally",
            date="2026-03-01",
            time_str="10:00",
            location="Bangor",
            source="Facebook",
            url="https://fb.com/event"
        )
        self.assertEqual(event.description, "")


class TestMobilizeScraper(unittest.TestCase):
    """Test cases for MobilizeScraper"""
    
    def setUp(self):
        """Set up scraper instance"""
        self.scraper = MobilizeScraper()
    
    def test_scraper_initialization(self):
        """Test scraper is initialized with correct base URL"""
        self.assertEqual(self.scraper.base_url, "https://www.mobilize.us")
        self.assertIn('User-Agent', self.scraper.headers)
    
    @patch('campaign_scraper.requests.get')
    def test_search_events_success(self, mock_get):
        """Test successful event search"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'data': [{
                'title': 'Campaign Rally',
                'timeslots': [{'start_date': '2026-02-20', 'start_time': '14:00'}],
                'location': {'venue': 'City Center', 'locality': 'Portland', 'region': 'ME'},
                'browser_url': 'https://mobilize.us/event/123',
                'description': 'Join us for a rally'
            }]
        }
        mock_get.return_value = mock_response
        
        events = self.scraper.search_events("Janet Mills")
        
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0].title, 'Campaign Rally')
        self.assertEqual(events[0].politician, 'Janet Mills')
        self.assertEqual(events[0].source, 'Mobilize.us')
    
    @patch('campaign_scraper.requests.get')
    def test_search_events_api_error(self, mock_get):
        """Test handling of API errors"""
        mock_get.side_effect = Exception("Connection error")
        
        events = self.scraper.search_events("Janet Mills")
        
        self.assertEqual(len(events), 0)
    
    @patch('campaign_scraper.requests.get')
    def test_search_events_404(self, mock_get):
        """Test handling of 404 response"""
        mock_response = Mock()
        mock_response.status_code = 404
        mock_get.return_value = mock_response
        
        events = self.scraper.search_events("Unknown Politician")
        
        self.assertEqual(len(events), 0)
    
    def test_format_location_full_address(self):
        """Test location formatting with complete address"""
        location = {
            'venue': 'Conference Center',
            'address_lines': ['123 Main St'],
            'locality': 'Portland',
            'region': 'ME'
        }
        formatted = self.scraper._format_location(location)
        self.assertIn('Conference Center', formatted)
        self.assertIn('Portland', formatted)
        self.assertIn('ME', formatted)
    
    def test_format_location_empty(self):
        """Test location formatting with empty dict"""
        formatted = self.scraper._format_location({})
        self.assertEqual(formatted, "Virtual Event")
    
    def test_format_location_none(self):
        """Test location formatting with None"""
        formatted = self.scraper._format_location(None)
        self.assertEqual(formatted, "Virtual Event")
    
    def test_parse_mobilize_events_empty_data(self):
        """Test parsing empty event data"""
        data = {'data': []}
        events = self.scraper._parse_mobilize_events(data, "Test Politician")
        self.assertEqual(len(events), 0)
    
    def test_parse_mobilize_events_malformed_data(self):
        """Test parsing malformed event data doesn't crash"""
        data = {'data': [{'incomplete': 'data'}]}
        events = self.scraper._parse_mobilize_events(data, "Test Politician")
        # Should handle gracefully without crashing
        self.assertIsInstance(events, list)
    
    @patch('campaign_scraper.requests.get')
    def test_search_events_with_pagination(self, mock_get):
        """Test that per_page parameter is set correctly"""
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {'data': []}
        mock_get.return_value = mock_response
        
        self.scraper.search_events("Janet Mills")
        
        # Verify the API was called with correct params
        call_args = mock_get.call_args
        self.assertEqual(call_args[1]['params']['per_page'], 50)


class TestFacebookScraper(unittest.TestCase):
    """Test cases for FacebookScraper"""
    
    def setUp(self):
        """Set up scraper instance"""
        self.scraper = FacebookScraper()
    
    def test_search_events_returns_empty_list(self):
        """Test that placeholder returns empty list"""
        events = self.scraper.search_events("Susan Collins")
        self.assertEqual(len(events), 0)
        self.assertIsInstance(events, list)


class TestMaineSecretaryOfStateScraper(unittest.TestCase):
    """Test cases for MaineSecretaryOfStateScraper"""
    
    def setUp(self):
        """Set up scraper instance"""
        self.scraper = MaineSecretaryOfStateScraper()
    
    def test_scraper_initialization(self):
        """Test scraper has correct base URL"""
        self.assertIn('maine.gov', self.scraper.base_url)
    
    def test_search_filings_returns_empty_list(self):
        """Test that placeholder returns empty list"""
        events = self.scraper.search_filings("Graham Platner")
        self.assertEqual(len(events), 0)
        self.assertIsInstance(events, list)


class TestCampaignScraper(unittest.TestCase):
    """Test cases for main CampaignScraper orchestrator"""
    
    def setUp(self):
        """Set up scraper instance"""
        self.scraper = CampaignScraper()
    
    def test_initialization(self):
        """Test scraper initializes with all sub-scrapers"""
        self.assertIsInstance(self.scraper.mobilize, MobilizeScraper)
        self.assertIsInstance(self.scraper.facebook, FacebookScraper)
        self.assertIsInstance(self.scraper.maine_sos, MaineSecretaryOfStateScraper)
    
    def test_politicians_list(self):
        """Test correct politicians are configured"""
        expected = ['Janet Mills', 'Graham Platner', 'Susan Collins']
        self.assertEqual(self.scraper.politicians, expected)
    
    @patch('campaign_scraper.time.sleep')
    @patch.object(MobilizeScraper, 'search_events')
    @patch.object(FacebookScraper, 'search_events')
    @patch.object(MaineSecretaryOfStateScraper, 'search_filings')
    def test_scrape_all(self, mock_sos, mock_fb, mock_mobilize, mock_sleep):
        """Test scraping all sources for all politicians"""
        # Mock return values
        mock_event = CampaignEvent(
            politician="Test",
            title="Event",
            date="2026-02-01",
            time_str="12:00",
            location="Location",
            source="Test",
            url="http://test.com"
        )
        mock_mobilize.return_value = [mock_event]
        mock_fb.return_value = []
        mock_sos.return_value = []
        
        events = self.scraper.scrape_all()
        
        # Should call each scraper for each politician
        self.assertEqual(mock_mobilize.call_count, 3)
        self.assertEqual(mock_fb.call_count, 3)
        self.assertEqual(mock_sos.call_count, 3)
        
        # Should include rate limiting sleeps
        self.assertTrue(mock_sleep.called)
    
    def test_to_spreadsheet_data(self):
        """Test conversion of events to spreadsheet format"""
        events = [
            CampaignEvent(
                politician="Janet Mills",
                title="Event 1",
                date="2026-02-01",
                time_str="10:00",
                location="Portland",
                source="Mobilize",
                url="http://example.com/1"
            ),
            CampaignEvent(
                politician="Susan Collins",
                title="Event 2",
                date="2026-02-02",
                time_str="14:00",
                location="Bangor",
                source="Facebook",
                url="http://example.com/2"
            )
        ]
        
        data = self.scraper.to_spreadsheet_data(events)
        
        self.assertEqual(len(data), 2)
        self.assertIsInstance(data[0], dict)
        self.assertEqual(data[0]['politician'], 'Janet Mills')
        self.assertEqual(data[1]['politician'], 'Susan Collins')
    
    def test_to_spreadsheet_data_empty(self):
        """Test conversion with no events"""
        data = self.scraper.to_spreadsheet_data([])
        self.assertEqual(len(data), 0)
        self.assertIsInstance(data, list)


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete scraping workflow"""
    
    @patch('campaign_scraper.requests.get')
    @patch('campaign_scraper.time.sleep')
    def test_full_scrape_workflow(self, mock_sleep, mock_get):
        """Test complete workflow from scraping to data output"""
        # Mock API response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            'data': [{
                'title': 'Integration Test Event',
                'timeslots': [{'start_date': '2026-02-15', 'start_time': '18:00'}],
                'location': {'venue': 'Test Venue', 'locality': 'Portland', 'region': 'ME'},
                'browser_url': 'https://mobilize.us/test',
                'description': 'Test event'
            }]
        }
        mock_get.return_value = mock_response
        
        scraper = CampaignScraper()
        events = scraper.scrape_all()
        data = scraper.to_spreadsheet_data(events)
        
        # Verify we got data
        self.assertGreater(len(data), 0)
        
        # Verify data structure
        self.assertIn('politician', data[0])
        self.assertIn('title', data[0])
        self.assertIn('date', data[0])
        self.assertIn('time', data[0])
        self.assertIn('location', data[0])
        self.assertIn('source', data[0])
        self.assertIn('url', data[0])


if __name__ == '__main__':
    unittest.main()
