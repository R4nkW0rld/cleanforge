"""macOS platform implementation."""
from pathlib import Path
import psutil

from app.platform.base import BasePlatform


class MacOSPlatform(BasePlatform):
    SYSTEM_PATHS = {
        Path("/System"), Path("/Library"), Path("/usr"),
        Path("/bin"), Path("/sbin"), Path("/cores"),
    }

    def __init__(self):
        self.home = Path.home()
        self.library = self.home / "Library"

    def get_temp_dirs(self) -> list[Path]:
        return [Path("/private/tmp"), self.library / "Caches"]

    def get_cache_dirs(self) -> list[Path]:
        return [self.library / "Caches"]

    def get_trash_dirs(self) -> list[Path]:
        return [self.home / ".Trash"]

    def get_log_dirs(self) -> list[Path]:
        return [self.library / "Logs", Path("/var/log")]

    def get_browser_cache_dirs(self) -> list[Path]:
        return [
            self.library / "Caches" / "Google" / "Chrome",
            self.library / "Caches" / "Firefox",
            self.library / "Caches" / "com.apple.Safari",
        ]

    def get_download_dirs(self) -> list[Path]:
        downloads = self.home / "Downloads"
        return [downloads] if downloads.exists() else []

    def get_prefetch_dir(self) -> Path | None:
        return None

    def get_system_info(self) -> dict:
        import platform
        return {
            "os": "macOS",
            "version": platform.mac_ver()[0],
            "arch": platform.machine(),
            "cpu_count": psutil.cpu_count(),
            "total_memory": psutil.virtual_memory().total,
        }

    def get_installed_apps(self) -> list[dict]:
        apps = []
        for d in [Path("/Applications"), self.home / "Applications"]:
            if d.exists():
                for app in d.iterdir():
                    if app.suffix == ".app":
                        apps.append({"name": app.stem, "path": str(app), "type": "app_bundle"})
        return apps

    def is_system_file(self, path: Path) -> bool:
        try:
            resolved = path.resolve()
            return any(resolved.is_relative_to(sp) for sp in self.SYSTEM_PATHS)
        except (OSError, ValueError):
            return True

    def move_to_trash(self, path: Path) -> bool:
        try:
            from send2trash import send2trash
            send2trash(str(path))
            return True
        except Exception:
            return False

    def get_disk_partitions(self) -> list[dict]:
        parts = []
        for p in psutil.disk_partitions(all=False):
            try:
                usage = psutil.disk_usage(p.mountpoint)
                parts.append({
                    "device": p.device,
                    "mountpoint": p.mountpoint,
                    "fstype": p.fstype,
                    "total": usage.total,
                    "used": usage.used,
                    "free": usage.free,
                    "percent": usage.percent,
                })
            except (PermissionError, OSError):
                continue
        return parts
