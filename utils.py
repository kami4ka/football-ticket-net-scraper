"""Utility functions for Football Ticket Net scraper."""

import re
from typing import Optional, Tuple
from urllib.parse import urljoin

from config import BASE_URL


def normalize_url(url: str) -> str:
    """Normalize a URL to absolute form."""
    if not url:
        return ""

    if url.startswith("http"):
        return url

    return urljoin(BASE_URL, url)


def clean_text(text: str) -> str:
    """Clean and normalize text content."""
    if not text:
        return ""

    # Remove extra whitespace
    text = " ".join(text.split())
    return text.strip()


def parse_match_title(title: str) -> Tuple[str, str]:
    """
    Parse match title to extract home and away teams.

    Args:
        title: Match title like "Arsenal vs Liverpool FC"

    Returns:
        Tuple of (home_team, away_team)
    """
    if not title:
        return ("", "")

    # Split by "vs" (case insensitive)
    parts = re.split(r"\s+vs\s+", title, flags=re.IGNORECASE)

    if len(parts) == 2:
        return (clean_text(parts[0]), clean_text(parts[1]))

    return (title, "")


def parse_location(location_text: str) -> Tuple[str, str]:
    """
    Parse location text to extract city and country.

    Args:
        location_text: Location like ", London, United Kingdom"

    Returns:
        Tuple of (city, country)
    """
    if not location_text:
        return ("", "")

    # Remove leading comma and whitespace
    location_text = location_text.lstrip(", ").strip()

    # Split by comma
    parts = [p.strip() for p in location_text.split(",")]

    if len(parts) >= 2:
        city = parts[0]
        country = parts[-1]
        return (city, country)
    elif len(parts) == 1:
        return (parts[0], "")

    return ("", "")


def extract_event_id_from_url(url: str) -> str:
    """
    Extract event ID from URL or data attribute.

    Args:
        url: Event URL like "/premier-league/arsenal-vs-liverpool-fc"

    Returns:
        Event ID (slug) or empty string
    """
    if not url:
        return ""

    # Get the last path segment as ID
    url = url.rstrip("/")
    parts = url.split("/")

    if parts:
        return parts[-1]

    return ""


def build_tournament_url(tournament_path: str, page: int = 1) -> str:
    """
    Build tournament URL with pagination.

    Args:
        tournament_path: Tournament path like "/premier-league-football-tickets"
        page: Page number (1-based)

    Returns:
        Full URL with pagination
    """
    base = normalize_url(tournament_path)

    if page > 1:
        return f"{base}?page={page}"

    return base


def is_valid_event_url(url: str) -> bool:
    """Check if URL is a valid event URL."""
    if not url:
        return False

    # Event URLs contain tournament slug followed by match slug
    # e.g., /premier-league/arsenal-vs-liverpool-fc
    pattern = r"^/[a-z0-9-]+/[a-z0-9-]+-vs-[a-z0-9-]+$"

    return bool(re.match(pattern, url, re.IGNORECASE))


def format_date(date_str: str) -> str:
    """
    Format date string for consistency.

    Args:
        date_str: Date like "06/01/26"

    Returns:
        Formatted date string
    """
    return clean_text(date_str)


def format_time(time_str: str) -> str:
    """
    Format time string for consistency.

    Args:
        time_str: Time like "Tue 20:00"

    Returns:
        Formatted time string
    """
    return clean_text(time_str)
