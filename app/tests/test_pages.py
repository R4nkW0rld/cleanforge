from pathlib import Path

import pytest
from PySide6.QtCore import QEvent
from PySide6.QtWidgets import QLabel

from app.pages.base_page import BasePage
from app.pages.downloads_page import DownloadsPage
from app.pages.app_analyzer_page import AppAnalyzerPage
from app.platform.detector import PlatformDetector
from app.themes.theme_engine import ThemeEngine
from app.themes.tokens import theme_bus
from app.ui.main_window import MainWindow


PAGE_IDS = [
    "scanner", "cleaner", "disk_analyzer", "duplicates", "large_files",
    "apps", "downloads", "search", "reports", "timeline", "ai_assistant",
    "security", "settings",
]


class FakeConfig:
    def __init__(self):
        self.values = {"window_width": 1280, "window_height": 800, "theme": "dark"}
        self.save_count = 0

    def get(self, key, default=None):
        return self.values.get(key, default)

    def set(self, key, value):
        self.values[key] = value
        self.save_count += 1

    def save(self):
        self.save_count += 1


class FakeDB:
    def __init__(self):
        self.scan_history = []
        self.clean_history = []
        self.achievements = []
        self.total_recovered = 0
        self.inserted_scan = []
        self.inserted_clean = []

    def insert_scan_history(self, *args, **kwargs):
        self.inserted_scan.append(args)

    def insert_clean_history(self, *args, **kwargs):
        self.inserted_clean.append(args)

    def get_scan_history(self, limit=50):
        return list(self.scan_history)[:limit]

    def get_clean_history(self, limit=50):
        return list(self.clean_history)[:limit]

    def get_total_recovered(self):
        return self.total_recovered

    def get_achievements(self):
        return list(self.achievements)


@pytest.fixture
def window(qapp):
    theme_bus.set_theme("dark")
    engine = ThemeEngine(qapp)
    engine.apply_theme("dark")
    config = FakeConfig()
    database = FakeDB()
    win = MainWindow(
        config=config,
        database=database,
        platform_detector=PlatformDetector(),
        theme_engine=engine,
        app_dir=Path("/home/blackenemy/cleanforge/app"),
    )
    yield win
    win.close()
    win.deleteLater()
    qapp.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    qapp.processEvents()


def _has_emoji(text: str) -> bool:
    for ch in text:
        code = ord(ch)
        if code >= 0x1F000 or 0x2600 <= code <= 0x27BF:
            return True
    return False


def test_all_remaining_pages_are_rebuilt_base_pages_without_duplicate_titles(window):
    for page_id in PAGE_IDS:
        page = window.pages[page_id]
        assert isinstance(page, BasePage), page_id
        labels = page.findChildren(QLabel)
        assert not any(label.objectName() == "title" for label in labels), page_id
        for label in labels:
            assert not _has_emoji(label.text()), f"{page_id}: {label.text()!r}"


def test_scanner_finish_updates_summary_results_and_history(window):
    page = window.pages["scanner"]
    assert hasattr(page, "scan_btn")
    assert hasattr(page, "progress_bar")
    assert page.empty_state is not None
    assert page.results_stack.currentWidget() is page.empty_state
    page.progress_bar.setVisible(True)

    page._on_scan_finished({
        "temp_files": 42,
        "temp_size": 12 * 1024 * 1024,
        "categories": {"cache": 10},
    })

    assert "42" in page.status_label.text()
    assert "12.0 MB" in page.status_label.text()
    assert page.scan_btn.isEnabled()
    assert page.progress_bar.isHidden()
    assert page.files_card.value_text() == "42"
    assert page.size_card.value_text() == "12.0 MB"
    assert page.results_stack.currentWidget() is page.results_card
    assert len(window.database.inserted_scan) == 1


def test_cleaner_toggles_update_selection_count_and_action(window):
    page = window.pages["cleaner"]
    assert len(page.toggles) == 8
    assert len(page.category_toggles) == 8
    assert page.selection_badge.text().startswith("5")
    assert page.clean_btn.isEnabled()

    page.toggles[0].toggle()
    assert page.selection_badge.text().startswith("4")

    for toggle in page.toggles:
        if toggle.isChecked():
            toggle.toggle()
    assert page.selection_badge.text().startswith("0")
    assert not page.clean_btn.isEnabled()


def test_settings_theme_switch_applies_and_persists(window):
    page = window.pages["settings"]
    window.navigate("settings")
    assert page.theme_combo.count() >= 2
    light_index = page.theme_combo.findData("light")
    assert light_index >= 0

    page.theme_combo.setCurrentIndex(light_index)

    assert theme_bus.current_name == "light"
    assert window.theme_engine.current_theme == "light"
    assert window.config.get("theme") == "light"
    assert window.config.save_count >= 1

    dark_index = page.theme_combo.findData("dark")
    page.theme_combo.setCurrentIndex(dark_index)
    assert theme_bus.current_name == "dark"
    assert window.config.get("theme") == "dark"


