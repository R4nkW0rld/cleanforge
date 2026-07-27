"""Glassmorphism panel widget."""
from PySide6.QtWidgets import QFrame
from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor, QLinearGradient, QBrush, QPen


class GlassPanel(QFrame):
    def __init__(self, parent=None, opacity: float = 0.6, border_opacity: float = 0.15,
                 glow_color: QColor = QColor(124, 77, 255)):
        super().__init__(parent)
        self._opacity = opacity
        self._border_opacity = border_opacity
        self._glow_color = glow_color
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent; border: none;")

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        rect = self.rect().adjusted(1, 1, -1, -1)

        gradient = QLinearGradient(0, 0, rect.width(), rect.height())
        gradient.setColorAt(0, QColor(21, 24, 34, int(255 * self._opacity)))
        gradient.setColorAt(1, QColor(30, 34, 51, int(255 * self._opacity * 0.8)))

        painter.setBrush(QBrush(gradient))
        border_color = QColor(self._glow_color)
        border_color.setAlphaF(self._border_opacity)
        painter.setPen(QPen(border_color, 1))
        painter.drawRoundedRect(rect, 20, 20)

        painter.end()
