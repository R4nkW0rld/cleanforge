"""System timeline page."""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget,
)

from app.pages.base_page import BasePage
from app.widgets.cards import Card, MetricCard
from app.widgets.common import Badge, EmptyState, format_bytes, make_section_header
from app.widgets.icons import IconTile


class TimelinePage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self.timeline_rows = []
        self._setup_ui()

    def _setup_ui(self):
        stats = QGridLayout()
        stats.setContentsMargins(0, 0, 0, 0)
        stats.setHorizontalSpacing(16)
        stats.setVerticalSpacing(16)

        self.total_cleaned_card = MetricCard(
            "Total cleaned", "0 B", "Space recovered", icon_name="storage",
            accent="success")
        self.sessions_card = MetricCard(
            "Sessions", "0", "Cleanup sessions", icon_name="cleaner", accent="accent")
        self.achievements_card = MetricCard(
            "Achievements", "0", "Milestones unlocked", icon_name="check_circle",
            accent="warning")
        self.days_active_card = MetricCard(
            "Days active", "0", "Unique activity days", icon_name="timeline",
            accent="cyan")
        for col, card in enumerate((
                self.total_cleaned_card, self.sessions_card,
                self.achievements_card, self.days_active_card)):
            stats.addWidget(card, 0, col)
            stats.setColumnStretch(col, 1)
        self.content.addLayout(stats)

        self.content.addWidget(make_section_header(
            "Activity Timeline",
            "Cleaning and scan history stored in your local database",
        ))

        self.timeline_card = Card(margins=(18, 16, 18, 16), spacing=12)
        self.timeline_card.setMinimumHeight(220)
        self.timeline_empty = EmptyState(
            "timeline",
            "No activity recorded yet",
            "Run a scan or cleanup to start building your timeline.",
        )
        self.timeline_rows_container = QWidget()
        self.timeline_rows_layout = QVBoxLayout(self.timeline_rows_container)
        self.timeline_rows_layout.setContentsMargins(0, 0, 0, 0)
        self.timeline_rows_layout.setSpacing(8)
        self.timeline_empty.setVisible(True)
        self.timeline_rows_container.setVisible(False)
        self.timeline_card.body.addWidget(self.timeline_empty)
        self.timeline_card.body.addWidget(self.timeline_rows_container)
        self.content.addWidget(self.timeline_card)
        self.content.addStretch(1)

    @staticmethod
    def _format_time(timestamp: str) -> str:
        text = str(timestamp or "").replace("T", " ")
        return text[:16] if text else "—"

    def _clear_rows(self):
        while self.timeline_rows_layout.count():
            child = self.timeline_rows_layout.takeAt(0)
            widget = child.widget()
            if widget is not None:
                widget.deleteLater()
        self.timeline_rows.clear()

    def _refresh(self):
        try:
            clean_history = list(self.database.get_clean_history(limit=30) or [])
        except Exception:
            clean_history = []
        try:
            scan_history = list(self.database.get_scan_history(limit=30) or [])
        except Exception:
            scan_history = []
        try:
            achievements = list(self.database.get_achievements() or [])
        except Exception:
            achievements = []
        try:
            recovered = self.database.get_total_recovered() or 0
        except Exception:
            recovered = 0

        entries = []
        for entry in clean_history:
            entries.append({
                "kind": "clean",
                "timestamp": str(entry.get("timestamp") or ""),
                "title": entry.get("action") or "Cleanup",
                "detail": (
                    f"{int(entry.get('files_cleaned', 0) or 0)} files cleaned  ·  "
                    f"{format_bytes(entry.get('space_recovered', 0))} recovered"
                ),
            })
        for entry in scan_history:
            entries.append({
                "kind": "scan",
                "timestamp": str(entry.get("timestamp") or ""),
                "title": str(entry.get("scan_type") or "scan").replace("_", " ").title(),
                "detail": (
                    f"{int(entry.get('total_files', 0) or 0)} files  ·  "
                    f"{format_bytes(entry.get('total_size', 0))}"
                ),
            })
        entries.sort(key=lambda e: e["timestamp"], reverse=True)

        self.total_cleaned_card.set_value(format_bytes(recovered))
        self.sessions_card.set_value(str(len(clean_history)))
        self.achievements_card.set_value(str(len(achievements)))
        days = {entry["timestamp"][:10] for entry in entries if entry["timestamp"]}
        self.days_active_card.set_value(str(len(days)))

        self._clear_rows()
        if not entries:
            self.timeline_empty.setVisible(True)
            self.timeline_rows_container.setVisible(False)
            return

        self.timeline_empty.setVisible(False)
        self.timeline_rows_container.setVisible(True)
        for entry in entries[:12]:
            is_clean = entry["kind"] == "clean"
            row = QFrame()
            row.setObjectName("softCard")
            row_layout = QHBoxLayout(row)
            row_layout.setContentsMargins(14, 10, 14, 10)
            row_layout.setSpacing(12)
            row_layout.addWidget(IconTile(
                "cleaner" if is_clean else "scanner",
                role="success" if is_clean else "accent2",
                size=34,
                icon_size=17,
            ))

            text_col = QVBoxLayout()
            text_col.setContentsMargins(0, 0, 0, 0)
            text_col.setSpacing(1)
            title = QLabel(entry["title"])
            title.setObjectName("cardTitle")
            text_col.addWidget(title)
            detail = QLabel(entry["detail"])
            detail.setObjectName("caption")
            detail.setWordWrap(True)
            text_col.addWidget(detail)
            row_layout.addLayout(text_col, 1)

            time_label = QLabel(self._format_time(entry["timestamp"]))
            time_label.setObjectName("caption")
            row_layout.addWidget(time_label, 0, Qt.AlignmentFlag.AlignVCenter)

            badge = Badge("Cleanup" if is_clean else "Scan",
                          "success" if is_clean else "info")
            row_layout.addWidget(badge, 0, Qt.AlignmentFlag.AlignVCenter)

            self.timeline_rows_layout.addWidget(row)
            self.timeline_rows.append(row)

    def on_activate(self):
        self._refresh()
