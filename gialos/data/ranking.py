"""Mock recommender: ranks the beaches for the quiz answers and returns the top 3.

PLACEHOLDER. The real recommender (later in the semester) will score every beach
by combining the user's preferences with the forecast conditions for the chosen
day (content-based scoring, later learning from user feedback).

For now the score is a handful of fixed, hand-picked points (surface, vibe,
beach bar, wind within the user's limit, water clarity). Only beaches with a
real photo are suggested. The "why it's your match" reasons are checked
honestly against the beach's attributes and the fake forecast for the chosen
day, so the explanation never contradicts the data shown on screen.
`recommend()` is the contract the real system will keep.

V2 (after reviewer feedback): top 3 instead of a single beach, and a beach-bar
question.
"""

from dataclasses import dataclass

from gialos.data.beaches import BEACHES, Beach
from gialos.data.forecasts import DayForecast, get_forecast
from gialos.images import has_photo

TOP_N = 3

# Highest wind (km/h) that still counts as a match for each tolerance
_WIND_LIMITS = {"low": 15, "medium": 25, "high": 999}

# How well each beach type fits each surface answer (0..1)
_SURFACE_FIT = {
    "sand": {"sand": 1.0, "mixed": 0.5, "pebbles": 0.0, "marble": 0.0},
    "pebbles": {"sand": 0.0, "mixed": 0.5, "pebbles": 1.0, "marble": 1.0},
}

# Points per criterion
_W_SURFACE, _W_VIBE, _W_BAR, _W_WIND = 3.0, 2.0, 2.0, 2.0
_CLARITY_POINTS_PER = 40   # 100/100 clarity = 2.5 points


@dataclass(frozen=True)
class Recommendation:
    beach_id: str
    reasons: tuple[str, ...]   # i18n keys without the "reason_" prefix


def _score(beach: Beach, day: DayForecast, surface: str, vibe: str, beach_bar: str, wind_tolerance: str) -> float:
    score = 0.0
    if surface != "any":
        score += _W_SURFACE * _SURFACE_FIT[surface][beach.beach_type]
    if vibe != "any":
        score += _W_VIBE if beach.setting == vibe else -_W_VIBE
    if beach_bar == "yes":
        score += _W_BAR if beach.facilities.beach_bar else -_W_BAR
    elif beach_bar == "no":
        score += _W_BAR if not beach.facilities.beach_bar else -_W_BAR / 2
    limit = _WIND_LIMITS[wind_tolerance]
    score += _W_WIND if day.wind_kmh <= limit else -(day.wind_kmh - limit) / 5
    score += day.clarity_score / _CLARITY_POINTS_PER
    return score


def _reasons(beach: Beach, day: DayForecast, surface: str, vibe: str, beach_bar: str, wind_tolerance: str) -> tuple[str, ...]:
    reasons = []
    if surface != "any" and _SURFACE_FIT[surface][beach.beach_type] >= 0.5:
        reasons.append(surface)
    if vibe != "any" and beach.setting == vibe:
        reasons.append(vibe)
    if beach_bar == "yes" and beach.facilities.beach_bar:
        reasons.append("beach_bar")
    if beach_bar == "no" and not beach.facilities.beach_bar:
        reasons.append("no_beach_bar")
    if day.wind_kmh <= _WIND_LIMITS[wind_tolerance]:
        reasons.append("low_wind" if wind_tolerance == "low" else "wind_ok")
    if day.clarity_score >= 80:
        reasons.append("clear_water")
    if not reasons:
        reasons.append("best_overall")
    return tuple(reasons)


def recommend(
    surface: str, vibe: str, beach_bar: str, wind_tolerance: str, day_index: int
) -> tuple[Recommendation, ...]:
    """The top 3 beaches for these answers, best first (mock)."""
    candidates = [b for b in BEACHES if has_photo(b.id)] or list(BEACHES)
    scored = []
    for order, beach in enumerate(candidates):
        day = get_forecast(beach.id)[day_index]
        score = _score(beach, day, surface, vibe, beach_bar, wind_tolerance)
        scored.append((-score, order, beach, day))   # ties keep the list order
    scored.sort(key=lambda item: item[:2])
    return tuple(
        Recommendation(beach.id, _reasons(beach, day, surface, vibe, beach_bar, wind_tolerance))
        for _, _, beach, day in scored[:TOP_N]
    )
