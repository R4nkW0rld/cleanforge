"""Windows platform implementation."""
import os
import tempfile
from pathlib import Path
import psutil

from app.platform.base import BasePlatform


class WindowsPlatform(BasePlatform):
    SYSTEM_PATHS = {
        Path(r"C:\Windows"), Path(r"C:\Program Files"),
        Path(r"C:\Program Files (x86)"), Path(r"C:\ProgramData"),
        Path(r"C:\Recovery"), Path(r"$Recycle.Bin"),
    }

    def __init__(self):
        self.local_appdata = Path(os.environ.get("LOCALAPPDATA", Path.home() / "AppData" / "Local"))
        self.roaming_appdata = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
        self.windir = Path(os.environ.get("WINDIR", r"C:\Windows"))

    def get_temp_dirs(self) -> list[Path]:
        return [Path(tempfile.gettempdir()), self.windir / "Temp"]

    def get_cache_dirs(self) -> list[Path]:
        return [self.local_appdata / "Temp", self.local_appdata / "cache"]

    def get_trash_dirs(self) -> list[Path]:
        return []

    def get_log_dirs(self) -> list[Path]:
        return [self.windir / "Logs", self.local_appdata / "Diagnostics"]

    def get_browser_cache_dirs(self) -> list[Path]:
        return [
            self.local_appdata / "Google" / "Chrome" / "User Data" / "Default" / "Cache",
            self.roaming_appdata / "Mozilla" / "Firefox",
            self.local_appdata / "Microsoft" / "Edge" / "User Data" / "Default" / "Cache",
        ]

    def get_download_dirs(self) -> list[Path]:
        downloads = Path.home() / "Downloads"
        return [downloads] if downloads.exists() else []

    def get_prefetch_dir(self) -> Path | None:
        d = self.windir / "Prefetch"
        return d if d.exists() else None

    def get_system_info(self) -> dict:
        import platform
        return {
            "os": "Windows",
            "version": platform.version(),
            "release": platform.release(),
            "arch": platform.machine(),
            "cpu_count": psutil.cpu_count(),
            "total_memory": psutil.virtual_memory().total,
        }

    def get_installed_apps(self) -> list[dict]:
        apps = []
        import winreg
        for hive_name, hive in [("HKLM", winreg.HKEY_LOCAL_MACHINE), ("HKCU", winreg.HKEY_CURRENT_USER)]:
            for subkey in [r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall",
                           r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"]:
                try:
                    key = winreg.OpenKey(hive, subkey)
                    i = 0
                    while True:
                        try:
                            subkey_name = winreg.EnumKey(key, i)
                            app_key = winreg.OpenKey(key, subkey_name)
                            try:
                                name = winreg.QueryValueEx(app_key, "DisplayName")[0]
                                apps.append({"name": name, "type": "registry"})
                            except FileNotFoundError:
                                pass
                            i += 1
                        except OSError:
                            break
                except OSError:
                    continue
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
