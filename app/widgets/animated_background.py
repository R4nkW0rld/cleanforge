"""Calm ambient gradient background (replaces the old particle animation)."""
from PySide6.QtCore import QPointF, Qt
from PySide6.QtGui import QColor, QLinearGradient, QPainter, QRadialGradient
from PySide6.QtWidgets import QWidget

from app.themes.tokens import parse_color, theme_bus


class AmbientBackground(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("ambient")
        self.setAttribute(Qt.WidgetAttribute.WA_OpaquePaintEvent, True)
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        w, h = self.width(), self.height()
        rect = self.rect()

        base = parse_color(theme_bus.color("bg"))
        painter.fillRect(rect, base)

        c1 = parse_color(theme_bus.color("bg_glow_1"))
        if c1.alpha() > 0:
            radius = max(w, h) * 0.72
            grad1 = QRadialGradient(QPointF(w * 0.22, 0), radius)
            grad1.setColorAt(0.0, c1)
            transparent1 = QColor(c1)
            transparent1.setAlpha(0)
            grad1.setColorAt(1.0, transparent1)
            painter.fillRect(rect, grad1)

        c2 = parse_color(theme_bus.color("bg_glow_2"))
        if c2.alpha() > 0:
            radius = max(w, h) * 0.58
            grad2 = QRadialGradient(QPointF(w * 0.96, h * 0.08), radius)
            grad2.setColorAt(0.0, c2)
            transparent2 = QColor(c2)
            transparent2.setAlpha(0)
            grad2.setColorAt(1.0, transparent2)
            painter.fillRect(rect, grad2)

        # A faint vertical wash keeps the canvas from feeling flat.
        wash = QLinearGradient(0, 0, 0, h)
        wash.setColorAt(0.0, QColor(255, 255, 255, 4))
        wash.setColorAt(0.4, QColor(255, 255, 255, 0))
        painter.fillRect(rect, wash)
        painter.end()


# Backward-compatible name used by older imports.
class AnimatedBackground(AmbientBackground):
    def __init__(self, parent=None, particle_count: int = 0):
        super().__init__(parent)
