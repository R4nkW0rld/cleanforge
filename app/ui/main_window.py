"""Main application window with grouped navigation, top bar telemetry and pages."""
import os

import psutil
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QMainWindow, QStackedWidget, QStatusBar,
    QVBoxLayout, QWidget,
)

from app import __version__
from app.widgets.animated_background import AmbientBackground
from app.widgets.buttons import AppButton
from app.widgets.common import StatusDot
from app.widgets.sidebar import NavItem, SidebarNav


NAVIGATION_ITEMS = [
    NavItem("dashboard", "Dashboard", "dashboard", "Overview"),
    NavItem("scanner", "Temp Scanner", "scanner", "Clean & Optimize"),
    NavItem("cleaner", "Smart Cleaner", "cleaner", "Clean & Optimize"),
    NavItem("disk_analyzer", "Disk Analyzer", "disk", "Clean & Optimize"),
    NavItem("duplicates", "Duplicates", "duplicates", "Clean & Optimize"),
    NavItem("large_files", "Large Files", "files", "Clean & Optimize"),
    NavItem("monitor", "System Monitor", "monitor", "System"),
    NavItem("apps", "App Analyzer", "apps", "System"),
    NavItem("downloads", "Downloads", "downloads", "System"),
    NavItem("search", "Search", "search", "Insights"),
    NavItem("reports", "Reports", "reports", "Insights"),
    NavItem("timeline", "Timeline", "timeline", "Insights"),
    NavItem("ai_assistant", "AI Assistant", "ai", "Insights"),
    NavItem("security", "Security", "security", "Insights"),
    NavItem("settings", "Settings", "settings", "Settings"),
]

PAGE_META = {
    "dashboard": ("Dashboard", "System health, storage and quick actions at a glance"),
    "scanner": ("Temp Scanner", "Find temporary files, caches and leftover junk"),
    "cleaner": ("Smart Cleaner", "Review cleanup categories with safe defaults"),
    "disk_analyzer": ("Disk Analyzer", "Visualize storage usage across partitions and folders"),
    "duplicates": ("Duplicate Finder", "Locate duplicate files by content hash before removing"),
    "large_files": ("Large Files", "Find the biggest space consumers on your system"),
    "monitor": ("System Monitor", "Live CPU, memory, disk and network activity"),
    "apps": ("App Analyzer", "Inspect installed applications on this machine"),
    "downloads": ("Downloads", "Analyze files in your Downloads folder"),
    "search": ("Search", "Find temporary and leftover file types by pattern"),
    "reports": ("Reports", "Generate reports from scans, cleanups and system health"),
    "timeline": ("Timeline", "Track cleaning history, recovered storage and milestones"),
    "ai_assistant": ("AI Assistant", "Offline, rule-based system insights and suggestions"),
    "security": ("Security", "Check your system security posture at a glance"),
    "settings": ("Settings", "Appearance, scan and performance preferences"),
}


