"""Command palette dialog for fast page navigation."""
from PySide6.QtCore import QEvent, QPoint, QRect, QSize, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import (
    QDialog, QFrame, QGraphicsDropShadowEffect, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QVBoxLayout,
)

from app.themes.tokens import parse_color, theme_bus
from app.widgets.common import repolish
from app.widgets.icons import Icon, render_icon


COMMANDS = [
    ("Dashboard", "dashboard", "dashboard"),
    ("Temp Scanner", "scanner", "scanner"),
    ("Smart Cleaner", "cleaner", "cleaner"),
    ("Disk Analyzer", "disk_analyzer", "disk"),
    ("Duplicate Finder", "duplicates", "duplicates"),
    ("Large Files", "large_files", "files"),
    ("System Monitor", "monitor", "monitor"),
    ("App Analyzer", "apps", "apps"),
    ("Downloads", "downloads", "downloads"),
    ("Search", "search", "search"),
    ("Reports", "reports", "reports"),
    ("Timeline", "timeline", "timeline"),
    ("AI Assistant", "ai_assistant", "ai"),
    ("Security", "security", "security"),
    ("Settings", "settings", "settings"),
]


class CommandPalette(QDialog):
    def __init__(self, pages: dict, navigate_fn, parent=None):
        super().__init__(parent)
        self._pages = pages
        self._navigate_fn = navigate_fn
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setModal(True)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        center_row = QHBoxLayout()
        center_row.setContentsMargins(0, 0, 0, 0)
        center_row.addStretch(1)

        self.panel = QFrame()
        self.panel.setObjectName("commandPanel")
        self.panel.setFixedSize(620, 500)
        shadow = QGraphicsDropShadowEffect(self.panel)
        shadow.setBlurRadius(44)
        shadow.setOffset(0, 14)
        shadow.setColor(QColor(0, 0, 0, 150))
        self.panel.setGraphicsEffect(shadow)
        center_row.addWidget(self.panel)
        center_row.addStretch(1)

        outer.addStretch(1)
        outer.addLayout(center_row)
        outer.addStretch(1)

        panel_layout = QVBoxLayout(self.panel)
        panel_layout.setContentsMargins(16, 16, 16, 12)
        panel_layout.setSpacing(12)

        self._input_wrap = QFrame()
        self._input_wrap.setObjectName("commandInputWrap")
        self._input_wrap.setFixedHeight(46)
        wrap_layout = QHBoxLayout(self._input_wrap)
        wrap_layout.setContentsMargins(14, 0, 14, 0)
        wrap_layout.setSpacing(10)
        wrap_layout.addWidget(Icon("search", 18, role="text_muted"))
        self.input = QLineEdit()
        self.input.setObjectName("commandInput")
        self.input.setPlaceholderText("Jump to a page or action...")
        self.input.setClearButtonEnabled(False)
        self.input.textChanged.connect(self._filter)
        self.input.installEventFilter(self)
        wrap_layout.addWidget(self.input, 1)
        panel_layout.addWidget(self._input_wrap)

        self.list = QListWidget()
        self.list.setObjectName("commandList")
        self.list.setFrameShape(QFrame.Shape.NoFrame)
        self.list.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.list.setIconSize(QSize(18, 18))
        self.list.setSelectionMode(QListWidget.SelectionMode.SingleSelection)
        self.list.itemClicked.connect(self._on_select)
        panel_layout.addWidget(self.list, 1)

        for name, page_id, icon_name in COMMANDS:
            item = QListWidgetItem(
                render_icon(icon_name, theme_bus.color("text_secondary"), 18), name)
            item.setData(Qt.ItemDataRole.UserRole, page_id)
            item.setData(Qt.ItemDataRole.UserRole + 1, icon_name)
            item.setSizeHint(QSize(0, 42))
            self.list.addItem(item)

        footer = QHBoxLayout()
        footer.setContentsMargins(4, 0, 4, 0)
        footer.setSpacing(6)
        footer.addWidget(self._hint("↑↓", "Navigate"))
        footer.addSpacing(10)
        footer.addWidget(self._hint("Enter", "Open"))
        footer.addSpacing(10)
        footer.addWidget(self._hint("Esc", "Close"))
        footer.addStretch(1)
        brand = QLabel("CleanForge")
        brand.setObjectName("caption")
        footer.addWidget(brand)
        panel_layout.addLayout(footer)

        self._filter("")
        self.input.setFocus()

    def _hint(self, key: str, label: str) -> QWidget:
        holder = QFrame()
        layout = QHBoxLayout(holder)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(5)
        key_label = QLabel(key)
        key_label.setObjectName("keyHint")
        layout.addWidget(key_label)
        text = QLabel(label)
        text.setObjectName("caption")
        layout.addWidget(text)
        return holder

    def showEvent(self, event):
        parent_window = self.parentWidget().window() if self.parentWidget() else None
        if parent_window is not None and parent_window.isVisible():
            top_left = parent_window.mapToGlobal(QPoint(0, 0))
            self.setGeometry(QRect(top_left, parent_window.size()))
        super().showEvent(event)
        self.input.setFocus()
        self.input.selectAll()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.fillRect(self.rect(), parse_color(theme_bus.color("overlay")))
        painter.end()

    def _filter(self, text: str):
        query = text.strip().lower()
        first_visible = None
        for i in range(self.list.count()):
            item = self.list.item(i)
            matches = not query or query in item.text().lower()
            item.setHidden(not matches)
            if matches and first_visible is None:
                first_visible = item
        self.list.setCurrentItem(first_visible)

    def _move_selection(self, delta: int):
        total = self.list.count()
        if total == 0:
            return
        visible_rows = [i for i in range(total) if not self.list.item(i).isHidden()]
        if not visible_rows:
            return
        current = self.list.currentRow()
        if current in visible_rows:
            pos = visible_rows.index(current)
            new_pos = max(0, min(len(visible_rows) - 1, pos + delta))
        else:
            new_pos = 0
        self.list.setCurrentRow(visible_rows[new_pos])

    def _activate_current(self):
        item = self.list.currentItem()
        if item is not None and not item.isHidden():
            self._on_select(item)

    def eventFilter(self, obj, event):
        if obj is self.input and event.type() == QEvent.Type.KeyPress:
            key = event.key()
            if key == Qt.Key.Key_Down:
                self._move_selection(1)
                return True
            if key == Qt.Key.Key_Up:
                self._move_selection(-1)
                return True
            if key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                self._activate_current()
                return True
            if key == Qt.Key.Key_Escape:
                self.reject()
                return True
        return super().eventFilter(obj, event)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.reject()
            return
        super().keyPressEvent(event)

    def _on_select(self, item: QListWidgetItem):
        page_id = item.data(Qt.ItemDataRole.UserRole)
        if page_id:
            self._navigate_fn(page_id)
        self.accept()
