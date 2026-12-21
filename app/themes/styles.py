"""Builds the global Qt stylesheet from theme tokens."""
from string import Template

from app.themes.tokens import DARK

_QSS = Template("""
/* ============================================================
   CleanForge UI — token-driven stylesheet
   ============================================================ */

QWidget {
    background: transparent;
    color: $text;
    font-size: 13px;
}
QMainWindow {
    background-color: $bg;
}
QDialog {
    background-color: transparent;
}
QToolTip {
    background-color: $surface_raised;
    color: $text;
    border: 1px solid $border_strong;
    border-radius: 8px;
    padding: 6px 10px;
    font-size: 12px;
}

/* ---------- Shell ---------- */
QFrame#sidebar {
    background-color: $sidebar_bg;
    border: none;
    border-right: 1px solid $border;
}
QFrame#topBar {
    background-color: $topbar_bg;
    border: none;
    border-bottom: 1px solid $border;
}
QFrame#statusBar, QStatusBar {
    background-color: $statusbar_bg;
    color: $text_muted;
    border: none;
    border-top: 1px solid $border;
    font-size: 11px;
    min-height: 26px;
}
QStatusBar::item { border: none; }
QLabel#brandName {
    color: $text;
    font-size: 16px;
    font-weight: 700;
}
QLabel#brandTag {
    color: $text_muted;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 1px;
}
QLabel#sideGroupLabel {
    color: $text_muted;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.1px;
    padding: 0 12px;
}
QLabel#sideVersion {
    color: $text_muted;
    font-size: 11px;
}
QLabel#sideStatus {
    color: $text_secondary;
    font-size: 11px;
}
QLabel#statusLabel {
    color: $text_muted;
    font-size: 11px;
    background: transparent;
}
QScrollArea#sidebarScroll, QWidget#sidebarInner {
    background: transparent;
    border: none;
}
QScrollArea#sidebarScroll QScrollBar:vertical {
    width: 4px;
    margin: 0;
}
QFrame#navIndicator {
    background-color: $accent;
    border: none;
    border-radius: 1px;
}
QFrame#statusDot {
    background-color: $success;
    border: none;
    border-radius: 3px;
}
QPushButton#navItem {
    background: transparent;
    border: none;
    border-radius: 9px;
    color: $text_secondary;
    text-align: left;
    padding: 0 10px;
    min-height: 32px;
    font-weight: 500;
}
QPushButton#navItem:hover {
    background-color: $surface_hover;
    color: $text;
}
QPushButton#navItem[active="true"] {
    background-color: $accent_soft;
    color: $text;
    font-weight: 600;
}
QPushButton#navItem QLabel#navText {
    color: $text_secondary;
}
QPushButton#navItem:hover QLabel#navText {
    color: $text;
}
QPushButton#navItem[active="true"] QLabel#navText {
    color: $text;
    font-weight: 600;
}
QLabel#pageTitle {
    color: $text;
    font-size: 21px;
    font-weight: 700;
}
QLabel#pageSubtitle {
    color: $text_muted;
    font-size: 12px;
}
QFrame#topStatChip {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 10px;
}
QLabel#topStatLabel {
    color: $text_muted;
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 0.4px;
}
QLabel#topStatValue {
    color: $text;
    font-size: 12px;
    font-weight: 600;
}
QPushButton#paletteButton {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 10px;
    color: $text_secondary;
    padding: 0 10px;
    min-height: 34px;
    font-size: 12px;
    font-weight: 500;
}
QPushButton#paletteButton:hover {
    background-color: $surface_hover;
    border-color: $border_strong;
    color: $text;
}

/* ---------- Typography ---------- */
QLabel#title {
    color: $text;
    font-size: 26px;
    font-weight: 700;
}
QLabel#sectionTitle {
    color: $text;
    font-size: 15px;
    font-weight: 600;
}
QLabel#sectionSubtitle {
    color: $text_secondary;
    font-size: 12px;
}
QLabel#settingLabel {
    color: $text;
    font-size: 13px;
    font-weight: 500;
}
QLabel#cardTitle {
    color: $text;
    font-size: 14px;
    font-weight: 600;
}
QLabel#cardSubtitle {
    color: $text_secondary;
    font-size: 12px;
}
QLabel#subtitle {
    color: $text_secondary;
    font-size: 13px;
}
QLabel#caption {
    color: $text_muted;
    font-size: 12px;
}
QLabel#metricValue {
    color: $text;
    font-size: 27px;
    font-weight: 700;
}
QLabel#metricLabel {
    color: $text_muted;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.9px;
}
QLabel#metricSubtitle {
    color: $text_secondary;
    font-size: 12px;
}
QLabel#accentText { color: $accent_text; font-weight: 600; }
QLabel#successText { color: $success; font-weight: 600; }
QLabel#warningText { color: $warning; font-weight: 600; }
QLabel#errorText { color: $danger; font-weight: 600; }
QLabel#linkText { color: $accent_text; font-size: 12px; font-weight: 600; }
QLabel#statBig {
    color: $text;
    font-size: 24px;
    font-weight: 700;
}
QLabel#statSmall {
    color: $text_muted;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.6px;
}
QLabel#heroEyebrow {
    color: $accent_text;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1.1px;
}
QLabel#heroRecovered {
    color: $text;
    font-size: 20px;
    font-weight: 700;
}
QLabel#dividerLabel {
    color: $text_muted;
    font-size: 11px;
}

/* ---------- Surfaces ---------- */
QFrame#card {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 16px;
}
QFrame#interactiveCard {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 16px;
}
QFrame#interactiveCard:hover {
    background-color: $surface_hover;
    border-color: $accent_border;
}
QFrame#glassCard {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 16px;
}
QFrame#softCard {
    background-color: $surface_raised;
    border: 1px solid $border_subtle;
    border-radius: 12px;
}
QFrame#accentCard {
    background-color: $accent_soft;
    border: 1px solid $accent_border;
    border-radius: 14px;
}
QFrame#heroCard {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $hero_start, stop:1 $hero_end);
    border: 1px solid $accent_border;
    border-radius: 18px;
}
QFrame#toolbarCard {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 14px;
}
QFrame#footerBar {
    background-color: $surface;
    border: 1px solid $border;
    border-radius: 14px;
}
QFrame#emptyState {
    background-color: $surface_raised;
    border: 1px dashed $border_strong;
    border-radius: 14px;
}
QFrame#tile {
    background-color: $surface_raised;
    border: 1px solid $border_subtle;
    border-radius: 10px;
}
QFrame#vDivider {
    background-color: $border;
    max-width: 1px;
    min-width: 1px;
    border: none;
}
QFrame#hDivider {
    background-color: $border_subtle;
    max-height: 1px;
    min-height: 1px;
    border: none;
}

/* ---------- Buttons ---------- */
QPushButton {
    background-color: $surface_raised;
    color: $text;
    border: 1px solid $border;
    border-radius: 10px;
    padding: 0 16px;
    min-height: 36px;
    font-weight: 500;
}
QPushButton:hover {
    background-color: $surface_hover;
    border-color: $border_strong;
}
QPushButton:pressed {
    background-color: $surface_active;
}
QPushButton:disabled {
    color: $text_muted;
    background-color: $surface_raised;
    border-color: $border_subtle;
}
QPushButton#primaryBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $gradient_start, stop:1 $gradient_end);
    border: none;
    color: $on_accent;
    font-weight: 600;
    border-radius: 10px;
    padding: 0 20px;
    min-height: 40px;
}
QPushButton#primaryBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $gradient_hover_start, stop:1 $gradient_hover_end);
}
QPushButton#primaryBtn:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $gradient_pressed_start, stop:1 $gradient_pressed_end);
}
QPushButton#dangerBtn {
    background-color: $danger_soft;
    border: 1px solid $danger;
    color: $danger;
    border-radius: 10px;
    font-weight: 600;
    padding: 0 16px;
}
QPushButton#dangerBtn:hover {
    background-color: $danger;
    color: $on_accent;
}
QPushButton#appBtn {
    border-radius: 10px;
    padding: 0 16px;
    min-height: 38px;
    font-weight: 600;
    background-color: $surface_raised;
    border: 1px solid $border;
    color: $text;
}
QPushButton#appBtn[variant="primary"] {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $gradient_start, stop:1 $gradient_end);
    border: none;
    color: $on_accent;
}
QPushButton#appBtn[variant="primary"]:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $gradient_hover_start, stop:1 $gradient_hover_end);
}
QPushButton#appBtn[variant="primary"]:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 $gradient_pressed_start, stop:1 $gradient_pressed_end);
}
QPushButton#appBtn[variant="primary"] QLabel { color: $on_accent; }
QPushButton#appBtn[variant="secondary"] {
    background-color: $surface_raised;
    border: 1px solid $border;
    color: $text;
}
QPushButton#appBtn[variant="secondary"]:hover {
    background-color: $surface_hover;
    border-color: $border_strong;
}
QPushButton#appBtn[variant="secondary"] QLabel { color: $text; }
QPushButton#appBtn[variant="ghost"] {
    background-color: transparent;
    border: 1px solid transparent;
    color: $text_secondary;
}
QPushButton#appBtn[variant="ghost"]:hover {
    background-color: $surface_hover;
    color: $text;
}
QPushButton#appBtn[variant="ghost"] QLabel { color: $text_secondary; }
QPushButton#appBtn[variant="danger"] {
    background-color: $danger_soft;
    border: 1px solid $danger;
    color: $danger;
}
QPushButton#appBtn[variant="danger"]:hover {
    background-color: $danger;
    color: $on_accent;
}
QPushButton#appBtn[variant="danger"] QLabel { color: $danger; }
QPushButton#appBtn[variant="danger"]:hover QLabel { color: $on_accent; }
QPushButton#appBtn[variant="soft"] {
    background-color: $accent_soft;
    border: 1px solid $accent_border;
    color: $accent_text;
}
QPushButton#appBtn[variant="soft"]:hover {
    background-color: $accent_border;
}
QPushButton#appBtn[variant="soft"] QLabel { color: $accent_text; }
QPushButton#appBtn:disabled {
    background-color: $surface_raised;
    border-color: $border_subtle;
    color: $text_muted;
}
QPushButton#appBtn:disabled QLabel { color: $text_muted; }
QPushButton#iconBtn {
    background-color: transparent;
    border: 1px solid transparent;
    border-radius: 9px;
    padding: 0;
    min-height: 0;
}
QPushButton#iconBtn:hover {
    background-color: $surface_hover;
    border-color: $border;
}
QPushButton#iconBtn:pressed {
    background-color: $surface_active;
}
QPushButton#pillBtn {
    background-color: $accent_soft;
    border: 1px solid $accent_border;
    color: $accent_text;
    border-radius: 16px;
    padding: 0 14px;
    min-height: 32px;
    font-size: 12px;
    font-weight: 600;
}
QPushButton#pillBtn:hover {
    background-color: $accent_border;
}
QPushButton#pillBtn:pressed {
    background-color: $accent;
    color: $on_accent;
}
QPushButton#presetChip {
    background-color: $surface_raised;
    border: 1px solid $border;
    border-radius: 8px;
    padding: 0 12px;
    min-height: 28px;
    color: $text_secondary;
    font-family: "Fira Code", "DejaVu Sans Mono", monospace;
    font-size: 11px;
    font-weight: 500;
}
QPushButton#presetChip:hover {
    background-color: $accent_soft;
    border-color: $accent_border;
    color: $accent_text;
}
QPushButton#segmentBtn {
    background: transparent;
    border: none;
    border-radius: 8px;
    color: $text_secondary;
    padding: 0 14px;
    min-height: 30px;
    font-size: 12px;
    font-weight: 600;
}
QPushButton#segmentBtn:hover {
    color: $text;
    background-color: $surface_hover;
}
QPushButton#segmentBtn[selected="true"] {
    background-color: $surface;
    color: $text;
    border: 1px solid $border;
}
QFrame#segmentControl {
    background-color: $surface_raised;
    border: 1px solid $border;
    border-radius: 10px;
}

/* ---------- Badges ---------- */
QLabel#badge {
    border-radius: 10px;
    padding: 3px 9px;
    font-size: 11px;
    font-weight: 600;
    background-color: $surface_hover;
    color: $text_secondary;
}
QLabel#badge[tone="accent"] {
    background-color: $accent_soft;
    color: $accent_text;
}
QLabel#badge[tone="success"] {
    background-color: $success_soft;
    color: $success;
}
QLabel#badge[tone="warning"] {
    background-color: $warning_soft;
    color: $warning;
}
QLabel#badge[tone="danger"] {
    background-color: $danger_soft;
    color: $danger;
}
QLabel#badge[tone="info"] {
    background-color: $accent2_soft;
    color: $accent2;
}
QLabel#badge[tone="cyan"] {
    background-color: $cyan_soft;
    color: $cyan;
}
QLabel#badge[tone="muted"] {
    background-color: $surface_hover;
    color: $text_muted;
}

/* ---------- Inputs ---------- */
QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox {
    background-color: $input_bg;
    border: 1px solid $border;
    border-radius: 10px;
    padding: 0 12px;
    min-height: 36px;
    color: $text;
    selection-background-color: $accent;
    selection-color: $on_accent;
}
QTextEdit, QPlainTextEdit {
    padding: 8px 12px;
}
QLineEdit:hover, QTextEdit:hover, QSpinBox:hover, QDoubleSpinBox:hover {
    border-color: $border_strong;
}
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {
    border: 1px solid $accent;
}
QLineEdit:disabled {
    color: $text_muted;
}
QFrame#searchField {
    background-color: $input_bg;
    border: 1px solid $border;
    border-radius: 10px;
}
QFrame#searchField[focused="true"] {
    border-color: $accent;
}
QFrame#searchField QLineEdit {
    background: transparent;
    border: none;
    padding: 0;
    min-height: 34px;
}
QComboBox {
    background-color: $input_bg;
    border: 1px solid $border;
    border-radius: 10px;
    padding: 0 32px 0 12px;
    min-height: 36px;
    color: $text;
}
QComboBox:hover {
    border-color: $border_strong;
}
QComboBox:focus, QComboBox:on {
    border-color: $accent;
}
QComboBox::drop-down {
    border: none;
    width: 28px;
}
QComboBox::down-arrow {
    image: none;
}
QComboBox QAbstractItemView {
    background-color: $surface_raised;
    border: 1px solid $border_strong;
    border-radius: 10px;
    padding: 4px;
    color: $text;
    outline: none;
    selection-background-color: $accent_soft;
    selection-color: $text;
}
QCheckBox {
    spacing: 8px;
    color: $text;
    background: transparent;
}
QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 1px solid $border_strong;
    background-color: $input_bg;
}
QCheckBox::indicator:hover {
    border-color: $accent;
}
QCheckBox::indicator:checked {
    background-color: $accent;
    border-color: $accent;
}
QSlider::groove:horizontal {
    background: $track;
    height: 4px;
    border-radius: 2px;
}
QSlider::sub-page:horizontal {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 $gradient_start, stop:1 $gradient_end);
    border-radius: 2px;
}
QSlider::handle:horizontal {
    background: $accent;
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
    border: 2px solid $surface;
}
QSlider::handle:horizontal:hover {
    background: $accent_hover;
}
QProgressBar {
    background-color: $track;
    border: none;
    border-radius: 4px;
    height: 8px;
    text-align: center;
    color: transparent;
}
QProgressBar::chunk {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 $gradient_start, stop:1 $gradient_end);
    border-radius: 4px;
}

/* ---------- Data tables / lists ---------- */
QTreeView, QTableView, QListView, QTreeWidget, QListWidget {
    background: transparent;
    alternate-background-color: $surface_raised;
    border: none;
    outline: 0;
    color: $text;
    selection-background-color: $selection_bg;
    selection-color: $text;
}
QTreeView::item, QTableView::item, QListView::item {
    padding: 9px 10px;
    border: none;
    border-bottom: 1px solid $border_subtle;
    border-radius: 0;
}
QTreeView::item:hover, QListView::item:hover {
    background-color: $surface_hover;
}
QTreeView::item:selected, QListView::item:selected {
    background-color: $selection_bg;
    color: $text;
}
QTreeView::branch {
    background: transparent;
}
QHeaderView {
    background: transparent;
    border: none;
}
QHeaderView::section {
    background-color: transparent;
    color: $text_muted;
    padding: 8px 10px;
    border: none;
    border-bottom: 1px solid $border;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.7px;
}
QTableCornerButton::section {
    background: transparent;
    border: none;
}

/* ---------- Scrollbars ---------- */
QScrollArea {
    background: transparent;
    border: none;
}
QScrollBar:vertical {
    background: transparent;
    width: 10px;
    margin: 2px;
}
QScrollBar::handle:vertical {
    background: $scrollbar;
    border-radius: 3px;
    min-height: 36px;
    margin: 0 1px;
}
QScrollBar::handle:vertical:hover {
    background: $scrollbar_hover;
}
QScrollBar:horizontal {
    background: transparent;
    height: 10px;
    margin: 2px;
}
QScrollBar::handle:horizontal {
    background: $scrollbar;
    border-radius: 3px;
    min-width: 36px;
    margin: 1px 0;
}
QScrollBar::handle:horizontal:hover {
    background: $scrollbar_hover;
}
QScrollBar::add-line, QScrollBar::sub-line {
    width: 0;
    height: 0;
    background: transparent;
    border: none;
}
QScrollBar::add-page, QScrollBar::sub-page {
    background: transparent;
}

/* ---------- Menus, tabs, dialogs ---------- */
QMenu {
    background-color: $surface_raised;
    border: 1px solid $border_strong;
    border-radius: 12px;
    padding: 6px;
}
QMenu::item {
    padding: 8px 16px;
    border-radius: 8px;
    color: $text;
}
QMenu::item:selected {
    background-color: $accent_soft;
}
QMenu::separator {
    height: 1px;
    background-color: $border;
    margin: 4px 8px;
}
QTabWidget::pane {
    border: 1px solid $border;
    border-radius: 12px;
    background-color: $surface;
}
QTabBar::tab {
    background-color: transparent;
    color: $text_secondary;
    padding: 9px 18px;
    border: none;
    font-weight: 600;
}
QTabBar::tab:selected {
    color: $accent_text;
    border-bottom: 2px solid $accent;
}
QTabBar::tab:hover {
    color: $text;
}
QSplitter::handle {
    background-color: $border;
}
QFrame#commandPanel {
    background-color: $surface;
    border: 1px solid $border_strong;
    border-radius: 18px;
}
QLineEdit#commandInput {
    background: transparent;
    border: none;
    padding: 0;
    min-height: 32px;
    font-size: 15px;
}
QFrame#commandInputWrap {
    background-color: $input_bg;
    border: 1px solid $accent_border;
    border-radius: 12px;
}
QListWidget#commandList {
    background: transparent;
    border: none;
    outline: none;
}
QListWidget#commandList::item {
    border: none;
    border-radius: 9px;
    padding: 9px 10px;
    margin: 1px 0;
    color: $text_secondary;
}
QListWidget#commandList::item:hover {
    background-color: $surface_hover;
    color: $text;
}
QListWidget#commandList::item:selected {
    background-color: $accent_soft;
    color: $text;
}
QLabel#keyHint {
    background-color: $surface_raised;
    border: 1px solid $border;
    border-radius: 5px;
    color: $text_muted;
    font-size: 10px;
    font-weight: 600;
    padding: 1px 6px;
}
""")


def build_stylesheet(tokens: dict | None = None) -> str:
    return _QSS.substitute(tokens or DARK)
