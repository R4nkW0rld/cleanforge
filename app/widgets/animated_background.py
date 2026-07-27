"""Animated background widget with floating particles."""
import random
from PySide6.QtWidgets import QWidget
from PySide6.QtCore import Qt, QTimer, QPointF
from PySide6.QtGui import QPainter, QColor, QRadialGradient, QBrush


class Particle:
    def __init__(self, w: int, h: int):
        self.x = random.uniform(0, w)
        self.y = random.uniform(0, h)
        self.vx = random.uniform(-0.2, 0.2)
        self.vy = random.uniform(-0.15, 0.15)
        self.radius = random.uniform(1, 3)
        self.alpha = random.uniform(0.05, 0.15)
        self.color = random.choice([
            QColor(124, 77, 255),
            QColor(68, 138, 255),
            QColor(0, 229, 255),
        ])

    def update(self, w: int, h: int):
        self.x += self.vx
        self.y += self.vy
        if self.x < 0:
            self.x = w
        elif self.x > w:
            self.x = 0
        if self.y < 0:
            self.y = h
        elif self.y > h:
            self.y = 0


class AnimatedBackground(QWidget):
    def __init__(self, parent=None, particle_count: int = 40):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        self.setStyleSheet("background: transparent;")
        self._particles = []
        self._particle_count = particle_count
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._update_and_paint)
        self._initialized = False

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if not self._initialized:
            w, h = self.width(), self.height()
            self._particles = [Particle(w, h) for _ in range(self._particle_count)]
            self._initialized = True
        self._timer.start(33)

    def _update_and_paint(self):
        w, h = self.width(), self.height()
        for p in self._particles:
            p.update(w, h)
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        for p in self._particles:
            c = QColor(p.color)
            c.setAlphaF(p.alpha)
            grad = QRadialGradient(QPointF(p.x, p.y), p.radius * 4)
            grad.setColorAt(0, c)
            grad.setColorAt(1, QColor(0, 0, 0, 0))
            painter.setBrush(QBrush(grad))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawEllipse(QPointF(p.x, p.y), p.radius * 4, p.radius * 4)

        painter.end()
