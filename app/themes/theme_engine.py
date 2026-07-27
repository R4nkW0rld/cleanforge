"""Theme engine - manages application theming."""
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QPalette, QColor
from app.themes.dark_theme import DARK_STYLESHEET


class ThemeEngine:
    def __init__(self, app: QApplication):
        self.app = app
        self.current_theme = "dark"

    def apply_theme(self, theme: str = "dark"):
        self.current_theme = theme
        if theme == "dark":
            self.app.setStyleSheet(DARK_STYLESHEET)
            palette = QPalette()
            palette.setColor(QPalette.ColorRole.Window, QColor("#0B0B12"))
            palette.setColor(QPalette.ColorRole.WindowText, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Base, QColor("#0B0B12"))
            palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#151822"))
            palette.setColor(QPalette.ColorRole.ToolTipBase, QColor("#1E2233"))
            palette.setColor(QPalette.ColorRole.ToolTipText, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Text, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Button, QColor("#151822"))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.BrightText, QColor("#FF4081"))
            palette.setColor(QPalette.ColorRole.Link, QColor("#7C4DFF"))
            palette.setColor(QPalette.ColorRole.Highlight, QColor("#7C4DFF"))
            palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#FFFFFF"))
            self.app.setPalette(palette)
        elif theme == "light":
            from app.themes.light_theme import LIGHT_STYLESHEET
            self.app.setStyleSheet(LIGHT_STYLESHEET)
            palette = QPalette()
            palette.setColor(QPalette.ColorRole.Window, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.WindowText, QColor("#000000"))
            palette.setColor(QPalette.ColorRole.Base, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.AlternateBase, QColor("#F5F5F5"))
            palette.setColor(QPalette.ColorRole.ToolTipBase, QColor("#F5F5F5"))
            palette.setColor(QPalette.ColorRole.ToolTipText, QColor("#000000"))
            palette.setColor(QPalette.ColorRole.Text, QColor("#000000"))
            palette.setColor(QPalette.ColorRole.Button, QColor("#F5F5F5"))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor("#000000"))
            palette.setColor(QPalette.ColorRole.BrightText, QColor("#FF4081"))
            palette.setColor(QPalette.ColorRole.Link, QColor("#6200EE"))
            palette.setColor(QPalette.ColorRole.Highlight, QColor("#6200EE"))
            palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#FFFFFF"))
            self.app.setPalette(palette)

    def get_colors(self) -> dict:
        if self.current_theme == "dark":
            return {
                "bg": "#0B0B12",
                "card": "#151822",
                "card_hover": "#1A1F30",
                "surface": "#1E2233",
                "border": "#252A3A",
                "text": "#FFFFFF",
                "text_secondary": "#8B8FA3",
                "accent": "#7C4DFF",
                "accent2": "#448AFF",
                "accent3": "#00E5FF",
                "success": "#00E676",
                "warning": "#FFD740",
                "error": "#FF5252",
                "pink": "#FF4081",
                "gradient_start": "#7C4DFF",
                "gradient_end": "#448AFF",
            }
        return {
            "bg": "#FFFFFF",
            "card": "#F5F5F5",
            "text": "#000000",
            "accent": "#6200EE",
        }
