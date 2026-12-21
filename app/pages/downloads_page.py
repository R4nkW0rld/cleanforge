"""Downloads analyzer page."""
from datetime import datetime

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QHeaderView, QLabel, QStackedWidget, QTreeWidgetItem, QVBoxLayout,
)

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import EmptyState, StyledTree, format_bytes
from app.widgets.icons import IconTile


class DownloadsPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._setup_ui()

    def _setup_ui(self):
        toolbar = Card(card_id="toolbarCard", margins=(18, 16, 18, 16), spacing=10)
        top = QHBoxLayout()
        top.setContentsMargins(0, 0, 0, 0)
        top.setSpacing(12)
        top.addWidget(IconTile("download", role="accent", size=40, icon_size=20))
        text_col = QVBoxLayout()
        text_col.setContentsMargins(0, 0, 0, 0)
        text_col.setSpacing(2)
        title = QLabel("Downloads folder")
        title.setObjectName("cardTitle")
        text_col.addWidget(title)
        hint = QLabel("Analyze your Downloads folder for old, large or duplicate files.")
        hint.setObjectName("caption")
        hint.setWordWrap(True)
        text_col.addWidget(hint)
        top.addLayout(text_col, 1)
        self.scan_btn = AppButton("Scan downloads", icon_name="download", variant="primary")
        self.scan_btn.clicked.connect(self._scan_downloads)
        top.addWidget(self.scan_btn, 0, Qt.AlignmentFlag.AlignVCenter)
        toolbar.body.addLayout(top)

        self.status_label = QLabel("Click scan to analyze your Downloads folder")
        self.status_label.setObjectName("caption")
        toolbar.body.addWidget(self.status_label)
        self.content.addWidget(toolbar)

        self.tree = StyledTree(["File", "Size", "Type", "Modified", "Category"])
        self.tree.setMinimumHeight(340)
        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3, 4):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.tree_card = Card(margins=(14, 12, 14, 12), spacing=0)
        self.tree_card.body.addWidget(self.tree)

        self.empty_state = EmptyState(
            "downloads",
            "No downloads analyzed yet",
            "Scan your Downloads folder to review file types, sizes and dates.",
            "Scan downloads",
            self._scan_downloads,
        )
        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(340)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.tree_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)
        self.content.addStretch(1)

    def _scan_downloads(self):
        self.tree.clear()
        try:
            platform = self.platform_detector.get_platform()
            dirs = list(platform.get_download_dirs() or [])
        except Exception:
            dirs = []
        total = 0
        count = 0
        displayed = 0
        for dl_dir in dirs:
            try:
                if not dl_dir.exists():
                    continue
            except OSError:
                continue
            try:
                entries = list(dl_dir.rglob("*"))
            except (OSError, PermissionError):
                continue
            for f in entries:
                if not f.is_file():
                    continue
                try:
                    stat = f.stat()
                except (OSError, PermissionError):
                    continue
                size = stat.st_size
                total += size
                count += 1
                if displayed < 500:
                    modified = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d")
                    item = QTreeWidgetItem([
                        f.name,
                        format_bytes(size),
                        f.suffix or "—",
                        modified,
                        "File",
                    ])
                    self.tree.addTopLevelItem(item)
                    displayed += 1

        self.status_label.setText(f"Found {count} files ({format_bytes(total)})")
        if count:
            self.results_stack.setCurrentWidget(self.tree_card)
        else:
            self.results_stack.setCurrentWidget(self.empty_state)

    def on_activate(self):
        pass
