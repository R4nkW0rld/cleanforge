"""Command palette dialog."""
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLineEdit, QListWidget, QListWidgetItem, QLabel
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QKeySequence, QShortcut


class CommandPalette(QDialog):
    def __init__(self, pages: dict, navigate_fn, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Command Palette")
        self.setFixedSize(560, 420)
        self.setWindowFlags(Qt.WindowType.Dialog | Qt.WindowType.FramelessWindowHint)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Type a command...")
        self.input.setFont(QFont("Segoe UI", 14))
        self.input.textChanged.connect(self._filter)
        layout.addWidget(self.input)

        self.list = QListWidget()
        self.list.setFont(QFont("Segoe UI", 12))
        self.list.itemActivated.connect(self._on_select)
        layout.addWidget(self.list, 1)

        commands = [
            ("Dashboard", "dashboard", "\U0001F3E0"),
            ("Temp Scanner", "scanner", "\U0001F50D"),
            ("Smart Cleaner", "cleaner", "\u2728"),
            ("Disk Analyzer", "disk_analyzer", "\U0001F4CA"),
            ("Duplicate Finder", "duplicates", "\U0001F501"),
            ("Large Files", "large_files", "\U0001F4C2"),
            ("System Monitor", "monitor", "\U0001F4BB"),
            ("App Analyzer", "apps", "\U0001F4E6"),
            ("Downloads", "downloads", "\U0001F4E5"),
            ("Search", "search", "\U0001F50E"),
            ("Reports", "reports", "\U0001F4C4"),
            ("Timeline", "timeline", "\u23F3"),
            ("AI Assistant", "ai_assistant", "\U0001F916"),
            ("Security", "security", "\U0001F512"),
            ("Settings", "settings", "\u2699\uFE0F"),
        ]

        self._commands = commands
        self._navigate_fn = navigate_fn

        for name, pid, icon in commands:
            item = QListWidgetItem(f"  {icon}  {name}")
            item.setData(Qt.ItemDataRole.UserRole, pid)
            self.list.addItem(item)

        self.input.setFocus()
        self.setStyleSheet("""
            QDialog { background: #151822; border: 1px solid #252A3A; border-radius: 16px; }
            QLineEdit {
                background: #0B0B12; border: 1px solid #252A3A; border-radius: 10px;
                padding: 12px 16px; color: #FFFFFF; font-size: 14px;
            }
            QLineEdit:focus { border-color: #7C4DFF; }
            QListWidget {
                background: transparent; border: none; outline: none; color: #FFFFFF;
            }
            QListWidget::item {
                padding: 10px 12px; border-radius: 8px;
            }
            QListWidget::item:selected {
                background: rgba(124, 77, 255, 0.2);
            }
            QListWidget::item:hover {
                background: rgba(124, 77, 255, 0.1);
            }
        """)

    def _filter(self, text: str):
        text = text.lower()
        for i in range(self.list.count()):
            item = self.list.item(i)
            item.setHidden(text not in item.text().lower())

    def _on_select(self, item: QListWidgetItem):
        page_id = item.data(Qt.ItemDataRole.UserRole)
        if page_id:
            self._navigate_fn(page_id)
        self.accept()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.reject()
        elif event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            current = self.list.currentItem()
            if current:
                self._on_select(current)
        elif event.key() in (Qt.Key.Key_Down, Qt.Key.Key_Up):
            super().keyPressEvent(event)
        else:
            super().keyPressEvent(event)
