#!/usr/bin/env python3
"""
Script to scrape campaign events and generate Excel spreadsheet
"""

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime
from campaign_scraper import CampaignScraper


def create_spreadsheet(events_data, filename='campaign_events.xlsx'):
    """Create formatted Excel spreadsheet from events data"""
    
    # Convert to DataFrame
    df = pd.DataFrame(events_data)
    
    # Sort by date and politician
    if not df.empty:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
        df = df.sort_values(['date', 'politician'], ascending=[True, True])
        df['date'] = df['date'].dt.strftime('%Y-%m-%d')
    
    # Write to Excel
    df.to_excel(filename, index=False, engine='openpyxl')
    
    # Format the spreadsheet
    wb = load_workbook(filename)
    ws = wb.active
    
    # Header formatting
    header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
    header_font = Font(bold=True, color='FFFFFF', size=11)
    
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal='center', vertical='center')
    
    # Column widths
    column_widths = {
        'A': 18,  # politician
        'B': 35,  # title
        'C': 12,  # date
        'D': 10,  # time
        'E': 30,  # location
        'F': 15,  # source
        'G': 40,  # url
        'H': 50   # description
    }
    
    for col, width in column_widths.items():
        ws.column_dimensions[col].width = width
    
    # Center align date and time columns
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=3, max_col=4):
        for cell in row:
            cell.alignment = Alignment(horizontal='center')
    
    # Add auto-filter
    ws.auto_filter.ref = ws.dimensions
    
    # Add metadata sheet
    metadata = wb.create_sheet('Metadata')
    metadata['A1'] = 'Last Updated'
    metadata['B1'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    metadata['A2'] = 'Total Events'
    metadata['B2'] = len(df)
    metadata['A3'] = 'Politicians Tracked'
    metadata['B3'] = 'Janet Mills, Graham Platner, Susan Collins'
    
    metadata['A1'].font = Font(bold=True)
    metadata['A2'].font = Font(bold=True)
    metadata['A3'].font = Font(bold=True)
    metadata.column_dimensions['A'].width = 20
    metadata.column_dimensions['B'].width = 40
    
    wb.save(filename)
    print(f"✓ Spreadsheet saved: {filename}")
    return filename


def main():
    """Main execution function"""
    print("Starting campaign event scraper...")
    print("=" * 60)
    
    # Initialize scraper
    scraper = CampaignScraper()
    
    # Scrape all events
    print("\nScraping events from all sources...")
    events = scraper.scrape_all()
    
    # Convert to spreadsheet format
    events_data = scraper.to_spreadsheet_data(events)
    
    print(f"\n✓ Found {len(events_data)} total events")
    
    # Create spreadsheet
    print("\nGenerating Excel spreadsheet...")
    filename = create_spreadsheet(events_data)
    
    # Summary
    print("\n" + "=" * 60)
    print("SCRAPING COMPLETE")
    print("=" * 60)
    print(f"Events scraped: {len(events_data)}")
    print(f"Output file: {filename}")
    
    # Show sample if events found
    if events_data:
        print("\nSample events:")
        for event in events_data[:3]:
            print(f"  • {event['politician']}: {event['title']} ({event['date']})")
    
    return filename


if __name__ == '__main__':
    main()