class MainWindow(QMainWindow):
    def __init__(self, config, database, platform_detector, theme_engine, app_dir):
        super().__init__()
        self.config = config
        self.database = database
        self.platform_detector = platform_detector
        self.theme_engine = theme_engine
        self.app_dir = app_dir

        self.setWindowTitle("CleanForge AI")
        self.setMinimumSize(1100, 720)
        self.resize(
            self.config.get("window_width", 1280),
            self.config.get("window_height", 800),
        )

        self._setup_ui()
        self._setup_shortcuts()
        self._setup_status_bar()
        self._start_system_timer()

    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.sidebar = SidebarNav(NAVIGATION_ITEMS)
        main_layout.addWidget(self.sidebar)

        self.content_area = AmbientBackground()
        content_layout = QVBoxLayout(self.content_area)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.top_bar = self._create_top_bar()
        content_layout.addWidget(self.top_bar)

        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack, 1)
        main_layout.addWidget(self.content_area, 1)

        self._create_pages()
        self.sidebar.page_changed.connect(self._on_page_changed)
        self.navigate("dashboard")

    def _create_top_bar(self) -> QFrame:
        bar = QFrame()
        bar.setObjectName("topBar")
        bar.setFixedHeight(72)
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(28, 0, 28, 0)
        layout.setSpacing(12)

        title_col = QVBoxLayout()
        title_col.setContentsMargins(0, 0, 0, 0)
        title_col.setSpacing(1)
        self.page_title = QLabel("Dashboard")
        self.page_title.setObjectName("pageTitle")
        title_col.addWidget(self.page_title)
        self.page_subtitle = QLabel("")
        self.page_subtitle.setObjectName("pageSubtitle")
        title_col.addWidget(self.page_subtitle)
        layout.addLayout(title_col)
        layout.addStretch(1)

        chips_row = QHBoxLayout()
        chips_row.setContentsMargins(0, 0, 0, 0)
        chips_row.setSpacing(8)
        self.cpu_chip, self.cpu_chip_value = self._make_stat_chip("CPU", "accent")
        self.ram_chip, self.ram_chip_value = self._make_stat_chip("RAM", "accent2")
        self.disk_chip, self.disk_chip_value = self._make_stat_chip("DISK", "cyan")
        chips_row.addWidget(self.cpu_chip)
        chips_row.addWidget(self.ram_chip)
        chips_row.addWidget(self.disk_chip)
        layout.addLayout(chips_row)

        layout.addSpacing(4)
        self.palette_btn = AppButton("Quick jump", icon_name="search", variant="secondary")
        self.palette_btn.setToolTip("Open command palette (Ctrl+K)")
        self.palette_btn.clicked.connect(self._show_command_palette)
        layout.addWidget(self.palette_btn)
        return bar

    def _make_stat_chip(self, title: str, dot_role: str):
        chip = QFrame()
        chip.setObjectName("topStatChip")
        chip.setFixedHeight(34)
        row = QHBoxLayout(chip)
        row.setContentsMargins(10, 0, 11, 0)
        row.setSpacing(7)
        row.addWidget(StatusDot(dot_role, 6))
        label = QLabel(title)
        label.setObjectName("topStatLabel")
        row.addWidget(label)
        value = QLabel("—")
        value.setObjectName("topStatValue")
        row.addWidget(value)
        return chip, value

    def _create_pages(self):
        from app.pages.ai_assistant_page import AIAssistantPage
        from app.pages.app_analyzer_page import AppAnalyzerPage
        from app.pages.cleaner_page import CleanerPage
        from app.pages.dashboard import DashboardPage
        from app.pages.disk_analyzer_page import DiskAnalyzerPage
        from app.pages.downloads_page import DownloadsPage
        from app.pages.duplicate_finder_page import DuplicateFinderPage
        from app.pages.large_files_page import LargeFilesPage
        from app.pages.monitor_page import MonitorPage
        from app.pages.reports_page import ReportsPage
        from app.pages.scanner_page import ScannerPage
        from app.pages.search_page import SearchPage
        from app.pages.security_page import SecurityPage
        from app.pages.settings_page import SettingsPage
        from app.pages.timeline_page import TimelinePage

        page_map = {
            "dashboard": DashboardPage,
            "scanner": ScannerPage,
            "cleaner": CleanerPage,
            "disk_analyzer": DiskAnalyzerPage,
            "duplicates": DuplicateFinderPage,
            "large_files": LargeFilesPage,
            "monitor": MonitorPage,
            "apps": AppAnalyzerPage,
            "downloads": DownloadsPage,
            "search": SearchPage,
            "reports": ReportsPage,
            "timeline": TimelinePage,
            "ai_assistant": AIAssistantPage,
            "security": SecurityPage,
            "settings": SettingsPage,
        }

        self.pages = {}
        for page_id, page_class in page_map.items():
            page = page_class(
                config=self.config,
                database=self.database,
                platform_detector=self.platform_detector,
                parent=self,
            )
            self.stack.addWidget(page)
            self.pages[page_id] = page

    def navigate(self, page_id: str):
        if page_id in self.pages:
            self.sidebar.set_active_page(page_id)

    def _on_page_changed(self, page_id: str):
        title, subtitle = PAGE_META.get(page_id, (page_id.title(), ""))
        self.page_title.setText(title)
        self.page_subtitle.setText(subtitle)

        page = self.pages.get(page_id)
        if page is not None:
            index = self.stack.indexOf(page)
            if index >= 0:
                self.stack.setCurrentIndex(index)
            if hasattr(page, "on_activate"):
                page.on_activate()

    def _setup_shortcuts(self):
        for sequence in ("Ctrl+K", "Ctrl+Shift+P"):
            shortcut = QShortcut(QKeySequence(sequence), self)
            shortcut.activated.connect(self._show_command_palette)

    def _show_command_palette(self):
        from app.dialogs.command_palette import CommandPalette
        dialog = CommandPalette(self.pages, self.navigate, self)
        dialog.exec()

    def _setup_status_bar(self):
        status = QStatusBar()
        status.setObjectName("statusBar")
        status.setSizeGripEnabled(False)
        self.setStatusBar(status)

        left = QWidget()
        row = QHBoxLayout(left)
        row.setContentsMargins(12, 0, 0, 0)
        row.setSpacing(7)
        row.addWidget(StatusDot("success", 6))
        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("statusLabel")
        row.addWidget(self.status_label)
        status.addWidget(left, 1)

        version = QLabel(f"CleanForge AI  ·  v{__version__}")
        version.setObjectName("statusLabel")
        status.addPermanentWidget(version)

    def _start_system_timer(self):
        psutil.cpu_percent(interval=None)
        self._system_timer = QTimer(self)
        self._system_timer.timeout.connect(self._update_system_info)
        self._system_timer.start(3000)
        self._update_system_info()

    def _update_system_info(self):
        try:
            cpu = psutil.cpu_percent(interval=None)
            mem = psutil.virtual_memory()
            root = "C:\\" if self.platform_detector.os_name == "windows" else "/"
            disk = psutil.disk_usage(root)
            self.cpu_chip_value.setText(f"{cpu:.0f}%")
            self.ram_chip_value.setText(f"{mem.percent:.0f}%")
            self.disk_chip_value.setText(f"{disk.percent:.0f}%")
        except Exception:
            self.cpu_chip_value.setText("—")
            self.ram_chip_value.setText("—")
            self.disk_chip_value.setText("—")

    def on_startup_complete(self):
        self.status_label.setText("CleanForge ready")

    def resizeEvent(self, event):
        super().resizeEvent(event)
        width, height = event.size().width(), event.size().height()
        if hasattr(self.config, "app_config"):
            self.config.app_config.window_width = width
            self.config.app_config.window_height = height
        else:
            self.config.set("window_width", width)
            self.config.set("window_height", height)

    def closeEvent(self, event):
        if hasattr(self.config, "save"):
            self.config.save()
        event.accept()
