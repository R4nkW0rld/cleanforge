"""System monitor page with live graphs."""
import psutil
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QScrollArea,
    QGridLayout, QTreeWidget, QTreeWidgetItem
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage
from app.widgets.progress import CircularProgress, AnimatedProgress
from app.widgets.cards import MetricCard


def _bytes_to_human(n):
    for u in ["B", "KB", "MB", "GB", "TB"]:
        if abs(n) < 1024:
            return f"{n:.1f} {u}"
        n /= 1024
    return f"{n:.1f} PB"


class MonitorPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()
        self._start_monitoring()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("System Monitor")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        desc = QLabel("Live system resource monitoring")
        desc.setObjectName("subtitle")
        layout.addWidget(desc)

        self.grid = QGridLayout()
        self.grid.setSpacing(16)

        self.cpu_card = MetricCard("CPU", "0%", "Processing power", "\U0001F4BB", "#7C4DFF")
        self.ram_card = MetricCard("RAM", "0%", "Memory usage", "\U0001F5A5", "#448AFF")
        self.swap_card = MetricCard("SWAP", "0%", "Swap usage", "\U0001F9E0", "#00E5FF")
        self.disk_card = MetricCard("DISK I/O", "0 B/s", "Read/Write", "\U0001F4BE", "#00E676")
        self.net_card = MetricCard("NETWORK", "0 B/s", "Total traffic", "\U0001F310", "#FFD740")
        self.proc_card = MetricCard("PROCESSES", "0", "Running", "\u2699\uFE0F", "#FF4081")

        self.grid.addWidget(self.cpu_card, 0, 0)
        self.grid.addWidget(self.ram_card, 0, 1)
        self.grid.addWidget(self.swap_card, 0, 2)
        self.grid.addWidget(self.disk_card, 1, 0)
        self.grid.addWidget(self.net_card, 1, 1)
        self.grid.addWidget(self.proc_card, 1, 2)
        layout.addLayout(self.grid)

        procs_label = QLabel("Top Processes")
        procs_label.setObjectName("sectionTitle")
        procs_label.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
        layout.addWidget(procs_label)

        self.proc_tree = QTreeWidget()
        self.proc_tree.setHeaderLabels(["Name", "PID", "CPU %", "Memory %", "Status"])
        self.proc_tree.setAlternatingRowColors(True)
        self.proc_tree.setRootIsDecorated(False)
        self.proc_tree.setAnimated(True)
        self.proc_tree.setMaximumHeight(300)
        layout.addWidget(self.proc_tree)

        layout.addStretch()

    def _start_monitoring(self):
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._update)
        self._timer.start(2000)
        self._update()

    def _update(self):
        try:
            cpu = psutil.cpu_percent(interval=0.1)
            mem = psutil.virtual_memory()
            swap = psutil.swap_memory()
            disk_io = psutil.disk_io_counters()
            net = psutil.net_io_counters()

            self.cpu_card.set_value(f"{cpu:.0f}%")
            self.cpu_card.set_subtitle(f"{psutil.cpu_count()} cores @ {psutil.cpu_freq().current:.0f}MHz" if psutil.cpu_freq() else "")

            self.ram_card.set_value(f"{mem.percent:.0f}%")
            self.ram_card.set_subtitle(f"{_bytes_to_human(mem.used)} / {_bytes_to_human(mem.total)}")

            self.swap_card.set_value(f"{swap.percent:.0f}%")
            self.swap_card.set_subtitle(f"{_bytes_to_human(swap.used)} / {_bytes_to_human(swap.total)}")

            if disk_io:
                io_rate = disk_io.read_bytes + disk_io.write_bytes
                self.disk_card.set_value(_bytes_to_human(io_rate) + "/s")

            self.net_card.set_value(_bytes_to_human(net.bytes_sent + net.bytes_recv))
            self.net_card.set_subtitle(f"Sent: {_bytes_to_human(net.bytes_sent)}")

            procs = list(psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent", "status"]))
            procs.sort(key=lambda p: p.info.get("cpu_percent", 0) or 0, reverse=True)
            self.proc_card.set_value(str(len(procs)))

            self.proc_tree.clear()
            for p in procs[:20]:
                info = p.info
                item = QTreeWidgetItem([
                    info.get("name", "?"),
                    str(info.get("pid", 0)),
                    f"{(info.get('cpu_percent', 0) or 0):.1f}",
                    f"{(info.get('memory_percent', 0) or 0):.1f}",
                    info.get("status", "?"),
                ])
                self.proc_tree.addTopLevelItem(item)

        except Exception:
            pass

    def on_activate(self):
        pass
