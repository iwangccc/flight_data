#!/usr/bin/env python3
"""
Example usage of the Baiyun Airport Scraper

This script demonstrates different ways to use the BaiyunAirportScraper class.
"""

from baiyun_scraper import BaiyunAirportScraper
import pandas as pd


def example_1_basic_usage():
    """Example 1: Basic usage with all defaults"""
    print("="*80)
    print("EXAMPLE 1: Basic Usage")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)
    scraper.print_summary(df)
    scraper.save_to_csv(df)

    print("\n✅ Example 1 completed\n")


def example_2_filter_by_date():
    """Example 2: Filter flights by specific date"""
    print("="*80)
    print("EXAMPLE 2: Filter by Date")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)

    # Get today's date
    dates = scraper.get_dates()
    today = dates['today']

    # Filter for today only
    today_df = df[df['date'] == today]

    print(f"\nFlights for today ({today}):")
    print(f"Total: {len(today_df)} flights")
    print(f"Arrivals: {len(today_df[today_df['type'] == 'arrivals'])}")
    print(f"Departures: {len(today_df[today_df['type'] == 'departures'])}")

    print("\n✅ Example 2 completed\n")


def example_3_filter_by_airline():
    """Example 3: Filter flights by airline"""
    print("="*80)
    print("EXAMPLE 3: Filter by Airline")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)

    # Filter for China Southern Airlines
    cz_flights = df[df['airline'] == 'China Southern Airlines']

    print(f"\nChina Southern Airlines flights:")
    print(f"Total: {len(cz_flights)} flights")
    print("\nSample:")
    print(cz_flights.head(10).to_string(index=False))

    print("\n✅ Example 3 completed\n")


def example_4_filter_by_status():
    """Example 4: Find delayed or cancelled flights"""
    print("="*80)
    print("EXAMPLE 4: Filter by Status")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)

    # Find delayed flights
    delayed = df[df['status'] == 'Delayed']
    cancelled = df[df['status'] == 'Cancelled']

    print(f"\nDelayed flights: {len(delayed)}")
    if len(delayed) > 0:
        print(delayed[['date', 'flight_number', 'airline', 'scheduled_time', 'actual_time']].head(5).to_string(index=False))

    print(f"\nCancelled flights: {len(cancelled)}")
    if len(cancelled) > 0:
        print(cancelled[['date', 'flight_number', 'airline', 'origin_destination']].head(5).to_string(index=False))

    print("\n✅ Example 4 completed\n")


def example_5_custom_analysis():
    """Example 5: Custom data analysis"""
    print("="*80)
    print("EXAMPLE 5: Custom Analysis")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)

    # Most common destinations/origins
    print("\nTop 5 Airports:")
    top_airports = df['origin_destination'].value_counts().head(5)
    for airport, count in top_airports.items():
        print(f"  {airport}: {count} flights")

    # Flights by airline
    print("\nFlights by Airline:")
    by_airline = df['airline'].value_counts()
    for airline, count in by_airline.items():
        print(f"  {airline}: {count} flights")

    # On-time performance
    total_flights = len(df)
    on_time = len(df[df['status'] == 'On Time'])
    delayed = len(df[df['status'] == 'Delayed'])

    print(f"\nOn-Time Performance:")
    print(f"  On Time: {on_time} ({on_time/total_flights*100:.1f}%)")
    print(f"  Delayed: {delayed} ({delayed/total_flights*100:.1f}%)")

    print("\n✅ Example 5 completed\n")


def example_6_export_formats():
    """Example 6: Different export formats"""
    print("="*80)
    print("EXAMPLE 6: Export Formats")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)

    # Export to CSV (by date)
    csv_files = scraper.save_to_csv(df, output_dir='.')
    print(f"\n📄 Created {len(csv_files)} CSV files")

    # Export to JSON
    scraper.save_to_json(df, 'example_output.json')
    print("📄 Created JSON file: example_output.json")

    # Export to Excel (if openpyxl is installed)
    try:
        df.to_excel('baiyun_flights_all.xlsx', index=False, engine='openpyxl')
        print("📄 Created Excel file: baiyun_flights_all.xlsx")
    except ImportError:
        print("⚠️  openpyxl not installed, skipping Excel export")
        print("   Install with: pip install openpyxl")

    print("\n✅ Example 6 completed\n")


def example_7_arrivals_only():
    """Example 7: Get arrivals only"""
    print("="*80)
    print("EXAMPLE 7: Arrivals Only")
    print("="*80)

    scraper = BaiyunAirportScraper()
    df = scraper.scrape_all_flights(use_sample_data=True)

    # Filter for arrivals
    arrivals = df[df['type'] == 'arrivals'].copy()
    arrivals = arrivals.sort_values(['date', 'scheduled_time'])

    print(f"\nTotal arrivals: {len(arrivals)}")
    print("\nSample arrivals:")
    print(arrivals[['date', 'flight_number', 'airline', 'origin_destination', 'scheduled_time', 'status']].head(10).to_string(index=False))

    # Save arrivals to separate file
    arrivals.to_csv('baiyun_arrivals_only.csv', index=False)
    print("\n📄 Saved to: baiyun_arrivals_only.csv")

    print("\n✅ Example 7 completed\n")


def main():
    """Run all examples"""
    print("\n" + "="*80)
    print("BAIYUN AIRPORT SCRAPER - USAGE EXAMPLES")
    print("="*80 + "\n")

    # Run examples
    example_1_basic_usage()
    example_2_filter_by_date()
    example_3_filter_by_airline()
    example_4_filter_by_status()
    example_5_custom_analysis()
    example_6_export_formats()
    example_7_arrivals_only()

    print("="*80)
    print("✨ All examples completed!")
    print("="*80)


if __name__ == "__main__":
    main()
