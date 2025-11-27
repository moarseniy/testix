"""Tests for utils module."""

from src.simple_app.utils import format_name, get_website_title

def test_format_name():
    """Test name formatting."""
    assert format_name("john", "doe") == "John Doe"
    assert format_name("  john  ", "  doe  ") == "John Doe"

def test_get_website_title():
    """Test website title extraction."""
    assert get_website_title("https://example.com") == "Example Domain"
    assert get_website_title("https://google.com") == "Google"
    assert get_website_title("https://unknown.com") is None
