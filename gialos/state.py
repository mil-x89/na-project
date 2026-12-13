"""App state: language, quiz answers, current screen, selected beach, favourites."""

from dataclasses import dataclass, field
from typing import Optional

from gialos import i18n

# Screen identifiers
ONBOARDING = "onboarding"     # welcome + preference questions + "finding your beach"
RECOMMENDED = "recommended"   # top match + 2 alternatives
BEACHES = "beaches"           # all beaches (with photos) + favourites filter (V2)
MAP = "map"
DETAIL = "detail"

# Tabs in the bottom navigation bar, in display order
TABS = (RECOMMENDED, BEACHES, MAP)

# Day choices, in forecast order (index = forecast day)
DAYS = ("today", "tomorrow", "day_after")


@dataclass
class Preferences:
    """Answers from the onboarding questions (input for the future recommender)."""

    day: str = "tomorrow"          # "today" | "tomorrow" | "day_after"
    surface: str = "sand"          # "sand" | "pebbles" | "any"
    vibe: str = "any"              # "quiet" | "organized" | "any"
    beach_bar: str = "any"         # "yes" | "no" | "any"   (V2)
    wind_tolerance: str = "low"    # "low" | "medium" | "high"

    @property
    def day_index(self) -> int:
        return DAYS.index(self.day)


@dataclass
class AppState:
    language: str = i18n.DEFAULT_LANGUAGE
    preferences: Preferences = field(default_factory=Preferences)
    screen: str = ONBOARDING
    onboarding_step: int = 0               # 0 = welcome, 1..N = questions
    matching: bool = False                 # showing "finding your beach"
    reveal_pending: bool = False           # play the entrance animation on the result
    current_tab: str = RECOMMENDED         # last tab shown in the bottom bar
    selected_beach_id: Optional[str] = None
    return_screen: str = RECOMMENDED       # where "back" from beach detail goes
    quiz_done: bool = False                # a recommendation has been made
    favourites: list[str] = field(default_factory=list)   # beach ids, this session only
    favourites_only: bool = False          # filter on the Beaches tab

    def t(self, key: str, **params) -> str:
        """Translate a string key into the current language."""
        return i18n.t(self.language, key, **params)
