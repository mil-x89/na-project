"""Beaches tab (V2, reviewer feedback): every Thassos beach with a photo, with a
favourites filter. Tap a beach to open its detail + 3-day forecast."""

from typing import TYPE_CHECKING, Callable, Optional

import flet as ft

from gialos import theme
from gialos.components.beach_row import build_beach_row
from gialos.data.beaches import BEACHES
from gialos.images import has_photo

if TYPE_CHECKING:
    from gialos.app import GialosApp


def _filter_chip(text: str, icon: ft.IconData, selected: bool, on_click: Callable[[], None]) -> ft.Container:
    color = theme.WHITE if selected else theme.ACCENT
    return ft.Container(
        content=ft.Row(
            [ft.Icon(icon, size=16, color=color), ft.Text(text, style=theme.LABEL, color=color)],
            spacing=6,
            tight=True,
        ),
        height=36,
        padding=ft.Padding.symmetric(horizontal=theme.S3),
        border_radius=18,
        bgcolor=theme.ACCENT if selected else theme.ACCENT_5,
        border=ft.Border.all(1, theme.ACCENT if selected else theme.ACCENT_12),
        ink=True,
        on_click=lambda _: on_click(),
    )


def _label(app: "GialosApp", beach_id: str) -> Optional[str]:
    rank = app.match_rank(beach_id)
    if rank is None:
        return None
    return app.state.t("top_match" if rank == 0 else "alt_match")


def build(app: "GialosApp") -> ft.Control:
    state = app.state
    favourites_only = state.favourites_only
    beaches = [b.id for b in BEACHES if has_photo(b.id)]
    if favourites_only:
        beaches = [b for b in beaches if app.is_favourite(b)]
    day_word = state.t("day_lower_" + state.preferences.day)

    filters = ft.Row(
        [
            _filter_chip(state.t("filter_all"), ft.Icons.FORMAT_LIST_BULLETED, not favourites_only,
                         lambda: app.set_favourites_only(False)),
            _filter_chip(state.t("filter_favourites", n=len(state.favourites)), ft.Icons.FAVORITE,
                         favourites_only, lambda: app.set_favourites_only(True)),
        ],
        spacing=theme.S2,
    )
    if beaches:
        rows = [build_beach_row(app, b, label=_label(app, b)) for b in beaches]
    else:
        rows = [
            ft.Container(
                content=ft.Column(
                    [
                        ft.Icon(ft.Icons.FAVORITE_BORDER, size=32, color=theme.INK_60),
                        ft.Text(state.t("no_favourites"), style=theme.BODY, text_align=ft.TextAlign.CENTER),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=theme.S2,
                ),
                padding=theme.S6,
                alignment=ft.Alignment.CENTER,
            )
        ]
    return ft.ListView(
        [
            ft.Text(state.t("all_title"), style=theme.DISPLAY),
            ft.Text(state.t("all_hint", day=day_word), style=theme.BODY),
            filters,
            *rows,
            ft.Text(state.t("favourites_note"), style=theme.CAPTION, text_align=ft.TextAlign.CENTER),
            ft.Text(state.t("mock_data_note"), style=theme.CAPTION, text_align=ft.TextAlign.CENTER),
        ],
        key="beaches",
        spacing=theme.S3,
        padding=ft.Padding.only(left=theme.S4, right=theme.S4, top=theme.S2, bottom=theme.S4),
        expand=True,
    )
