"""Security dashboard page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class SecurityPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("Security Dashboard")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        desc = QLabel("Overview of your system security status.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        checks = [
            ("Firewall", "Active", True, "\U0001F6E1"),
            ("Disk Encryption", "Checking...", False, "\U0001F512"),
            ("OS Updates", "Up to date", True, "\U0001F4E5"),
            ("Admin Privileges", "Standard user", True, "\U0001F464"),
            ("Antivirus", "Not detected", False, "\U0001F9E0"),
            ("Secure Boot", "Checking...", False, "\U0001F510"),
        ]

        grid = QHBoxLayout()
        grid.setSpacing(16)

        col1 = QVBoxLayout()
        col1.setSpacing(12)
        col2 = QVBoxLayout()
        col2.setSpacing(12)

        for i, (name, status, ok, icon) in enumerate(checks):
            card = QFrame()
            card.setObjectName("card")
            card.setFixedHeight(80)
            row = QHBoxLayout(card)
            row.setContentsMargins(16, 0, 16, 0)

            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 20))
            icon_label.setFixedSize(40, 40)
            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon_label.setStyleSheet(f"""
                background: {"rgba(0,230,118,0.1)" if ok else "rgba(255,215,64,0.1)"};
                border-radius: 10px;
            """)
            row.addWidget(icon_label)

            text_col = QVBoxLayout()
            n = QLabel(name)
            n.setObjectName("sectionTitle")
            n.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
            text_col.addWidget(n)
            s = QLabel(status)
            s.setObjectName("subtitle")
            text_col.addWidget(s)
            row.addLayout(text_col, 1)

            status_indicator = QLabel("OK" if ok else "!")
            status_indicator.setFixedSize(32, 32)
            status_indicator.setAlignment(Qt.AlignmentFlag.AlignCenter)
            status_indicator.setStyleSheet(f"""
                background: {"#00E676" if ok else "#FFD740"};
                color: {"#000" if ok else "#000"};
                border-radius: 16px;
                font-weight: bold;
                font-size: 12px;
            """)
            row.addWidget(status_indicator)

            if i % 2 == 0:
                col1.addWidget(card)
            else:
                col2.addWidget(card)

        grid.addLayout(col1)
        grid.addLayout(col2)
        layout.addLayout(grid)

        suggestions_label = QLabel("Security Suggestions")
        suggestions_label.setObjectName("sectionTitle")
        suggestions_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(suggestions_label)

        suggestions = [
            "Keep your operating system updated for the latest security patches.",
            "Use a standard user account for daily tasks instead of admin.",
            "Enable disk encryption to protect data at rest.",
            "Consider installing antivirus software if not already present.",
        ]
        for s in suggestions:
            card = QFrame()
            card.setObjectName("card")
            card.setFixedHeight(52)
            row = QHBoxLayout(card)
            row.setContentsMargins(16, 0, 16, 0)
            bullet = QLabel("\u2022")
            bullet.setObjectName("accentText")
            row.addWidget(bullet)
            label = QLabel(s)
            label.setObjectName("subtitle")
            row.addWidget(label, 1)
            layout.addWidget(card)

        layout.addStretch()

    def on_activate(self):
        pass
