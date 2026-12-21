"""Search page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QHeaderView, QLabel, QPushButton, QStackedWidget,
)

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import EmptyState, SearchField, StyledTree


class SearchPage(BasePage):
    PRESETS = ["*.tmp", "*.cache", "*.log", "*.bak", "*.old", "*.dmp"]

    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.preset_buttons = []
        self._setup_ui()

    def _setup_ui(self):
        toolbar = Card(card_id="toolbarCard", margins=(16, 14, 16, 14), spacing=12)

        self.search_input = SearchField("Enter pattern (e.g. *.tmp, *.cache)...")
        self.search_input.setMinimumHeight(38)
        self.search_input.returnPressed.connect(self._on_search)
        search_row = QHBoxLayout()
        search_row.setContentsMargins(0, 0, 0, 0)
        search_row.setSpacing(10)
        search_row.addWidget(self.search_input, 1)
        self.search_btn = AppButton("Search", icon_name="search", variant="primary")
        self.search_btn.clicked.connect(self._on_search)
        search_row.addWidget(self.search_btn)
        toolbar.body.addLayout(search_row)

        presets_row = QHBoxLayout()
        presets_row.setContentsMargins(0, 0, 0, 0)
        presets_row.setSpacing(8)
        preset_label = QLabel("PRESETS")
        preset_label.setObjectName("metricLabel")
        presets_row.addWidget(preset_label)
        for preset in self.PRESETS:
            btn = QPushButton(preset)
            btn.setObjectName("presetChip")
            btn.setFixedHeight(28)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda checked=False, p=preset: self.search_input.setText(p))
            presets_row.addWidget(btn)
            self.preset_buttons.append(btn)
        presets_row.addStretch(1)
        toolbar.body.addLayout(presets_row)
        self.content.addWidget(toolbar)

        self.tree = StyledTree(["File", "Size", "Location", "Modified"])
        self.tree.setMinimumHeight(320)
        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.tree_card = Card(margins=(14, 12, 14, 12), spacing=0)
        self.tree_card.body.addWidget(self.tree)

        self.empty_state = EmptyState(
            "search",
            "Start with a pattern",
            "Choose a preset or enter a file pattern such as *.tmp to find leftover files.",
        )
        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(320)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.tree_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)

        self.status_label = QLabel("Enter a search pattern to begin")
        self.status_label.setObjectName("caption")
        self.content.addWidget(self.status_label)
        self.content.addStretch(1)

    def _on_search(self):
        pattern = self.search_input.text().strip()
        if not pattern:
            self.status_label.setText("Enter a search pattern to begin")
            return
        self.status_label.setText(f"Searching for {pattern}...")

    def on_activate(self):
        pass
