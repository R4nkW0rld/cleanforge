"""Settings page with functional appearance controls."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication, QHBoxLayout, QLabel, QLineEdit, QSlider, QVBoxLayout, QWidget,
)

from app.pages.base_page import BasePage
from app.widgets.cards import Card
from app.widgets.common import Divider, ToggleSwitch, make_section_header
from app.widgets.icons import IconTile
from app.widgets.inputs import AppComboBox


class SettingsPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.toggles = []
        self._setup_ui()

    # ------------------------------------------------------------------ helpers
    def _persist(self, key: str, value):
        try:
            if hasattr(self.config, "set"):
                self.config.set(key, value)
        except Exception:
            pass

    def _toggle(self, checked: bool, persist_key: str | None = None) -> ToggleSwitch:
        toggle = ToggleSwitch(checked)
        if persist_key:
            toggle.toggled.connect(
                lambda value, k=persist_key: self._persist(k, value))
        self.toggles.append(toggle)
        return toggle

    def _row(self, title: str, description: str, control: QWidget) -> QWidget:
        holder = QWidget()
        row = QHBoxLayout(holder)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(16)

        text_col = QVBoxLayout()
        text_col.setContentsMargins(0, 0, 0, 0)
        text_col.setSpacing(1)
        label = QLabel(title)
        label.setObjectName("settingLabel")
        text_col.addWidget(label)
        if description:
            desc = QLabel(description)
            desc.setObjectName("caption")
            desc.setWordWrap(True)
            text_col.addWidget(desc)
        row.addLayout(text_col, 1)
        row.addWidget(control, 0, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        return holder

    def _section(self, title: str, icon_name: str, accent: str,
                 rows: list[tuple[str, str, QWidget]]) -> Card:
        card = Card(margins=(20, 16, 20, 16), spacing=12)
        header = QHBoxLayout()
        header.setContentsMargins(0, 0, 0, 0)
        header.setSpacing(10)
        header.addWidget(IconTile(icon_name, role=accent, size=32, icon_size=16))
        title_label = QLabel(title)
        title_label.setObjectName("sectionTitle")
        header.addWidget(title_label, 0, Qt.AlignmentFlag.AlignVCenter)
        header.addStretch(1)
        card.body.addLayout(header)

        for index, (label, description, control) in enumerate(rows):
            if index:
                card.body.addWidget(Divider("h"))
            card.body.addWidget(self._row(label, description, control))
        return card

    def _line_edit(self, text: str, width: int = 210) -> QLineEdit:
        line = QLineEdit()
        line.setText(text)
        line.setFixedWidth(width)
        return line

    # ------------------------------------------------------------------ layout
    def _setup_ui(self):
        self.content.addWidget(make_section_header(
            "Preferences",
            "Tune appearance, scan behavior, notifications and performance.",
        ))

        sections_wrap = QWidget()
        sections_layout = QVBoxLayout(sections_wrap)
        sections_layout.setContentsMargins(0, 0, 0, 0)
        sections_layout.setSpacing(14)

        # Appearance -----------------------------------------------------------
        self.theme_combo = AppComboBox()
        self.theme_combo.setFixedWidth(190)
        for label, value in (("Dark", "dark"), ("Light", "light"), ("System", "system")):
            self.theme_combo.addItem(label, value)
        saved_theme = self.config.get("theme", "dark") if hasattr(self.config, "get") else "dark"
        theme_index = self.theme_combo.findData(saved_theme)
        self.theme_combo.setCurrentIndex(theme_index if theme_index >= 0 else 0)
        self.theme_combo.currentIndexChanged.connect(self._on_theme_changed)

        self.animations_toggle = self._toggle(
            bool(self.config.get("animations_enabled", True)), "animations_enabled")

        speed_value = int(round(float(self.config.get("animation_speed", 1.0)) * 100))
        self.speed_slider = QSlider(Qt.Orientation.Horizontal)
        self.speed_slider.setRange(50, 200)
        self.speed_slider.setValue(max(50, min(200, speed_value)))
        self.speed_slider.setFixedWidth(140)
        self.speed_value_label = QLabel(f"{self.speed_slider.value() / 100.0:.1f}x")
        self.speed_value_label.setObjectName("caption")
        self.speed_value_label.setFixedWidth(36)
        self.speed_slider.valueChanged.connect(self._on_speed_changed)
        speed_control = QWidget()
        speed_row = QHBoxLayout(speed_control)
        speed_row.setContentsMargins(0, 0, 0, 0)
        speed_row.setSpacing(8)
        speed_row.addWidget(self.speed_slider)
        speed_row.addWidget(self.speed_value_label)

        self.compact_toggle = self._toggle(bool(self.config.get("compact_mode", False)))
        sections_layout.addWidget(self._section(
            "Appearance", "moon", "accent", [
                ("Theme", "Switch between dark and light surfaces instantly.", self.theme_combo),
                ("Animations", "Use subtle motion for progress and toggles.", self.animations_toggle),
                ("Animation speed", "Adjust how quickly interface transitions settle.", speed_control),
                ("Compact mode", "Reduce vertical spacing in dense lists.", self.compact_toggle),
            ]))

        # Scan & Clean ---------------------------------------------------------
        self.safe_mode_toggle = self._toggle(
            bool(self.config.get("safe_mode", True)), "safe_mode")
        self.move_to_trash_toggle = self._toggle(True)
        self.auto_clean_combo = AppComboBox()
        self.auto_clean_combo.setFixedWidth(190)
        self.auto_clean_combo.addItems(["Weekly", "Bi-weekly", "Monthly"])
        exclude_paths = self.config.get("exclude_paths", []) if hasattr(self.config, "get") else []
        if isinstance(exclude_paths, (list, tuple)):
            exclude_text = ", ".join(str(p) for p in exclude_paths)
        else:
            exclude_text = str(exclude_paths or "")
        self.exclude_paths_input = self._line_edit(exclude_text, width=240)
        self.exclude_paths_input.setPlaceholderText("e.g. ~/Videos, /mnt/backups")
        self.scan_on_startup_toggle = self._toggle(
            bool(self.config.get("scan_on_startup", False)), "scan_on_startup")
        sections_layout.addWidget(self._section(
            "Scan & Clean", "scanner", "accent2", [
                ("Safe mode", "Skip system-critical paths during cleanup.", self.safe_mode_toggle),
                ("Move to trash", "Keep deleted files recoverable before emptying trash.",
                 self.move_to_trash_toggle),
                ("Auto clean interval", "How often scheduled cleanups can run.",
                 self.auto_clean_combo),
                ("Exclude paths", "Folders to skip, separated by commas.", self.exclude_paths_input),
                ("Scan on startup", "Run a quick scan when CleanForge launches.",
                 self.scan_on_startup_toggle),
            ]))

        # Notifications --------------------------------------------------------
        self.notifications_toggle = self._toggle(
            bool(self.config.get("notifications_enabled", True)), "notifications_enabled")
        self.large_file_input = self._line_edit("500")
        self.downloads_alert_input = self._line_edit("15")
        sections_layout.addWidget(self._section(
            "Notifications", "bell", "warning", [
                ("Enable notifications", "Show alerts for scan results and cleanup summaries.",
                 self.notifications_toggle),
                ("Large file alert (MB)", "Notify when a file exceeds this size.",
                 self.large_file_input),
                ("Downloads alert (GB)", "Notify when the Downloads folder grows past this size.",
                 self.downloads_alert_input),
            ]))

        # Performance ----------------------------------------------------------
        self.performance_combo = AppComboBox()
        self.performance_combo.setFixedWidth(190)
        for label, value in (("Balanced", "balanced"), ("Gaming", "gaming"),
                             ("Creator", "creator"), ("Work", "work")):
            self.performance_combo.addItem(label, value)
        saved_mode = str(self.config.get("performance_mode", "balanced") or "balanced").lower()
        mode_index = self.performance_combo.findData(saved_mode)
        if mode_index >= 0:
            self.performance_combo.setCurrentIndex(mode_index)
        self.performance_combo.currentIndexChanged.connect(
            lambda index: self._persist("performance_mode", self.performance_combo.itemData(index)))

        self.background_scan_toggle = self._toggle(True)
        self.max_cpu_input = self._line_edit("25")
        sections_layout.addWidget(self._section(
            "Performance", "cpu", "cyan", [
                ("Performance mode", "Tailor background activity to how you use this machine.",
                 self.performance_combo),
                ("Background scanning", "Allow low-priority scans while you work.",
                 self.background_scan_toggle),
                ("Max CPU usage (%)", "Upper limit for background scan activity.",
                 self.max_cpu_input),
            ]))

        # Advanced -------------------------------------------------------------
        self.debug_logging_toggle = self._toggle(False)
        self.crash_reporting_toggle = self._toggle(True)
        self.auto_updates_toggle = self._toggle(True)
        sections_layout.addWidget(self._section(
            "Advanced", "braces", "pink", [
                ("Debug logging", "Store verbose diagnostic logs for troubleshooting.",
                 self.debug_logging_toggle),
                ("Crash reporting", "Keep local crash traces to help diagnose issues.",
                 self.crash_reporting_toggle),
                ("Auto updates", "Check for application updates when available.",
                 self.auto_updates_toggle),
            ]))

        self.content.addWidget(sections_wrap)
        self.content.addStretch(1)

    # ------------------------------------------------------------------ actions
    @staticmethod
    def _resolve_system_theme() -> str:
        try:
            scheme = str(QApplication.styleHints().colorScheme())
            if scheme.endswith("Light"):
                return "light"
            if scheme.endswith("Dark"):
                return "dark"
        except Exception:
            pass
        return "dark"

    def _on_speed_changed(self, value: int):
        self.speed_value_label.setText(f"{value / 100.0:.1f}x")
        self._persist("animation_speed", value / 100.0)

    def _on_theme_changed(self, index: int):
        choice = self.theme_combo.itemData(index)
        if not choice:
            return
        resolved = self._resolve_system_theme() if choice == "system" else choice
        engine = getattr(self.window(), "theme_engine", None)
        if engine is None:
            from app.themes.theme_engine import ThemeEngine
            app = QApplication.instance()
            if app is not None:
                engine = ThemeEngine(app)
        if engine is not None:
            try:
                engine.apply_theme(resolved)
            except Exception:
                pass
        self._persist("theme", choice)

    def on_activate(self):
        pass
