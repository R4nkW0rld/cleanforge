"""Linux platform implementation."""
import os
from pathlib import Path
import psutil

from app.platform.base import BasePlatform


class LinuxPlatform(BasePlatform):
    SYSTEM_PATHS = {
        Path("/bin"), Path("/sbin"), Path("/usr"), Path("/lib"), Path("/lib64"),
        Path("/etc"), Path("/boot"), Path("/dev"), Path("/proc"), Path("/sys"),
        Path("/run"), Path("/snap"), Path("/var/lib"),
    }

    def get_temp_dirs(self) -> list[Path]:
        dirs = []
        for d in [Path("/tmp"), Path("/var/tmp"), Path.home() / ".cache" / "tmp"]:
            if d.exists():
                dirs.append(d)
        return dirs

    def get_cache_dirs(self) -> list[Path]:
        xdg_cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache"))
        dirs = [xdg_cache]
        for d in Path("/var/cache").iterdir() if Path("/var/cache").exists() else []:
            if d.is_dir():
                dirs.append(d)
        return dirs

    def get_trash_dirs(self) -> list[Path]:
        xdg_data = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
        trash = xdg_data / "Trash"
        return [trash] if trash.exists() else []

    def get_log_dirs(self) -> list[Path]:
        dirs = [Path("/var/log")]
        xdg_data = Path(os.environ.get("XDG_DATA_HOME", Path.home() / ".local" / "share"))
        log_dir = xdg_data / "log"
        if log_dir.exists():
            dirs.append(log_dir)
        return dirs

    def get_browser_cache_dirs(self) -> list[Path]:
        xdg_cache = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache"))
        return [
            xdg_cache / "google-chrome",
            xdg_cache / "chromium",
            xdg_cache / "mozilla" / "firefox",
        ]

    def get_download_dirs(self) -> list[Path]:
        downloads = Path.home() / "Downloads"
        return [downloads] if downloads.exists() else []

    def get_prefetch_dir(self) -> Path | None:
        return None

    def get_system_info(self) -> dict:
        import platform
        return {
            "os": "Linux",
            "distro": platform.freedesktop_os_release().get("PRETTY_NAME", "Unknown Linux"),
            "kernel": platform.release(),
            "arch": platform.machine(),
            "cpu_count": psutil.cpu_count(),
            "total_memory": psutil.virtual_memory().total,
        }

    def get_installed_apps(self) -> list[dict]:
        apps = []
        for dir_path in ["/usr/share/applications", "/usr/local/share/applications"]:
            dp = Path(dir_path)
            if not dp.exists():
                continue
            for f in dp.glob("*.desktop"):
                info = {"name": f.stem, "path": str(f), "type": "desktop_entry"}
                apps.append(info)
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
