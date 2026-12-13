"""Compact, tappable beach card: photo, name, type and the forecast for the chosen day.

Used for the 2 alternatives on the result screen and for the Beaches tab (V2).
"""

from typing import TYPE_CHECKING, Optional

import flet as ft

from gialos import theme
from gialos.data.beaches import get_beach
from gialos.data.forecasts import get_forecast
from gialos.images import beach_image_src

if TYPE_CHECKING:
    from gialos.app import GialosApp

THUMB_SIZE = 72


def build_beach_row(app: "GialosApp", beach_id: str, label: Optional[str] = None) -> ft.Container:
    state = app.state
    beach = get_beach(beach_id)
    day = get_forecast(beach_id)[state.preferences.day_index]
    level = day.clarity_level

    lines: list[ft.Control] = []
    if label:
        lines.append(ft.Text(label, style=theme.LABEL, color=theme.ACCENT))
    lines += [
        ft.Text(beach.name[state.language], style=theme.BODY_STRONG, max_lines=1),
        ft.Text(f"{state.t('type_' + beach.beach_type)} · {state.t('setting_' + beach.setting)}",
                style=theme.CAPTION, max_lines=2),
        ft.Row(
            [
                ft.Icon(ft.Icons.WATER_DROP, size=14, color=theme.CLARITY_COLORS[level]),
                ft.Text(f"{day.clarity_score}/100 {state.t('level_' + level)}",
                        style=theme.CAPTION, color=theme.CLARITY_COLORS[level], weight=theme.BOLD),
                ft.Icon(ft.Icons.AIR, size=14, color=theme.INK_60),
                ft.Text(state.t("kmh", kmh=day.wind_kmh), style=theme.CAPTION),
            ],
            spacing=theme.S1,
            tight=True,
        ),
    ]
    trailing: list[ft.Control] = []
    if app.is_favourite(beach_id):
        trailing.append(ft.Icon(ft.Icons.FAVORITE, size=18, color=theme.FAVOURITE))
    trailing.append(ft.Icon(ft.Icons.ARROW_FORWARD_IOS, size=16, color=theme.INK_60))

    return ft.Container(
        content=ft.Row(
            [
                ft.Container(
                    content=ft.Image(src=beach_image_src(beach_id), fit=ft.BoxFit.COVER),
                    width=THUMB_SIZE,
                    height=THUMB_SIZE,
                    border_radius=theme.RADIUS_SMALL,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                ),
                ft.Column(lines, spacing=2, expand=True),
                *trailing,
            ],
            spacing=12,
        ),
        bgcolor=theme.SURFACE,
        border_radius=theme.RADIUS,
        padding=12,
        shadow=theme.soft_shadow(),
        ink=True,
        on_click=lambda _: app.open_beach(beach_id),
    )
