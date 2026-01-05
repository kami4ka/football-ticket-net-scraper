"""Configuration settings for Football Ticket Net scraper."""

# Base URL
BASE_URL = "https://www.footballticketnet.com"

# ScrapingAnt API
SCRAPINGANT_API_URL = "https://api.scrapingant.com/v2/general"

# Request settings
REQUEST_TIMEOUT = 120
BROWSER_RENDERING = True

# Default settings
DEFAULT_OUTPUT_PATH = "output/football_tickets.csv"
ITEMS_PER_PAGE = 25

# Available pages to scrape (team pages work better with ScrapingAnt)
TOURNAMENTS = {
    "arsenal": "/arsenal-football-tickets",
    "manchester-united": "/manchester-united-football-tickets",
    "liverpool": "/liverpool-football-tickets",
    "chelsea": "/chelsea-football-tickets",
    "manchester-city": "/manchester-city-football-tickets",
    "tottenham": "/tottenham-hotspur-football-tickets",
    "barcelona": "/fc-barcelona-football-tickets",
    "real-madrid": "/real-madrid-football-tickets",
    "most-popular": "/most-popular-events",
}

# CSS Selectors
SELECTORS = {
    # Event card container
    "event_card": ".events_box, .ticktet_sec.team-event",

    # Event data attribute for ID
    "event_id_attr": "data-event",

    # Match title and URL
    "title_link": ".team_info h3 a",

    # Competition/tournament name (first span in team_info)
    "competition": ".team_info > span:first-of-type",

    # Venue name
    "venue": ".team_info .place i",

    # Location (city, country)
    "location": ".team_info .place .desktop-only",

    # Date and time
    "date": ".team_date span:first-child",
    "time": ".team_date span:nth-child(2)",

    # Team logos
    "team_logos": ".team_vs img",

    # Pagination
    "pagination_links": "a[href*='page=']",
    "next_page": "a[href*='page=']:contains('>')",
}
