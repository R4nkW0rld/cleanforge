"""System timeline page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class TimelinePage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("System Timeline")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        desc = QLabel("Track your cleaning history, recovered storage, and achievements over time.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        stats_row = QHBoxLayout()
        stats_row.setSpacing(16)

        for label_text, value_text in [
            ("Total Cleaned", "0 GB"),
            ("Sessions", "0"),
            ("Achievements", "0"),
            ("Days Active", "0"),
        ]:
            card = QFrame()
            card.setObjectName("card")
            card.setMinimumHeight(100)
            card_layout = QVBoxLayout(card)
            card_layout.setSpacing(4)
            val = QLabel(value_text)
            val.setObjectName("metricValue")
            val.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
            card_layout.addWidget(val)
            lbl = QLabel(label_text)
            lbl.setObjectName("metricLabel")
            card_layout.addWidget(lbl)
            stats_row.addWidget(card)

        stats_row.addStretch()
        layout.addLayout(stats_row)

        timeline_label = QLabel("Activity Timeline")
        timeline_label.setObjectName("sectionTitle")
        timeline_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(timeline_label)

        empty = QFrame()
        empty.setObjectName("card")
        empty.setMinimumHeight(150)
        empty_layout = QVBoxLayout(empty)
        empty_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_text = QLabel("No activity recorded yet. Start scanning to build your timeline!")
        empty_text.setObjectName("subtitle")
        empty_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_layout.addWidget(empty_text)
        layout.addWidget(empty)

        layout.addStretch()

    def on_activate(self):
        pass
