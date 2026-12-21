"""Report generator page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QVBoxLayout

from app.pages.base_page import BasePage
from app.widgets.cards import Card
from app.widgets.common import EmptyState, make_section_header
from app.widgets.icons import Icon, IconTile


FORMAT_SPECS = [
    ("PDF", "reports", "accent", "Detailed printable report"),
    ("HTML", "code", "accent2", "Shareable browser report"),
    ("CSV", "table", "cyan", "Spreadsheet-friendly data"),
    ("JSON", "braces", "warning", "Machine-readable export"),
    ("TXT", "file_text", "success", "Plain text summary"),
]


class ReportsPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.format_cards = {}
        self._setup_ui()

    def _setup_ui(self):
        self.content.addWidget(make_section_header(
            "Export Formats",
            "Generate detailed reports of scans, cleanups and system health.",
        ))

        formats_grid = QGridLayout()
        formats_grid.setContentsMargins(0, 0, 0, 0)
        formats_grid.setHorizontalSpacing(12)
        formats_grid.setVerticalSpacing(12)
        for index, (name, icon_name, accent, desc_text) in enumerate(FORMAT_SPECS):
            card = Card(interactive=True, margins=(16, 16, 16, 14), spacing=8)
            card.setMinimumHeight(140)
            top = QHBoxLayout()
            top.setContentsMargins(0, 0, 0, 0)
            top.setSpacing(8)
            top.addWidget(IconTile(icon_name, role=accent, size=38, icon_size=18))
            top.addStretch(1)
            top.addWidget(Icon("arrow_right", 15, role="text_muted"))
            card.body.addLayout(top)

            title = QLabel(name)
            title.setObjectName("cardTitle")
            card.body.addWidget(title)
            desc = QLabel(desc_text)
            desc.setObjectName("caption")
            desc.setWordWrap(True)
            card.body.addWidget(desc)
            card.body.addStretch(1)
            card.clicked.connect(lambda fmt=name: self._prepare(fmt))
            self.format_cards[name] = card
            formats_grid.addWidget(card, 0, index)
            formats_grid.setColumnStretch(index, 1)
        self.content.addLayout(formats_grid)

        self.status_label = QLabel("Choose a format to prepare a report.")
        self.status_label.setObjectName("caption")
        self.content.addWidget(self.status_label)

        self.content.addWidget(make_section_header(
            "Recent Reports",
            "Generated report history will appear here",
        ))
        self.empty_state = EmptyState(
            "reports",
            "No reports generated yet",
            "Choose a format above to create your first system report.",
        )
        self.content.addWidget(self.empty_state)
        self.content.addStretch(1)

    def _prepare(self, fmt_name: str):
        self.status_label.setText(
            f"{fmt_name} report selected. Generate a report from your latest scan or cleanup.")

    def on_activate(self):
        pass
