"""Application constants."""
from enum import Enum, auto
from pathlib import Path


APP_NAME = "CleanForge AI"
APP_VERSION = "1.0.0"
APP_AUTHOR = "CleanForge"


class ScanCategory(Enum):
    TEMP_FILES = auto()
    BROWSER_CACHE = auto()
    APPLICATION_CACHE = auto()
    LOGS = auto()
    CRASH_DUMPS = auto()
    THUMBNAIL_CACHE = auto()
    TRASH = auto()
    DOWNLOADS = auto()
    PREFETCH = auto()
    OLD_FILES = auto()


class CleanAction(Enum):
    SAFE_DELETE = "safe_delete"
    PERMANENT_DELETE = "permanent_delete"
    MOVE_TO_TRASH = "move_to_trash"
    COMPRESS = "compress"


class PerformanceMode(Enum):
    BALANCED = "balanced"
    GAMING = "gaming"
    CREATOR = "creator"
    WORK = "work"


class NotificationType(Enum):
    INFO = "info"
    WARNING = "warning"
    SUCCESS = "success"
    ERROR = "error"


class FileType:
    TEMP_EXTENSIONS = {".tmp", ".temp", ".cache", ".log", ".bak", ".old", ".dmp"}
    ARCHIVE_EXTENSIONS = {".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso"}
    INSTALLER_EXTENSIONS = {".exe", ".msi", ".deb", ".rpm", ".dmg", ".pkg", ".app"}
    MEDIA_EXTENSIONS = {".mp4", ".avi", ".mkv", ".mov", ".mp3", ".wav", ".flac", ".ogg"}
    DOCUMENT_EXTENSIONS = {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt"}


MAX_FILE_SIZE_SCAN = 100 * 1024 * 1024 * 1024  # 100GB
CHUNK_SIZE = 8192
HASH_CHUNK_SIZE = 65536


HEALTH_SCORE_WEIGHTS = {
    "temp_files": 20,
    "browser_cache": 15,
    "ram_usage": 15,
    "cpu_usage": 10,
    "storage": 15,
    "duplicates": 10,
    "crash_logs": 5,
    "downloads": 5,
    "startup_apps": 5,
}
