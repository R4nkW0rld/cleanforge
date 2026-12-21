"""Duplicate file finder page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QHeaderView, QLabel, QStackedWidget

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import EmptyState, SearchField, StyledTree
from app.widgets.inputs import AppComboBox


class DuplicateFinderPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._setup_ui()

    def _setup_ui(self):
        toolbar = Card(card_id="toolbarCard", margins=(16, 12, 16, 12), spacing=0)
        filters = QHBoxLayout()
        filters.setContentsMargins(0, 0, 0, 0)
        filters.setSpacing(10)

        self.search_field = SearchField("Filter duplicates by name...")
        self.search_field.setMinimumWidth(220)
        self.search_input = self.search_field.line_edit
        filters.addWidget(self.search_field, 1)

        self.ext_filter = AppComboBox()
        self.ext_filter.addItems(
            ["All Types", "Images", "Videos", "Documents", "Archives", "Other"])
        self.ext_filter.setFixedWidth(140)
        filters.addWidget(self.ext_filter)

        self.size_filter = AppComboBox()
        self.size_filter.addItems(["Any Size", "> 1MB", "> 10MB", "> 100MB", "> 1GB"])
        self.size_filter.setFixedWidth(140)
        filters.addWidget(self.size_filter)

        self.scan_btn = AppButton("Find duplicates", icon_name="duplicates", variant="primary")
        self.scan_btn.clicked.connect(self._on_find_clicked)
        filters.addWidget(self.scan_btn)
        toolbar.body.addLayout(filters)
        self.content.addWidget(toolbar)

        self.tree = StyledTree(["File", "Size", "Location", "Hash", "Keep"])
        self.tree.setMinimumHeight(300)
        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3, 4):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.tree_card = Card(margins=(14, 12, 14, 12), spacing=0)
        self.tree_card.body.addWidget(self.tree)

        self.empty_state = EmptyState(
            "duplicates",
            "No duplicates to review",
            "Run a duplicate scan to locate files with identical content hashes.",
            "Find duplicates",
            self._on_find_clicked,
        )
        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(300)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.tree_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)

        footer = Card(card_id="footerBar", margins=(16, 10, 16, 10), spacing=0)
        footer_row = QHBoxLayout()
        footer_row.setContentsMargins(0, 0, 0, 0)
        footer_row.setSpacing(12)
        self.status_label = QLabel("No duplicates found yet")
        self.status_label.setObjectName("caption")
        self.status_label.setWordWrap(True)
        footer_row.addWidget(self.status_label, 1)
        self.delete_btn = AppButton(
            "Delete selected", icon_name="trash", variant="danger")
        self.delete_btn.clicked.connect(self._on_delete_clicked)
        footer_row.addWidget(self.delete_btn)
        footer.body.addLayout(footer_row)
        self.content.addWidget(footer)
        self.content.addStretch(1)

    def _on_find_clicked(self):
        query = self.search_input.text().strip()
        if query:
            self.status_label.setText(f'Ready to look for duplicates matching "{query}".')
        else:
            self.status_label.setText(
                "Duplicate scanning uses SHA-256 hashing. Preview results before deleting.")

    def _on_delete_clicked(self):
        self.status_label.setText(
            "Preview only: review duplicate groups before removing any files.")

    def on_activate(self):
        pass
