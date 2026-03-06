"""
EcoTrack - Parser module.
Extracts food and transport activities from natural language.
"""

import re
from dataclasses import dataclass
from typing import Optional


@dataclass
class FoodActivity:
    """A food item mentioned by the user."""
    item: str
    amount_kg: float  # default portion if not specified


@dataclass
class TransportActivity:
    """A transport segment with distance and mode."""
    mode: str
    km: float


# Keywords that indicate eating (verb + food)
EAT_PATTERNS = [
    r"(?:ate|eaten|had|eating|eat)\s+(\w+(?:\s+\w+)?)",
    r"(?:comí|comía|tomé|tomé)\s+(\w+(?:\s+\w+)?)",  # Spanish
]

# Transport: "X km by bus", "traveled X km by car", "drove X km"
TRANSPORT_PATTERNS = [
    r"(?:traveled?|travelled?|drove|rode|went)\s+(\d+(?:\.\d+)?)\s*km\s+(?:by|in)\s+(\w+)",
    r"(\d+(?:\.\d+)?)\s*km\s+(?:by|in)\s+(\w+)",
    r"(\d+(?:\.\d+)?)\s*km\s+(\w+)",
]

# Default portion in kg when user doesn't specify amount
DEFAULT_FOOD_PORTION_KG = 0.15


def _normalize_food(raw: str) -> str:
    """Normalize food name for lookup (lowercase, strip)."""
    return raw.strip().lower()


def _normalize_transport(raw: str) -> str:
    """Normalize transport mode for lookup."""
    return raw.strip().lower()


def parse_food(text: str) -> list[FoodActivity]:
    """Extract food items from text. Uses default portion if no amount given."""
    foods: list[FoodActivity] = []
    seen = set()
    text_lower = text.lower()

    for pattern in EAT_PATTERNS:
        for m in re.finditer(pattern, text_lower, re.IGNORECASE):
            item = _normalize_food(m.group(1))
            if item and item not in seen:
                seen.add(item)
                foods.append(FoodActivity(item=item, amount_kg=DEFAULT_FOOD_PORTION_KG))

    return foods


def parse_transport(text: str) -> list[TransportActivity]:
    """Extract transport segments (mode + distance in km)."""
    activities: list[TransportActivity] = []
    text_lower = text.lower()

    for pattern in TRANSPORT_PATTERNS:
        for m in re.finditer(pattern, text_lower, re.IGNORECASE):
            km = float(m.group(1))
            mode = _normalize_transport(m.group(2))
            if km > 0 and mode:
                activities.append(TransportActivity(mode=mode, km=km))

    return activities


def parse(text: str) -> dict:
    """
    Parse natural language into structured activities.
    Returns dict with keys: 'food' (list of FoodActivity), 'transport' (list of TransportActivity).
    """
    return {
        "food": parse_food(text),
        "transport": parse_transport(text),
    }
