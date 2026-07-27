"""Temporary file scanner page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea,
    QTreeWidget, QPushButton, QProgressBar
)
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class ScanWorker(QThread):
    progress = Signal(str, int)
    finished = Signal(dict)

    def __init__(self, platform_detector):
        super().__init__()
        self.platform = platform_detector.get_platform()

    def run(self):
        results = {"temp_files": 0, "temp_size": 0, "categories": {}}
        dirs_to_scan = self.platform.get_temp_dirs() + self.platform.get_cache_dirs()

        for d in dirs_to_scan:
            if not d.exists():
                continue
            try:
                for f in d.rglob("*"):
                    if f.is_file():
                        try:
                            size = f.stat().st_size
                            results["temp_files"] += 1
                            results["temp_size"] += size
                        except (OSError, PermissionError):
                            continue
            except (OSError, PermissionError):
                continue

        self.finished.emit(results)


class ScannerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._scan_worker = None
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        header = QHBoxLayout()
        title = QLabel("Temporary File Scanner")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        header.addWidget(title)
        header.addStretch()

        self.scan_btn = QPushButton("Start Scan")
        self.scan_btn.setObjectName("primaryBtn")
        self.scan_btn.setMinimumSize(140, 42)
        self.scan_btn.clicked.connect(self._start_scan)
        header.addWidget(self.scan_btn)
        layout.addLayout(header)

        desc = QLabel("Scan your system for temporary files, caches, and junk data.")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximum(0)
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar { border: none; border-radius: 6px; height: 8px; background: #1E2233; }
            QProgressBar::chunk { border-radius: 6px; background: qlineargradient(x1:0,y1:0,x2:1,y2:0,
                stop:0 #7C4DFF, stop:1 #448AFF); }
        """)
        layout.addWidget(self.progress_bar)

        self.status_label = QLabel("Ready to scan")
        self.status_label.setObjectName("subtitle")
        layout.addWidget(self.status_label)

        self.results_frame = QFrame()
        self.results_frame.setObjectName("glassCard")
        self.results_frame.setVisible(False)
        results_layout = QVBoxLayout(self.results_frame)

        results_header = QLabel("Scan Results")
        results_header.setObjectName("sectionTitle")
        results_header.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        results_layout.addWidget(results_header)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["File", "Size", "Modified", "Type"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setAnimated(True)
        results_layout.addWidget(self.tree)

        layout.addWidget(self.results_frame)
        layout.addStretch()

    def _start_scan(self):
        self.scan_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.status_label.setText("Scanning...")

        self._scan_worker = ScanWorker(self.platform_detector)
        self._scan_worker.finished.connect(self._on_scan_finished)
        self._scan_worker.start()

    def _on_scan_finished(self, results: dict):
        self.scan_btn.setEnabled(True)
        self.progress_bar.setVisible(False)

        total = results.get("temp_size", 0)
        count = results.get("temp_files", 0)

        def _b2h(n):
            for u in ["B", "KB", "MB", "GB", "TB"]:
                if abs(n) < 1024:
                    return f"{n:.1f} {u}"
                n /= 1024
            return f"{n:.1f} PB"

        self.status_label.setText(f"Found {count} files ({_b2h(total)})")
        self.results_frame.setVisible(True)

        self.database.insert_scan_history(
            "temp_scan", count, total, results.get("categories", {}), 0
        )

    def on_activate(self):
        pass
