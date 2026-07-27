"""Report generator page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QPushButton, QComboBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class ReportsPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("Report Generator")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        desc = QLabel("Generate detailed reports of scans, cleanups, and system health.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        formats_layout = QHBoxLayout()
        formats_layout.setSpacing(16)

        for fmt_name, fmt_icon in [("PDF", "\U0001F4C4"), ("HTML", "\U0001F310"),
                                     ("CSV", "\U0001F4CA"), ("JSON", "{ }"),
                                     ("TXT", "\U0001F4DD")]:
            card = QFrame()
            card.setObjectName("card")
            card.setFixedSize(140, 120)
            card.setCursor(Qt.CursorShape.PointingHandCursor)
            card_layout = QVBoxLayout(card)
            card_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

            icon = QLabel(fmt_icon)
            icon.setFont(QFont("Segoe UI Emoji", 24))
            icon.setAlignment(Qt.AlignmentFlag.AlignCenter)
            card_layout.addWidget(icon)

            name = QLabel(fmt_name)
            name.setObjectName("sectionTitle")
            name.setAlignment(Qt.AlignmentFlag.AlignCenter)
            card_layout.addWidget(name)

            formats_layout.addWidget(card)

        formats_layout.addStretch()
        layout.addLayout(formats_layout)

        history_label = QLabel("Recent Reports")
        history_label.setObjectName("sectionTitle")
        history_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(history_label)

        empty = QFrame()
        empty.setObjectName("card")
        empty.setMinimumHeight(120)
        empty_layout = QVBoxLayout(empty)
        empty_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_text = QLabel("No reports generated yet. Create your first report above!")
        empty_text.setObjectName("subtitle")
        empty_text.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_layout.addWidget(empty_text)
        layout.addWidget(empty)

        layout.addStretch()

    def on_activate(self):
        pass
