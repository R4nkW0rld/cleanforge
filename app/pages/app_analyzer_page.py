"""Application analyzer page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QHeaderView, QLabel, QStackedWidget
from PySide6.QtWidgets import QTreeWidgetItem

from app.pages.base_page import BasePage
from app.widgets.buttons import AppButton
from app.widgets.cards import Card
from app.widgets.common import EmptyState, SearchField, StyledTree


class AppAnalyzerPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._setup_ui()

    def _setup_ui(self):
        toolbar = Card(card_id="toolbarCard", margins=(16, 12, 16, 12), spacing=0)
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(10)

        self.search_field = SearchField("Search installed applications...")
        self.search_field.setMinimumWidth(240)
        self.search_field.textChanged.connect(self._apply_filter)
        self.search_input = self.search_field.line_edit
        row.addWidget(self.search_field, 1)

        self.refresh_btn = AppButton("Refresh", icon_name="refresh", variant="secondary")
        self.refresh_btn.clicked.connect(self._load_apps)
        row.addWidget(self.refresh_btn)
        toolbar.body.addLayout(row)
        self.content.addWidget(toolbar)

        self.tree = StyledTree(["Application", "Version", "Size", "Last Used", "Status"])
        self.tree.setMinimumHeight(360)
        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3, 4):
            header.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        self.tree_card = Card(margins=(14, 12, 14, 12), spacing=0)
        self.tree_card.body.addWidget(self.tree)

        self.empty_state = EmptyState(
            "apps",
            "No applications loaded",
            "Applications installed on this machine will appear here.",
            "Refresh",
            self._load_apps,
        )
        self.results_stack = QStackedWidget()
        self.results_stack.setMinimumHeight(360)
        self.results_stack.addWidget(self.empty_state)
        self.results_stack.addWidget(self.tree_card)
        self.results_stack.setCurrentWidget(self.empty_state)
        self.content.addWidget(self.results_stack)

        self.status_label = QLabel("Loading applications...")
        self.status_label.setObjectName("caption")
        self.content.addWidget(self.status_label)
        self.content.addStretch(1)

    def on_activate(self):
        self._load_apps()

    def _load_apps(self):
        try:
            platform = self.platform_detector.get_platform()
            apps = list(platform.get_installed_apps() or [])
        except Exception:
            apps = []

        self.tree.clear()
        for app in apps[:500]:
            item = QTreeWidgetItem([
                app.get("name", "Unknown"),
                app.get("version") or "—",
                app.get("size") or "—",
                app.get("last_used") or "—",
                "Installed",
            ])
            self.tree.addTopLevelItem(item)

        self.status_label.setText(f"Found {len(apps)} applications")
        if apps:
            self.results_stack.setCurrentWidget(self.tree_card)
        else:
            self.results_stack.setCurrentWidget(self.empty_state)
        self._apply_filter(self.search_field.text())

    def _apply_filter(self, text: str):
        query = (text or "").strip().lower()
        for index in range(self.tree.topLevelItemCount()):
            item = self.tree.topLevelItem(index)
            matches = not query or query in item.text(0).lower()
            item.setHidden(not matches)

    def _on_filter_text(self, text: str):
        self._apply_filter(text)
