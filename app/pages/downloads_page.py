"""Downloads analyzer page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTreeWidget,
    QTreeWidgetItem, QPushButton
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from pathlib import Path

from app.pages.dashboard import BasePage


class DownloadsPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header = QHBoxLayout()
        title = QLabel("Downloads Analyzer")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header.addWidget(title)
        header.addStretch()
        scan_btn = QPushButton("Scan Downloads")
        scan_btn.setObjectName("primaryBtn")
        scan_btn.setMinimumSize(160, 42)
        scan_btn.clicked.connect(self._scan_downloads)
        header.addWidget(scan_btn)
        layout.addLayout(header)

        desc = QLabel("Analyze your Downloads folder for old, large, or duplicate files.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["File", "Size", "Type", "Modified", "Category"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setAnimated(True)
        layout.addWidget(self.tree, 1)

        self.status_label = QLabel("Click scan to analyze your Downloads folder")
        self.status_label.setObjectName("subtitle")
        layout.addWidget(self.status_label)

    def _scan_downloads(self):
        self.tree.clear()
        platform = self.platform_detector.get_platform()
        total = 0
        count = 0

        def _b2h(n):
            for u in ["B", "KB", "MB", "GB"]:
                if abs(n) < 1024:
                    return f"{n:.1f} {u}"
                n /= 1024
            return f"{n:.1f} TB"

        for dl_dir in platform.get_download_dirs():
            if not dl_dir.exists():
                continue
            for f in dl_dir.rglob("*"):
                if f.is_file():
                    try:
                        size = f.stat().st_size
                        total += size
                        count += 1
                        item = QTreeWidgetItem([
                            f.name, _b2h(size), f.suffix, "", ""
                        ])
                        self.tree.addTopLevelItem(item)
                    except (OSError, PermissionError):
                        continue

        self.status_label.setText(f"Found {count} files ({_b2h(total)})")

    def on_activate(self):
        pass
