"""Shared UI primitives: badges, toggles, search field, tables, empty states."""
from PySide6.QtCore import (
    QEasingCurve, QEvent, QPropertyAnimation, QRectF, QSize, Qt, Property, Signal,
)
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPen
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QHeaderView, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QTreeWidget, QVBoxLayout, QWidget,
)

from app.themes.tokens import parse_color, theme_bus
from app.widgets.buttons import AppButton
from app.widgets.icons import Icon, IconTile


def repolish(widget: QWidget):
    widget.style().unpolish(widget)
    widget.style().polish(widget)
    widget.update()


def format_bytes(n: float) -> str:
    """Format a byte count into a human-friendly string."""
    n = float(n or 0)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if abs(n) < 1024:
            return f"{n:.1f} {unit}"
        n /= 1024
    return f"{n:.1f} PB"


class Badge(QLabel):
    def __init__(self, text: str, tone: str = "muted", parent=None):
        super().__init__(text, parent)
        self.setObjectName("badge")
        self.setProperty("tone", tone)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)

    def set_tone(self, tone: str):
        self.setProperty("tone", tone)
        repolish(self)


class Divider(QFrame):
    def __init__(self, orientation: str = "h", parent=None):
        super().__init__(parent)
        if orientation == "v":
            self.setObjectName("vDivider")
            self.setFixedWidth(1)
            self.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        else:
            self.setObjectName("hDivider")
            self.setFixedHeight(1)
            self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)


def make_section_header(title: str, subtitle: str = "", right_widget: QWidget | None = None) -> QWidget:
    holder = QWidget()
    row = QHBoxLayout(holder)
    row.setContentsMargins(0, 0, 0, 0)
    row.setSpacing(12)

    col = QVBoxLayout()
    col.setContentsMargins(0, 0, 0, 0)
    col.setSpacing(2)
    title_label = QLabel(title)
    title_label.setObjectName("sectionTitle")
    col.addWidget(title_label)
    if subtitle:
        sub = QLabel(subtitle)
        sub.setObjectName("sectionSubtitle")
        col.addWidget(sub)
    row.addLayout(col)
    row.addStretch(1)
    if right_widget is not None:
        row.addWidget(right_widget, 0, Qt.AlignmentFlag.AlignVCenter)
    return holder


class SearchField(QFrame):
    textChanged = Signal(str)
    returnPressed = Signal()

    def __init__(self, placeholder: str = "Search...", parent=None):
        super().__init__(parent)
        self.setObjectName("searchField")
        self.setMinimumHeight(38)
        self.setProperty("focused", False)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(11, 0, 11, 0)
        layout.setSpacing(8)

        self._icon = Icon("search", 16, role="text_muted")
        layout.addWidget(self._icon)

        self.line_edit = QLineEdit()
        self.line_edit.setObjectName("searchInput")
        self.line_edit.setPlaceholderText(placeholder)
        self.line_edit.textChanged.connect(self.textChanged.emit)
        self.line_edit.returnPressed.connect(self.returnPressed.emit)
        self.line_edit.installEventFilter(self)
        layout.addWidget(self.line_edit, 1)

    def eventFilter(self, obj, event):
        if obj is self.line_edit:
            if event.type() == QEvent.Type.FocusIn:
                self.setProperty("focused", True)
                repolish(self)
            elif event.type() == QEvent.Type.FocusOut:
                self.setProperty("focused", False)
                repolish(self)
        return super().eventFilter(obj, event)

    def text(self) -> str:
        return self.line_edit.text()

    def setText(self, text: str):
        self.line_edit.setText(text)

    def setPlaceholderText(self, text: str):
        self.line_edit.setPlaceholderText(text)


class StyledTree(QTreeWidget):
    def __init__(self, headers: list[str], parent=None, root_decorated: bool = False):
        super().__init__(parent)
        self.setHeaderLabels(headers)
        self.setRootIsDecorated(root_decorated)
        self.setAlternatingRowColors(False)
        self.setUniformRowHeights(True)
        self.setSelectionBehavior(QTreeWidget.SelectionBehavior.SelectRows)
        self.setSelectionMode(QTreeWidget.SelectionMode.SingleSelection)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setIndentation(12 if root_decorated else 0)
        self.setAnimated(False)
        self.setMouseTracking(True)
        self.setAllColumnsShowFocus(True)
        self.setIconSize(QSize(16, 16))
        header = self.header()
        if header is not None:
            header.setStretchLastSection(False)
            header.setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
            header.setHighlightSections(False)
            header.setSectionsClickable(True)
            header.setMinimumSectionSize(48)


