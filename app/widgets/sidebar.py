"""Modern sidebar navigation widget."""
from PySide6.QtWidgets import (
    QFrame, QVBoxLayout, QHBoxLayout, QLabel, QWidget, QSizePolicy, QPushButton
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QFont
from typing import NamedTuple

from app import __version__


class NavItem(NamedTuple):
    id: str
    label: str
    icon: str
    badge: str = ""


class SidebarButton(QPushButton):
    clicked_nav = Signal(str)

    def __init__(self, item: NavItem, parent=None):
        super().__init__(parent)
        self.item = item
        self._active = False
        self.setFixedHeight(44)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(12, 0, 12, 0)
        layout.setSpacing(10)

        self._icon_label = QLabel(item.icon)
        self._icon_label.setFixedSize(24, 24)
        self._icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._icon_label.setFont(QFont("Segoe UI Emoji", 14))
        layout.addWidget(self._icon_label)

        self._text_label = QLabel(item.label)
        self._text_label.setFont(QFont("Segoe UI", 12))
        layout.addWidget(self._text_label)
        layout.addStretch()

        if item.badge:
            badge = QLabel(item.badge)
            badge.setStyleSheet("""
                background: #FF4081;
                color: #FFFFFF;
                border-radius: 8px;
                padding: 2px 8px;
                font-size: 10px;
                font-weight: 600;
            """)
            badge.setFixedHeight(18)
            layout.addWidget(badge)

        self.clicked.connect(lambda: self.clicked_nav.emit(item.id))
        self._update_style()

    def set_active(self, active: bool):
        self._active = active
        self._update_style()

    def _update_style(self):
        if self._active:
            self.setStyleSheet("""
                QPushButton {
                    background: rgba(124, 77, 255, 0.15);
                    border-left: 3px solid #7C4DFF;
                    border-radius: 0px;
                    color: #FFFFFF;
                    text-align: left;
                    padding-left: 9px;
                }
            """)
        else:
            self.setStyleSheet("""
                QPushButton {
                    background: transparent;
                    border-left: 3px solid transparent;
                    border-radius: 0px;
                    color: #8B8FA3;
                    text-align: left;
                    padding-left: 9px;
                }
                QPushButton:hover {
                    background: rgba(124, 77, 255, 0.08);
                    color: #FFFFFF;
                }
            """)


class SidebarNav(QFrame):
    page_changed = Signal(str)

    def __init__(self, items: list[NavItem], parent=None):
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.setFixedWidth(240)
        self._buttons: dict[str, SidebarButton] = {}
        self._current_id = ""

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 16, 0, 16)
        layout.setSpacing(2)

        brand = QHBoxLayout()
        brand.setContentsMargins(20, 8, 20, 20)
        brand_label = QLabel("\u2726 CF")
        brand_label.setFont(QFont("Segoe UI", 18, QFont.Weight.Bold))
        brand_label.setStyleSheet("color: #7C4DFF; background: transparent;")
        brand.addWidget(brand_label)
        name = QLabel("CleanForge")
        name.setFont(QFont("Segoe UI", 14, QFont.Weight.DemiBold))
        name.setStyleSheet("color: #FFFFFF; background: transparent;")
        brand.addWidget(name)
        brand.addStretch()
        layout.addLayout(brand)

        layout.addSpacing(8)

        for item in items:
            btn = SidebarButton(item)
            btn.clicked_nav.connect(self._on_nav)
            layout.addWidget(btn)
            self._buttons[item.id] = btn

        layout.addStretch()

        version = QLabel(f"v{__version__}")
        version.setAlignment(Qt.AlignmentFlag.AlignCenter)
        version.setStyleSheet("color: #4A4F63; font-size: 11px; background: transparent;")
        layout.addWidget(version)

    def _on_nav(self, page_id: str):
        for bid, btn in self._buttons.items():
            btn.set_active(bid == page_id)
        self._current_id = page_id
        self.page_changed.emit(page_id)

    def set_active_page(self, page_id: str):
        self._on_nav(page_id)
