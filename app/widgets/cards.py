"""Card widgets for CleanForge surfaces."""
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QSizePolicy, QVBoxLayout

from app.widgets.buttons import AppButton
from app.widgets.icons import Icon, IconTile
from app.widgets.progress import AnimatedProgress, Sparkline


class CardBase(QFrame):
    clicked = Signal()

    def __init__(self, parent=None, card_id: str = "card", interactive: bool = False):
        super().__init__(parent)
        self._interactive = interactive
        self.setObjectName("interactiveCard" if interactive else card_id)
        if interactive:
            self.setCursor(Qt.CursorShape.PointingHandCursor)
            self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

    def mouseReleaseEvent(self, event):
        if (self._interactive and event.button() == Qt.MouseButton.LeftButton
                and self.rect().contains(event.position().toPoint())):
            self.clicked.emit()
            event.accept()
            return
        super().mouseReleaseEvent(event)


class Card(CardBase):
    def __init__(self, parent=None, interactive: bool = False,
                 margins: tuple[int, int, int, int] = (20, 18, 20, 18),
                 spacing: int = 12, card_id: str = "card"):
        super().__init__(parent, card_id, interactive)
        self.body = QVBoxLayout(self)
        self.body.setContentsMargins(*margins)
        self.body.setSpacing(spacing)


class MetricCard(Card):
    def __init__(self, title: str, value: str, subtitle: str = "",
                 icon_name: str = "activity", accent: str = "accent",
                 show_progress: bool = False, show_sparkline: bool = False,
                 parent=None):
        super().__init__(parent, margins=(18, 16, 18, 16), spacing=8)
        self.setMinimumHeight(142 if (show_progress or show_sparkline) else 128)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self._show_progress = show_progress
        self._show_sparkline = show_sparkline
        self._progress = None
        self._sparkline = None

        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        top_row.setSpacing(10)
        self._tile = IconTile(icon_name, role=accent, size=36, icon_size=18)
        top_row.addWidget(self._tile)
        top_row.addStretch(1)
        self._title_label = QLabel(title.upper())
        self._title_label.setObjectName("metricLabel")
        top_row.addWidget(self._title_label, 0, Qt.AlignmentFlag.AlignVCenter)
        self.body.addLayout(top_row)

        self._value_label = QLabel(value)
        self._value_label.setObjectName("metricValue")
        self.body.addWidget(self._value_label)

        self._subtitle_label = QLabel(subtitle)
        self._subtitle_label.setObjectName("metricSubtitle")
        self._subtitle_label.setWordWrap(True)
        self._subtitle_label.setVisible(bool(subtitle))
        self.body.addWidget(self._subtitle_label)

        self.body.addStretch(1)

        if show_progress:
            self._progress = AnimatedProgress(height=5)
            self.body.addWidget(self._progress)
        if show_sparkline:
            self._sparkline = Sparkline(height=24)
            self.body.addWidget(self._sparkline)

    def value_text(self) -> str:
        return self._value_label.text()

    def subtitle_text(self) -> str:
        return self._subtitle_label.text()

    def set_value(self, value: str):
        self._value_label.setText(value)

    def set_subtitle(self, text: str):
        self._subtitle_label.setText(text)
        self._subtitle_label.setVisible(bool(text))

    def set_progress(self, value: float, animate: bool = False):
        if self._progress is not None:
            self._progress.set_progress(value, animate=animate)

    def progress_value(self) -> float:
        return self._progress.get_progress() if self._progress is not None else 0.0

    def set_history(self, values: list[float]):
        if self._sparkline is not None:
            self._sparkline.set_values(values)


class FeatureCard(Card):
    def __init__(self, title: str, description: str, icon_name: str = "sparkles",
                 accent: str = "accent", parent=None):
        super().__init__(parent, margins=(20, 18, 20, 18), spacing=10)
        self.setMinimumHeight(148)
        top = QHBoxLayout()
        top.addWidget(IconTile(icon_name, role=accent, size=40, icon_size=20))
        top.addStretch(1)
        self.body.addLayout(top)

        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")
        self.body.addWidget(title_label)

        desc_label = QLabel(description)
        desc_label.setObjectName("cardSubtitle")
        desc_label.setWordWrap(True)
        self.body.addWidget(desc_label)
        self.body.addStretch(1)


class ActionCard(Card):
    def __init__(self, title: str, description: str, button_text: str = "Open",
                 icon_name: str = "zap", accent: str = "accent",
                 on_click=None, parent=None):
        super().__init__(parent, interactive=True, margins=(20, 18, 20, 18), spacing=9)
        self.setMinimumHeight(172)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self._on_click = on_click

        top = QHBoxLayout()
        top.setContentsMargins(0, 0, 0, 0)
        top.addWidget(IconTile(icon_name, role=accent, size=40, icon_size=20))
        top.addStretch(1)
        top.addWidget(Icon("arrow_right", 16, role="text_muted"))
        self.body.addLayout(top)

        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")
        self.body.addWidget(title_label)

        desc_label = QLabel(description)
        desc_label.setObjectName("cardSubtitle")
        desc_label.setWordWrap(True)
        self.body.addWidget(desc_label)

        self.body.addStretch(1)

        self.button = AppButton(button_text, variant="soft")
        self.button.clicked.connect(self.trigger)
        self.body.addWidget(self.button, 0, Qt.AlignmentFlag.AlignLeft)
        self.clicked.connect(self.trigger)

    def trigger(self):
        if self._on_click is not None:
            self._on_click()
