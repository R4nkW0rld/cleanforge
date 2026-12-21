"""Temporary file scanner page."""
from PySide6.QtCore import QThread, Qt, Signal
from PySide6.QtWidgets import (
    QGridLayout, QHBoxLayout, QLabel, QProgressBar, QStackedWidget,
    QTreeWidgetItem, QVBoxLayout,
)

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card, MetricCard
from app.widgets.common import EmptyState, StyledTree, format_bytes
from app.widgets.icons import IconTile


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
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._scan_worker = None
        self._setup_ui()

    def _setup_ui(self):
        metrics = QGridLayout()
        metrics.setContentsMargins(0, 0, 0, 0)
        metrics.setHorizontalSpacing(16)
        metrics.setVerticalSpacing(16)

        self.files_card = MetricCard(
            "Files found", "0", "No scan yet", icon_name="files", accent="accent")
        self.size_card = MetricCard(
            "Recoverable", "0 B", "Estimated temp size", icon_name="storage",
            accent="accent2")
        self.last_scan_card = MetricCard(
            "Last scan", "Not run", "Ready when you are", icon_name="timeline",
            accent="cyan")
        for col, card in enumerate((self.files_card, self.size_card, self.last_scan_card)):
            metrics.addWidget(card, 0, col)
            metrics.setColumnStretch(col, 1)
        self.content.addLayout(metrics)

        toolbar = Card(card_id="toolbarCard", margins=(18, 16, 18, 16), spacing=12)
        top = QHBoxLayout()
        top.setContentsMargins(0, 0, 0, 0)
        top.setSpacing(12)
        top.addWidget(IconTile("scanner", role="accent", size=40, icon_size=20))
        text_col = QVBoxLayout()
        text_col.setContentsMargins(0, 0, 0, 0)
        text_col.setSpacing(2)
        title = QLabel("Scan for temporary files")
        title.setObjectName("cardTitle")
        text_col.addWidget(title)
        hint = QLabel("Find leftover caches, temp folders and junk that may be safe to review.")
        hint.setObjectName("caption")
        hint.setWordWrap(True)
        text_col.addWidget(hint)
        top.addLayout(text_col, 1)
        self.scan_btn = AppButton("Start scan", icon_name="scanner", variant="primary")
        self.scan_btn.clicked.connect(self._start_scan)
        top.addWidget(self.scan_btn, 0, Qt.AlignmentFlag.AlignVCenter)
        toolbar.body.addLayout(top)

        self.status_label = QLabel("Ready to scan")
        self.status_label.setObjectName("caption")
        toolbar.body.addWidget(self.status_label)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 0)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(6)
        self.progress_bar.setVisible(False)
        toolbar.body.addWidget(self.progress_bar)
        self.content.addWidget(toolbar)

        self.empty_state = EmptyState(
            "scanner",
            "No scan results yet",
            "Run a scan to review temporary files and caches found on this system.",
            "Start scan",
            self._start_scan,
        )
        self.results_card = Card(margins=(14, 12, 14, 12), spacing=10)
        self.results_card.setMinimumHeight(260)
        results_header = QHBoxLayout()
        results_header.setContentsMargins(0, 0, 0, 0)
        results_title = QLabel("Scan results")
        results_title.setObjectName("sectionTitle")
        results_header.addWidget(results_title)
        results_header.addStretch(1)
        self.results_caption = QLabel("Grouped by category")
        self.results_caption.setObjectName("caption")
        results_header.addWidget(self.results_caption)
        self.results_card.body.addLayout(results_header)

        self.tree = StyledTree(["File", "Size", "Modified", "Type"])
        self.tree.setMinimumHeight(210)
        self.results_card.body.addWidget(self.tree)
        self.results_frame = self.results_card

        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(260)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.results_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)
        self.content.addStretch(1)

    def _start_scan(self):
        if self._scan_worker is not None and self._scan_worker.isRunning():
            return
        self.scan_btn.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.status_label.setText("Scanning temporary files and caches...")
        self.last_scan_card.set_value("Scanning")
        self.last_scan_card.set_subtitle("Collecting file information")

        self._scan_worker = ScanWorker(self.platform_detector)
        self._scan_worker.finished.connect(self._on_scan_finished)
        self._scan_worker.start()

    def _on_scan_finished(self, results: dict):
        self.scan_btn.setEnabled(True)
        self.progress_bar.setVisible(False)

        count = int(results.get("temp_files", 0) or 0)
        total = int(results.get("temp_size", 0) or 0)
        size_text = format_bytes(total)
        categories = results.get("categories") or {}

        self.status_label.setText(f"Found {count} files ({size_text})")
        self.files_card.set_value(str(count))
        self.files_card.set_subtitle("Temporary files found")
        self.size_card.set_value(size_text)
        self.size_card.set_subtitle("Estimated recoverable space")
        self.last_scan_card.set_value("Complete")
        self.last_scan_card.set_subtitle("Scan finished")

        self.tree.clear()
        for category, value in categories.items():
            size = value.get("size", 0) if isinstance(value, dict) else value
            item = QTreeWidgetItem([
                str(category).replace("_", " ").title(),
                format_bytes(size),
                "—",
                "Category",
            ])
            self.tree.addTopLevelItem(item)
        self.results_caption.setText(
            f"{len(categories)} categories" if categories else "Scan summary recorded"
        )
        self.results_stack.setCurrentWidget(self.results_card)

        try:
            self.database.insert_scan_history(
                "temp_scan", count, total, categories, 0
            )
        except Exception:
            pass

    def on_activate(self):
        pass
