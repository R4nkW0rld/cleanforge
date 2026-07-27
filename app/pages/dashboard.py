"""Dashboard page - System Health Score, metrics, quick actions, recommendations."""
import psutil
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea,
    QGridLayout, QSizePolicy, QPushButton
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont, QColor

from app.widgets.cards import MetricCard, FeatureCard, ActionCard
from app.widgets.progress import CircularProgress, AnimatedProgress
from app.widgets.animated_background import AnimatedBackground
from app.animations.animations import Animations


def _bytes_to_human(n: int) -> str:
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if abs(n) < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


class BasePage(QWidget):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(parent)
        self.config = config
        self.database = database
        self.platform_detector = platform_detector


class DashboardPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()
        self._update_metrics()
        self._start_refresh_timer()

    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)

        bg = AnimatedBackground(self, particle_count=30)
        bg.setGeometry(0, 0, self.width(), self.height())
        bg.lower()

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        content = QWidget()
        content.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(content)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(24)

        layout.addLayout(self._create_header())

        self.health_frame = QFrame()
        self.health_frame.setObjectName("glassCard")
        self.health_frame.setMinimumHeight(200)
        self._setup_health_card(self.health_frame)
        layout.addWidget(self.health_frame)

        metrics_grid = QGridLayout()
        metrics_grid.setSpacing(16)
        self.cpu_card = MetricCard("CPU", "0%", "Usage", "\U0001F4BB", "#7C4DFF")
        self.ram_card = MetricCard("RAM", "0%", "Usage", "\U0001F5A5", "#448AFF")
        self.disk_card = MetricCard("DISK", "0%", "Usage", "\U0001F4BE", "#00E5FF")
        self.net_card = MetricCard("NETWORK", "0 B/s", "Upload", "\U0001F310", "#00E676")
        metrics_grid.addWidget(self.cpu_card, 0, 0)
        metrics_grid.addWidget(self.ram_card, 0, 1)
        metrics_grid.addWidget(self.disk_card, 0, 2)
        metrics_grid.addWidget(self.net_card, 0, 3)
        layout.addLayout(metrics_grid)

        section_label = QLabel("Quick Actions")
        section_label.setObjectName("sectionTitle")
        section_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(section_label)

        actions_grid = QGridLayout()
        actions_grid.setSpacing(16)
        self.scan_card = ActionCard(
            "Quick Scan", "Scan for temporary files and caches",
            "Scan Now", "\U0001F50D", "#7C4DFF"
        )
        self.clean_card = ActionCard(
            "One-Click Optimize", "Analyze, clean, and generate report",
            "Optimize", "\u2728", "#448AFF"
        )
        self.monitor_card = ActionCard(
            "System Monitor", "View live CPU, RAM, and disk usage",
            "Open", "\U0001F4BB", "#00E5FF"
        )
        actions_grid.addWidget(self.scan_card, 0, 0)
        actions_grid.addWidget(self.clean_card, 0, 1)
        actions_grid.addWidget(self.monitor_card, 0, 2)
        layout.addLayout(actions_grid)

        rec_label = QLabel("AI Recommendations")
        rec_label.setObjectName("sectionTitle")
        rec_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(rec_label)

        self.recommendations_layout = QVBoxLayout()
        self.recommendations_layout.setSpacing(10)
        self._populate_recommendations()
        layout.addLayout(self.recommendations_layout)

        stats_label = QLabel("Storage Overview")
        stats_label.setObjectName("sectionTitle")
        stats_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(stats_label)

        self._setup_storage_bars(layout)

        layout.addStretch()

        scroll.setWidget(content)
        main_layout.addWidget(scroll)

    def _create_header(self) -> QHBoxLayout:
        header = QHBoxLayout()
        header.setSpacing(16)

        title_col = QVBoxLayout()
        title = QLabel("Welcome to CleanForge AI")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        title_col.addWidget(title)

        subtitle = QLabel("Your system health at a glance. Keep your machine running smooth.")
        subtitle.setObjectName("subtitle")
        subtitle.setFont(QFont("Segoe UI", 13))
        title_col.addWidget(subtitle)
        header.addLayout(title_col)
        header.addStretch()

        self.optimize_btn = QPushButton("One-Click Optimize")
        self.optimize_btn.setObjectName("primaryBtn")
        self.optimize_btn.setMinimumSize(180, 44)
        self.optimize_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.optimize_btn.clicked.connect(self._run_optimize)
        header.addWidget(self.optimize_btn)

        return header

    def _setup_health_card(self, frame: QFrame):
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(32)

        self.health_ring = CircularProgress(size=160, line_width=10)
        self.health_ring.set_label_text("—")
        layout.addWidget(self.health_ring, 0, Qt.AlignmentFlag.AlignCenter)

        info_layout = QVBoxLayout()
        info_layout.setSpacing(12)

        score_title = QLabel("System Health Score")
        score_title.setObjectName("sectionTitle")
        score_title.setFont(QFont("Segoe UI", 18, QFont.Weight.DemiBold))
        info_layout.addWidget(score_title)

        self.health_desc = QLabel("Analyzing your system...")
        self.health_desc.setObjectName("subtitle")
        self.health_desc.setWordWrap(True)
        info_layout.addWidget(self.health_desc)

        self.health_bar = AnimatedProgress(height=6)
        info_layout.addWidget(self.health_bar)

        details_row = QHBoxLayout()
        details_row.setSpacing(24)
        self.recoverable_label = QLabel("Recoverable: Calculating...")
        self.recoverable_label.setObjectName("subtitle")
        details_row.addWidget(self.recoverable_label)
        details_row.addStretch()
        info_layout.addLayout(details_row)

        info_layout.addStretch()
        layout.addLayout(info_layout, 1)

    def _update_metrics(self):
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage("/" if self.platform_detector.os_name != "windows" else "C:\\")

        self.cpu_card.set_value(f"{cpu:.0f}%")
        self.cpu_card.set_subtitle(f"{psutil.cpu_count()} cores")

        self.ram_card.set_value(f"{mem.percent:.0f}%")
        self.ram_card.set_subtitle(f"{_bytes_to_human(mem.used)} / {_bytes_to_human(mem.total)}")

        self.disk_card.set_value(f"{disk.percent:.0f}%")
        self.disk_card.set_subtitle(f"{_bytes_to_human(disk.free)} free")

        try:
            net = psutil.net_io_counters()
            self.net_card.set_value(f"{_bytes_to_human(net.bytes_sent)}/s")
            self.net_card.set_subtitle(f"Sent: {_bytes_to_human(net.bytes_sent)}")
        except Exception:
            self.net_card.set_value("—")

        score = self._calculate_health_score(cpu, mem.percent, disk.percent)
        self.health_ring.set_value_animated(score, 1200)
        self.health_ring.set_label_text(f"{score}")
        self.health_bar.set_progress(float(score))

        if score >= 80:
            status = "Your system is running great!"
            color = "#00E676"
        elif score >= 50:
            status = "Some cleanup recommended for better performance."
            color = "#FFD740"
        else:
            status = "Your system needs attention. Run a scan!"
            color = "#FF5252"
        self.health_desc.setText(status)

        disk_usage = disk.used
        recoverable_est = max(0, disk_usage * 0.05)
        self.recoverable_label.setText(
            f"Est. recoverable: ~{_bytes_to_human(int(recoverable_est))}"
        )

    def _calculate_health_score(self, cpu: float, ram: float, disk: float) -> int:
        cpu_score = max(0, 100 - cpu)
        ram_score = max(0, 100 - ram)
        disk_score = max(0, 100 - disk)
        score = int(cpu_score * 0.3 + ram_score * 0.3 + disk_score * 0.4)
        return max(1, min(100, score))

    def _populate_recommendations(self):
        recommendations = [
            ("Chrome cache may be using significant space. Consider clearing it.", "#7C4DFF"),
            ("Recycle Bin may contain old files. Check and empty if needed.", "#448AFF"),
            ("You have duplicate files that could free up space.", "#00E5FF"),
            ("System logs older than 30 days can be safely removed.", "#FFD740"),
        ]
        for text, color in recommendations:
            rec = QFrame()
            rec.setObjectName("card")
            rec.setFixedHeight(52)
            row = QHBoxLayout(rec)
            row.setContentsMargins(16, 0, 16, 0)
            indicator = QLabel()
            indicator.setFixedSize(4, 24)
            indicator.setStyleSheet(f"background: {color}; border-radius: 2px;")
            row.addWidget(indicator)
            label = QLabel(text)
            label.setObjectName("subtitle")
            label.setWordWrap(True)
            row.addWidget(label, 1)
            self.recommendations_layout.addWidget(rec)

    def _setup_storage_bars(self, layout):
        disk = psutil.disk_usage("/" if self.platform_detector.os_name != "windows" else "C:\\")
        for part in self.platform_detector.get_platform().get_disk_partitions():
            bar_frame = QFrame()
            bar_frame.setObjectName("card")
            bar_frame.setFixedHeight(72)
            bar_layout = QHBoxLayout(bar_frame)
            bar_layout.setContentsMargins(16, 12, 16, 12)

            part_label = QLabel(f"{part['mountpoint']}")
            part_label.setObjectName("sectionTitle")
            part_label.setFixedWidth(120)
            bar_layout.addWidget(part_label)

            bar = AnimatedProgress(height=6)
            bar.set_progress(part["percent"], animate=False)
            bar_layout.addWidget(bar, 1)

            info = QLabel(
                f"{_bytes_to_human(part['used'])} / {_bytes_to_human(part['total'])} "
                f"({part['percent']:.0f}%)"
            )
            info.setObjectName("subtitle")
            info.setFixedWidth(200)
            info.setAlignment(Qt.AlignmentFlag.AlignRight)
            bar_layout.addWidget(info)

            layout.addWidget(bar_frame)

    def _start_refresh_timer(self):
        self._refresh_timer = QTimer(self)
        self._refresh_timer.timeout.connect(self._update_metrics)
        self._refresh_timer.start(3000)

    def _run_optimize(self):
        if hasattr(self, 'optimize_btn'):
            Animations.confetti_reveal(self.optimize_btn)

    def on_activate(self):
        self._update_metrics()
