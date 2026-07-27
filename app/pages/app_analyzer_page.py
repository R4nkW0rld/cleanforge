"""Application analyzer page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTreeWidget,
    QTreeWidgetItem, QPushButton, QLineEdit
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class AppAnalyzerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header = QHBoxLayout()
        title = QLabel("Application Analyzer")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header.addWidget(title)
        header.addStretch()
        layout.addLayout(header)

        desc = QLabel("View installed applications, sizes, and usage patterns.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        search = QLineEdit()
        search.setPlaceholderText("Search applications...")
        search.setFixedWidth(300)
        layout.addWidget(search)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Application", "Version", "Size", "Last Used", "Status"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setAnimated(True)
        layout.addWidget(self.tree, 1)

        self.status_label = QLabel("Loading applications...")
        self.status_label.setObjectName("subtitle")
        layout.addWidget(self.status_label)

    def on_activate(self):
        self._load_apps()

    def _load_apps(self):
        platform = self.platform_detector.get_platform()
        apps = platform.get_installed_apps()
        self.tree.clear()
        for app in apps[:500]:
            item = QTreeWidgetItem([
                app.get("name", "Unknown"),
                "-",
                "-",
                "-",
                "Installed",
            ])
            self.tree.addTopLevelItem(item)
        self.status_label.setText(f"Found {len(apps)} applications")
