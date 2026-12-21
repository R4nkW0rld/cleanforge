"""Smart cleaner page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import Badge, Divider, make_section_header
from app.widgets.icons import IconTile
from app.widgets.inputs import AppComboBox
from app.widgets.common import ToggleSwitch


CLEAN_CATEGORIES = [
    ("Browser Cache", "Clear cached data from browsers", "globe", "accent", True),
    ("Application Cache", "Remove application temporary data", "apps", "accent2", True),
    ("System Logs", "Delete old system log files", "file_text", "cyan", True),
    ("Crash Dumps", "Remove crash dump files", "alert", "warning", True),
    ("Temporary Files", "Clean temp folders", "files", "pink", True),
    ("Thumbnail Cache", "Clear cached thumbnails", "sparkles", "accent", False),
    ("Recycle Bin", "Empty the recycle bin / trash", "trash", "danger", False),
    ("Downloads", "Review and clean old downloads", "download", "success", False),
]


class CleanerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.toggles = []
        self.category_toggles = {}
        self._setup_ui()

    def _setup_ui(self):
        self.content.addWidget(make_section_header(
            "Cleaning Categories",
            "Select categories to review. Files are moved to trash by default for safety.",
        ))

        list_wrap = QWidget()
        list_layout = QVBoxLayout(list_wrap)
        list_layout.setContentsMargins(0, 0, 0, 0)
        list_layout.setSpacing(8)

        self._checkboxes = []
        for name, desc_text, icon_name, accent, default in CLEAN_CATEGORIES:
            card = Card(margins=(16, 8, 16, 8), spacing=0)
            card.setMinimumHeight(56)
            row = QHBoxLayout()
            row.setContentsMargins(0, 0, 0, 0)
            row.setSpacing(14)
            row.addWidget(IconTile(icon_name, role=accent, size=40, icon_size=20))

            text_col = QVBoxLayout()
            text_col.setContentsMargins(0, 0, 0, 0)
            text_col.setSpacing(2)
            name_label = QLabel(name)
            name_label.setObjectName("cardTitle")
            text_col.addWidget(name_label)
            desc_label = QLabel(desc_text)
            desc_label.setObjectName("caption")
            desc_label.setWordWrap(True)
            text_col.addWidget(desc_label)
            row.addLayout(text_col, 1)

            toggle = ToggleSwitch(default)
            toggle.toggled.connect(self._update_selection)
            row.addWidget(toggle, 0, Qt.AlignmentFlag.AlignVCenter)
            self.toggles.append(toggle)
            self.category_toggles[name] = toggle
            self._checkboxes.append((name, toggle))
            card.body.addLayout(row)
            list_layout.addWidget(card)

        self.content.addWidget(list_wrap)

        footer = QFrame()
        footer.setObjectName("footerBar")
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(16, 12, 16, 12)
        footer_layout.setSpacing(12)

        self.selection_badge = Badge("5 selected", "accent")
        footer_layout.addWidget(self.selection_badge)
        self.status_label = QLabel("Review selected categories before cleaning.")
        self.status_label.setObjectName("caption")
        self.status_label.setWordWrap(True)
        footer_layout.addWidget(self.status_label, 1)

        self.clean_btn = AppButton("Clean selected", icon_name="cleaner", variant="primary")
        self.clean_btn.clicked.connect(self._on_clean_clicked)
        footer_layout.addWidget(self.clean_btn)
        self.content.addWidget(footer)
        self.content.addStretch(1)

    def _selected_count(self) -> int:
        return sum(1 for toggle in self.toggles if toggle.isChecked())

    def _update_selection(self, *_args):
        count = self._selected_count()
        self.selection_badge.setText(f"{count} selected")
        self.selection_badge.set_tone("accent" if count else "muted")
        self.clean_btn.setEnabled(count > 0)

    def _on_clean_clicked(self):
        count = self._selected_count()
        self.status_label.setText(
            f"{count} categories selected. Review these choices before cleaning."
        )

    def on_activate(self):
        self._update_selection()
