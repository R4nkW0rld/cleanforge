"""Disk analyzer page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QHeaderView, QLabel, QStackedWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget,
)

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import Badge, Divider, EmptyState, StyledTree, format_bytes, make_section_header
from app.widgets.icons import IconTile
from app.widgets.progress import AnimatedProgress


class DiskAnalyzerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        try:
            platform = self.platform_detector.get_platform()
            self.partitions = list(platform.get_disk_partitions())
        except Exception:
            self.partitions = []
        self.partition_rows = []
        self._setup_ui()

    def _setup_ui(self):
        toolbar = Card(card_id="toolbarCard", margins=(18, 16, 18, 16), spacing=12)
        top = QHBoxLayout()
        top.setContentsMargins(0, 0, 0, 0)
        top.setSpacing(12)
        top.addWidget(IconTile("disk", role="accent", size=40, icon_size=20))
        text_col = QVBoxLayout()
        text_col.setContentsMargins(0, 0, 0, 0)
        text_col.setSpacing(2)
        title = QLabel("Storage analysis")
        title.setObjectName("cardTitle")
        text_col.addWidget(title)
        hint = QLabel("Inspect mounted partitions and review folder-level storage usage.")
        hint.setObjectName("caption")
        hint.setWordWrap(True)
        text_col.addWidget(hint)
        top.addLayout(text_col, 1)
        self.scan_btn = AppButton("Analyze disk", icon_name="disk", variant="primary")
        self.scan_btn.clicked.connect(self._analyze)
        top.addWidget(self.scan_btn, 0, Qt.AlignmentFlag.AlignVCenter)
        toolbar.body.addLayout(top)
        self.status_label = QLabel("Analysis has not been run yet.")
        self.status_label.setObjectName("caption")
        toolbar.body.addWidget(self.status_label)
        self.content.addWidget(toolbar)

        partitions_card = Card(margins=(20, 18, 20, 18), spacing=12)
        part_header = QHBoxLayout()
        part_header.setContentsMargins(0, 0, 0, 0)
        part_header.setSpacing(10)
        part_title = QLabel("Partitions")
        part_title.setObjectName("sectionTitle")
        part_header.addWidget(part_title)
        part_header.addStretch(1)
        part_header.addWidget(Badge(f"{len(self.partitions)} mounted", "accent"))
        partitions_card.body.addLayout(part_header)

        if not self.partitions:
            empty = QLabel("No mounted partitions were detected.")
            empty.setObjectName("caption")
            partitions_card.body.addWidget(empty)
        else:
            for index, part in enumerate(self.partitions):
                if index:
                    partitions_card.body.addWidget(Divider("h"))
                row_widget = QWidget()
                row = QHBoxLayout(row_widget)
                row.setContentsMargins(0, 0, 0, 0)
                row.setSpacing(12)

                mount = QLabel(part.get("mountpoint", "/"))
                mount.setObjectName("cardTitle")
                mount.setMinimumWidth(130)
                row.addWidget(mount)

                fstype = QLabel(part.get("fstype") or "disk")
                fstype.setObjectName("caption")
                fstype.setFixedWidth(60)
                row.addWidget(fstype)

                bar = AnimatedProgress(height=6)
                bar.set_progress(float(part.get("percent", 0) or 0), animate=False)
                row.addWidget(bar, 1)

                info_text = (
                    f"{format_bytes(part.get('used', 0))} / "
                    f"{format_bytes(part.get('total', 0))}  ·  "
                    f"{float(part.get('percent', 0) or 0):.0f}%"
                )
                info = QLabel(info_text)
                info.setObjectName("caption")
                info.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                row.addWidget(info)
                self.partition_rows.append((part, bar))
                partitions_card.body.addWidget(row_widget)
        self.content.addWidget(partitions_card)

        self.content.addWidget(make_section_header(
            "Folder Size Overview",
            "Largest folders found on the analyzed volumes",
        ))

        self.tree = StyledTree(["Folder", "Size", "Files", "Last Modified"], root_decorated=True)
        self.tree.setMinimumHeight(260)
        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.tree_card = Card(margins=(14, 12, 14, 12), spacing=0)
        self.tree_card.body.addWidget(self.tree)

        self.empty_state = EmptyState(
            "disk",
            "No folder analysis yet",
            "Analyze your disk to map which folders consume the most storage.",
            "Analyze disk",
            self._analyze,
        )
        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(260)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.tree_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)
        self.content.addStretch(1)

    def _analyze(self):
        self.tree.clear()
        for part in self.partitions:
            mount = part.get("mountpoint", "/")
            item = QTreeWidgetItem([
                mount,
                format_bytes(part.get("used", 0)) + " used",
                "—",
                part.get("fstype") or "—",
            ])
            self.tree.addTopLevelItem(item)
        if self.partitions:
            self.results_stack.setCurrentWidget(self.tree_card)
            self.status_label.setText(
                f"Showing {len(self.partitions)} mounted partitions. "
                "Folder-level scanning is handled by the analysis engine."
            )
        else:
            self.status_label.setText("No mounted partitions were detected.")

    def on_activate(self):
        pass
