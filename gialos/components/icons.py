"""Icon choices shared across screens."""

import flet as ft

WEATHER = {
    "sunny": ft.Icons.WB_SUNNY,
    "partly_cloudy": ft.Icons.WB_CLOUDY,
    "cloudy": ft.Icons.CLOUD,
    "rain": ft.Icons.UMBRELLA,
}

BEACH_TYPE = {
    "sand": ft.Icons.BEACH_ACCESS,
    "pebbles": ft.Icons.GRAIN,
    "mixed": ft.Icons.GRAIN,
    "marble": ft.Icons.GRAIN,
}

SETTING = {
    "organized": ft.Icons.DECK,
    "quiet": ft.Icons.SPA,
}

# Quiz options: (question field, value) -> icon
OPTIONS = {
    ("day", "today"): ft.Icons.WB_SUNNY,
    ("day", "tomorrow"): ft.Icons.EVENT,
    ("day", "day_after"): ft.Icons.DATE_RANGE,
    ("surface", "sand"): ft.Icons.BEACH_ACCESS,
    ("surface", "pebbles"): ft.Icons.GRAIN,
    ("surface", "any"): ft.Icons.SHUFFLE,
    ("vibe", "quiet"): ft.Icons.SPA,
    ("vibe", "organized"): ft.Icons.DECK,
    ("vibe", "any"): ft.Icons.SHUFFLE,
    ("beach_bar", "yes"): ft.Icons.LOCAL_BAR,
    ("beach_bar", "no"): ft.Icons.PARK,
    ("beach_bar", "any"): ft.Icons.SHUFFLE,
    ("wind_tolerance", "low"): ft.Icons.WATER,
    ("wind_tolerance", "medium"): ft.Icons.AIR,
    ("wind_tolerance", "high"): ft.Icons.KITESURFING,
}

REASONS = {
    "sand": ft.Icons.BEACH_ACCESS,
    "pebbles": ft.Icons.GRAIN,
    "quiet": ft.Icons.SPA,
    "organized": ft.Icons.DECK,
    "beach_bar": ft.Icons.LOCAL_BAR,
    "no_beach_bar": ft.Icons.PARK,
    "low_wind": ft.Icons.WATER,
    "wind_ok": ft.Icons.AIR,
    "clear_water": ft.Icons.WATER_DROP,
    "best_overall": ft.Icons.STAR,
}


# "Good to know" card (beach facilities, V2)
FACILITIES = {
    "parking": ft.Icons.LOCAL_PARKING,
    "shade": ft.Icons.PARK,
    "sunbeds": ft.Icons.BEACH_ACCESS,
    "bar": ft.Icons.LOCAL_BAR,
    "road": ft.Icons.ADD_ROAD,
    "crowds": ft.Icons.GROUPS,
}
