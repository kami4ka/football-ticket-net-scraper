"""Data models for Football Ticket Net scraper."""

import csv
import json
from dataclasses import dataclass, field, asdict
from datetime import datetime
from typing import List, Optional, Set


@dataclass
class Match:
    """Represents a football match/event."""

    event_id: str
    home_team: str
    away_team: str
    match_title: str
    competition: str
    venue: str
    city: str
    country: str
    date: str
    time: str
    event_url: str
    home_logo_url: Optional[str] = None
    away_logo_url: Optional[str] = None
    scraped_at: str = field(default_factory=lambda: datetime.utcnow().isoformat() + "Z")

    @classmethod
    def from_parsed_data(cls, data: dict) -> "Match":
        """Create a Match from parsed data dictionary."""
        return cls(
            event_id=data.get("event_id", ""),
            home_team=data.get("home_team", ""),
            away_team=data.get("away_team", ""),
            match_title=data.get("match_title", ""),
            competition=data.get("competition", ""),
            venue=data.get("venue", ""),
            city=data.get("city", ""),
            country=data.get("country", ""),
            date=data.get("date", ""),
            time=data.get("time", ""),
            event_url=data.get("event_url", ""),
            home_logo_url=data.get("home_logo_url"),
            away_logo_url=data.get("away_logo_url"),
        )

    def to_dict(self) -> dict:
        """Convert to dictionary."""
        return asdict(self)


class MatchCollection:
    """Collection of matches with deduplication."""

    def __init__(self):
        self._matches: List[Match] = []
        self._seen_ids: Set[str] = set()

    def add(self, match: Match) -> bool:
        """
        Add a match to the collection.

        Returns True if added, False if duplicate.
        """
        if match.event_id in self._seen_ids:
            return False

        self._seen_ids.add(match.event_id)
        self._matches.append(match)
        return True

    def add_many(self, matches: List[Match]) -> int:
        """
        Add multiple matches to the collection.

        Returns the number of new matches added.
        """
        added = 0
        for match in matches:
            if self.add(match):
                added += 1
        return added

    def __len__(self) -> int:
        return len(self._matches)

    def __iter__(self):
        return iter(self._matches)

    def to_csv(self, filepath: str) -> None:
        """Export collection to CSV file."""
        if not self._matches:
            return

        fieldnames = list(self._matches[0].to_dict().keys())

        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for match in self._matches:
                writer.writerow(match.to_dict())

    def to_json(self, filepath: str) -> None:
        """Export collection to JSON file."""
        data = [match.to_dict() for match in self._matches]

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
