"""
EcoTrack - Emissions module.
Rule-based CO2 estimation from food and transport activities.
"""

from dataclasses import dataclass
from parser import FoodActivity, TransportActivity


# kg CO2 per kg of food (approximate lifecycle emissions)
FOOD_EMISSION_FACTORS = {
    "beef": 27.0,
    "lamb": 24.0,
    "cheese": 11.0,
    "pork": 6.0,
    "bacon": 6.0,
    "chicken": 4.5,
    "turkey": 4.5,
    "fish": 3.0,
    "salmon": 3.0,
    "tuna": 3.0,
    "eggs": 2.7,
    "rice": 1.4,
    "bread": 1.0,
    "milk": 1.0,
    "potato": 0.5,
    "potatoes": 0.5,
    "vegetables": 0.5,
    "vegetable": 0.5,
    "fruit": 0.5,
    "fruits": 0.5,
    "apple": 0.4,
    "banana": 0.4,
    "salad": 0.4,
    "tofu": 1.0,
    "beans": 0.9,
    "lentils": 0.9,
    "pasta": 1.4,
    "pizza": 3.0,
}

# kg CO2 per passenger-km (approximate)
TRANSPORT_EMISSION_FACTORS = {
    "bus": 0.1,
    "car": 0.2,
    "taxi": 0.2,
    "train": 0.05,
    "plane": 0.25,
    "flight": 0.25,
    "motorcycle": 0.15,
    "bike": 0.0,
    "bicycle": 0.0,
    "walk": 0.0,
    "walking": 0.0,
    "metro": 0.05,
    "subway": 0.05,
    "tram": 0.05,
}

# Default when food or transport not in table (moderate guess)
DEFAULT_FOOD_FACTOR = 2.0   # kg CO2 per kg
DEFAULT_TRANSPORT_FACTOR = 0.15  # kg CO2 per km


@dataclass
class EmissionItem:
    """Single line in the breakdown."""
    label: str
    kg_co2: float
    detail: str


def _match_food_key(item: str) -> str | None:
    """Find best matching food key (exact or partial)."""
    item = item.strip().lower()
    if item in FOOD_EMISSION_FACTORS:
        return item
    for key in FOOD_EMISSION_FACTORS:
        if key in item or item in key:
            return key
    return None


def _match_transport_key(mode: str) -> str | None:
    """Find best matching transport mode."""
    mode = mode.strip().lower()
    if mode in TRANSPORT_EMISSION_FACTORS:
        return mode
    for key in TRANSPORT_EMISSION_FACTORS:
        if key in mode or mode in key:
            return key
    return None


def estimate_food_emissions(activities: list[FoodActivity]) -> list[EmissionItem]:
    """Estimate CO2 for food activities. Returns list of EmissionItem."""
    result: list[EmissionItem] = []
    for a in activities:
        key = _match_food_key(a.item)
        factor = FOOD_EMISSION_FACTORS.get(key, DEFAULT_FOOD_FACTOR) if key else DEFAULT_FOOD_FACTOR
        kg_co2 = a.amount_kg * factor
        detail = f"{a.amount_kg * 1000:.0f} g × {factor:.1f} kg CO2/kg"
        result.append(EmissionItem(label=f"Comida: {a.item}", kg_co2=kg_co2, detail=detail))
    return result


def estimate_transport_emissions(activities: list[TransportActivity]) -> list[EmissionItem]:
    """Estimate CO2 for transport activities."""
    result: list[EmissionItem] = []
    for a in activities:
        key = _match_transport_key(a.mode)
        factor = TRANSPORT_EMISSION_FACTORS.get(key, DEFAULT_TRANSPORT_FACTOR) if key else DEFAULT_TRANSPORT_FACTOR
        kg_co2 = a.km * factor
        detail = f"{a.km:.1f} km × {factor:.2f} kg CO2/km"
        result.append(EmissionItem(label=f"Transporte: {a.mode} ({a.km:.0f} km)", kg_co2=kg_co2, detail=detail))
    return result


def estimate_total(parsed: dict) -> tuple[float, list[EmissionItem]]:
    """
    Estimate total CO2 and full breakdown from parsed activities.
    parsed: dict with 'food' and 'transport' lists from parser.parse().
    Returns (total_kg_co2, list of EmissionItem).
    """
    breakdown: list[EmissionItem] = []
    breakdown.extend(estimate_food_emissions(parsed.get("food", [])))
    breakdown.extend(estimate_transport_emissions(parsed.get("transport", [])))
    total = sum(item.kg_co2 for item in breakdown)
    return total, breakdown