def test_timeline_populates_from_history(window):
    window.database.clean_history = [
        {"action": "Smart Clean", "files_cleaned": 12, "space_recovered": 2 * 1024**3,
         "categories": "[]", "timestamp": "2026-12-21T10:00:00"},
        {"action": "Cache Clean", "files_cleaned": 3, "space_recovered": 1 * 1024**3,
         "categories": "[]", "timestamp": "2026-12-20T09:00:00"},
    ]
    window.database.scan_history = [
        {"scan_type": "temp_scan", "total_files": 90, "total_size": 4 * 1024**2,
         "categories": "{}", "duration": 1.2, "timestamp": "2026-12-21T08:00:00"},
    ]
    window.database.achievements = [
        {"achievement_id": "first", "name": "First Clean", "description": "",
         "badge": "", "unlocked_at": "2026-12-20T09:05:00"},
    ]
    window.database.total_recovered = 3 * 1024**3

    window.navigate("timeline")
    page = window.pages["timeline"]
    page._refresh()

    assert len(page.timeline_rows) >= 3
    assert page.timeline_empty.isHidden()
    assert "GB" in page.total_cleaned_card.value_text()
    assert page.sessions_card.value_text() == "2"
    assert page.achievements_card.value_text() == "1"
    assert page.days_active_card.value_text() == "2"


def test_remaining_pages_expose_core_controls(window):
    disk = window.pages["disk_analyzer"]
    assert disk.tree is not None
    assert disk.scan_btn is not None
    assert hasattr(disk, "partitions")

    dup = window.pages["duplicates"]
    assert dup.tree is not None
    assert dup.search_field is not None
    assert dup.ext_filter is not None
    assert dup.size_filter is not None
    assert dup.delete_btn is not None
    assert dup.status_label is not None
    assert dup.empty_state is not None

    large = window.pages["large_files"]
    assert large.tree is not None
    assert large.size_combo is not None
    assert large.type_combo is not None
    assert large.scan_btn is not None
    assert large.status_label is not None
    assert large.empty_state is not None

    apps = window.pages["apps"]
    assert apps.tree is not None
    assert apps.search_field is not None
    assert apps.status_label is not None

    downloads = window.pages["downloads"]
    assert downloads.tree is not None
    assert downloads.scan_btn is not None
    assert downloads.status_label is not None
    assert downloads.empty_state is not None

    search = window.pages["search"]
    assert search.search_input is not None
    assert search.search_btn is not None
    assert len(search.preset_buttons) == 6
    search.preset_buttons[0].click()
    assert search.search_input.text() == "*.tmp"

    reports = window.pages["reports"]
    assert len(reports.format_cards) >= 5
    assert reports.empty_state is not None
    assert reports.status_label is not None

    assistant = window.pages["ai_assistant"]
    assert len(assistant.insight_cards) == 6
    assert "Offline" in assistant.mode_badge.text()

    security = window.pages["security"]
    assert len(security.check_cards) == 6
    assert len(security.suggestion_cards) == 4

    settings = window.pages["settings"]
    assert settings.theme_combo is not None
    assert len(settings.toggles) >= 8
    assert settings.speed_slider is not None
    assert settings.exclude_paths_input is not None


def test_app_analyzer_loads_and_filters_apps(qapp):
    class StubPlatform:
        def get_installed_apps(self):
            return [{"name": "Firefox", "path": "/firefox"},
                    {"name": "LibreOffice", "path": "/libre"}]

    class StubDetector:
        os_name = "linux"

        def get_platform(self):
            return StubPlatform()

    page = AppAnalyzerPage(FakeConfig(), FakeDB(), StubDetector())
    try:
        page.on_activate()
        assert page.status_label.text() == "Found 2 applications"
        assert page.tree.topLevelItemCount() == 2
        assert page.results_stack.currentWidget() is page.tree_card

        page.search_field.setText("fire")
        assert not page.tree.topLevelItem(0).isHidden()
        assert page.tree.topLevelItem(1).isHidden()
    finally:
        page.deleteLater()
        qapp.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        qapp.processEvents()


def test_downloads_scan_populates_table_from_configured_dirs(qapp, tmp_path):
    (tmp_path / "movie.bin").write_bytes(b"x" * 2048)
    (tmp_path / "notes.txt").write_text("hello")

    class StubPlatform:
        def get_download_dirs(self):
            return [tmp_path]

    class StubDetector:
        os_name = "linux"

        def get_platform(self):
            return StubPlatform()

    page = DownloadsPage(FakeConfig(), FakeDB(), StubDetector())
    try:
        page.scan_btn.click()
        assert page.tree.topLevelItemCount() == 2
        assert "Found 2 files" in page.status_label.text()
        assert page.results_stack.currentWidget() is page.tree_card
    finally:
        page.deleteLater()
        qapp.sendPostedEvents(None, QEvent.Type.DeferredDelete)
        qapp.processEvents()
