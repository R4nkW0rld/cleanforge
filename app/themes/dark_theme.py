"""Dark theme with glassmorphism - 2026 Gen Z aesthetic."""

DARK_STYLESHEET = """
/* ============================================
   CLEANFORGE AI - DARK GLASSMORPHISM THEME
   ============================================ */

/* === BASE === */
QWidget {
    background-color: #0B0B12;
    color: #FFFFFF;
    font-family: 'Segoe UI', 'SF Pro Display', 'Inter', 'Roboto', sans-serif;
    font-size: 13px;
}

/* === MAIN WINDOW === */
QMainWindow {
    background-color: #0B0B12;
}

/* === SCROLLBAR === */
QScrollBar:vertical {
    background: transparent;
    width: 8px;
    margin: 0;
    border-radius: 4px;
}
QScrollBar::handle:vertical {
    background: #2A2F42;
    border-radius: 4px;
    min-height: 30px;
}
QScrollBar::handle:vertical:hover {
    background: #3A3F52;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}
QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
    background: transparent;
}
QScrollBar:horizontal {
    background: transparent;
    height: 8px;
    border-radius: 4px;
}
QScrollBar::handle:horizontal {
    background: #2A2F42;
    border-radius: 4px;
    min-width: 30px;
}
QScrollBar::handle:horizontal:hover {
    background: #3A3F52;
}
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

/* === BUTTONS === */
QPushButton {
    background-color: #1E2233;
    color: #FFFFFF;
    border: 1px solid #252A3A;
    border-radius: 12px;
    padding: 10px 24px;
    font-weight: 500;
    font-size: 13px;
    min-height: 20px;
}
QPushButton:hover {
    background-color: #252A3A;
    border-color: #7C4DFF;
}
QPushButton:pressed {
    background-color: #7C4DFF;
    border-color: #7C4DFF;
}
QPushButton:disabled {
    background-color: #151822;
    color: #4A4F63;
    border-color: #1E2233;
}

/* Primary button */
QPushButton#primaryBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #7C4DFF, stop:1 #448AFF);
    border: none;
    color: #FFFFFF;
    font-weight: 600;
    border-radius: 12px;
    padding: 12px 32px;
}
QPushButton#primaryBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #8C5EFF, stop:1 #549AFF);
}
QPushButton#primaryBtn:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #6C3DEF, stop:1 #347AFF);
}

/* Danger button */
QPushButton#dangerBtn {
    background-color: #2A1520;
    border: 1px solid #FF5252;
    color: #FF5252;
    border-radius: 12px;
    padding: 10px 24px;
}
QPushButton#dangerBtn:hover {
    background-color: #FF5252;
    color: #FFFFFF;
}

/* === CARDS / FRAMES === */
QFrame#card {
    background-color: rgba(21, 24, 34, 0.8);
    border: 1px solid #252A3A;
    border-radius: 16px;
    padding: 20px;
}
QFrame#card:hover {
    border-color: #2E3348;
}

QFrame#glassCard {
    background-color: rgba(21, 24, 34, 0.6);
    border: 1px solid rgba(124, 77, 255, 0.15);
    border-radius: 20px;
    padding: 24px;
}

QFrame#accentCard {
    background-color: rgba(124, 77, 255, 0.08);
    border: 1px solid rgba(124, 77, 255, 0.25);
    border-radius: 16px;
    padding: 20px;
}

QFrame#sidebar {
    background-color: rgba(11, 11, 18, 0.95);
    border-right: 1px solid #1E2233;
}

QFrame#topBar {
    background-color: rgba(11, 11, 18, 0.9);
    border-bottom: 1px solid #1E2233;
}

/* === LABELS === */
QLabel {
    background: transparent;
    border: none;
    color: #FFFFFF;
}
QLabel#title {
    font-size: 28px;
    font-weight: 700;
    letter-spacing: -0.5px;
}
QLabel#subtitle {
    font-size: 15px;
    font-weight: 400;
    color: #8B8FA3;
}
QLabel#sectionTitle {
    font-size: 18px;
    font-weight: 600;
    color: #FFFFFF;
    letter-spacing: -0.3px;
}
QLabel#metricValue {
    font-size: 32px;
    font-weight: 700;
    color: #FFFFFF;
}
QLabel#metricLabel {
    font-size: 12px;
    font-weight: 500;
    color: #8B8FA3;
    text-transform: uppercase;
    letter-spacing: 1px;
}
QLabel#accentText {
    color: #7C4DFF;
    font-weight: 600;
}
QLabel#successText {
    color: #00E676;
    font-weight: 600;
}
QLabel#warningText {
    color: #FFD740;
    font-weight: 600;
}
QLabel#errorText {
    color: #FF5252;
    font-weight: 600;
}

/* === LINE EDIT === */
QLineEdit {
    background-color: #151822;
    border: 1px solid #252A3A;
    border-radius: 10px;
    padding: 10px 16px;
    color: #FFFFFF;
    font-size: 13px;
    selection-background-color: #7C4DFF;
}
QLineEdit:focus {
    border-color: #7C4DFF;
}
QLineEdit::placeholder {
    color: #4A4F63;
}

/* === COMBO BOX === */
QComboBox {
    background-color: #151822;
    border: 1px solid #252A3A;
    border-radius: 10px;
    padding: 8px 16px;
    color: #FFFFFF;
    min-width: 120px;
}
QComboBox:hover {
    border-color: #7C4DFF;
}
QComboBox::drop-down {
    border: none;
    width: 30px;
}
QComboBox::down-arrow {
    image: none;
    border: none;
}
QComboBox QAbstractItemView {
    background-color: #1E2233;
    border: 1px solid #252A3A;
    border-radius: 10px;
    selection-background-color: #7C4DFF;
    padding: 4px;
    outline: none;
}

/* === CHECKBOX === */
QCheckBox {
    spacing: 10px;
    color: #FFFFFF;
    background: transparent;
}
QCheckBox::indicator {
    width: 20px;
    height: 20px;
    border-radius: 6px;
    border: 2px solid #252A3A;
    background-color: #151822;
}
QCheckBox::indicator:hover {
    border-color: #7C4DFF;
}
QCheckBox::indicator:checked {
    background-color: #7C4DFF;
    border-color: #7C4DFF;
}

/* === PROGRESS BAR === */
QProgressBar {
    background-color: #1E2233;
    border: none;
    border-radius: 6px;
    height: 8px;
    text-align: center;
    color: transparent;
}
QProgressBar::chunk {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #7C4DFF, stop:1 #448AFF);
    border-radius: 6px;
}

/* === SLIDER === */
QSlider::groove:horizontal {
    background: #1E2233;
    height: 6px;
    border-radius: 3px;
}
QSlider::handle:horizontal {
    background: #7C4DFF;
    width: 18px;
    height: 18px;
    margin: -6px 0;
    border-radius: 9px;
}
QSlider::handle:horizontal:hover {
    background: #8C5EFF;
}
QSlider::sub-page:horizontal {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #7C4DFF, stop:1 #448AFF);
    border-radius: 3px;
}

/* === SPIN BOX === */
QSpinBox, QDoubleSpinBox {
    background-color: #151822;
    border: 1px solid #252A3A;
    border-radius: 10px;
    padding: 8px 12px;
    color: #FFFFFF;
}

/* === TAB WIDGET === */
QTabWidget::pane {
    border: 1px solid #252A3A;
    border-radius: 12px;
    background-color: #0B0B12;
}
QTabBar::tab {
    background-color: #151822;
    color: #8B8FA3;
    padding: 10px 24px;
    border: 1px solid #252A3A;
    border-bottom: none;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    font-weight: 500;
}
QTabBar::tab:selected {
    background-color: #1E2233;
    color: #FFFFFF;
    border-color: #7C4DFF;
}
QTabBar::tab:hover {
    background-color: #1E2233;
    color: #FFFFFF;
}

/* === TOOLTIP === */
QToolTip {
    background-color: #1E2233;
    color: #FFFFFF;
    border: 1px solid #252A3A;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 12px;
}

/* === TREE VIEW / LIST VIEW === */
QTreeView, QListView, QTableView {
    background-color: #0B0B12;
    border: 1px solid #252A3A;
    border-radius: 12px;
    padding: 8px;
    outline: none;
    color: #FFFFFF;
    alternate-background-color: #151822;
}
QTreeView::item, QListView::item {
    padding: 8px 12px;
    border-radius: 8px;
}
QTreeView::item:selected, QListView::item:selected {
    background-color: rgba(124, 77, 255, 0.2);
    color: #FFFFFF;
}
QTreeView::item:hover, QListView::item:hover {
    background-color: #1E2233;
}
QHeaderView::section {
    background-color: #151822;
    color: #8B8FA3;
    padding: 10px 12px;
    border: none;
    border-bottom: 1px solid #252A3A;
    font-weight: 600;
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* === MENU === */
QMenu {
    background-color: #1E2233;
    border: 1px solid #252A3A;
    border-radius: 12px;
    padding: 6px;
}
QMenu::item {
    padding: 10px 20px;
    border-radius: 8px;
    color: #FFFFFF;
}
QMenu::item:selected {
    background-color: rgba(124, 77, 255, 0.2);
}
QMenu::separator {
    height: 1px;
    background-color: #252A3A;
    margin: 4px 10px;
}

/* === STATUS BAR === */
QStatusBar {
    background-color: #0B0B12;
    color: #8B8FA3;
    border-top: 1px solid #1E2233;
    font-size: 12px;
}

/* === GROUP BOX === */
QGroupBox {
    border: 1px solid #252A3A;
    border-radius: 12px;
    margin-top: 16px;
    padding-top: 20px;
    font-weight: 600;
    color: #FFFFFF;
}
QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 16px;
    padding: 0 8px;
    color: #8B8FA3;
}

/* === DIALOG === */
QDialog {
    background-color: #0B0B12;
    border: 1px solid #252A3A;
    border-radius: 16px;
}

/* === MESSAGE BOX === */
QMessageBox {
    background-color: #0B0B12;
}

/* === STACKED WIDGET === */
QStackedWidget {
    background: transparent;
    border: none;
}

/* === SPLITTER === */
QSplitter::handle {
    background-color: #252A3A;
    width: 1px;
}

/* === ANIMATIONS GLOBAL === */
"""
