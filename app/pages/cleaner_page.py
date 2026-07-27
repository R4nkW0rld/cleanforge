"""Smart cleaner page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QCheckBox,
    QPushButton, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


CLEAN_CATEGORIES = [
    ("Browser Cache", "Clear cached data from browsers", "\U0001F310", True),
    ("Application Cache", "Remove application temporary data", "\U0001F4E6", True),
    ("System Logs", "Delete old system log files", "\U0001F4CB", True),
    ("Crash Dumps", "Remove crash dump files", "\U0001F4A5", True),
    ("Temporary Files", "Clean temp folders", "\U0001F5C4", True),
    ("Thumbnail Cache", "Clear cached thumbnails", "\U0001F5BC", False),
    ("Recycle Bin", "Empty the recycle bin / trash", "\U0001F5D1", False),
    ("Downloads", "Review and clean old downloads", "\U0001F4E5", False),
]


class CleanerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("Smart Cleaner")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        desc = QLabel("Select categories to clean. Files are moved to trash by default for safety.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        container = QWidget()
        container.setStyleSheet("background: transparent;")
        cat_layout = QVBoxLayout(container)
        cat_layout.setSpacing(10)

        self._checkboxes = []
        for name, desc_text, icon, default in CLEAN_CATEGORIES:
            card = QFrame()
            card.setObjectName("card")
            card.setFixedHeight(72)
            row = QHBoxLayout(card)
            row.setContentsMargins(16, 0, 16, 0)

            icon_label = QLabel(icon)
            icon_label.setFont(QFont("Segoe UI Emoji", 18))
            icon_label.setFixedSize(40, 40)
            icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            icon_label.setStyleSheet(
                "background: rgba(124,77,255,0.1); border-radius: 10px;"
            )
            row.addWidget(icon_label)

            text_col = QVBoxLayout()
            name_label = QLabel(name)
            name_label.setObjectName("sectionTitle")
            name_label.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
            text_col.addWidget(name_label)
            desc_label = QLabel(desc_text)
            desc_label.setObjectName("subtitle")
            text_col.addWidget(desc_label)
            row.addLayout(text_col, 1)

            cb = QCheckBox()
            cb.setChecked(default)
            row.addWidget(cb)
            self._checkboxes.append((name, cb))

            cat_layout.addWidget(card)

        cat_layout.addStretch()
        scroll.setWidget(container)
        layout.addWidget(scroll)

        btn_row = QHBoxLayout()
        btn_row.addStretch()
        clean_btn = QPushButton("Clean Selected")
        clean_btn.setObjectName("primaryBtn")
        clean_btn.setMinimumSize(180, 44)
        btn_row.addWidget(clean_btn)
        layout.addLayout(btn_row)

    def on_activate(self):
        pass
