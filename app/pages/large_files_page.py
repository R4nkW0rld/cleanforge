"""Large file finder page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QHeaderView, QLabel, QStackedWidget

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import EmptyState, StyledTree
from app.widgets.inputs import AppComboBox


class LargeFilesPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._setup_ui()

    def _setup_ui(self):
        toolbar = Card(card_id="toolbarCard", margins=(16, 12, 16, 12), spacing=0)
        filters = QHBoxLayout()
        filters.setContentsMargins(0, 0, 0, 0)
        filters.setSpacing(10)

        self.size_combo = AppComboBox()
        self.size_combo.addItems([
            "Greater than 100MB", "Greater than 500MB", "Greater than 1GB",
            "Greater than 5GB", "Custom...",
        ])
        self.size_combo.setFixedWidth(200)
        filters.addWidget(self.size_combo)

        self.type_combo = AppComboBox()
        self.type_combo.addItems(["All Files", "Videos", "Images", "Archives", "Documents"])
        self.type_combo.setFixedWidth(150)
        filters.addWidget(self.type_combo)
        filters.addStretch(1)

        self.scan_btn = AppButton("Find large files", icon_name="files", variant="primary")
        self.scan_btn.clicked.connect(self._on_find_clicked)
        filters.addWidget(self.scan_btn)
        toolbar.body.addLayout(filters)
        self.content.addWidget(toolbar)

        self.tree = StyledTree(["File", "Size", "Location", "Modified", "Type"])
        self.tree.setMinimumHeight(320)
        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3, 4):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.tree_card = Card(margins=(14, 12, 14, 12), spacing=0)
        self.tree_card.body.addWidget(self.tree)

        self.empty_state = EmptyState(
            "files",
            "No large files found yet",
            "Choose a size threshold and find the biggest space consumers on your system.",
            "Find large files",
            self._on_find_clicked,
        )
        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(320)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.tree_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)

        self.status_label = QLabel("No results yet")
        self.status_label.setObjectName("caption")
        self.content.addWidget(self.status_label)
        self.content.addStretch(1)

    def _on_find_clicked(self):
        size_text = self.size_combo.currentText()
        type_text = self.type_combo.currentText()
        self.status_label.setText(
            f'Ready to find {type_text.lower()} {size_text.lower()}.')

    def on_activate(self):
        pass
