"""Animation helpers for smooth UI transitions."""
from PySide6.QtCore import (
    QPropertyAnimation, QEasingCurve, QParallelAnimationGroup,
    QSequentialAnimationGroup, QTimer, QPoint, QSize, QRect,
    Property, Signal, QObject
)
from PySide6.QtWidgets import QWidget, QGraphicsOpacityEffect


class Animations:
    @staticmethod
    def fade_in(widget: QWidget, duration: int = 300, start: float = 0.0, end: float = 1.0):
        effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(effect)
        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setStartValue(start)
        anim.setEndValue(end)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.start()
        widget._fade_anim = anim
        return anim

    @staticmethod
    def fade_out(widget: QWidget, duration: int = 300, callback=None):
        effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(effect)
        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setStartValue(1.0)
        anim.setEndValue(0.0)
        anim.setEasingCurve(QEasingCurve.Type.InCubic)
        if callback:
            anim.finished.connect(callback)
        anim.start()
        widget._fade_anim = anim
        return anim

    @staticmethod
    def slide_in(widget: QWidget, direction: str = "left", duration: int = 400, distance: int = 100):
        start_pos = widget.pos()
        if direction == "left":
            start_offset = QPoint(start_pos.x() - distance, start_pos.y())
        elif direction == "right":
            start_offset = QPoint(start_pos.x() + distance, start_pos.y())
        elif direction == "up":
            start_offset = QPoint(start_pos.x(), start_pos.y() - distance)
        else:
            start_offset = QPoint(start_pos.x(), start_pos.y() + distance)

        widget.move(start_offset)
        Animations.fade_in(widget, duration)

        anim = QPropertyAnimation(widget, b"pos")
        anim.setDuration(duration)
        anim.setStartValue(start_offset)
        anim.setEndValue(start_pos)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.start()
        widget._slide_anim = anim
        return anim

    @staticmethod
    def scale_in(widget: QWidget, duration: int = 300):
        widget.setMinimumSize(0, 0)
        anim = QPropertyAnimation(widget, b"size")
        anim.setDuration(duration)
        target = widget.geometry()
        anim.setStartValue(QSize(0, 0))
        anim.setEndValue(target.size())
        anim.setEasingCurve(QEasingCurve.Type.OutBack)
        anim.start()
        widget._scale_anim = anim
        return anim

    @staticmethod
    def hover_glow(widget: QWidget, enter_color: str = "#7C4DFF", leave_color: str = "#252A3A"):
        original_border = "1px solid #252A3A"
        hover_border = f"1px solid {enter_color}"

        def on_enter(e):
            widget.setStyleSheet(widget.styleSheet().replace(original_border, hover_border))
            QWidget.enterEvent(widget, e)

        def on_leave(e):
            widget.setStyleSheet(widget.styleSheet().replace(hover_border, original_border))
            QWidget.leaveEvent(widget, e)

        widget.enterEvent = on_enter
        widget.leaveEvent = on_leave

    @staticmethod
    def pulse(widget: QWidget, count: int = 3, duration: int = 600):
        effect = QGraphicsOpacityEffect(widget)
        widget.setGraphicsEffect(effect)

        anim = QPropertyAnimation(effect, b"opacity")
        anim.setDuration(duration)
        anim.setKeyValueAt(0.0, 1.0)
        anim.setKeyValueAt(0.5, 0.3)
        anim.setKeyValueAt(1.0, 1.0)
        anim.setLoopCount(count)
        anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        anim.start()
        widget._pulse_anim = anim
        return anim

    @staticmethod
    def animate_number(label, start: int, end: int, duration: int = 1000, suffix: str = ""):
        class NumberAnimation(QObject):
            value_changed = Signal(int)

            def __init__(self):
                super().__init__()
                self._value = 0

            def get_value(self):
                return self._value

            def set_value(self, val):
                self._value = int(val)
                self.value_changed.emit(self._value)

            value = Property(int, get_value, set_value)

        obj = NumberAnimation()
        obj.value_changed.connect(lambda v: label.setText(f"{v}{suffix}"))

        anim = QPropertyAnimation(obj, b"value")
        anim.setDuration(duration)
        anim.setStartValue(start)
        anim.setEndValue(end)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.start()
        label._number_anim = anim
        label._number_obj = obj
        return anim

    @staticmethod
    def confetti_reveal(widget: QWidget):
        widget.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #00E676, stop:0.5 #448AFF, stop:1 #7C4DFF);
            border-radius: 16px;
        """)
        anim = QPropertyAnimation(widget, b"geometry")
        anim.setDuration(600)
        geom = widget.geometry()
        anim.setStartValue(geom.adjusted(10, 10, -10, -10))
        anim.setEndValue(geom)
        anim.setEasingCurve(QEasingCurve.Type.OutElastic)
        anim.start()
        widget._confetti_anim = anim
        QTimer.singleShot(2000, lambda: widget.setStyleSheet(""))
        return anim
