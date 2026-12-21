"""Base page widget with consistent content gutters and optional scrolling."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QScrollArea, QVBoxLayout, QWidget

from app.widgets.common import make_section_header


class BasePage(QWidget):
    def __init__(self, config, database, platform_detector, parent=None,
                 scrollable: bool = False):
        super().__init__(parent)
        self.config = config
        self.database = database
        self.platform_detector = platform_detector

        self._root = QVBoxLayout(self)
        self._root.setContentsMargins(0, 0, 0, 0)
        self._root.setSpacing(0)

        if scrollable:
            self.scroll_area = QScrollArea()
            self.scroll_area.setObjectName("pageScroll")
            self.scroll_area.setWidgetResizable(True)
            self.scroll_area.setFrameShape(QFrame.Shape.NoFrame)
            self.scroll_area.setHorizontalScrollBarPolicy(
                Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
            canvas = QWidget()
            canvas.setObjectName("pageCanvas")
            self.content = QVBoxLayout(canvas)
            self.content.setContentsMargins(28, 22, 28, 28)
            self.content.setSpacing(22)
            self.scroll_area.setWidget(canvas)
            self._root.addWidget(self.scroll_area)
            self.canvas = canvas
        else:
            self.setObjectName("pageCanvas")
            self.content = self._root
            self.content.setContentsMargins(28, 22, 28, 28)
            self.content.setSpacing(22)
            self.canvas = self

    def navigate(self, page_id: str):
        window = self.window()
        if hasattr(window, "navigate"):
            window.navigate(page_id)

    def add_section_header(self, title: str, subtitle: str = "",
                           right_widget: QWidget | None = None):
        header = make_section_header(title, subtitle, right_widget)
        self.content.addWidget(header)
        return header

    def on_activate(self):
        pass
