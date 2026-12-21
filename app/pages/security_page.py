"""Security dashboard page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from app.pages.base_page import BasePage
from app.widgets.cards import Card
from app.widgets.common import Badge, make_section_header
from app.widgets.icons import Icon, IconTile


CHECKS = [
    ("Firewall", "Active", True, "shield"),
    ("Disk Encryption", "Checking...", False, "lock"),
    ("OS Updates", "Up to date", True, "download"),
    ("Admin Privileges", "Standard user", True, "user"),
    ("Antivirus", "Not detected", False, "alert"),
    ("Secure Boot", "Checking...", False, "key"),
]

SUGGESTIONS = [
    "Keep your operating system updated for the latest security patches.",
    "Use a standard user account for daily tasks instead of admin.",
    "Enable disk encryption to protect data at rest.",
    "Consider installing antivirus software if not already present.",
]


class SecurityPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.check_cards = []
        self.suggestion_cards = []
        self._setup_ui()

    def _setup_ui(self):
        passed = sum(1 for check in CHECKS if check[2])
        to_review = len(CHECKS) - passed

        banner = Card(card_id="accentCard", margins=(18, 16, 18, 16), spacing=0)
        banner_row = QHBoxLayout()
        banner_row.setContentsMargins(0, 0, 0, 0)
        banner_row.setSpacing(12)
        banner_row.addWidget(IconTile("security", role="success", size=40, icon_size=20))
        banner_col = QVBoxLayout()
        banner_col.setContentsMargins(0, 0, 0, 0)
        banner_col.setSpacing(2)
        banner_title = QLabel("Security posture")
        banner_title.setObjectName("sectionTitle")
        banner_col.addWidget(banner_title)
        banner_desc = QLabel("A quick overview of key protections on this machine.")
        banner_desc.setObjectName("caption")
        banner_desc.setWordWrap(True)
        banner_col.addWidget(banner_desc)
        banner_row.addLayout(banner_col, 1)
        self.summary_badge = Badge(
            f"{passed} passed  ·  {to_review} to review",
            "warning" if to_review else "success",
        )
        banner_row.addWidget(self.summary_badge)
        banner.body.addLayout(banner_row)
        self.content.addWidget(banner)

        checks_grid = QGridLayout()
        checks_grid.setContentsMargins(0, 0, 0, 0)
        checks_grid.setHorizontalSpacing(14)
        checks_grid.setVerticalSpacing(14)
        for index, (name, status, ok, icon_name) in enumerate(CHECKS):
            card = Card(margins=(16, 12, 16, 12), spacing=0)
            card.setMinimumHeight(74)
            row = QHBoxLayout()
            row.setContentsMargins(0, 0, 0, 0)
            row.setSpacing(12)
            row.addWidget(IconTile(
                icon_name,
                role="success" if ok else "warning",
                size=38,
                icon_size=19,
            ))
            text_col = QVBoxLayout()
            text_col.setContentsMargins(0, 0, 0, 0)
            text_col.setSpacing(2)
            title = QLabel(name)
            title.setObjectName("cardTitle")
            text_col.addWidget(title)
            detail = QLabel(status)
            detail.setObjectName("caption")
            text_col.addWidget(detail)
            row.addLayout(text_col, 1)
            indicator = Badge("OK", "success") if ok else Badge("Review", "warning")
            row.addWidget(indicator, 0, Qt.AlignmentFlag.AlignVCenter)
            card.body.addLayout(row)

            self.check_cards.append(card)
            checks_grid.addWidget(card, index // 2, index % 2)
            checks_grid.setColumnStretch(index % 2, 1)
        self.content.addLayout(checks_grid)

        self.content.addWidget(make_section_header(
            "Security Suggestions",
            "Practical steps to keep your system protected",
        ))
        suggestions_box = QWidget()
        suggestions_layout = QVBoxLayout(suggestions_box)
        suggestions_layout.setContentsMargins(0, 0, 0, 0)
        suggestions_layout.setSpacing(10)
        for suggestion in SUGGESTIONS:
            row_widget = QFrame()
            row_widget.setObjectName("softCard")
            row = QHBoxLayout(row_widget)
            row.setContentsMargins(14, 10, 14, 10)
            row.setSpacing(10)
            row.addWidget(Icon("check_circle", 16, role="accent_text"))
            label = QLabel(suggestion)
            label.setObjectName("cardSubtitle")
            label.setWordWrap(True)
            row.addWidget(label, 1)
            suggestions_layout.addWidget(row_widget)
            self.suggestion_cards.append(row_widget)
        self.content.addWidget(suggestions_box)
        self.content.addStretch(1)

    def on_activate(self):
        pass
