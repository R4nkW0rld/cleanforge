"""Input controls with custom-painted chrome."""
from PySide6.QtCore import QRectF, Qt, Signal
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QComboBox, QFrame, QHBoxLayout, QPushButton

from app.themes.tokens import theme_bus
from app.widgets.common import repolish
from app.widgets.icons import draw_icon


class AppComboBox(QComboBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(36)
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        size = 14.0
        rect = QRectF(self.width() - 24, (self.height() - size) / 2, size, size)
        draw_icon(painter, "chevron_down", rect, theme_bus.color("text_muted"), 2.0)
        painter.end()


class SegmentedControl(QFrame):
    changed = Signal(str)

    def __init__(self, options: list[tuple[str, str]], value: str | None = None, parent=None):
        super().__init__(parent)
        self.setObjectName("segmentControl")
        self.setFixedHeight(38)
        self._buttons: dict[str, QPushButton] = {}
        self._value = value if value is not None else (options[0][1] if options else "")

        layout = QHBoxLayout(self)
        layout.setContentsMargins(3, 3, 3, 3)
        layout.setSpacing(2)

        for label, val in options:
            btn = QPushButton(label)
            btn.setObjectName("segmentBtn")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setProperty("selected", val == self._value)
            btn.clicked.connect(lambda _checked=False, v=val: self.set_value(v))
            layout.addWidget(btn)
            self._buttons[val] = btn
        self._apply_selected()

    def value(self) -> str:
        return self._value

    def set_value(self, value: str):
        if value not in self._buttons:
            return
        changed = value != self._value
        self._value = value
        self._apply_selected()
        if changed:
            self.changed.emit(value)

    def _apply_selected(self):
        for val, btn in self._buttons.items():
            btn.setProperty("selected", val == self._value)
            repolish(btn)
