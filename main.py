#!/usr/bin/env python3
"""CLI entry point for Football Ticket Net scraper."""

import argparse
import os
import sys

from config import DEFAULT_OUTPUT_PATH, TOURNAMENTS
from scraper import FootballTicketNetScraper


def main():
    parser = argparse.ArgumentParser(
        description="Scrape football match listings from FootballTicketNet.com"
    )

    parser.add_argument(
        "--tournament",
        type=str,
        choices=list(TOURNAMENTS.keys()),
        help="Scrape a specific tournament only",
    )

    parser.add_argument(
        "--tournaments",
        type=str,
        nargs="+",
        choices=list(TOURNAMENTS.keys()),
        help="Scrape multiple specific tournaments",
    )

    parser.add_argument(
        "--all-tournaments",
        action="store_true",
        help="Scrape all available tournaments",
    )

    parser.add_argument(
        "--max-pages",
        type=int,
        default=None,
        help="Maximum pages to scrape per tournament",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=str,
        default=DEFAULT_OUTPUT_PATH,
        help=f"Output CSV file path (default: {DEFAULT_OUTPUT_PATH})",
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Also export to JSON format",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose output",
    )

    parser.add_argument(
        "--api-key",
        type=str,
        help="ScrapingAnt API key (or set SCRAPINGANT_API_KEY env var)",
    )

    parser.add_argument(
        "--list-tournaments",
        action="store_true",
        help="List available tournaments and exit",
    )

    args = parser.parse_args()

    # Handle list tournaments
    if args.list_tournaments:
        print("Available tournaments:")
        for key, path in TOURNAMENTS.items():
            print(f"  - {key}: {path}")
        return 0

    # Get API key
    api_key = args.api_key or os.environ.get("SCRAPINGANT_API_KEY")
    if not api_key:
        print("Error: ScrapingAnt API key is required.")
        print(
            "Set SCRAPINGANT_API_KEY environment variable or use --api-key option."
        )
        return 1

    # Initialize scraper
    scraper = FootballTicketNetScraper(api_key=api_key, verbose=args.verbose)

    # Determine scraping mode
    if args.tournament:
        if args.verbose:
            print(f"Scraping tournament: {args.tournament}")
        count = scraper.scrape_tournament(
            args.tournament, max_pages=args.max_pages
        )
    elif args.tournaments:
        if args.verbose:
            print(f"Scraping tournaments: {args.tournaments}")
        count = scraper.scrape_multiple_tournaments(
            args.tournaments, max_pages_per_tournament=args.max_pages
        )
    elif args.all_tournaments:
        if args.verbose:
            print(f"Scraping all {len(TOURNAMENTS)} tournaments...")
        count = scraper.scrape_multiple_tournaments(
            max_pages_per_tournament=args.max_pages
        )
    else:
        # Default: scrape Premier League (2 pages for demo)
        if args.verbose:
            print("Scraping Premier League (default)...")
        count = scraper.scrape_tournament(
            "premier-league", max_pages=args.max_pages or 2
        )

    # Export results
    collection = scraper.get_collection()

    if len(collection) == 0:
        print("No matches found. Check your API key and network connection.")
        return 1

    # Ensure output directory exists
    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    # Export to CSV
    collection.to_csv(args.output)
    print(f"Exported {len(collection)} matches to {args.output}")

    # Optionally export to JSON
    if args.json:
        json_path = args.output.rsplit(".", 1)[0] + ".json"
        collection.to_json(json_path)
        print(f"Exported {len(collection)} matches to {json_path}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
