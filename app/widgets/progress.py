"""Animated progress widgets."""
import math
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, Property
from PySide6.QtGui import (
    QPainter, QColor, QPen, QLinearGradient, QBrush, QFont,
    QRadialGradient
)


class CircularProgress(QWidget):
    def __init__(self, parent=None, size: int = 160, line_width: int = 10,
                 value: int = 0, max_value: int = 100,
                 color1: str = "#7C4DFF", color2: str = "#448AFF"):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self._value = value
        self._max_value = max_value
        self._color1 = QColor(color1)
        self._color2 = QColor(color2)
        self._animation_progress = 0.0
        self._anim = None

        self._label = QLabel(self)
        self._label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._label.setFont(QFont("Segoe UI", size // 5, QFont.Weight.Bold))
        self._label.setStyleSheet("background: transparent; color: #FFFFFF;")

    def get_value(self):
        return self._animation_progress

    def set_value(self, val):
        self._animation_progress = val
        self.update()

    value_prop = Property(float, get_value, set_value)

    def set_value_animated(self, value: int, duration: int = 1200):
        self._anim = QPropertyAnimation(self, b"value_prop")
        self._anim.setDuration(duration)
        self._anim.setStartValue(self._animation_progress)
        self._anim.setEndValue(float(value))
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._anim.start()
        self._target_value = value

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w, h = self.width(), self.height()
        margin = 5
        pen_width = 10
        size = min(w, h) - 2 * margin
        rect_x = (w - size) / 2
        rect_y = (h - size) / 2

        from PySide6.QtCore import QRectF
        rect = QRectF(rect_x + pen_width / 2, rect_y + pen_width / 2,
                       size - pen_width, size - pen_width)

        bg_pen = QPen(QColor(30, 34, 51), pen_width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
        painter.setPen(bg_pen)
        painter.drawArc(rect, 0, 360 * 16)

        progress = self._animation_progress / self._max_value if self._max_value else 0
        angle = int(360 * 16 * progress)

        if angle > 0:
            grad = QLinearGradient(0, 0, w, h)
            grad.setColorAt(0, self._color1)
            grad.setColorAt(1, self._color2)
            progress_pen = QPen(QBrush(grad), pen_width, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
            painter.setPen(progress_pen)
            painter.drawArc(rect, 90 * 16, -angle)

        painter.end()

    def set_label_text(self, text: str):
        self._label.setText(text)
        self._label.adjustSize()
        self._label.move(
            (self.width() - self._label.width()) // 2,
            (self.height() - self._label.height()) // 2,
        )


class AnimatedProgress(QWidget):
    def __init__(self, parent=None, height: int = 8, color1: str = "#7C4DFF",
                 color2: str = "#448AFF"):
        super().__init__(parent)
        self.setFixedHeight(height)
        self._progress = 0.0
        self._anim = None
        self._color1 = QColor(color1)
        self._color2 = QColor(color2)

    def set_progress(self, value: float, animate: bool = True, duration: int = 800):
        if animate and self._anim is None:
            self._anim = QPropertyAnimation(self, b"progress_val")
            self._anim.setDuration(duration)
            self._anim.setStartValue(self._progress)
            self._anim.setEndValue(value)
            self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            self._anim.finished.connect(lambda: setattr(self, '_anim', None))
            self._anim.start()
        else:
            self._progress = value
            self.update()

    def get_progress(self):
        return self._progress

    def set_progress_val(self, val):
        self._progress = val
        self.update()

    progress_val = Property(float, get_progress, set_progress_val)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        w, h = self.width(), self.height()
        r = h // 2

        from PySide6.QtCore import QRectF
        bg = QPen(QColor(30, 34, 51), 0)
        painter.setPen(bg)
        painter.setBrush(QColor(30, 34, 51))
        painter.drawRoundedRect(QRectF(0, 0, w, h), r, r)

        fill_w = w * min(self._progress / 100.0, 1.0)
        if fill_w > 0:
            grad = QLinearGradient(0, 0, fill_w, 0)
            grad.setColorAt(0, self._color1)
            grad.setColorAt(1, self._color2)
            painter.setBrush(QBrush(grad))
            painter.setPen(Qt.PenStyle.NoPen)
            painter.drawRoundedRect(QRectF(0, 0, fill_w, h), r, r)

        painter.end()


class GradientProgressBar(AnimatedProgress):
    pass
