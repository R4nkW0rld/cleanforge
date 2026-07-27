"""Search page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox,
    QTreeWidget, QTreeWidgetItem, QPushButton
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class SearchPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("Search")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        desc = QLabel("Search for specific file types: .tmp, .cache, .log, .bak, .old, .dmp")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        search_row = QHBoxLayout()
        search_row.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Enter pattern (e.g. *.tmp, *.cache)...")
        self.search_input.setFixedWidth(400)
        search_row.addWidget(self.search_input)

        search_btn = QPushButton("Search")
        search_btn.setObjectName("primaryBtn")
        search_btn.setMinimumSize(120, 40)
        search_row.addWidget(search_btn)
        search_row.addStretch()
        layout.addLayout(search_row)

        presets = QHBoxLayout()
        presets.setSpacing(8)
        for preset in ["*.tmp", "*.cache", "*.log", "*.bak", "*.old", "*.dmp"]:
            btn = QPushButton(preset)
            btn.setFixedHeight(32)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked, p=preset: self.search_input.setText(p))
            presets.addWidget(btn)
        presets.addStretch()
        layout.addLayout(presets)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["File", "Size", "Location", "Modified"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        layout.addWidget(self.tree, 1)

        self.status_label = QLabel("Enter a search pattern to begin")
        self.status_label.setObjectName("subtitle")
        layout.addWidget(self.status_label)

    def on_activate(self):
        pass
