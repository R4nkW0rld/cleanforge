"""Modern card widgets for dashboard and features."""
from PySide6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QWidget, QGraphicsDropShadowEffect
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class CardBase(QFrame):
    def __init__(self, parent=None, card_id: str = "card"):
        super().__init__(parent)
        self.setObjectName(card_id)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._hover_scale = 1.0

    def enterEvent(self, event):
        self._animate_border(True)

    def leaveEvent(self, event):
        self._animate_border(False)

    def _animate_border(self, hover: bool):
        pass


class MetricCard(CardBase):
    def __init__(self, title: str, value: str, subtitle: str = "",
                 icon_text: str = "", accent_color: str = "#7C4DFF", parent=None):
        super().__init__(parent, "card")
        self.setMinimumSize(200, 140)
        self.setMaximumHeight(180)

        layout = QVBoxLayout(self)
        layout.setSpacing(8)
        layout.setContentsMargins(20, 18, 20, 18)

        top_row = QHBoxLayout()
        if icon_text:
            icon_label = QLabel(icon_text)
            icon_label.setObjectName("accentText")
            icon_label.setFont(QFont("Segoe UI Emoji", 20))
            icon_label.setFixedSize(40, 40)
            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            top_row.addWidget(icon_label)

        top_row.addStretch()

        self._title_label = QLabel(title)
        self._title_label.setObjectName("metricLabel")
        top_row.addWidget(self._title_label)
        layout.addLayout(top_row)

        self._value_label = QLabel(value)
        self._value_label.setObjectName("metricValue")
        self._value_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        layout.addWidget(self._value_label)

        if subtitle:
            self._subtitle_label = QLabel(subtitle)
            self._subtitle_label.setObjectName("subtitle")
            layout.addWidget(self._subtitle_label)

        self._accent_color = accent_color

    def set_value(self, value: str):
        self._value_label.setText(value)

    def set_subtitle(self, text: str):
        if hasattr(self, '_subtitle_label'):
            self._subtitle_label.setText(text)


class FeatureCard(CardBase):
    def __init__(self, title: str, description: str, icon_text: str = "",
                 accent_color: str = "#7C4DFF", parent=None):
        super().__init__(parent, "card")
        self.setMinimumSize(280, 160)
        self.setMaximumHeight(200)

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 20, 24, 20)

        header = QHBoxLayout()
        if icon_text:
            icon = QLabel(icon_text)
            icon.setFont(QFont("Segoe UI Emoji", 24))
            icon.setFixedSize(48, 48)
            icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon.setStyleSheet(f"""
                background: rgba(124, 77, 255, 0.1);
                border-radius: 12px;
                color: {accent_color};
            """)
            header.addWidget(icon)
        header.addStretch()
        layout.addLayout(header)

        self._title = QLabel(title)
        self._title.setObjectName("sectionTitle")
        self._title.setFont(QFont("Segoe UI", 15, QFont.Weight.DemiBold))
        layout.addWidget(self._title)

        self._desc = QLabel(description)
        self._desc.setObjectName("subtitle")
        self._desc.setWordWrap(True)
        layout.addWidget(self._desc)

        layout.addStretch()
        self._accent_color = accent_color


class ActionCard(CardBase):
    def __init__(self, title: str, description: str, button_text: str = "Go",
                 icon_text: str = "", accent_color: str = "#7C4DFF",
                 on_click=None, parent=None):
        super().__init__(parent, "card")
        self.setMinimumSize(250, 150)

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(24, 20, 24, 20)

        header_row = QHBoxLayout()
        if icon_text:
            icon = QLabel(icon_text)
            icon.setFont(QFont("Segoe UI Emoji", 20))
            icon.setFixedSize(44, 44)
            icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon.setStyleSheet(f"""
                background: qlineargradient(x1:0,y1:0,x2:1,y2:1,
                    stop:0 {accent_color}33, stop:1 {accent_color}11);
                border-radius: 12px;
            """)
            header_row.addWidget(icon)
        header_row.addStretch()
        layout.addLayout(header_row)

        title = QLabel(title)
        title.setObjectName("sectionTitle")
        title.setFont(QFont("Segoe UI", 15, QFont.Weight.DemiBold))
        layout.addWidget(title)

        desc = QLabel(description)
        desc.setObjectName("subtitle")
        desc.setWordWrap(True)
        layout.addWidget(desc)

        from app.widgets.buttons import PillButton
        btn = PillButton(button_text, accent_color=accent_color)
        if on_click:
            btn.clicked.connect(on_click)
        layout.addWidget(btn)

        layout.addStretch()
