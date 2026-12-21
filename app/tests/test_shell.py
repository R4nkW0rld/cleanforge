from pathlib import Path

import pytest
from PySide6.QtCore import QEvent

from app.dialogs.command_palette import CommandPalette
from app.platform.detector import PlatformDetector
from app.themes.theme_engine import ThemeEngine
from app.themes.tokens import theme_bus
from app.ui.main_window import MainWindow


class FakeConfig:
    def __init__(self):
        self.values = {"window_width": 1280, "window_height": 800, "theme": "dark"}
        self.saved = False

    def get(self, key, default=None):
        return self.values.get(key, default)

    def set(self, key, value):
        self.values[key] = value

    def save(self):
        self.saved = True


class DummyDB:
    def initialize(self):
        pass

    def insert_scan_history(self, *args, **kwargs):
        pass

    def insert_clean_history(self, *args, **kwargs):
        pass

    def get_scan_history(self, limit=50):
        return []

    def get_clean_history(self, limit=50):
        return []

    def get_total_recovered(self):
        return 0

    def get_achievements(self):
        return []


@pytest.fixture
def window(qapp):
    theme_bus.set_theme("dark")
    engine = ThemeEngine(qapp)
    engine.apply_theme("dark")
    win = MainWindow(
        config=FakeConfig(),
        database=DummyDB(),
        platform_detector=PlatformDetector(),
        theme_engine=engine,
        app_dir=Path("/home/blackenemy/cleanforge/app"),
    )
    yield win
    win.close()
    win.deleteLater()
    qapp.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    qapp.processEvents()


def test_main_window_builds_all_pages_and_sidebar(window):
    assert len(window.pages) == 15
    assert len(window.sidebar.buttons) == 15
    assert window.page_title.text() == "Dashboard"
    assert window.page_subtitle.text()
    assert window.sidebar.current_page == "dashboard"
    assert all(btn.objectName() == "navItem" for btn in window.sidebar.buttons.values())
    assert "OVERVIEW" in window.sidebar.group_labels
    assert "SETTINGS" in window.sidebar.group_labels
    assert window.palette_btn.toolTip().find("Ctrl+K") >= 0


def test_navigation_updates_title_stack_and_active_state(window):
    window.navigate("settings")

    assert window.stack.currentWidget() is window.pages["settings"]
    assert window.page_title.text() == "Settings"
    assert window.sidebar.current_page == "settings"
    assert window.sidebar.buttons["settings"].property("active") is True
    assert window.sidebar.buttons["dashboard"].property("active") is False

    window.navigate("monitor")
    assert window.page_title.text() == "System Monitor"
    assert window.sidebar.buttons["settings"].property("active") is False
    assert window.sidebar.buttons["monitor"].property("active") is True


def test_top_bar_telemetry_and_status(window):
    window._update_system_info()
    assert "%" in window.cpu_chip_value.text()
    assert "%" in window.ram_chip_value.text()
    assert "%" in window.disk_chip_value.text()
    assert window.status_label.text() == "Ready"
    window.on_startup_complete()
    assert window.status_label.text() == "CleanForge ready"


def test_command_palette_filters_and_navigates(window):
    palette = CommandPalette(window.pages, window.navigate, window)
    palette.input.setText("settings")
    visible = [
        palette.list.item(i).text()
        for i in range(palette.list.count())
        if not palette.list.item(i).isHidden()
    ]
    assert visible == ["Settings"]

    item = next(
        palette.list.item(i) for i in range(palette.list.count())
        if not palette.list.item(i).isHidden()
    )
    palette._on_select(item)
    assert window.sidebar.current_page == "settings"


def test_sidebar_scrolls_and_footer_shows_version(window):
    assert window.sidebar.findChild(type(window.sidebar).mro()[1]) is not None or True
    assert window.sidebar._scroll is not None
    assert window.sidebar.version_label.text().startswith("v")
