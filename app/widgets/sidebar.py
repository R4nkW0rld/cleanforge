"""Sidebar navigation with grouped sections and painted icons."""
from typing import NamedTuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QPushButton, QScrollArea, QVBoxLayout, QWidget,
)

from app import __version__
from app.widgets.common import repolish
from app.widgets.icons import Icon, LogoMark


class NavItem(NamedTuple):
    id: str
    label: str
    icon: str
    group: str = ""
    badge: str = ""


class SidebarButton(QPushButton):
    clicked_nav = Signal(str)

    def __init__(self, item: NavItem, parent=None):
        super().__init__(parent)
        self.item = item
        self._active = False
        self.setObjectName("navItem")
        self.setFixedHeight(32)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setAccessibleName(item.label)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(9, 0, 10, 0)
        layout.setSpacing(10)

        self._indicator = QFrame()
        self._indicator.setObjectName("navIndicator")
        self._indicator.setFixedSize(3, 16)
        self._indicator.setVisible(False)
        layout.addWidget(self._indicator)

        self._icon = Icon(item.icon, 17, role="text_muted")
        layout.addWidget(self._icon)

        self._text_label = QLabel(item.label)
        self._text_label.setObjectName("navText")
        layout.addWidget(self._text_label, 1)

        if item.badge:
            badge = QLabel(item.badge)
            badge.setObjectName("badge")
            badge.setProperty("tone", "accent")
            layout.addWidget(badge)

        self.clicked.connect(lambda: self.clicked_nav.emit(item.id))

    def set_active(self, active: bool):
        self._active = bool(active)
        self.setProperty("active", self._active)
        self._indicator.setVisible(self._active)
        self._icon.set_role("accent_text" if self._active else "text_muted")
        repolish(self)
        repolish(self._text_label)


class SidebarNav(QFrame):
    page_changed = Signal(str)

    def __init__(self, items: list[NavItem], parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setFixedWidth(236)
        self.buttons: dict[str, SidebarButton] = {}
        self.group_labels: list[str] = []
        self._current_id = ""

        root = QVBoxLayout(self)
        root.setContentsMargins(12, 16, 12, 10)
        root.setSpacing(0)

        brand_row = QHBoxLayout()
        brand_row.setContentsMargins(8, 0, 8, 12)
        brand_row.setSpacing(10)
        brand_row.addWidget(LogoMark(32))
        brand_col = QVBoxLayout()
        brand_col.setContentsMargins(0, 0, 0, 0)
        brand_col.setSpacing(0)
        brand_name = QLabel("CleanForge")
        brand_name.setObjectName("brandName")
        brand_col.addWidget(brand_name)
        brand_tag = QLabel("SYSTEM OPTIMIZER")
        brand_tag.setObjectName("brandTag")
        brand_col.addWidget(brand_tag)
        brand_row.addLayout(brand_col)
        brand_row.addStretch(1)
        root.addLayout(brand_row)

        self._scroll = QScrollArea()
        self._scroll.setObjectName("sidebarScroll")
        self._scroll.setWidgetResizable(True)
        self._scroll.setFrameShape(QFrame.Shape.NoFrame)
        self._scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self._scroll.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)

        inner = QWidget()
        inner.setObjectName("sidebarInner")
        nav = QVBoxLayout(inner)
        nav.setContentsMargins(0, 0, 2, 0)
        nav.setSpacing(1)

        last_group = None
        for item in items:
            if item.group != last_group:
                if last_group is not None:
                    nav.addSpacing(6)
                group_label = QLabel(item.group.upper())
                group_label.setObjectName("sideGroupLabel")
                group_label.setFixedHeight(20)
                group_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
                nav.addWidget(group_label)
                self.group_labels.append(item.group.upper())
                last_group = item.group

            btn = SidebarButton(item)
            btn.clicked_nav.connect(self._on_nav)
            nav.addWidget(btn)
            self.buttons[item.id] = btn

        nav.addStretch(1)
        self._scroll.setWidget(inner)
        root.addWidget(self._scroll, 1)

        divider = QFrame()
        divider.setObjectName("hDivider")
        divider.setFixedHeight(1)
        root.addWidget(divider)
        root.addSpacing(10)

        footer = QHBoxLayout()
        footer.setContentsMargins(8, 0, 8, 0)
        footer.setSpacing(8)
        dot = QFrame()
        dot.setObjectName("statusDot")
        dot.setFixedSize(7, 7)
        footer.addWidget(dot)
        status = QLabel("System ready")
        status.setObjectName("sideStatus")
        footer.addWidget(status)
        footer.addStretch(1)
        self.version_label = QLabel(f"v{__version__}")
        self.version_label.setObjectName("sideVersion")
        footer.addWidget(self.version_label)
        root.addLayout(footer)

    @property
    def current_page(self) -> str:
        return self._current_id

    def _on_nav(self, page_id: str):
        self._current_id = page_id
        for bid, btn in self.buttons.items():
            btn.set_active(bid == page_id)
        self.page_changed.emit(page_id)

    def set_active_page(self, page_id: str):
        if page_id in self.buttons:
            self._on_nav(page_id)
