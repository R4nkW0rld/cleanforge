"""Design tokens and runtime theme bus for CleanForge."""
import re
from PySide6.QtCore import QObject, Signal
from PySide6.QtGui import QColor


DARK = {
    "bg": "#080B14",
    "bg_glow_1": "rgba(124, 92, 255, 0.16)",
    "bg_glow_2": "rgba(59, 130, 246, 0.10)",
    "sidebar_bg": "#0A0E19",
    "topbar_bg": "rgba(8, 11, 20, 0.88)",
    "statusbar_bg": "#0A0E19",
    "surface": "#101524",
    "surface_raised": "#151B2D",
    "surface_hover": "#1A2137",
    "surface_active": "#202A45",
    "input_bg": "#0C101D",
    "track": "#1B2338",
    "border": "#1E2740",
    "border_strong": "#2B3654",
    "border_subtle": "rgba(255, 255, 255, 0.055)",
    "text": "#F1F4FF",
    "text_secondary": "#A0AAC0",
    "text_muted": "#6B7690",
    "on_accent": "#FFFFFF",
    "accent": "#7C5CFF",
    "accent_hover": "#8E72FF",
    "accent_pressed": "#6A48F0",
    "accent_soft": "rgba(124, 92, 255, 0.14)",
    "accent_border": "rgba(124, 92, 255, 0.32)",
    "accent_text": "#B7A4FF",
    "accent2": "#3B82F6",
    "accent2_soft": "rgba(59, 130, 246, 0.13)",
    "cyan": "#22D3EE",
    "cyan_soft": "rgba(34, 211, 238, 0.12)",
    "success": "#34D399",
    "success_soft": "rgba(52, 211, 153, 0.12)",
    "warning": "#FBBF24",
    "warning_soft": "rgba(251, 191, 36, 0.12)",
    "danger": "#F87171",
    "danger_soft": "rgba(248, 113, 113, 0.12)",
    "pink": "#F472B6",
    "pink_soft": "rgba(244, 114, 182, 0.12)",
    "gradient_start": "#7C5CFF",
    "gradient_end": "#3B82F6",
    "gradient_hover_start": "#8E72FF",
    "gradient_hover_end": "#4E90FF",
    "gradient_pressed_start": "#6A48F0",
    "gradient_pressed_end": "#2F73E8",
    "selection_bg": "rgba(124, 92, 255, 0.18)",
    "scrollbar": "#232D47",
    "scrollbar_hover": "#32405F",
    "overlay": "rgba(3, 5, 10, 0.72)",
    "shadow": "rgba(0, 0, 0, 0.45)",
    "hero_start": "#141B30",
    "hero_end": "#0E1322",
    "input_focus_ring": "rgba(124, 92, 255, 0.25)",
}

LIGHT = {
    "bg": "#F5F7FB",
    "bg_glow_1": "rgba(124, 92, 255, 0.09)",
    "bg_glow_2": "rgba(59, 130, 246, 0.07)",
    "sidebar_bg": "#FFFFFF",
    "topbar_bg": "rgba(255, 255, 255, 0.92)",
    "statusbar_bg": "#FFFFFF",
    "surface": "#FFFFFF",
    "surface_raised": "#F8FAFD",
    "surface_hover": "#F1F4FA",
    "surface_active": "#EAE6FF",
    "input_bg": "#F8FAFD",
    "track": "#E8EDF6",
    "border": "#E2E8F1",
    "border_strong": "#C9D3E2",
    "border_subtle": "rgba(15, 23, 42, 0.055)",
    "text": "#101828",
    "text_secondary": "#5B667A",
    "text_muted": "#8A94A6",
    "on_accent": "#FFFFFF",
    "accent": "#6D4AFF",
    "accent_hover": "#5B3BF0",
    "accent_pressed": "#4E2FE0",
    "accent_soft": "rgba(109, 74, 255, 0.10)",
    "accent_border": "rgba(109, 74, 255, 0.26)",
    "accent_text": "#5B3BF0",
    "accent2": "#2563EB",
    "accent2_soft": "rgba(37, 99, 235, 0.10)",
    "cyan": "#0891B2",
    "cyan_soft": "rgba(8, 145, 178, 0.10)",
    "success": "#059669",
    "success_soft": "rgba(5, 150, 105, 0.11)",
    "warning": "#D97706",
    "warning_soft": "rgba(217, 119, 6, 0.11)",
    "danger": "#DC2626",
    "danger_soft": "rgba(220, 38, 38, 0.10)",
    "pink": "#DB2777",
    "pink_soft": "rgba(219, 39, 119, 0.10)",
    "gradient_start": "#6D4AFF",
    "gradient_end": "#2563EB",
    "gradient_hover_start": "#7D5DFF",
    "gradient_hover_end": "#3B7BF6",
    "gradient_pressed_start": "#5B3BF0",
    "gradient_pressed_end": "#1E55CE",
    "selection_bg": "rgba(109, 74, 255, 0.12)",
    "scrollbar": "#CFD7E4",
    "scrollbar_hover": "#AAB6C8",
    "overlay": "rgba(15, 23, 42, 0.32)",
    "shadow": "rgba(15, 23, 42, 0.10)",
    "hero_start": "#FFFFFF",
    "hero_end": "#F7F9FF",
    "input_focus_ring": "rgba(109, 74, 255, 0.20)",
}

THEMES = {"dark": DARK, "light": LIGHT}

REQUIRED_TOKENS = {
    "bg", "sidebar_bg", "topbar_bg", "statusbar_bg",
    "surface", "surface_raised", "surface_hover", "surface_active",
    "input_bg", "track", "border", "border_strong", "border_subtle",
    "text", "text_secondary", "text_muted", "on_accent",
    "accent", "accent_hover", "accent_pressed", "accent_soft",
    "accent_border", "accent_text", "accent2", "accent2_soft",
    "cyan", "cyan_soft", "success", "success_soft", "warning", "warning_soft",
    "danger", "danger_soft", "pink", "pink_soft",
    "gradient_start", "gradient_end", "gradient_hover_start",
    "gradient_hover_end", "selection_bg", "scrollbar", "scrollbar_hover",
    "overlay", "shadow",
}


def parse_color(value) -> QColor:
    """Parse hex, named, or CSS-style rgb()/rgba() color strings."""
    if isinstance(value, QColor):
        return QColor(value)
    text = str(value).strip()
    match = re.match(r"rgba?\(([^)]+)\)", text)
    if match:
        parts = [part.strip() for part in match.group(1).split(",")]
        r, g, b = (int(float(part)) for part in parts[:3])
        if len(parts) > 3:
            alpha_text = parts[3]
            alpha = (float(alpha_text[:-1]) / 100.0 if alpha_text.endswith("%")
                     else float(alpha_text))
            return QColor(r, g, b, max(0, min(255, int(round(alpha * 255)))))
        return QColor(r, g, b)
    return QColor(text)


class ThemeBus(QObject):
    """Notifies custom-painted widgets when the active theme changes."""

    changed = Signal(str)

    def __init__(self):
        super().__init__()
        self._name = "dark"
        self._tokens = DARK

    @property
    def current_name(self) -> str:
        return self._name

    @property
    def tokens(self) -> dict:
        return self._tokens

    def set_theme(self, name: str):
        if name not in THEMES:
            raise ValueError(f"Unknown theme: {name}")
        self._name = name
        self._tokens = THEMES[name]
        self.changed.emit(name)

    def color(self, role: str) -> str:
        return self._tokens.get(role, self._tokens["text"])


theme_bus = ThemeBus()
