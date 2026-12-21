"""Theme-aware glass panel surface (kept for backward compatibility)."""
from PySide6.QtCore import Qt
from PySide6.QtGui import QBrush, QColor, QLinearGradient, QPainter, QPen
from PySide6.QtWidgets import QFrame

from app.themes.tokens import parse_color, theme_bus


class GlassPanel(QFrame):
    def __init__(self, parent=None, opacity: float = 0.6, border_opacity: float = 0.15,
                 glow_color: QColor = QColor(124, 77, 255)):
        super().__init__(parent)
        self._opacity = opacity
        self._border_opacity = border_opacity
        self._glow_color = glow_color
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent; border: none;")
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        rect = self.rect().adjusted(1, 1, -1, -1)

        start = parse_color(theme_bus.color("surface_raised"))
        end = parse_color(theme_bus.color("surface"))
        start.setAlphaF(max(0.0, min(1.0, self._opacity)))
        end.setAlphaF(max(0.0, min(1.0, self._opacity)))
        gradient = QLinearGradient(0, 0, rect.width(), rect.height())
        gradient.setColorAt(0.0, start)
        gradient.setColorAt(1.0, end)
        painter.setBrush(QBrush(gradient))

        border = parse_color(theme_bus.color("border"))
        border.setAlphaF(max(0.0, min(1.0, self._border_opacity * 4)))
        painter.setPen(QPen(border, 1))
        painter.drawRoundedRect(rect, 16, 16)
        painter.end()
