"""Utility functions."""

import requests
from typing import Optional

def get_website_title(url: str) -> Optional[str]:
    """Get website title (mock implementation)."""
    # В реальном проекте здесь был бы requests.get
    if "example.com" in url:
        return "Example Domain"
    elif "google.com" in url:
        return "Google"
    return None

def format_name(first: str, last: str) -> str:
    """Format full name."""
    return f"{first} {last}".strip().title()
