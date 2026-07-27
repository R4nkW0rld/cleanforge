"""Settings page."""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QCheckBox,
    QComboBox, QSlider, QLineEdit, QScrollArea
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

from app.pages.dashboard import BasePage


class SettingsPage(BasePage):
    def __init__(self, config, database, platform_detector, parent=None):
        super().__init__(config, database, platform_detector, parent)
        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 20, 28, 28)
        layout.setSpacing(20)

        title = QLabel("Settings")
        title.setObjectName("title")
        title.setFont(QFont("Segoe UI", 22, QFont.Weight.Bold))
        layout.addWidget(title)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        container = QWidget()
        container.setStyleSheet("background: transparent;")
        settings_layout = QVBoxLayout(container)
        settings_layout.setSpacing(16)

        sections = [
            ("Appearance", [
                ("Theme", "combo", ["Dark", "Light", "System"], 0),
                ("Animations", "checkbox", True),
                ("Animation Speed", "slider", (0.5, 2.0, 1.0)),
                ("Compact Mode", "checkbox", False),
            ]),
            ("Scan & Clean", [
                ("Safe Mode", "checkbox", True),
                ("Move to Trash", "checkbox", True),
                ("Auto Clean Interval", "combo", ["Weekly", "Bi-weekly", "Monthly"], 0),
                ("Exclude Paths", "text", ""),
                ("Scan on Startup", "checkbox", False),
            ]),
            ("Notifications", [
                ("Enable Notifications", "checkbox", True),
                ("Large File Alert (MB)", "text", "500"),
                ("Downloads Alert (GB)", "text", "15"),
            ]),
            ("Performance", [
                ("Performance Mode", "combo", ["Balanced", "Gaming", "Creator", "Work"], 0),
                ("Background Scanning", "checkbox", True),
                ("Max CPU Usage (%)", "text", "25"),
            ]),
            ("Advanced", [
                ("Debug Logging", "checkbox", False),
                ("Crash Reporting", "checkbox", True),
                ("Auto Updates", "checkbox", True),
            ]),
        ]

        for section_name, items in sections:
            section_frame = QFrame()
            section_frame.setObjectName("glassCard")
            section_layout = QVBoxLayout(section_frame)
            section_layout.setSpacing(12)

            section_title = QLabel(section_name)
            section_title.setObjectName("sectionTitle")
            section_title.setFont(QFont("Segoe UI", 16, QFont.Weight.DemiBold))
            section_layout.addWidget(section_title)

            for item in items:
                label_text, widget_type, *args = item
                row = QHBoxLayout()
                row.setSpacing(12)

                lbl = QLabel(label_text)
                lbl.setFixedWidth(220)
                row.addWidget(lbl)
                row.addStretch()

                if widget_type == "checkbox":
                    cb = QCheckBox()
                    cb.setChecked(args[0] if args else False)
                    row.addWidget(cb)
                elif widget_type == "combo":
                    combo = QComboBox()
                    combo.addItems(args[0])
                    combo.setFixedWidth(180)
                    combo.setCurrentIndex(args[1] if len(args) > 1 else 0)
                    row.addWidget(combo)
                elif widget_type == "slider":
                    slider = QSlider(Qt.Orientation.Horizontal)
                    slider.setFixedWidth(200)
                    slider.setRange(int(args[0][0] * 100), int(args[0][1] * 100))
                    slider.setValue(int(args[0][2] * 100))
                    row.addWidget(slider)
                elif widget_type == "text":
                    line = QLineEdit()
                    line.setText(args[0] if args else "")
                    line.setFixedWidth(180)
                    row.addWidget(line)

                section_layout.addLayout(row)

            settings_layout.addWidget(section_frame)

        settings_layout.addStretch()
        scroll.setWidget(container)
        layout.addWidget(scroll, 1)

    def on_activate(self):
        pass
