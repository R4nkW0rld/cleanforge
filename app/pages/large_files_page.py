"""Large file finder page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTreeWidget,
    QPushButton, QComboBox
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class LargeFilesPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header = QHBoxLayout()
        title = QLabel("Large File Finder")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header.addWidget(title)
        header.addStretch()
        scan_btn = QPushButton("Find Large Files")
        scan_btn.setObjectName("primaryBtn")
        scan_btn.setMinimumSize(160, 42)
        header.addWidget(scan_btn)
        layout.addLayout(header)

        desc = QLabel("Locate files consuming the most storage space on your system.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        filters = QHBoxLayout()
        filters.setSpacing(12)

        size_combo = QComboBox()
        size_combo.addItems(["Greater than 100MB", "Greater than 500MB", "Greater than 1GB", "Greater than 5GB", "Custom..."])
        size_combo.setFixedWidth(200)
        filters.addWidget(size_combo)

        type_combo = QComboBox()
        type_combo.addItems(["All Files", "Videos", "Images", "Archives", "Documents"])
        type_combo.setFixedWidth(150)
        filters.addWidget(type_combo)

        filters.addStretch()
        layout.addLayout(filters)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["File", "Size", "Location", "Modified", "Type"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setAnimated(True)
        layout.addWidget(self.tree, 1)

        self.status_label = QLabel("No results yet")
        self.status_label.setObjectName("subtitle")
        layout.addWidget(self.status_label)

    def on_activate(self):
        pass
