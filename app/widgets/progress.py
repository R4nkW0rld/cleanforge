"""Animated progress and activity widgets."""
from PySide6.QtCore import QEasingCurve, QPropertyAnimation, QRectF, Property, Qt
from PySide6.QtGui import (
    QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen,
)
from PySide6.QtWidgets import QWidget

from app.themes.tokens import parse_color, theme_bus


class CircularProgress(QWidget):
    def __init__(self, parent=None, size: int = 160, line_width: int = 12,
                 value: int = 0, max_value: int = 100,
                 color1: str | None = None, color2: str | None = None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self._value = float(value)
        self._max_value = max_value
        self._line_width = line_width
        self._color1 = color1
        self._color2 = color2
        self._label_text: str | None = None
        self._caption = ""
        self._anim = None
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def get_value(self) -> float:
        return self._value

    def set_value(self, value: float):
        self._value = float(value)
        self.update()

    value_prop = Property(float, get_value, set_value)

    def set_value_animated(self, value: int, duration: int = 900):
        self._anim = QPropertyAnimation(self, b"value_prop")
        self._anim.setDuration(duration)
        self._anim.setStartValue(float(self._value))
        self._anim.setEndValue(float(value))
        self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._anim.start()
        self._target_value = value

    def set_label_text(self, text: str):
        self._label_text = text
        self.update()

    def set_caption(self, text: str):
        self._caption = text
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        w, h = self.width(), self.height()
        pen_width = max(4.0, float(self._line_width))
        margin = pen_width / 2 + 3
        rect = QRectF(margin, margin, w - 2 * margin, h - 2 * margin)

        track_color = parse_color(theme_bus.color("track"))
        track_pen = QPen(track_color, pen_width, Qt.PenStyle.SolidLine,
                         Qt.PenCapStyle.RoundCap)
        painter.setPen(track_pen)
        painter.drawArc(rect, 0, 360 * 16)

        ratio = 0.0
        if self._max_value:
            ratio = max(0.0, min(1.0, self._value / self._max_value))
        angle = int(360 * 16 * ratio)
        if angle > 0:
            c1 = parse_color(self._color1 or theme_bus.color("gradient_start"))
            c2 = parse_color(self._color2 or theme_bus.color("gradient_end"))
            gradient = QLinearGradient(0, 0, w, h)
            gradient.setColorAt(0, c1)
            gradient.setColorAt(1, c2)
            progress_pen = QPen(QPen(gradient, pen_width, Qt.PenStyle.SolidLine,
                                     Qt.PenCapStyle.RoundCap))
            painter.setPen(progress_pen)
            painter.drawArc(rect, 90 * 16, -angle)

        main_text = (self._label_text if self._label_text is not None
                     else str(int(round(self._value))))
        font = QFont(self.font())
        font.setWeight(QFont.Weight.Bold)
        font.setPixelSize(max(12, int(w * 0.19)))
        painter.setFont(font)
        painter.setPen(parse_color(theme_bus.color("text")))

        if self._caption:
            main_rect = QRectF(0, h * 0.29, w, h * 0.28)
            painter.drawText(main_rect, Qt.AlignmentFlag.AlignCenter, main_text)
            caption_font = QFont(self.font())
            caption_font.setWeight(QFont.Weight.DemiBold)
            caption_font.setPixelSize(max(9, int(w * 0.068)))
            caption_font.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, 0.8)
            painter.setFont(caption_font)
            painter.setPen(parse_color(theme_bus.color("text_muted")))
            caption_rect = QRectF(0, h * 0.55, w, h * 0.14)
            painter.drawText(caption_rect, Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop,
                             self._caption.upper())
        else:
            painter.drawText(QRectF(0, 0, w, h), Qt.AlignmentFlag.AlignCenter, main_text)
        painter.end()


class AnimatedProgress(QWidget):
    def __init__(self, parent=None, height: int = 6, color1: str | None = None,
                 color2: str | None = None):
        super().__init__(parent)
        self.setFixedHeight(height)
        self.setMinimumWidth(40)
        self._progress = 0.0
        self._color1 = color1
        self._color2 = color2
        self._anim = None
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def set_progress(self, value: float, animate: bool = True, duration: int = 600):
        value = max(0.0, min(100.0, float(value)))
        if animate:
            if self._anim is not None:
                self._anim.stop()
            self._anim = QPropertyAnimation(self, b"progress_val")
            self._anim.setDuration(duration)
            self._anim.setStartValue(float(self._progress))
            self._anim.setEndValue(value)
            self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            self._anim.finished.connect(self._on_anim_finished)
            self._anim.start()
        else:
            self._progress = value
            self.update()

    def _on_anim_finished(self):
        self._anim = None

    def get_progress(self) -> float:
        return self._progress

    def set_progress_val(self, val: float):
        self._progress = float(val)
        self.update()

    progress_val = Property(float, get_progress, set_progress_val)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        w, h = self.width(), self.height()
        r = h / 2

        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(parse_color(theme_bus.color("track")))
        painter.drawRoundedRect(QRectF(0, 0, w, h), r, r)

        fill_w = w * max(0.0, min(1.0, self._progress / 100.0))
        if fill_w > 0.5:
            c1 = parse_color(self._color1 or theme_bus.color("gradient_start"))
            c2 = parse_color(self._color2 or theme_bus.color("gradient_end"))
            gradient = QLinearGradient(0, 0, max(fill_w, 1.0), 0)
            gradient.setColorAt(0, c1)
            gradient.setColorAt(1, c2)
            painter.setBrush(gradient)
            painter.drawRoundedRect(QRectF(0, 0, max(fill_w, h), h), r, r)
        painter.end()


class Sparkline(QWidget):
    """Compact activity chart for metric cards."""

    def __init__(self, parent=None, height: int = 26):
        super().__init__(parent)
        self.setFixedHeight(height)
        self.setMinimumWidth(60)
        self._values: list[float] = []
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def set_values(self, values: list[float]):
        self._values = list(values)[-40:]
        self.update()

    def paintEvent(self, event):
        if len(self._values) < 2:
            return
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        w, h = self.width(), self.height()
        pad = 2.0
        values = self._values
        lo, hi = min(values), max(values)
        if hi - lo < 1e-6:
            hi = lo + 1.0
        step = (w - 2 * pad) / (len(values) - 1)
        points = []
        for i, val in enumerate(values):
            x = pad + i * step
            y = h - pad - (val - lo) / (hi - lo) * (h - 2 * pad)
            points.append((x, y))

        line = QPainterPath()
        line.moveTo(*points[0])
        for p in points[1:]:
            line.lineTo(*p)

        fill = QPainterPath(line)
        fill.lineTo(points[-1][0], h)
        fill.lineTo(points[0][0], h)
        fill.closeSubpath()

        c1 = parse_color(theme_bus.color("accent"))
        c1.setAlpha(48)
        c2 = parse_color(theme_bus.color("accent2"))
        c2.setAlpha(0)
        gradient = QLinearGradient(0, 0, 0, h)
        gradient.setColorAt(0, c1)
        gradient.setColorAt(1, c2)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(gradient)
        painter.drawPath(fill)

        pen_color = parse_color(theme_bus.color("accent_text"))
        pen = QPen(pen_color, 1.6, Qt.PenStyle.SolidLine,
                   Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(line)
        painter.end()


class GradientProgressBar(AnimatedProgress):
    pass
