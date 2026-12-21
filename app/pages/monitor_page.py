"""System monitor page with live resource cards and process table."""
import time

import psutil
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QGridLayout, QHeaderView, QTreeWidgetItem

from app.pages.base_page import BasePage
from app.widgets.cards import Card, MetricCard
from app.widgets.common import Badge, StyledTree, make_section_header


def _bytes_to_human(n: float) -> str:
    n = float(n)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if abs(n) < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


class MonitorPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent, scrollable=True)
        self._last_disk_io = None
        self._last_net_io = None
        self._last_io_time = None
        self._setup_ui()
        self._start_monitoring()

    def _setup_ui(self):
        header = make_section_header(
            "Live Resources", "Refreshes every 2 seconds", Badge("Live", "success"))
        self.content.addWidget(header)

        grid = QGridLayout()
        grid.setContentsMargins(0, 0, 0, 0)
        grid.setHorizontalSpacing(16)
        grid.setVerticalSpacing(16)

        self.cpu_card = MetricCard("CPU", "—", "", icon_name="cpu", accent="accent",
                                   show_progress=True)
        self.ram_card = MetricCard("RAM", "—", "", icon_name="ram", accent="accent2",
                                   show_progress=True)
        self.swap_card = MetricCard("Swap", "—", "", icon_name="storage", accent="cyan",
                                    show_progress=True)
        self.disk_card = MetricCard("Disk I/O", "0 B/s", "", icon_name="disk",
                                    accent="success")
        self.net_card = MetricCard("Network", "0 B/s", "", icon_name="network",
                                   accent="warning")
        self.proc_card = MetricCard("Processes", "0", "Running", icon_name="apps",
                                    accent="pink")
        self.metric_cards = [
            self.cpu_card, self.ram_card, self.swap_card,
            self.disk_card, self.net_card, self.proc_card,
        ]
        for index, card in enumerate(self.metric_cards):
            grid.addWidget(card, index // 3, index % 3)
        for col in range(3):
            grid.setColumnStretch(col, 1)
        self.content.addLayout(grid)

        table_header = make_section_header(
            "Top Processes", "Highest CPU consumers right now")
        self.content.addWidget(table_header)

        table_card = Card(margins=(12, 10, 12, 10), spacing=0)
        self.proc_tree = StyledTree(["Process", "PID", "CPU %", "Memory %", "Status"])
        self.proc_tree.setMinimumHeight(320)
        header_view = self.proc_tree.header()
        header_view.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        for col in (1, 2, 3, 4):
            header_view.setSectionResizeMode(col, QHeaderView.ResizeMode.ResizeToContents)
        table_card.body.addWidget(self.proc_tree)
        self.content.addWidget(table_card)
        self.content.addStretch(1)

    def _start_monitoring(self):
        psutil.cpu_percent(interval=None)
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._update)
        self._timer.start(2000)
        self._update()

    def _update(self):
        try:
            cpu = psutil.cpu_percent(interval=None)
            mem = psutil.virtual_memory()
            swap = psutil.swap_memory()
            now = time.monotonic()
            elapsed = max(0.001, now - self._last_io_time) if self._last_io_time else 1.0

            self.cpu_card.set_value(f"{cpu:.0f}%")
            self.cpu_card.set_progress(cpu)
            try:
                freq = psutil.cpu_freq()
                freq_text = f" @ {freq.current / 1000:.1f} GHz" if freq and freq.current else ""
            except Exception:
                freq_text = ""
            self.cpu_card.set_subtitle(f"{psutil.cpu_count() or 1} cores{freq_text}")

            self.ram_card.set_value(f"{mem.percent:.0f}%")
            self.ram_card.set_progress(mem.percent)
            self.ram_card.set_subtitle(
                f"{_bytes_to_human(mem.used)} / {_bytes_to_human(mem.total)}")

            self.swap_card.set_value(f"{swap.percent:.0f}%")
            self.swap_card.set_progress(swap.percent)
            self.swap_card.set_subtitle(
                f"{_bytes_to_human(swap.used)} / {_bytes_to_human(swap.total)}")

            try:
                disk_io = psutil.disk_io_counters()
                if disk_io is not None:
                    total_io = disk_io.read_bytes + disk_io.write_bytes
                    if self._last_disk_io is not None:
                        rate = max(0.0, (total_io - self._last_disk_io) / elapsed)
                    else:
                        rate = 0.0
                    self._last_disk_io = total_io
                    self.disk_card.set_value(f"{_bytes_to_human(rate)}/s")
                    self.disk_card.set_subtitle(
                        f"Read {_bytes_to_human(disk_io.read_bytes)} · "
                        f"Write {_bytes_to_human(disk_io.write_bytes)}")
                else:
                    self.disk_card.set_value("—")
                    self.disk_card.set_subtitle("No disk I/O data")
            except Exception:
                self.disk_card.set_value("—")
                self.disk_card.set_subtitle("Unavailable")

            try:
                net = psutil.net_io_counters()
                total_net = net.bytes_sent + net.bytes_recv
                if self._last_net_io is not None:
                    net_rate = max(0.0, (total_net - self._last_net_io) / elapsed)
                else:
                    net_rate = 0.0
                self._last_net_io = total_net
                self.net_card.set_value(f"{_bytes_to_human(net_rate)}/s")
                self.net_card.set_subtitle(
                    f"Sent {_bytes_to_human(net.bytes_sent)} · "
                    f"Recv {_bytes_to_human(net.bytes_recv)}")
            except Exception:
                self.net_card.set_value("—")
                self.net_card.set_subtitle("Unavailable")
            self._last_io_time = now

            procs = list(psutil.process_iter(
                ["pid", "name", "cpu_percent", "memory_percent", "status"]))
            self.proc_card.set_value(str(len(procs)))
            procs.sort(key=lambda p: p.info.get("cpu_percent", 0) or 0, reverse=True)

            self.proc_tree.setUpdatesEnabled(False)
            self.proc_tree.clear()
            for proc in procs[:12]:
                info = proc.info
                item = QTreeWidgetItem([
                    info.get("name") or "?",
                    str(info.get("pid", 0)),
                    f"{(info.get('cpu_percent') or 0):.1f}",
                    f"{(info.get('memory_percent') or 0):.1f}",
                    str(info.get("status") or "—").title(),
                ])
                item.setTextAlignment(1, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
                self.proc_tree.addTopLevelItem(item)
            self.proc_tree.setUpdatesEnabled(True)
        except Exception:
            pass

    def on_activate(self):
        self._update()
