"""CleanForge AI - Modern Desktop System Optimizer"""
import sys
import os
import argparse
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont, QFontDatabase

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

from app import __version__
from app.core.config import Config
from app.core.logger import setup_logger
from app.core.database import Database
from app.platform.detector import PlatformDetector
from app.themes.theme_engine import ThemeEngine
from app.ui.main_window import MainWindow


class StartupWorker(QThread):
    finished = Signal()

    def __init__(self, config, database):
        super().__init__()
        self.config = config
        self.database = database

    def run(self):
        self.database.initialize()
        self.finished.emit()


def setup_high_dpi():
    os.environ.setdefault("QT_ENABLE_HIGHDPI_SCALING", "1")
    os.environ.setdefault("QT_SCALE_FACTOR_ROUNDING_POLICY", "PassThrough")


def parse_args():
    parser = argparse.ArgumentParser(
        prog="cleanforge",
        description="CleanForge AI - Modern Desktop System Optimizer",
    )
    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser.parse_args()


PREFERRED_FONTS = [
    "Inter", "SF Pro Display", "Segoe UI", "Adwaita Sans", "Lato", "DejaVu Sans",
]


def resolve_theme(app: QApplication, name: str) -> str:
    """Resolve a stored theme preference to a concrete theme."""
    if name in ("dark", "light"):
        return name
    if name == "system":
        try:
            scheme = str(app.styleHints().colorScheme())
            if scheme.endswith("Light"):
                return "light"
            if scheme.endswith("Dark"):
                return "dark"
        except Exception:
            pass
    return "dark"


def pick_font_family() -> str:
    """Choose the best available font from the design stack."""
    if QApplication.instance() is None:
        return "DejaVu Sans"
    try:
        available = set(QFontDatabase.families())
        for family in PREFERRED_FONTS:
            if family in available:
                return family
    except Exception:
        pass
    return QFont().defaultFamily()


def main():
    parse_args()
    setup_high_dpi()
    app = QApplication(sys.argv)
    app.setApplicationName("CleanForge AI")
    app.setOrganizationName("CleanForge")
    app.setApplicationVersion(__version__)

    config = Config(APP_DIR)
    config.load()
    logger = setup_logger(config)
    database = Database(config)
    platform_detector = PlatformDetector()
    theme_engine = ThemeEngine(app)

    saved_theme = config.get("theme", "dark")
    theme_engine.apply_theme(resolve_theme(app, saved_theme))

    font = QFont(pick_font_family(), 10)
    font.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
    app.setFont(font)

    window = MainWindow(
        config=config,
        database=database,
        platform_detector=platform_detector,
        theme_engine=theme_engine,
        app_dir=APP_DIR,
    )

    startup = StartupWorker(config, database)
    startup.finished.connect(window.on_startup_complete)
    startup.start()

    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
