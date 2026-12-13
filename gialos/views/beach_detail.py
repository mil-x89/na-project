"""Screen 4: beach detail + 3-day forecast.

V2 (reviewer feedback): favourite heart, "Directions" button (opens Google Maps)
and a "Good to know" card with parking, shade, sunbeds, beach bar, road, crowds.
"""

from typing import TYPE_CHECKING

import flet as ft

from gialos import theme
from gialos.components import icons
from gialos.components.forecast_strip import build_forecast_strip
from gialos.components.hero import build_hero
from gialos.components.info_note import build_info_note
from gialos.data.beaches import Beach, get_beach
from gialos.data.forecasts import get_forecast
from gialos.state import AppState

if TYPE_CHECKING:
    from gialos.app import GialosApp

# Google Maps directions to a point (opened in the browser / Maps app).
DIRECTIONS_URL = "https://www.google.com/maps/dir/?api=1&destination={lat},{lon}"


def _card(*controls: ft.Control) -> ft.Container:
    return ft.Container(
        content=ft.Column(list(controls), spacing=theme.S2),
        bgcolor=theme.SURFACE,
        border_radius=theme.RADIUS,
        padding=theme.CARD_PADDING,
    )


def _fact(icon: ft.IconData, text: str) -> ft.Row:
    return ft.Row(
        [
            ft.Container(
                content=ft.Icon(icon, size=18, color=theme.ACCENT),
                width=36,
                height=36,
                alignment=ft.Alignment.CENTER,
                shape=ft.BoxShape.CIRCLE,
                bgcolor=theme.ACCENT_5,
            ),
            ft.Text(text, style=theme.BODY, color=theme.INK, expand=True),
        ],
        spacing=12,
    )


def _good_to_know(state: AppState, beach: Beach) -> ft.Container:
    f = beach.facilities
    facts = [
        ("parking", f"fac_parking_{f.parking}"),
        ("shade", f"fac_shade_{f.shade}"),
        ("sunbeds", "fac_sunbeds_yes" if f.sunbeds else "fac_sunbeds_no"),
        ("bar", "fac_bar_yes" if f.beach_bar else "fac_bar_no"),
        ("road", f"fac_road_{f.road}"),
        ("crowds", f"fac_crowds_{f.crowds}"),
    ]
    return _card(
        ft.Text(state.t("good_to_know"), style=theme.LABEL),
        *[_fact(icons.FACILITIES[kind], state.t(key)) for kind, key in facts],
    )


def _directions_button(state: AppState, beach: Beach) -> ft.OutlinedButton:
    return ft.OutlinedButton(
        content=state.t("directions"),
        icon=ft.Icons.DIRECTIONS,
        url=DIRECTIONS_URL.format(lat=beach.lat, lon=beach.lon),
        tooltip=state.t("directions_hint"),
        expand=True,
        height=48,
        style=ft.ButtonStyle(
            color=theme.ACCENT,
            side=ft.BorderSide(1.5, theme.ACCENT),
            shape=ft.RoundedRectangleBorder(radius=24),
            text_style=ft.TextStyle(size=theme.SIZE_BODY, weight=theme.BOLD),
        ),
    )


def build(app: "GialosApp") -> ft.Control:
    state = app.state
    beach = get_beach(state.selected_beach_id)
    rank = app.match_rank(beach.id)
    badge = None if rank is None else state.t("top_match" if rank == 0 else "alt_match")
    about = _card(
        ft.Text(state.t("about"), style=theme.LABEL),
        ft.Text(beach.description[state.language], style=theme.BODY),
    )
    return ft.ListView(
        [
            build_hero(
                state,
                beach,
                theme.DETAIL_HERO_HEIGHT,
                badge=badge,
                on_favourite=lambda: app.toggle_favourite(beach.id),
                favourite=app.is_favourite(beach.id),
            ),
            ft.Row([_directions_button(state, beach)]),
            about,
            _good_to_know(state, beach),
            ft.Container(height=theme.S2),
            ft.Text(state.t("forecast_title"), style=theme.TITLE),
            build_forecast_strip(state, get_forecast(beach.id), state.preferences.day_index),
            ft.Container(height=theme.S2),
            build_info_note(ft.Icons.INSIGHTS, state.t("prediction_note_title"), state.t("prediction_note")),
            ft.Text(state.t("mock_data_note"), style=theme.CAPTION, text_align=ft.TextAlign.CENTER),
        ],
        key=f"detail-{beach.id}",
        spacing=theme.S3,
        padding=ft.Padding.only(left=theme.S4, right=theme.S4, top=theme.S2, bottom=theme.S6),
        expand=True,
    )
