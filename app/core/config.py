"""Application configuration management."""
import json
import os
import sys
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Optional


@dataclass
class AppConfig:
    theme: str = "dark"
    language: str = "en"
    animations_enabled: bool = True
    animation_speed: float = 1.0
    auto_clean_enabled: bool = False
    auto_clean_interval_days: int = 7
    notifications_enabled: bool = True
    scan_on_startup: bool = False
    performance_mode: str = "balanced"
    window_width: int = 1280
    window_height: int = 800
    window_x: Optional[int] = None
    window_y: Optional[int] = None
    sidebar_collapsed: bool = False
    log_level: str = "INFO"
    safe_mode: bool = True
    exclude_paths: list[str] = field(default_factory=list)


class Config:
    def __init__(self, app_dir: Path):
        self.app_dir = app_dir
        self.data_dir = self._get_data_dir()
        self.config_dir = self.data_dir / "config"
        self.logs_dir = self.data_dir / "logs"
        self.cache_dir = self.data_dir / "cache"
        self.db_path = self.data_dir / "cleanforge.db"
        self.config_file = self.config_dir / "settings.json"
        self.app_config = AppConfig()
        self._ensure_dirs()

    def _get_data_dir(self) -> Path:
        if os.name == "nt":
            base = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
        elif sys.platform == "darwin":
            base = Path.home() / "Library" / "Application Support"
        else:
            base = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
        return base / "CleanForgeAI"

    def _ensure_dirs(self):
        for d in [self.data_dir, self.config_dir, self.logs_dir, self.cache_dir]:
            d.mkdir(parents=True, exist_ok=True)

    def load(self) -> AppConfig:
        if self.config_file.exists():
            try:
                data = json.loads(self.config_file.read_text())
                for key, value in data.items():
                    if hasattr(self.app_config, key):
                        setattr(self.app_config, key, value)
            except (json.JSONDecodeError, OSError):
                pass
        return self.app_config

    def save(self):
        self.config_file.write_text(json.dumps(asdict(self.app_config), indent=2))

    def get(self, key: str, default=None):
        return getattr(self.app_config, key, default)

    def set(self, key: str, value):
        if hasattr(self.app_config, key):
            setattr(self.app_config, key, value)
            self.save()
