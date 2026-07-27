"""Disk analyzer page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QTreeWidget,
    QPushButton, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class DiskAnalyzerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header = QHBoxLayout()
        title = QLabel("Disk Analyzer")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header.addWidget(title)
        header.addStretch()
        scan_btn = QPushButton("Analyze Disk")
        scan_btn.setObjectName("primaryBtn")
        scan_btn.setMinimumSize(140, 42)
        header.addWidget(scan_btn)
        layout.addLayout(header)

        desc = QLabel("Visualize your disk usage and find the largest folders.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        partitions_frame = QFrame()
        partitions_frame.setObjectName("glassCard")
        part_layout = QVBoxLayout(partitions_frame)
        part_title = QLabel("Partitions")
        part_title.setObjectName("sectionTitle")
        part_title.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        part_layout.addWidget(part_title)

        platform = self.platform_detector.get_platform()
        for part in platform.get_disk_partitions():
            part_row = QHBoxLayout()
            mount = QLabel(part["mountpoint"])
            mount.setFixedWidth(120)
            mount.setObjectName("sectionTitle")
            part_row.addWidget(mount)

            from app.widgets.progress import AnimatedProgress
            bar = AnimatedProgress(height=6)
            bar.set_progress(part["percent"], animate=False)
            part_row.addWidget(bar, 1)

            used_gb = part["used"] / (1024**3)
            total_gb = part["total"] / (1024**3)
            info = QLabel(f"{used_gb:.1f} GB / {total_gb:.1f} GB ({part['percent']:.0f}%)")
            info.setObjectName("subtitle")
            info.setFixedWidth(220)
            info.setAlignment(Qt.AlignmentFlag.AlignRight)
            part_row.addWidget(info)
            part_layout.addLayout(part_row)

        layout.addWidget(partitions_frame)

        tree_frame = QFrame()
        tree_frame.setObjectName("glassCard")
        tree_layout = QVBoxLayout(tree_frame)
        tree_title = QLabel("Folder Size Overview")
        tree_title.setObjectName("sectionTitle")
        tree_title.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        tree_layout.addWidget(tree_title)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Folder", "Size", "Files", "Last Modified"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(True)
        self.tree.setAnimated(True)
        tree_layout.addWidget(self.tree)

        layout.addWidget(tree_frame, 1)

    def on_activate(self):
        pass
