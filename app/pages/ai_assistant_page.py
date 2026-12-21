"""AI Assistant page - offline rule-based insights."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QVBoxLayout

from app.pages.base_page import BasePage
from app.widgets.cards import Card
from app.widgets.common import Badge, make_section_header
from app.widgets.icons import IconTile


INSIGHTS = [
    (
        "Storage Analysis",
        "Your Downloads folder contains approximately 15GB of data. "
        "Consider reviewing old installers and archives.",
        "files", "accent", "Review", "accent",
    ),
    (
        "Cache Cleanup",
        "Browser caches may be using 2-4GB of space. "
        "Clearing Chrome cache could recover significant storage.",
        "globe", "accent2", "Optimize", "info",
    ),
    (
        "Duplicate Files",
        "You may have duplicate files in your home directory. "
        "Run the Duplicate Finder to identify and remove them.",
        "duplicates", "cyan", "Check", "cyan",
    ),
    (
        "System Health",
        "Your RAM usage is elevated. Consider closing unused "
        "applications or upgrading memory if persistent.",
        "monitor", "warning", "Monitor", "warning",
    ),
    (
        "Maintenance",
        "Log files older than 30 days can be safely removed. "
        "Set up auto-clean rules for regular maintenance.",
        "trash", "success", "Plan", "success",
    ),
    (
        "Security",
        "Check for pending OS updates and verify disk encryption "
        "status in the Security Dashboard.",
        "lock", "pink", "Review", "danger",
    ),
]


class AIAssistantPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.insight_cards = []
        self._setup_ui()

    def _setup_ui(self):
        self.mode_badge = Badge("Offline mode", "cyan")
        self.content.addWidget(make_section_header(
            "Offline Insights",
            "Rule-based observations about your system. No data leaves your machine.",
            self.mode_badge,
        ))

        banner = Card(card_id="accentCard", margins=(18, 14, 18, 14), spacing=0)
        banner_row = QHBoxLayout()
        banner_row.setContentsMargins(0, 0, 0, 0)
        banner_row.setSpacing(12)
        banner_row.addWidget(IconTile("ai", role="accent", size=40, icon_size=20))
        banner_col = QVBoxLayout()
        banner_col.setContentsMargins(0, 0, 0, 0)
        banner_col.setSpacing(2)
        banner_title = QLabel("Local analysis")
        banner_title.setObjectName("sectionTitle")
        banner_col.addWidget(banner_title)
        banner_desc = QLabel(
            "Insights are generated locally from simple rules and system observations.")
        banner_desc.setObjectName("caption")
        banner_desc.setWordWrap(True)
        banner_col.addWidget(banner_desc)
        banner_row.addLayout(banner_col, 1)
        banner_row.addWidget(Badge("Private by design", "accent"))
        banner.body.addLayout(banner_row)
        self.content.addWidget(banner)

        insights_grid = QGridLayout()
        insights_grid.setContentsMargins(0, 0, 0, 0)
        insights_grid.setHorizontalSpacing(14)
        insights_grid.setVerticalSpacing(14)

        for index, (title_text, body, icon_name, accent, badge_text, tone) in enumerate(INSIGHTS):
            card = Card(margins=(18, 14, 18, 14), spacing=8)
            card.setMinimumHeight(140)
            top = QHBoxLayout()
            top.setContentsMargins(0, 0, 0, 0)
            top.setSpacing(10)
            top.addWidget(IconTile(icon_name, role=accent, size=38, icon_size=19))
            title = QLabel(title_text)
            title.setObjectName("cardTitle")
            top.addWidget(title, 0, Qt.AlignmentFlag.AlignVCenter)
            top.addStretch(1)
            top.addWidget(Badge(badge_text, tone), 0, Qt.AlignmentFlag.AlignVCenter)
            card.body.addLayout(top)

            desc = QLabel(body)
            desc.setObjectName("cardSubtitle")
            desc.setWordWrap(True)
            card.body.addWidget(desc)
            card.body.addStretch(1)

            self.insight_cards.append(card)
            insights_grid.addWidget(card, index // 2, index % 2)
            insights_grid.setColumnStretch(index % 2, 1)

        self.content.addLayout(insights_grid)
        self.content.addStretch(1)

    def on_activate(self):
        pass
