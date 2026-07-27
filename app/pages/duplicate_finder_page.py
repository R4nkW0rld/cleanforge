"""Duplicate file finder page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTreeWidget,
    QPushButton, QLineEdit, QComboBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class DuplicateFinderPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header = QHBoxLayout()
        title = QLabel("Duplicate File Finder")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header.addWidget(title)
        header.addStretch()
        scan_btn = QPushButton("Find Duplicates")
        scan_btn.setObjectName("primaryBtn")
        scan_btn.setMinimumSize(160, 42)
        header.addWidget(scan_btn)
        layout.addLayout(header)

        desc = QLabel("Find duplicate files using SHA256 hashing. Preview before deleting.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        filters = QHBoxLayout()
        filters.setSpacing(12)

        search = QLineEdit()
        search.setPlaceholderText("Filter by name...")
        search.setFixedWidth(250)
        filters.addWidget(search)

        ext_filter = QComboBox()
        ext_filter.addItems(["All Types", "Images", "Videos", "Documents", "Archives", "Other"])
        ext_filter.setFixedWidth(150)
        filters.addWidget(ext_filter)

        size_filter = QComboBox()
        size_filter.addItems(["Any Size", "> 1MB", "> 10MB", "> 100MB", "> 1GB"])
        size_filter.setFixedWidth(150)
        filters.addWidget(size_filter)

        filters.addStretch()
        layout.addLayout(filters)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["File", "Size", "Location", "Hash", "Keep"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setAnimated(True)
        layout.addWidget(self.tree, 1)

        status_row = QHBoxLayout()
        self.status_label = QLabel("No duplicates found yet")
        self.status_label.setObjectName("subtitle")
        status_row.addWidget(self.status_label)
        status_row.addStretch()

        delete_btn = QPushButton("Delete Selected Duplicates")
        delete_btn.setObjectName("dangerBtn")
        delete_btn.setMinimumSize(200, 40)
        status_row.addWidget(delete_btn)
        layout.addLayout(status_row)

    def on_activate(self):
        pass
