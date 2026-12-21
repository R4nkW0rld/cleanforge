from PySide6.QtGui import QColor, QPalette

from app.themes.styles import build_stylesheet
from app.themes.theme_engine import ThemeEngine
from app.themes.tokens import REQUIRED_TOKENS, THEMES, theme_bus


def test_themes_define_all_required_tokens():
    for name, tokens in THEMES.items():
        missing = REQUIRED_TOKENS - set(tokens)
        assert not missing, f"{name} missing tokens: {sorted(missing)}"


def test_stylesheet_is_generated_from_theme_tokens():
    dark = build_stylesheet(THEMES["dark"])
    light = build_stylesheet(THEMES["light"])

    assert THEMES["dark"]["bg"] in dark
    assert THEMES["dark"]["accent"] in dark
    assert THEMES["light"]["bg"] in light
    assert THEMES["light"]["accent"] in light
    assert dark != light
    assert "QPushButton#primaryBtn" in dark
    assert "QFrame#card" in dark
    assert "QPushButton#primaryBtn" in light


def test_theme_engine_applies_light_and_emits_change(qapp):
    engine = ThemeEngine(qapp)
    seen = []
    theme_bus.changed.connect(seen.append)

    engine.apply_theme("light")

    assert theme_bus.current_name == "light"
    assert theme_bus.color("bg") == THEMES["light"]["bg"]
    assert THEMES["light"]["bg"] in qapp.styleSheet()
    assert qapp.palette().color(QPalette.ColorRole.Window) == QColor(THEMES["light"]["bg"])
    assert seen[-1] == "light"

    engine.apply_theme("dark")
    assert theme_bus.current_name == "dark"
    assert THEMES["dark"]["bg"] in qapp.styleSheet()
    assert seen[-1] == "dark"
    assert engine.get_colors()["accent"] == THEMES["dark"]["accent"]
