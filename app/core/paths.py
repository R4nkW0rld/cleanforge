"""Platform-aware path management."""
import os
import sys
import tempfile
from pathlib import Path
from dataclasses import dataclass


@dataclass
class PlatformPaths:
    temp_dirs: list[Path]
    cache_dirs: list[Path]
    trash_dirs: list[Path]
    log_dirs: list[Path]
    browser_cache_dirs: list[Path]
    thumbnail_cache_dirs: list[Path]
    prefetch_dir: Path | None
    download_dirs: list[Path]


def get_platform_paths() -> PlatformPaths:
    home = Path.home()
    if sys.platform == "win32":
        return _windows_paths(home)
    elif sys.platform == "darwin":
        return _macos_paths(home)
    else:
        return _linux_paths(home)


def _windows_paths(home: Path) -> PlatformPaths:
    temp = Path(tempfile.gettempdir())
    appdata = Path(os.environ.get("LOCALAPPDATA", home / "AppData" / "Local"))
    roamdata = Path(os.environ.get("APPDATA", home / "AppData" / "Roaming"))
    win_dir = Path(os.environ.get("WINDIR", r"C:\Windows"))

    chrome_cache = appdata / "Google" / "Chrome" / "User Data" / "Default" / "Cache"
    firefox_cache = roamdata / "Mozilla" / "Firefox" / "Profiles"
    edge_cache = appdata / "Microsoft" / "Edge" / "User Data" / "Default" / "Cache"

    return PlatformPaths(
        temp_dirs=[temp, win_dir / "Temp"],
        cache_dirs=[appdata / "Temp", appdata / "cache"],
        trash_dirs=[Path("C:$Recycle.Bin")],
        log_dirs=[win_dir / "Logs", appdata / "Logs", appdata / "Diagnostics"],
        browser_cache_dirs=[chrome_cache, firefox_cache, edge_cache],
        thumbnail_cache_dirs=[appdata / "Microsoft" / "Windows" / "Explorer"],
        prefetch_dir=win_dir / "Prefetch",
        download_dirs=[home / "Downloads"],
    )


def _macos_paths(home: Path) -> PlatformPaths:
    lib = home / "Library"
    temp = Path("/private/tmp") if Path("/private/tmp").exists() else Path(tempfile.gettempdir())

    chrome_cache = lib / "Caches" / "Google" / "Chrome"
    firefox_cache = lib / "Caches" / "Firefox"
    safari_cache = lib / "Caches" / "com.apple.Safari"

    return PlatformPaths(
        temp_dirs=[temp, lib / "Caches"],
        cache_dirs=[lib / "Caches"],
        trash_dirs=[home / ".Trash"],
        log_dirs=[lib / "Logs", Path("/var/log")],
        browser_cache_dirs=[chrome_cache, firefox_cache, safari_cache],
        thumbnail_cache_dirs=[lib / "Caches" / "com.apple.quicklook"],
        prefetch_dir=None,
        download_dirs=[home / "Downloads"],
    )


def _linux_paths(home: Path) -> PlatformPaths:
    xdg_cache = Path(os.environ.get("XDG_CACHE_HOME", home / ".cache"))
    xdg_data = Path(os.environ.get("XDG_DATA_HOME", home / ".local" / "share"))
    temp = Path(tempfile.gettempdir())

    chrome_cache = xdg_cache / "google-chrome"
    firefox_cache = xdg_cache / "mozilla" / "firefox"

    trash_dirs = [xdg_data / "Trash"]
    for mount in Path("/media").glob("*"):
        trash_dirs.append(mount / ".Trash-1000")
    for mount in Path("/mnt").glob("*"):
        trash_dirs.append(mount / ".Trash-1000")

    return PlatformPaths(
        temp_dirs=[temp, Path("/var/tmp"), Path("/tmp")],
        cache_dirs=[xdg_cache, Path("/var/cache")],
        trash_dirs=trash_dirs,
        log_dirs=[Path("/var/log"), xdg_data / "log"],
        browser_cache_dirs=[chrome_cache, firefox_cache],
        thumbnail_cache_dirs=[xdg_cache / "thumbnails"],
        prefetch_dir=None,
        download_dirs=[home / "Downloads"],
    )
