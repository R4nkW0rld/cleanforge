"""Main application window with navigation and page management."""
import psutil
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QStackedWidget,
    QLabel, QFrame, QSplitter, QStatusBar
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont, QKeySequence, QAction, QShortcut

from app.widgets.sidebar import SidebarNav, NavItem


NAVIGATION_ITEMS = [
    NavItem("dashboard", "Dashboard", "\U0001F3E0"),
    NavItem("scanner", "Temp Scanner", "\U0001F50D"),
    NavItem("cleaner", "Smart Cleaner", "\u2728"),
    NavItem("disk_analyzer", "Disk Analyzer", "\U0001F4CA"),
    NavItem("duplicates", "Duplicates", "\U0001F501"),
    NavItem("large_files", "Large Files", "\U0001F4C2"),
    NavItem("monitor", "System Monitor", "\U0001F4BB"),
    NavItem("apps", "App Analyzer", "\U0001F4E6"),
    NavItem("downloads", "Downloads", "\U0001F4E5"),
    NavItem("search", "Search", "\U0001F50E"),
    NavItem("reports", "Reports", "\U0001F4C4"),
    NavItem("timeline", "Timeline", "\u23F3"),
    NavItem("ai_assistant", "AI Assistant", "\U0001F916"),
    NavItem("security", "Security", "\U0001F512"),
    NavItem("settings", "Settings", "\u2699\uFE0F"),
]


class MainWindow(QMainWindow):
    def __init__(self, config, database, platform_detector, theme_engine, app_dir):
        super().__init__()
        self.config = config
        self.database = database
        self.platform_detector = platform_detector
        self.theme_engine = theme_engine
        self.app_dir = app_dir

        self.setWindowTitle("CleanForge AI")
        self.setMinimumSize(1100, 700)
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
        self.sidebar.page_changed.connect(self._on_page_changed)
        main_layout.addWidget(self.sidebar)

        content_area = QWidget()
        content_layout = QVBoxLayout(content_area)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.top_bar = self._create_top_bar()
        content_layout.addWidget(self.top_bar)

        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack)

        main_layout.addWidget(content_area)

        self._create_pages()
        self.sidebar.set_active_page("dashboard")

    def _create_top_bar(self):
        bar = QFrame()
        bar.setObjectName("topBar")
        bar.setFixedHeight(60)
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(24, 0, 24, 0)

        self.page_title = QLabel("Dashboard")
        self.page_title.setObjectName("title")
        self.page_title.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        layout.addWidget(self.page_title)

        layout.addStretch()

        self.system_info_label = QLabel()
        self.system_info_label.setObjectName("subtitle")
        layout.addWidget(self.system_info_label)

        return bar

    def _create_pages(self):
        from app.pages.dashboard import DashboardPage
        from app.pages.scanner_page import ScannerPage
        from app.pages.cleaner_page import CleanerPage
        from app.pages.disk_analyzer_page import DiskAnalyzerPage
        from app.pages.duplicate_finder_page import DuplicateFinderPage
        from app.pages.large_files_page import LargeFilesPage
        from app.pages.monitor_page import MonitorPage
        from app.pages.app_analyzer_page import AppAnalyzerPage
        from app.pages.downloads_page import DownloadsPage
        from app.pages.search_page import SearchPage
        from app.pages.reports_page import ReportsPage
        from app.pages.timeline_page import TimelinePage
        from app.pages.ai_assistant_page import AIAssistantPage
        from app.pages.security_page import SecurityPage
        from app.pages.settings_page import SettingsPage

        self.pages = {}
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

        for page_id, page_class in page_map.items():
            page = page_class(
                config=self.config,
                database=self.database,
                platform_detector=self.platform_detector,
                parent=self,
            )
            self.stack.addWidget(page)
            self.pages[page_id] = page

    def _on_page_changed(self, page_id: str):
        page_titles = {
            "dashboard": "Dashboard",
            "scanner": "Temporary File Scanner",
            "cleaner": "Smart Cleaner",
            "disk_analyzer": "Disk Analyzer",
            "duplicates": "Duplicate File Finder",
            "large_files": "Large File Finder",
            "monitor": "System Monitor",
            "apps": "Application Analyzer",
            "downloads": "Downloads Analyzer",
            "search": "Search",
            "reports": "Report Generator",
            "timeline": "System Timeline",
            "ai_assistant": "AI Assistant",
            "security": "Security Dashboard",
            "settings": "Settings",
        }
        self.page_title.setText(page_titles.get(page_id, page_id))

        if page_id in self.pages:
            index = self.stack.indexOf(self.pages[page_id])
            if index >= 0:
                self.stack.setCurrentIndex(index)

        page = self.pages.get(page_id)
        if page and hasattr(page, 'on_activate'):
            page.on_activate()

    def _setup_shortcuts(self):
        ctrl_shift_p = QShortcut(QKeySequence("Ctrl+Shift+P"), self)
        ctrl_shift_p.activated.connect(self._show_command_palette)

    def _show_command_palette(self):
        from app.dialogs.command_palette import CommandPalette
        dialog = CommandPalette(self.pages, self._on_page_changed, self)
        dialog.exec()

    def _setup_status_bar(self):
        status = QStatusBar()
        self.setStatusBar(status)
        self.status_label = QLabel("Ready")
        status.addWidget(self.status_label)

    def _start_system_timer(self):
        self._system_timer = QTimer(self)
        self._system_timer.timeout.connect(self._update_system_info)
        self._system_timer.start(3000)
        self._update_system_info()

    def _update_system_info(self):
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage("/")
        self.system_info_label.setText(
            f"CPU {cpu:.0f}%  |  RAM {mem.percent:.0f}%  |  Disk {disk.percent:.0f}%"
        )

    def on_startup_complete(self):
        self.status_label.setText("CleanForge AI ready")

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.config.set("window_width", event.size().width())
        self.config.set("window_height", event.size().height())

    def closeEvent(self, event):
        self.config.save()
        event.accept()
