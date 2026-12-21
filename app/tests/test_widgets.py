from PySide6.QtCore import QElapsedTimer, QEvent, QEventLoop, QPointF, Qt, QTimer
from PySide6.QtGui import QColor, QImage, QKeyEvent, QMouseEvent
from PySide6.QtWidgets import QApplication

from app.themes.tokens import THEMES, theme_bus
from app.widgets.buttons import AppButton, IconButton
from app.widgets.cards import ActionCard, Card, MetricCard
from app.widgets.common import Badge, EmptyState, SearchField, StyledTree, ToggleSwitch
from app.widgets.icons import Icon, IconTile, render_pixmap
from app.widgets.inputs import AppComboBox, SegmentedControl
from app.widgets.progress import AnimatedProgress, CircularProgress


def _click(widget, pos=None):
    pos = pos or widget.rect().center()
    local = QPointF(pos)
    global_pos = QPointF(widget.mapToGlobal(pos))
    events = [
        QMouseEvent(QEvent.Type.MouseButtonPress, local, global_pos,
                    Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton,
                    Qt.KeyboardModifier.NoModifier),
        QMouseEvent(QEvent.Type.MouseButtonRelease, local, global_pos,
                    Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton,
                    Qt.KeyboardModifier.NoModifier),
    ]
    for event in events:
        QApplication.sendEvent(widget, event)


def _key(widget, key):
    event = QKeyEvent(QEvent.Type.KeyPress, key, Qt.KeyboardModifier.NoModifier)
    QApplication.sendEvent(widget, event)


def _wait(ms):
    loop = QEventLoop()
    QTimer.singleShot(ms, loop.quit)
    loop.exec()


def _wait_until(predicate, timeout_ms=1000):
    elapsed = QElapsedTimer()
    elapsed.start()
    while not predicate() and elapsed.elapsed() < timeout_ms:
        _wait(10)
    return predicate()


def _has_visible_pixels(image: QImage) -> bool:
    for y in range(image.height()):
        for x in range(image.width()):
            if image.pixelColor(x, y).alpha() > 0:
                return True
    return False


def test_render_pixmap_paints_visible_pixels(qapp):
    pixmap = render_pixmap("dashboard", THEMES["dark"]["text"], 18)
    assert not pixmap.isNull()
    assert pixmap.devicePixelRatio() == 2.0
    assert _has_visible_pixels(pixmap.toImage())


def test_icon_resolves_role_color_and_tracks_theme(qapp):
    try:
        theme_bus.set_theme("dark")
        icon = Icon("dashboard", role="text")
        assert icon.resolved_color() == QColor(THEMES["dark"]["text"])

        theme_bus.set_theme("light")
        assert icon.resolved_color() == QColor(THEMES["light"]["text"])
    finally:
        theme_bus.set_theme("dark")


def test_icon_tile_instantiates_with_roles(qapp):
    tile = IconTile("shield", role="success", size=40)
    assert tile.width() == 40
    assert tile.height() == 40


def test_app_button_variants_and_icon_refresh(qapp):
    try:
        theme_bus.set_theme("dark")
        btn = AppButton("Start Scan", icon_name="search", variant="primary")
        assert btn.property("variant") == "primary"
        assert not btn.icon().isNull()
        theme_bus.set_theme("light")
        assert not btn.icon().isNull()
        icon_btn = IconButton("settings", "Settings")
        assert icon_btn.objectName() == "iconBtn"
        assert not icon_btn.icon().isNull()
    finally:
        theme_bus.set_theme("dark")


def test_toggle_switch_mouse_and_keyboard(qapp):
    toggle = ToggleSwitch()
    changes = []
    toggle.toggled.connect(changes.append)

    _click(toggle)
    assert toggle.isChecked() is True
    assert changes == [True]

    _key(toggle, Qt.Key.Key_Space)
    assert toggle.isChecked() is False
    assert changes == [True, False]


def test_metric_card_updates_text_and_progress(qapp):
    card = MetricCard("CPU", "10%", "8 cores", icon_name="cpu", show_progress=True)
    card.set_value("42%")
    card.set_subtitle("16 cores")
    card.set_progress(64)

    assert card.value_text() == "42%"
    assert card.subtitle_text() == "16 cores"
    assert card.progress_value() == 64


def test_card_and_action_card_click(qapp):
    clicked = []
    card = Card(interactive=True)
    card.clicked.connect(lambda: clicked.append("card"))
    _click(card)
    assert clicked == ["card"]

    actions = []
    action = ActionCard("Quick Scan", "Scan temp files", "Scan", icon_name="search", on_click=lambda: actions.append("go"))
    action.trigger()
    assert actions == ["go"]


def test_circular_progress_reaches_target(qapp):
    ring = CircularProgress(size=120)
    ring.set_value_animated(75, duration=10)
    assert _wait_until(lambda: int(round(ring.get_value())) == 75)


def test_animated_progress_sets_value(qapp):
    bar = AnimatedProgress(height=6)
    bar.set_progress(55, animate=False)
    assert bar.get_progress() == 55


def test_badge_tone_and_polish(qapp):
    badge = Badge("Active", "success")
    assert badge.property("tone") == "success"
    badge.set_tone("danger")
    assert badge.property("tone") == "danger"
    assert badge.text() == "Active"


def test_search_field_forwards_text(qapp):
    field = SearchField("Search files...")
    seen = []
    field.textChanged.connect(seen.append)
    field.setText("*.tmp")
    assert seen and seen[-1] == "*.tmp"
    assert field.text() == "*.tmp"


def test_segmented_control_emits_value(qapp):
    control = SegmentedControl([("Dark", "dark"), ("Light", "light")])
    seen = []
    control.changed.connect(seen.append)
    control.set_value("light")
    assert control.value() == "light"
    assert seen == ["light"]


def test_combo_box_and_empty_state_and_tree(qapp):
    combo = AppComboBox()
    combo.addItems(["All Types", "Images"])
    assert combo.currentText() == "All Types"

    empty = EmptyState("folder", "Nothing here", "Run a scan to see results.")
    assert empty.title == "Nothing here"

    tree = StyledTree(["File", "Size"])
    assert tree.columnCount() == 2
    assert tree.rootIsDecorated() is False
