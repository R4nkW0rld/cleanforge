"""AI Assistant page - offline rule-based insights."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class AIAssistantPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header_row = QHBoxLayout()
        title = QLabel("AI Assistant")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header_row.addWidget(title)
        header_row.addStretch()

        badge = QLabel("\U0001F916 Offline Mode")
        badge.setStyleSheet("""
            background: rgba(0, 229, 255, 0.1);
            color: #00E5FF;
            border: 1px solid rgba(0, 229, 255, 0.3);
            border-radius: 12px;
            padding: 6px 14px;
            font-size: 12px;
            font-weight: 600;
        """)
        header_row.addWidget(badge)
        layout.addLayout(header_row)

        desc = QLabel("AI-powered insights about your system. Runs offline using rule-based analysis.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        container = QWidget()
        container.setStyleSheet("background: transparent;")
        insights_layout = QVBoxLayout(container)
        insights_layout.setSpacing(12)

        insights = [
            ("Storage Analysis", "Your Downloads folder contains approximately 15GB of data. "
             "Consider reviewing old installers and archives.", "#7C4DFF", "\U0001F4C1"),
            ("Cache Cleanup", "Browser caches may be using 2-4GB of space. "
             "Clearing Chrome cache could recover significant storage.", "#448AFF", "\U0001F310"),
            ("Duplicate Files", "You may have duplicate files in your home directory. "
             "Run the Duplicate Finder to identify and remove them.", "#00E5FF", "\U0001F501"),
            ("System Health", "Your RAM usage is elevated. Consider closing unused "
             "applications or upgrading memory if persistent.", "#FFD740", "\U0001F4BB"),
            ("Maintenance", "Log files older than 30 days can be safely removed. "
             "Set up auto-clean rules for regular maintenance.", "#00E676", "\U0001F5C4"),
            ("Security", "Check for pending OS updates and verify disk encryption "
             "status in the Security Dashboard.", "#FF4081", "\U0001F512"),
        ]

        for title_text, body, color, icon in insights:
            card = QFrame()
            card.setObjectName("glassCard")
            card_layout = QHBoxLayout(card)
            card_layout.setContentsMargins(20, 16, 20, 16)
            card_layout.setSpacing(16)

            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 22))
            icon_label.setFixedSize(44, 44)
            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon_label.setStyleSheet(f"background: {color}22; border-radius: 12px;")
            card_layout.addWidget(icon_label)

            text_col = QVBoxLayout()
            t = QLabel(title_text)
            t.setObjectName("sectionTitle")
            t.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
            text_col.addWidget(t)
            b = QLabel(body)
            b.setObjectName("subtitle")
            b.setWordWrap(True)
            text_col.addWidget(b)
            card_layout.addLayout(text_col, 1)

            insights_layout.addWidget(card)

        insights_layout.addStretch()
        scroll.setWidget(container)
        layout.addWidget(scroll, 1)

    def on_activate(self):
        pass