class EmptyState(QFrame):
    def __init__(self, icon_name: str, title: str, description: str = "",
                 action_text: str | None = None, on_action=None, parent=None):
        super().__init__(parent)
        self.setObjectName("emptyState")
        self.title = title

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 28, 24, 28)
        layout.setSpacing(10)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        tile = IconTile(icon_name, role="neutral", size=52, icon_size=24)
        layout.addWidget(tile, 0, Qt.AlignmentFlag.AlignHCenter)

        self._title_label = QLabel(title)
        self._title_label.setObjectName("cardTitle")
        self._title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self._title_label)

        if description:
            self._desc_label = QLabel(description)
            self._desc_label.setObjectName("caption")
            self._desc_label.setWordWrap(True)
            self._desc_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._desc_label.setMaximumWidth(440)
            layout.addWidget(self._desc_label, 0, Qt.AlignmentFlag.AlignHCenter)

        if action_text and on_action is not None:
            btn = AppButton(action_text, icon_name="play", variant="primary")
            btn.clicked.connect(on_action)
            layout.addSpacing(6)
            layout.addWidget(btn, 0, Qt.AlignmentFlag.AlignHCenter)


class ToggleSwitch(QWidget):
    toggled = Signal(bool)

    def __init__(self, checked: bool = False, parent=None):
        super().__init__(parent)
        self._checked = bool(checked)
        self._position = 1.0 if checked else 0.0
        self._anim = None
        self.setFixedSize(42, 24)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def sizeHint(self) -> QSize:
        return QSize(42, 24)

    def isChecked(self) -> bool:
        return self._checked

    def get_position(self) -> float:
        return self._position

    def set_position(self, value: float):
        self._position = float(value)
        self.update()

    position = Property(float, get_position, set_position)

    def setChecked(self, checked: bool, animate: bool = True, emit: bool = False):
        checked = bool(checked)
        if self._anim is not None:
            self._anim.stop()
            self._anim = None
        changed = checked != self._checked
        self._checked = checked
        target = 1.0 if checked else 0.0
        if animate and self.isVisible():
            self._anim = QPropertyAnimation(self, b"position")
            self._anim.setDuration(140)
            self._anim.setStartValue(float(self._position))
            self._anim.setEndValue(target)
            self._anim.setEasingCurve(QEasingCurve.Type.OutCubic)
            self._anim.start()
        else:
            self._position = target
            self.update()
        if changed and emit:
            self.toggled.emit(checked)

    def toggle(self):
        self.setChecked(not self._checked, emit=True)

    def mouseReleaseEvent(self, event):
        if (event.button() == Qt.MouseButton.LeftButton
                and self.rect().contains(event.position().toPoint())):
            self.toggle()
            event.accept()
            return
        super().mouseReleaseEvent(event)

    def keyPressEvent(self, event):
        if event.key() in (Qt.Key.Key_Space, Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.toggle()
            event.accept()
            return
        super().keyPressEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)

        w, h = self.width(), self.height()
        track = QRectF(1.0, (h - 22) / 2.0, w - 2.0, 22.0)
        radius = track.height() / 2.0

        painter.setPen(Qt.PenStyle.NoPen)
        if self._checked:
            gradient = QLinearGradient(track.topLeft(), track.topRight())
            gradient.setColorAt(0, parse_color(theme_bus.color("gradient_start")))
            gradient.setColorAt(1, parse_color(theme_bus.color("gradient_end")))
            painter.setBrush(gradient)
        else:
            painter.setBrush(parse_color(theme_bus.color("track")))
        painter.drawRoundedRect(track, radius, radius)

        if not self._checked:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(parse_color(theme_bus.color("border_strong")), 1.0))
            painter.drawRoundedRect(track.adjusted(0.5, 0.5, -0.5, -0.5), radius - 0.5, radius - 0.5)

        knob_radius = 8.0
        cx = 11.0 + self._position * (w - 22.0)
        cy = h / 2.0
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(0, 0, 0, 34))
        painter.drawEllipse(QRectF(cx - knob_radius, cy - knob_radius + 1.0,
                                   knob_radius * 2, knob_radius * 2))
        painter.setBrush(QColor("#FFFFFF"))
        painter.drawEllipse(QRectF(cx - knob_radius, cy - knob_radius,
                                   knob_radius * 2, knob_radius * 2))
        if not self._checked:
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(QColor(15, 23, 42, 26), 1.0))
            painter.drawEllipse(QRectF(cx - knob_radius, cy - knob_radius,
                                       knob_radius * 2, knob_radius * 2))

        if self.hasFocus():
            painter.setBrush(Qt.BrushStyle.NoBrush)
            painter.setPen(QPen(parse_color(theme_bus.color("accent_border")), 1.4))
            painter.drawRoundedRect(QRectF(0.4, 0.4, w - 0.8, h - 0.8), 11.5, 11.5)
        painter.end()


class StatusDot(QWidget):
    def __init__(self, role: str = "success", size: int = 7, parent=None):
        super().__init__(parent)
        self._role = role
        self.setFixedSize(size, size)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        theme_bus.changed.connect(self.update)

    def set_role(self, role: str):
        self._role = role
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(parse_color(theme_bus.color(self._role)))
        painter.drawEllipse(QRectF(0, 0, self.width(), self.height()))
        painter.end()
