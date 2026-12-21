"""Button widgets built on the CleanForge design system."""
from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import QPushButton

from app.themes.tokens import theme_bus
from app.widgets.icons import render_icon

_VARIANT_ROLE = {
    "primary": "on_accent",
    "secondary": "text",
    "ghost": "text_secondary",
    "danger": "danger",
    "soft": "accent_text",
}


class AppButton(QPushButton):
    def __init__(self, text: str, icon_name: str | None = None,
                 variant: str = "secondary", parent=None):
        super().__init__(text, parent)
        self._icon_name = icon_name
        self._variant = variant
        self._hovered = False
        self.setObjectName("appBtn")
        self.setProperty("variant", variant)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(38)
        if icon_name:
            self.setIconSize(QSize(16, 16))
            self._refresh_icon()
        theme_bus.changed.connect(self._refresh_icon)

    def _icon_role(self) -> str:
        if self._variant == "danger" and self._hovered:
            return "on_accent"
        return _VARIANT_ROLE.get(self._variant, "text")

    def _refresh_icon(self, *_args):
        if not self._icon_name:
            return
        color = theme_bus.color(self._icon_role())
        self.setIcon(render_icon(self._icon_name, color, 16))

    def enterEvent(self, event):
        self._hovered = True
        self._refresh_icon()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._hovered = False
        self._refresh_icon()
        super().leaveEvent(event)


class GradientButton(AppButton):
    """Backward-compatible primary gradient button."""

    def __init__(self, text: str, color1: str = "#7C5CFF", color2: str = "#3B82F6",
                 parent=None):
        super().__init__(text, variant="primary", parent=parent)
        self.setMinimumHeight(40)


class IconButton(QPushButton):
    def __init__(self, icon_name: str, tooltip: str = "", size: int = 34, parent=None):
        super().__init__(parent)
        self._icon_name = icon_name
        self.setObjectName("iconBtn")
        self.setFixedSize(size, size)
        self.setIconSize(QSize(int(size * 0.5), int(size * 0.5)))
        self.setToolTip(tooltip)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._refresh_icon()
        theme_bus.changed.connect(self._refresh_icon)

    def _refresh_icon(self, *_args):
        self.setIcon(render_icon(self._icon_name, theme_bus.color("text_secondary"),
                                 int(self.width() * 0.5)))


class PillButton(AppButton):
    """Small soft-accent action button."""

    def __init__(self, text: str, accent_color: str = "#7C5CFF", parent=None):
        super().__init__(text, variant="soft", parent=parent)
