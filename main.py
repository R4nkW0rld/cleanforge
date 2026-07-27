"""CleanForge AI - Modern Desktop System Optimizer"""
import sys
import os
import argparse
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QFont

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


def main():
    parse_args()
    setup_high_dpi()
    app = QApplication(sys.argv)
    app.setApplicationName("CleanForge AI")
    app.setOrganizationName("CleanForge")
    app.setApplicationVersion(__version__)

    config = Config(APP_DIR)
    logger = setup_logger(config)
    database = Database(config)
    platform_detector = PlatformDetector()
    theme_engine = ThemeEngine(app)

    theme_engine.apply_theme("dark")

    font = QFont("Segoe UI", 10)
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
