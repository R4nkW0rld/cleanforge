"""OS detection and platform instance factory."""
import sys
import platform as _platform


class PlatformDetector:
    def __init__(self):
        self.os_name = self._detect_os()
        self._platform_instance = None

    def _detect_os(self) -> str:
        if sys.platform == "win32":
            return "windows"
        elif sys.platform == "darwin":
            return "macos"
        else:
            return "linux"

    def get_platform(self):
        if self._platform_instance is None:
            self._platform_instance = self._create_platform()
        return self._platform_instance

    def _create_platform(self):
        if self.os_name == "windows":
            from app.platform.windows.platform import WindowsPlatform
            return WindowsPlatform()
        elif self.os_name == "macos":
            from app.platform.macos.platform import MacOSPlatform
            return MacOSPlatform()
        else:
            from app.platform.linux.platform import LinuxPlatform
            return LinuxPlatform()

    @property
    def os_label(self) -> str:
        labels = {"windows": "Windows", "linux": "Linux", "macos": "macOS"}
        return labels.get(self.os_name, "Unknown")
