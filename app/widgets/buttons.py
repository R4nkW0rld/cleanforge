"""Modern button widgets."""
from PySide6.QtWidgets import QPushButton, QWidget
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class GradientButton(QPushButton):
    def __init__(self, text: str, color1: str = "#7C4DFF", color2: str = "#448AFF",
                 parent=None):
        super().__init__(text, parent)
        self._color1 = color1
        self._color2 = color2
        self.setObjectName("primaryBtn")
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(44)
        self.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        self.setStyleSheet(f"""
            QPushButton {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {color1}, stop:1 {color2});
                border: none;
                color: #FFFFFF;
                font-weight: 600;
                border-radius: 12px;
                padding: 12px 32px;
                font-size: 13px;
            }}
            QPushButton:hover {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {color1}CC, stop:1 {color2}CC);
            }}
            QPushButton:pressed {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {color1}AA, stop:1 {color2}AA);
            }}
        """)


class IconButton(QPushButton):
    def __init__(self, icon_text: str, tooltip: str = "", size: int = 40, parent=None):
        super().__init__(icon_text, parent)
        self.setFixedSize(size, size)
        self.setToolTip(tooltip)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                border: 1px solid transparent;
                border-radius: {size // 2}px;
                font-size: {size // 2}px;
                color: #8B8FA3;
            }}
            QPushButton:hover {{
                background: rgba(124, 77, 255, 0.1);
                border-color: rgba(124, 77, 255, 0.2);
                color: #FFFFFF;
            }}
            QPushButton:pressed {{
                background: rgba(124, 77, 255, 0.2);
            }}
        """)


class PillButton(QPushButton):
    def __init__(self, text: str, accent_color: str = "#7C4DFF", parent=None):
        super().__init__(text, parent)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFixedHeight(36)
        self.setStyleSheet(f"""
            QPushButton {{
                background: {accent_color}22;
                border: 1px solid {accent_color}44;
                color: {accent_color};
                border-radius: 18px;
                padding: 6px 20px;
                font-size: 12px;
                font-weight: 600;
            }}
            QPushButton:hover {{
                background: {accent_color}33;
                border-color: {accent_color}66;
            }}
            QPushButton:pressed {{
                background: {accent_color};
                color: #FFFFFF;
            }}
        """)
