"""Theme engine - applies token-driven themes to the application."""
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QPalette, QColor

from app.themes.styles import build_stylesheet
from app.themes.tokens import THEMES, theme_bus


class ThemeEngine:
    def __init__(self, app: QApplication):
        self.app = app
        self.current_theme = theme_bus.current_name

    def apply_theme(self, theme: str = "dark"):
        if theme not in THEMES:
            raise ValueError(f"Unknown theme: {theme}")
        tokens = THEMES[theme]
        self.current_theme = theme

        theme_bus.set_theme(theme)
        self.app.setStyleSheet(build_stylesheet(tokens))

        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor(tokens["bg"]))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(tokens["text"]))
        palette.setColor(QPalette.ColorRole.Base, QColor(tokens["input_bg"]))
        palette.setColor(QPalette.ColorRole.AlternateBase, QColor(tokens["surface_raised"]))
        palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(tokens["surface_raised"]))
        palette.setColor(QPalette.ColorRole.ToolTipText, QColor(tokens["text"]))
        palette.setColor(QPalette.ColorRole.Text, QColor(tokens["text"]))
        palette.setColor(QPalette.ColorRole.Button, QColor(tokens["surface_raised"]))
        palette.setColor(QPalette.ColorRole.ButtonText, QColor(tokens["text"]))
        palette.setColor(QPalette.ColorRole.BrightText, QColor(tokens["danger"]))
        palette.setColor(QPalette.ColorRole.Link, QColor(tokens["accent"]))
        palette.setColor(QPalette.ColorRole.Highlight, QColor(tokens["accent"]))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(tokens["on_accent"]))
        palette.setColor(QPalette.ColorRole.PlaceholderText, QColor(tokens["text_muted"]))
        self.app.setPalette(palette)

    def get_colors(self) -> dict:
        """Backward-compatible color map for any legacy callers."""
        tokens = THEMES[self.current_theme]
        return {
            **tokens,
            "card": tokens["surface"],
            "card_hover": tokens["surface_hover"],
            "surface": tokens["surface_raised"],
            "text": tokens["text"],
            "text_secondary": tokens["text_secondary"],
            "accent": tokens["accent"],
            "accent2": tokens["accent2"],
            "accent3": tokens["cyan"],
            "success": tokens["success"],
            "warning": tokens["warning"],
            "error": tokens["danger"],
            "pink": tokens["pink"],
        }
