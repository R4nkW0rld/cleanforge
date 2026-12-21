from pathlib import Path

import pytest
from PySide6.QtCore import QEvent

from app.dialogs.command_palette import CommandPalette  # noqa: F401
from app.pages.base_page import BasePage
from app.platform.detector import PlatformDetector
from app.themes.theme_engine import ThemeEngine
from app.themes.tokens import theme_bus
from app.ui.main_window import MainWindow


class FakeConfig:
    def __init__(self):
        self.values = {"window_width": 1280, "window_height": 800, "theme": "dark"}

    def get(self, key, default=None):
        return self.values.get(key, default)

    def set(self, key, value):
        self.values[key] = value

    def save(self):
        pass


class DummyDB:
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


def test_dashboard_is_rebuilt_on_base_page(window):
    page = window.pages["dashboard"]
    assert isinstance(page, BasePage)
    assert page.health_ring is not None
    assert len(page.metric_cards) == 4
    assert len(page.recommendation_cards) == 4
    for card in page.metric_cards:
        assert card.value_text()
    assert "recoverable" in page.recoverable_label.text().lower()
    assert page.cpu_card._sparkline is not None


def test_dashboard_metrics_update_and_collect_history(window):
    page = window.pages["dashboard"]
    page._update_metrics()
    page._update_metrics()
    for card in page.metric_cards:
        assert card.value_text()
    assert len(page.cpu_card._sparkline._values) >= 2
    assert 0 < int(page.health_ring._target_value) <= 100


def test_dashboard_quick_actions_navigate(window):
    page = window.pages["dashboard"]
    page.scan_card.trigger()
    assert window.sidebar.current_page == "scanner"
    window.navigate("dashboard")
    page.clean_card.trigger()
    assert window.sidebar.current_page == "cleaner"
    window.navigate("dashboard")
    page.monitor_card.trigger()
    assert window.sidebar.current_page == "monitor"


def test_monitor_is_rebuilt_and_updates(window):
    page = window.pages["monitor"]
    assert isinstance(page, BasePage)
    assert len(page.metric_cards) == 6
    page._update()
    assert page.cpu_card.value_text().endswith("%")
    assert page.ram_card.value_text().endswith("%")
    assert page.proc_card.value_text().isdigit()
    assert page.proc_tree.columnCount() == 5
    assert page.proc_tree.topLevelItemCount() >= 0
    assert page.cpu_card.progress_value() >= 0
