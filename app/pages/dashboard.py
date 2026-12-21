"""Dashboard page - system health, live metrics, actions and storage overview."""
from collections import deque
import time

import psutil
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QFrame, QGridLayout, QHBoxLayout, QLabel, QSizePolicy, QVBoxLayout, QWidget,
)

from app.pages.base_page import BasePage
from app.widgets.cards import ActionCard, Card, MetricCard
from app.widgets.common import Badge, Divider, make_section_header
from app.widgets.icons import Icon, IconTile
from app.widgets.progress import AnimatedProgress, CircularProgress


def _bytes_to_human(n: float) -> str:
    n = float(n)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if abs(n) < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


class DashboardPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._history = {
            "cpu": deque(maxlen=32),
            "ram": deque(maxlen=32),
            "disk": deque(maxlen=32),
            "net": deque(maxlen=32),
        }
        self._last_net = None
        self._last_net_time = None
        self._first_metrics = True
        self._setup_ui()
        self._update_metrics()
        self._start_refresh_timer()

    # ------------------------------------------------------------------ layout
    def _setup_ui(self):
        metrics_grid = QGridLayout()
        metrics_grid.setContentsMargins(0, 0, 0, 0)
        metrics_grid.setHorizontalSpacing(16)
        metrics_grid.setVerticalSpacing(16)

        self.cpu_card = MetricCard("CPU", "0%", "", icon_name="cpu", accent="accent",
                                   show_sparkline=True)
        self.ram_card = MetricCard("RAM", "0%", "", icon_name="ram", accent="accent2",
                                   show_sparkline=True)
        self.disk_card = MetricCard("Disk", "0%", "", icon_name="disk", accent="cyan",
                                    show_sparkline=True)
        self.net_card = MetricCard("Network", "0 B/s", "", icon_name="network",
                                   accent="success", show_sparkline=True)
        self.metric_cards = [self.cpu_card, self.ram_card, self.disk_card, self.net_card]
        for col, card in enumerate(self.metric_cards):
            metrics_grid.addWidget(card, 0, col)
            metrics_grid.setColumnStretch(col, 1)
        self.content.addLayout(metrics_grid)

        self.hero_card = self._build_health_card()
        self.content.addWidget(self.hero_card)

        actions_header = make_section_header(
            "Quick Actions", "Jump into the most common CleanForge workflows")
        self.content.addWidget(actions_header)

        actions_grid = QGridLayout()
        actions_grid.setContentsMargins(0, 0, 0, 0)
        actions_grid.setHorizontalSpacing(16)
        actions_grid.setVerticalSpacing(16)
        self.scan_card = ActionCard(
            "Temp Scanner", "Scan temporary files, caches and leftover junk.",
            "Run scan", icon_name="scanner", accent="accent",
            on_click=lambda: self.navigate("scanner"))
        self.clean_card = ActionCard(
            "Smart Cleaner", "Review safe categories and choose what to clean.",
            "Open cleaner", icon_name="cleaner", accent="accent2",
            on_click=lambda: self.navigate("cleaner"))
        self.monitor_card = ActionCard(
            "System Monitor", "Watch live CPU, memory, disk and network activity.",
            "View monitor", icon_name="monitor", accent="cyan",
            on_click=lambda: self.navigate("monitor"))
        for col, card in enumerate([self.scan_card, self.clean_card, self.monitor_card]):
            actions_grid.addWidget(card, 0, col)
            actions_grid.setColumnStretch(col, 1)
        self.content.addLayout(actions_grid)

        rec_header = make_section_header(
            "AI Recommendations", "Suggestions based on your current system state",
            Badge("4 insights", "accent"))
        self.content.addWidget(rec_header)

        rec_grid = QGridLayout()
        rec_grid.setContentsMargins(0, 0, 0, 0)
        rec_grid.setHorizontalSpacing(14)
        rec_grid.setVerticalSpacing(14)
        self.recommendation_cards = []
        recommendations = [
            ("Browser cache", "Browser caches can grow to several gigabytes. Review them in Smart Cleaner.",
             "globe", "accent", "cleaner"),
            ("Trash & temp files", "Temporary folders and trash may hold files you no longer need.",
             "trash", "accent2", "scanner"),
            ("Duplicate files", "Find repeated files and keep the copy you want to preserve.",
             "duplicates", "cyan", "duplicates"),
            ("Old system logs", "Logs older than 30 days can usually be reviewed and safely removed.",
             "file_text", "warning", "cleaner"),
        ]
        for index, (title, desc, icon_name, accent, target) in enumerate(recommendations):
            card = self._recommendation_card(title, desc, icon_name, accent, target)
            self.recommendation_cards.append(card)
            rec_grid.addWidget(card, index // 2, index % 2)
            rec_grid.setColumnStretch(index % 2, 1)
        self.content.addLayout(rec_grid)

        storage_header = make_section_header(
            "Storage Overview", "Usage across mounted partitions")
        self.content.addWidget(storage_header)
        self.storage_card = self._build_storage_card()
        self.content.addWidget(self.storage_card)
        self.content.addStretch(1)

    def _build_health_card(self) -> QFrame:
        card = QFrame()
        card.setObjectName("heroCard")
        layout = QHBoxLayout(card)
        layout.setContentsMargins(24, 22, 24, 22)
        layout.setSpacing(24)

        self.health_ring = CircularProgress(size=148, line_width=12)
        self.health_ring.set_caption("of 100")
        layout.addWidget(self.health_ring, 0, Qt.AlignmentFlag.AlignVCenter)

        info = QVBoxLayout()
        info.setContentsMargins(0, 0, 0, 0)
        info.setSpacing(8)

        header_row = QHBoxLayout()
        header_row.setContentsMargins(0, 0, 0, 0)
        header_row.setSpacing(10)
        eyebrow = QLabel("SYSTEM HEALTH")
        eyebrow.setObjectName("heroEyebrow")
        header_row.addWidget(eyebrow)
        self.health_badge = Badge("Analyzing", "muted")
        header_row.addWidget(self.health_badge)
        header_row.addStretch(1)
        info.addLayout(header_row)

        self.health_desc = QLabel("Analyzing your system...")
        self.health_desc.setObjectName("subtitle")
        self.health_desc.setWordWrap(True)
        info.addWidget(self.health_desc)

        self.health_bar = AnimatedProgress(height=6)
        info.addWidget(self.health_bar)

        footer = QHBoxLayout()
        footer.setContentsMargins(0, 0, 0, 0)
        hint = QLabel("Health score combines CPU, memory and disk pressure.")
        hint.setObjectName("caption")
        hint.setWordWrap(True)
        footer.addWidget(hint, 1)
        info.addLayout(footer)
        info.addStretch(1)
        layout.addLayout(info, 1)

        layout.addWidget(Divider("v"))

        estimate = QFrame()
        estimate.setObjectName("softCard")
        estimate.setFixedWidth(206)
        est_layout = QVBoxLayout(estimate)
        est_layout.setContentsMargins(16, 14, 16, 14)
        est_layout.setSpacing(4)
        est_layout.addWidget(IconTile("sparkles", role="accent", size=34, icon_size=18))
        est_layout.addSpacing(4)
        self.recoverable_label = QLabel("Recoverable estimate")
        self.recoverable_label.setObjectName("caption")
        est_layout.addWidget(self.recoverable_label)
        self.recovery_value = QLabel("—")
        self.recovery_value.setObjectName("heroRecovered")
        est_layout.addWidget(self.recovery_value)
        est_sub = QLabel("space to review safely")
        est_sub.setObjectName("caption")
        est_sub.setWordWrap(True)
        est_layout.addWidget(est_sub)
        est_layout.addStretch(1)
        layout.addWidget(estimate, 0, Qt.AlignmentFlag.AlignVCenter)
        return card

    def _recommendation_card(self, title: str, desc: str, icon_name: str,
                             accent: str, target_page: str) -> Card:
        card = Card(interactive=True, margins=(16, 14, 16, 14), spacing=8)
        card.setMinimumHeight(92)
        card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        top = QHBoxLayout()
        top.setContentsMargins(0, 0, 0, 0)
        top.setSpacing(10)
        top.addWidget(IconTile(icon_name, role=accent, size=36, icon_size=18))
        title_label = QLabel(title)
        title_label.setObjectName("cardTitle")
        top.addWidget(title_label, 0, Qt.AlignmentFlag.AlignVCenter)
        top.addStretch(1)
        top.addWidget(Icon("chevron_right", 16, role="text_muted"))
        card.body.addLayout(top)

        desc_label = QLabel(desc)
        desc_label.setObjectName("cardSubtitle")
        desc_label.setWordWrap(True)
        card.body.addWidget(desc_label)
        card.clicked.connect(lambda page=target_page: self.navigate(page))
        return card

    def _build_storage_card(self) -> Card:
        card = Card(margins=(20, 18, 20, 18), spacing=14)
        platform = self.platform_detector.get_platform()
        partitions = platform.get_disk_partitions()
        if not partitions:
            root = "C:\\" if self.platform_detector.os_name == "windows" else "/"
            try:
                usage = psutil.disk_usage(root)
                partitions = [{
                    "mountpoint": root,
                    "fstype": "disk",
                    "total": usage.total,
                    "used": usage.used,
                    "free": usage.free,
                    "percent": usage.percent,
                }]
            except Exception:
                partitions = []

        self.partition_rows = []
        if not partitions:
            label = QLabel("No mounted partitions were detected.")
            label.setObjectName("caption")
            card.body.addWidget(label)
            return card

        for part in partitions:
            row_widget = QWidget()
            row_layout = QVBoxLayout(row_widget)
            row_layout.setContentsMargins(0, 0, 0, 0)
            row_layout.setSpacing(7)

            top = QHBoxLayout()
            top.setContentsMargins(0, 0, 0, 0)
            top.setSpacing(8)
            mount = QLabel(part.get("mountpoint", "/"))
            mount.setObjectName("cardTitle")
            top.addWidget(mount)
            fstype = part.get("fstype") or ""
            if fstype:
                fs_label = QLabel(fstype)
                fs_label.setObjectName("caption")
                top.addWidget(fs_label)
            top.addStretch(1)
            info = QLabel(
                f"{_bytes_to_human(part['used'])} of {_bytes_to_human(part['total'])}  ·  "
                f"{part['percent']:.0f}% used"
            )
            info.setObjectName("caption")
            top.addWidget(info)
            row_layout.addLayout(top)

            bar = AnimatedProgress(height=6)
            bar.set_progress(part["percent"], animate=False)
            row_layout.addWidget(bar)
            card.body.addWidget(row_widget)
            self.partition_rows.append((part, bar))
        return card

    # ------------------------------------------------------------------ metrics
    def _update_metrics(self):
        try:
            cpu = psutil.cpu_percent(interval=0.05 if self._first_metrics else None)
        except Exception:
            cpu = 0.0
        self._first_metrics = False

        mem = psutil.virtual_memory()
        root = "C:\\" if self.platform_detector.os_name == "windows" else "/"
        try:
            disk = psutil.disk_usage(root)
        except Exception:
            disk = None

        try:
            cpu_freq = psutil.cpu_freq()
        except Exception:
            cpu_freq = None
        cores = psutil.cpu_count() or 1
        cpu_sub = f"{cores} cores"
        if cpu_freq and cpu_freq.max:
            cpu_sub += f"  ·  {cpu_freq.max / 1000:.1f} GHz"
        self.cpu_card.set_value(f"{cpu:.0f}%")
        self.cpu_card.set_subtitle(cpu_sub)

        self.ram_card.set_value(f"{mem.percent:.0f}%")
        self.ram_card.set_subtitle(
            f"{_bytes_to_human(mem.used)} / {_bytes_to_human(mem.total)} used")

        if disk is not None:
            self.disk_card.set_value(f"{disk.percent:.0f}%")
            self.disk_card.set_subtitle(f"{_bytes_to_human(disk.free)} free")
        else:
            self.disk_card.set_value("—")
            self.disk_card.set_subtitle("Unavailable")

        net_rate = 0.0
        try:
            net = psutil.net_io_counters()
            now = time.monotonic()
            total_now = net.bytes_sent + net.bytes_recv
            if self._last_net is not None and self._last_net_time is not None:
                elapsed = max(0.001, now - self._last_net_time)
                net_rate = max(0.0, (total_now - self._last_net) / elapsed)
            self._last_net = total_now
            self._last_net_time = now
            self.net_card.set_value(f"{_bytes_to_human(net_rate)}/s")
            self.net_card.set_subtitle(
                f"Sent {_bytes_to_human(net.bytes_sent)}  ·  Recv {_bytes_to_human(net.bytes_recv)}")
        except Exception:
            self.net_card.set_value("—")
            self.net_card.set_subtitle("Unavailable")

        self._history["cpu"].append(cpu)
        self._history["ram"].append(mem.percent)
        self._history["disk"].append(disk.percent if disk is not None else 0.0)
        self._history["net"].append(net_rate / (1024 * 1024))
        self.cpu_card.set_history(list(self._history["cpu"]))
        self.ram_card.set_history(list(self._history["ram"]))
        self.disk_card.set_history(list(self._history["disk"]))
        self.net_card.set_history(list(self._history["net"]))

        disk_percent = disk.percent if disk is not None else 0.0
        score = self._calculate_health_score(cpu, mem.percent, disk_percent)
        self.health_ring.set_value_animated(score, 900)
        self.health_bar.set_progress(score, animate=False)

        if score >= 80:
            status = "Your system is running smoothly. Keep it this way with periodic scans."
            badge_text, tone = "Excellent", "success"
        elif score >= 50:
            status = "Some cleanup is recommended to keep performance and storage optimal."
            badge_text, tone = "Fair", "warning"
        else:
            status = "Your system is under pressure. Run a scan and clean safely."
            badge_text, tone = "Needs attention", "danger"
        self.health_desc.setText(status)
        self.health_badge.setText(badge_text)
        self.health_badge.set_tone(tone)

        if disk is not None:
            recoverable_est = max(0, disk.used * 0.05)
            self.recovery_value.setText(f"~{_bytes_to_human(recoverable_est)}")
        else:
            self.recovery_value.setText("—")

    def _calculate_health_score(self, cpu: float, ram: float, disk: float) -> int:
        cpu_score = max(0, 100 - cpu)
        ram_score = max(0, 100 - ram)
        disk_score = max(0, 100 - disk)
        score = int(cpu_score * 0.3 + ram_score * 0.3 + disk_score * 0.4)
        return max(1, min(100, score))

    def _start_refresh_timer(self):
        self._refresh_timer = QTimer(self)
        self._refresh_timer.timeout.connect(self._update_metrics)
        self._refresh_timer.start(3000)

    def on_activate(self):
        self._update_metrics()
