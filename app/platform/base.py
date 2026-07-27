"""Base platform interface."""
from abc import ABC, abstractmethod
from pathlib import Path


class BasePlatform(ABC):
    @abstractmethod
    def get_temp_dirs(self) -> list[Path]: ...

    @abstractmethod
    def get_cache_dirs(self) -> list[Path]: ...

    @abstractmethod
    def get_trash_dirs(self) -> list[Path]: ...

    @abstractmethod
    def get_log_dirs(self) -> list[Path]: ...

    @abstractmethod
    def get_browser_cache_dirs(self) -> list[Path]: ...

    @abstractmethod
    def get_download_dirs(self) -> list[Path]: ...

    @abstractmethod
    def get_prefetch_dir(self) -> Path | None: ...

    @abstractmethod
    def get_system_info(self) -> dict: ...

    @abstractmethod
    def get_installed_apps(self) -> list[dict]: ...

    @abstractmethod
    def is_system_file(self, path: Path) -> bool: ...

    @abstractmethod
    def move_to_trash(self, path: Path) -> bool: ...

    @abstractmethod
    def get_disk_partitions(self) -> list[dict]: ...
