"""Shared file-loading and formatting utilities."""

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent


def load_json(relative_path):
    """Load a JSON file relative to the project root."""
    file_path = PROJECT_ROOT / relative_path
    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def format_route(route):
    """Convert a route list into a readable arrow-separated string."""
    return " -> ".join(route)
