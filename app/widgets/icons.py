"""Vector line icons painted with QPainter (no emoji or SVG dependency)."""
from functools import lru_cache
from PySide6.QtCore import QPointF, QRectF, Qt
from PySide6.QtGui import (
    QBrush, QColor, QIcon, QLinearGradient, QPainter, QPainterPath, QPen,
    QPixmap, QPolygonF,
)
from PySide6.QtWidgets import QWidget

from app.themes.tokens import parse_color, theme_bus


def _line(p: QPainter, x1, y1, x2, y2):
    p.drawLine(QPointF(x1, y1), QPointF(x2, y2))


def _poly(p: QPainter, points, close=False):
    poly = QPolygonF([QPointF(x, y) for x, y in points])
    if close:
        p.drawPolygon(poly)
    else:
        p.drawPolyline(poly)


def _draw_dashboard(p: QPainter):
    rect = QRectF(3.5, 5.0, 17.0, 17.0)
    path = QPainterPath()
    path.arcMoveTo(rect, 200)
    path.arcTo(rect, 200, -220)
    p.drawPath(path)
    _line(p, 12, 13.5, 16.8, 8.6)
    p.save()
    p.setBrush(p.pen().color())
    p.drawEllipse(QPointF(12, 13.5), 1.25, 1.25)
    p.restore()


def _draw_scanner(p: QPainter):
    p.drawEllipse(QRectF(3.5, 3.5, 12.5, 12.5))
    _line(p, 14.6, 14.6, 20.5, 20.5)


def _draw_cleaner(p: QPainter):
    path = QPainterPath()
    path.moveTo(10, 2.8)
    path.cubicTo(11.0, 7.0, 12.8, 8.8, 17.0, 9.8)
    path.cubicTo(12.8, 10.8, 11.0, 12.6, 10, 16.8)
    path.cubicTo(9.0, 12.6, 7.2, 10.8, 3.0, 9.8)
    path.cubicTo(7.2, 8.8, 9.0, 7.0, 10, 2.8)
    path.closeSubpath()
    p.drawPath(path)
    _poly(p, [(18.5, 3.2), (19.4, 5.6), (21.8, 6.5), (19.4, 7.4),
              (18.5, 9.8), (17.6, 7.4), (15.2, 6.5), (17.6, 5.6)], close=True)


def _draw_disk(p: QPainter):
    p.drawRoundedRect(QRectF(3, 5, 18, 14), 2.5, 2.5)
    _line(p, 3, 11, 21, 11)
    p.save()
    p.setBrush(p.pen().color())
    p.drawEllipse(QPointF(7, 16), 1.0, 1.0)
    p.drawEllipse(QPointF(10.5, 16), 1.0, 1.0)
    p.restore()
    _line(p, 16, 16, 18.5, 16)


def _draw_duplicates(p: QPainter):
    p.drawRoundedRect(QRectF(3.5, 3.5, 11.5, 12.5), 2.2, 2.2)
    p.drawRoundedRect(QRectF(8.5, 7.5, 12.0, 13.0), 2.2, 2.2)


def _draw_files(p: QPainter):
    path = QPainterPath()
    path.moveTo(3.5, 7.5)
    path.lineTo(3.5, 5.5)
    path.quadTo(3.5, 4.3, 4.7, 4.3)
    path.lineTo(8.6, 4.3)
    path.lineTo(11.0, 7.5)
    path.lineTo(19.3, 7.5)
    path.quadTo(20.5, 7.5, 20.5, 8.7)
    path.lineTo(20.5, 17.8)
    path.quadTo(20.5, 19.0, 19.3, 19.0)
    path.lineTo(4.7, 19.0)
    path.quadTo(3.5, 19.0, 3.5, 17.8)
    path.closeSubpath()
    p.drawPath(path)


def _draw_monitor(p: QPainter):
    _poly(p, [(2.2, 12), (6.4, 12), (9.2, 5.8), (12.6, 18.2),
              (15.0, 12), (21.8, 12)])


def _draw_apps(p: QPainter):
    for x, y in [(3.5, 3.5), (13.0, 3.5), (3.5, 13.0), (13.0, 13.0)]:
        p.save()
        p.setBrush(p.pen().color())
        p.drawRoundedRect(QRectF(x, y, 7.5, 7.5), 2.0, 2.0)
        p.restore()


def _draw_downloads(p: QPainter):
    _line(p, 12, 3.5, 12, 15.5)
    _poly(p, [(7.2, 10.8), (12, 15.6), (16.8, 10.8)])
    _poly(p, [(4, 20), (20, 20)])


def _draw_reports(p: QPainter):
    _poly(p, [(6, 3), (14, 3), (19, 8), (19, 21), (5, 21), (5, 3)], close=True)
    _poly(p, [(14, 3), (14, 8), (19, 8)])
    _line(p, 8, 12.5, 16, 12.5)
    _line(p, 8, 16.5, 16, 16.5)
    _line(p, 8, 8.5, 11, 8.5)


def _draw_timeline(p: QPainter):
    p.drawEllipse(QRectF(3, 3, 18, 18))
    _poly(p, [(12, 7.2), (12, 12), (15.6, 14.2)])


def _draw_ai(p: QPainter):
    path = QPainterPath()
    path.moveTo(11, 4.0)
    path.cubicTo(12.0, 8.2, 13.4, 9.6, 17.5, 10.6)
    path.cubicTo(13.4, 11.6, 12.0, 13.0, 11, 17.2)
    path.cubicTo(10.0, 13.0, 8.6, 11.6, 4.5, 10.6)
    path.cubicTo(8.6, 9.6, 10.0, 8.2, 11, 4.0)
    path.closeSubpath()
    p.drawPath(path)
    _poly(p, [(18.6, 3.2), (19.4, 5.2), (21.4, 6.0), (19.4, 6.8),
              (18.6, 8.8), (17.8, 6.8), (15.8, 6.0), (17.8, 5.2)], close=True)
    p.save()
    p.setBrush(p.pen().color())
    p.drawEllipse(QPointF(18.2, 18.0), 1.2, 1.2)
    p.restore()


def _draw_security(p: QPainter):
    path = QPainterPath()
    path.moveTo(12, 3.0)
    path.lineTo(19.6, 5.9)
    path.lineTo(19.6, 11.4)
    path.cubicTo(19.6, 16.0, 16.5, 19.4, 12, 21.0)
    path.cubicTo(7.5, 19.4, 4.4, 16.0, 4.4, 11.4)
    path.lineTo(4.4, 5.9)
    path.closeSubpath()
    p.drawPath(path)
    _poly(p, [(8.6, 11.8), (11.0, 14.3), (15.6, 9.4)])


def _draw_settings(p: QPainter):
    for y, kx, left_end, right_start in [(6, 8.5, 6.0, 11.0),
                                         (12, 15.5, 13.2, 18.0),
                                         (18, 10.5, 8.1, 13.0)]:
        _line(p, 3.2, y, left_end, y)
        _line(p, right_start, y, 20.8, y)
        p.drawEllipse(QPointF(kx, y), 2.4, 2.4)


def _draw_cpu(p: QPainter):
    p.drawRoundedRect(QRectF(6, 6, 12, 12), 2.2, 2.2)
    p.drawRoundedRect(QRectF(9.4, 9.4, 5.2, 5.2), 1.2, 1.2)
    for v in (9, 12, 15):
        _line(p, v, 3.2, v, 6)
        _line(p, v, 18, v, 20.8)
        _line(p, 3.2, v, 6, v)
        _line(p, 18, v, 20.8, v)


def _draw_ram(p: QPainter):
    p.drawRoundedRect(QRectF(3, 7, 18, 10), 2.2, 2.2)
    _line(p, 8, 10, 8, 14)
    _line(p, 12, 10, 12, 14)
    _line(p, 16, 10, 16, 14)
    for x in (6.5, 10.5, 14.5, 18):
        _line(p, x, 17, x, 20)
    _line(p, 4.5, 11.5, 3, 11.5)
    _line(p, 19.5, 11.5, 21, 11.5)


def _draw_storage(p: QPainter):
    p.drawEllipse(QRectF(4, 4, 16, 5))
    _line(p, 4, 6.5, 4, 18)
    _line(p, 20, 6.5, 20, 18)
    path = QPainterPath()
    path.moveTo(4, 18)
    path.arcTo(QRectF(4, 15.5, 16, 5), 180, -180)
    p.drawPath(path)
    path2 = QPainterPath()
    path2.moveTo(4, 12)
    path2.arcTo(QRectF(4, 9.5, 16, 5), 180, -180)
    p.drawPath(path2)


def _draw_network(p: QPainter):
    p.drawEllipse(QRectF(3, 3, 18, 18))
    p.drawEllipse(QRectF(8.2, 3, 7.6, 18))
    _line(p, 3, 12, 21, 12)
    path = QPainterPath()
    path.moveTo(5.2, 7.2)
    path.quadTo(12, 9.4, 18.8, 7.2)
    path2 = QPainterPath()
    path2.moveTo(5.2, 16.8)
    path2.quadTo(12, 14.6, 18.8, 16.8)
    p.drawPath(path)
    p.drawPath(path2)


def _draw_zap(p: QPainter):
    _poly(p, [(13.2, 2.4), (5.2, 13.2), (10.8, 13.2),
              (9.8, 21.6), (18.8, 10.4), (13.2, 10.4)], close=True)


def _draw_trash(p: QPainter):
    _line(p, 4, 6.2, 20, 6.2)
    _poly(p, [(9, 6.2), (9, 4.2), (15, 4.2), (15, 6.2)])
    _poly(p, [(6.2, 6.2), (7.2, 20), (16.8, 20), (17.8, 6.2)])
    _line(p, 10, 10, 10, 16.5)
    _line(p, 14, 10, 14, 16.5)


def _draw_check(p: QPainter):
    _poly(p, [(5, 12.5), (9.6, 17.0), (19, 7.5)])


def _draw_check_circle(p: QPainter):
    p.drawEllipse(QRectF(3, 3, 18, 18))
    _poly(p, [(8, 12.2), (11, 15.2), (16.2, 9.5)])


def _draw_alert(p: QPainter):
    _poly(p, [(12, 3.5), (21.5, 20), (2.5, 20)], close=True)
    _line(p, 12, 9, 12, 14)
    p.save()
    p.setBrush(p.pen().color())
    p.drawEllipse(QPointF(12, 17), 1.0, 1.0)
    p.restore()


def _draw_info(p: QPainter):
    p.drawEllipse(QRectF(3, 3, 18, 18))
    _line(p, 12, 11, 12, 16.5)
    p.save()
    p.setBrush(p.pen().color())
    p.drawEllipse(QPointF(12, 7.8), 1.0, 1.0)
    p.restore()


def _draw_chevron_down(p: QPainter):
    _poly(p, [(6, 9), (12, 15), (18, 9)])


def _draw_chevron_right(p: QPainter):
    _poly(p, [(9, 6), (15, 12), (9, 18)])


def _draw_arrow_right(p: QPainter):
    _line(p, 4.2, 12, 20, 12)
    _poly(p, [(14, 6), (20, 12), (14, 18)])


def _draw_refresh(p: QPainter):
    rect = QRectF(4, 4, 16, 16)
    path = QPainterPath()
    path.arcMoveTo(rect, 55)
    path.arcTo(rect, 55, 300)
    p.drawPath(path)
    _poly(p, [(13.6, 4.6), (18.7, 6.1), (19.0, 11.3)])


def _draw_play(p: QPainter):
    _poly(p, [(8.4, 5.2), (19, 12), (8.4, 18.8)], close=True)


def _draw_file(p: QPainter):
    _poly(p, [(6, 3), (14, 3), (19, 8), (19, 21), (5, 21), (5, 3)], close=True)
    _poly(p, [(14, 3), (14, 8), (19, 8)])


def _draw_table(p: QPainter):
    p.drawRoundedRect(QRectF(3, 4, 18, 16), 2.2, 2.2)
    _line(p, 3, 9, 21, 9)
    _line(p, 3, 14.5, 21, 14.5)
    _line(p, 9.5, 4, 9.5, 20)
    _line(p, 15.5, 4, 15.5, 20)


def _draw_code(p: QPainter):
    _poly(p, [(9, 7), (4, 12), (9, 17)])
    _poly(p, [(15, 7), (20, 12), (15, 17)])
    _line(p, 13.2, 5, 10.8, 19)


def _draw_lock(p: QPainter):
    p.drawRoundedRect(QRectF(5, 10, 14, 11), 2.2, 2.2)
    path = QPainterPath()
    path.moveTo(8, 10)
    path.lineTo(8, 7)
    path.cubicTo(8, 3.4, 16, 3.4, 16, 7)
    path.lineTo(16, 10)
    p.drawPath(path)
    p.save()
    p.setBrush(p.pen().color())
    p.drawEllipse(QPointF(12, 15.2), 1.2, 1.2)
    p.restore()


def _draw_key(p: QPainter):
    p.drawEllipse(QRectF(3.5, 10.5, 9, 9))
    _line(p, 11.2, 11.2, 20, 3.4)
    _line(p, 16, 6.2, 18.8, 9.0)
    _line(p, 14, 8.2, 16.8, 11.0)


def _draw_user(p: QPainter):
    p.drawEllipse(QRectF(8, 3.5, 8, 8))
    path = QPainterPath()
    path.moveTo(4, 20.5)
    path.cubicTo(4, 16.0, 7.2, 14.2, 12, 14.2)
    path.cubicTo(16.8, 14.2, 20, 16.0, 20, 20.5)
    p.drawPath(path)


def _draw_heart(p: QPainter):
    path = QPainterPath()
    path.moveTo(12, 20.4)
    path.cubicTo(4.5, 15.8, 2.8, 12.2, 3.4, 8.8)
    path.cubicTo(4.1, 5.4, 8.8, 3.8, 12, 7.0)
    path.cubicTo(15.2, 3.8, 19.9, 5.4, 20.6, 8.8)
    path.cubicTo(21.2, 12.2, 19.5, 15.8, 12, 20.4)
    path.closeSubpath()
    p.drawPath(path)


def _draw_bell(p: QPainter):
    path = QPainterPath()
    path.moveTo(6, 16.5)
    path.lineTo(6, 11)
    path.cubicTo(6, 7.2, 8.6, 4.8, 12, 4.8)
    path.cubicTo(15.4, 4.8, 18, 7.2, 18, 11)
    path.lineTo(18, 16.5)
    path.lineTo(20, 18.2)
    path.lineTo(4, 18.2)
    path.closeSubpath()
    p.drawPath(path)
    path2 = QPainterPath()
    path2.moveTo(10, 20.2)
    path2.cubicTo(10.4, 21.4, 13.6, 21.4, 14.0, 20.2)
    p.drawPath(path2)


def _draw_sun(p: QPainter):
    p.drawEllipse(QPointF(12, 12), 4, 4)
    for x1, y1, x2, y2 in [(12, 2, 12, 4.6), (12, 19.4, 12, 22),
                           (2, 12, 4.6, 12), (19.4, 12, 22, 12),
                           (4.9, 4.9, 6.8, 6.8), (17.2, 17.2, 19.1, 19.1),
                           (17.2, 6.8, 19.1, 4.9), (6.8, 17.2, 4.9, 19.1)]:
        _line(p, x1, y1, x2, y2)


def _draw_moon(p: QPainter):
    path = QPainterPath()
    path.moveTo(19.5, 14.6)
    path.cubicTo(18.0, 17.8, 14.7, 20.0, 10.8, 19.9)
    path.cubicTo(6.2, 19.8, 2.8, 16.2, 3.0, 11.7)
    path.cubicTo(3.2, 8.0, 5.5, 4.9, 9.0, 3.8)
    path.cubicTo(6.8, 7.7, 7.5, 12.4, 10.7, 15.3)
    path.cubicTo(13.2, 17.5, 16.5, 16.5, 19.5, 14.6)
    path.closeSubpath()
    p.drawPath(path)


def _draw_plus(p: QPainter):
    _line(p, 12, 4.5, 12, 19.5)
    _line(p, 4.5, 12, 19.5, 12)


def _draw_x(p: QPainter):
    _line(p, 6, 6, 18, 18)
    _line(p, 18, 6, 6, 18)


def _draw_filter(p: QPainter):
    _line(p, 3.5, 6.5, 20.5, 6.5)
    _line(p, 6.5, 12, 17.5, 12)
    _line(p, 9.5, 17.5, 14.5, 17.5)


_DRAWERS = {
    "dashboard": _draw_dashboard,
    "scanner": _draw_scanner,
    "search": _draw_scanner,
    "cleaner": _draw_cleaner,
    "sparkles": _draw_cleaner,
    "disk": _draw_disk,
    "hard_drive": _draw_disk,
    "duplicates": _draw_duplicates,
    "files": _draw_files,
    "folder": _draw_files,
    "monitor": _draw_monitor,
    "activity": _draw_monitor,
    "apps": _draw_apps,
    "downloads": _draw_downloads,
    "download": _draw_downloads,
    "reports": _draw_reports,
    "file_text": _draw_reports,
    "timeline": _draw_timeline,
    "clock": _draw_timeline,
    "ai": _draw_ai,
    "security": _draw_security,
    "shield": _draw_security,
    "settings": _draw_settings,
    "sliders": _draw_settings,
    "cpu": _draw_cpu,
    "ram": _draw_ram,
    "storage": _draw_storage,
    "database": _draw_storage,
    "network": _draw_network,
    "globe": _draw_network,
    "zap": _draw_zap,
    "trash": _draw_trash,
    "check": _draw_check,
    "check_circle": _draw_check_circle,
    "alert": _draw_alert,
    "info": _draw_info,
    "chevron_down": _draw_chevron_down,
    "chevron_right": _draw_chevron_right,
    "arrow_right": _draw_arrow_right,
    "refresh": _draw_refresh,
    "play": _draw_play,
    "file": _draw_file,
    "table": _draw_table,
    "code": _draw_code,
    "braces": _draw_code,
    "lock": _draw_lock,
    "key": _draw_key,
    "user": _draw_user,
    "heart": _draw_heart,
    "bell": _draw_bell,
    "sun": _draw_sun,
    "moon": _draw_moon,
    "plus": _draw_plus,
    "x": _draw_x,
    "filter": _draw_filter,
}

ICON_NAMES = frozenset(_DRAWERS)


def draw_icon(painter: QPainter, name: str, rect: QRectF, color, stroke: float = 1.8):
    """Draw a 24x24 line icon into rect using the given color."""
    painter.save()
    painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
    painter.translate(rect.left(), rect.top())
    scale = min(rect.width(), rect.height()) / 24.0
    painter.scale(scale, scale)

    qcolor = parse_color(color)
    pen = QPen(qcolor, stroke, Qt.PenStyle.SolidLine,
               Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
    painter.setPen(pen)
    painter.setBrush(Qt.BrushStyle.NoBrush)

    drawer = _DRAWERS.get(name, _draw_info)
    drawer(painter)
    painter.restore()


@lru_cache(maxsize=512)
def render_pixmap(name: str, color: str, size: int = 18, stroke: float = 1.8) -> QPixmap:
    pixel_size = max(1, int(size * 2))
    pixmap = QPixmap(pixel_size, pixel_size)
    pixmap.fill(Qt.GlobalColor.transparent)
    painter = QPainter(pixmap)
    draw_icon(painter, name, QRectF(0, 0, pixel_size, pixel_size), color, stroke)
    painter.end()
    pixmap.setDevicePixelRatio(2.0)
    return pixmap


def render_icon(name: str, color: str, size: int = 18, stroke: float = 1.8) -> QIcon:
    return QIcon(render_pixmap(name, color, size, stroke))


class Icon(QWidget):
    """Theme-aware icon widget."""

    def __init__(self, name: str, size: int = 18, role: str = "text",
                 color: str | None = None, stroke: float = 1.8, parent=None):
        super().__init__(parent)
        self._name = name
        self._role = role
        self._explicit_color = color
        self._stroke = stroke
        self.setFixedSize(size, size)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def resolved_color(self) -> QColor:
        if self._explicit_color:
            return QColor(self._explicit_color)
        return parse_color(theme_bus.color(self._role))

    def set_role(self, role: str):
        self._role = role
        self._explicit_color = None
        self.update()

    def set_color(self, color: str):
        self._explicit_color = color
        self.update()

    def set_icon_name(self, name: str):
        self._name = name
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        draw_icon(painter, self._name, QRectF(0, 0, self.width(), self.height()),
                  self.resolved_color(), self._stroke)
        painter.end()


class IconTile(QWidget):
    """Rounded tinted tile with a centered line icon."""

    ROLE_MAP = {
        "accent": ("accent_soft", "accent_text"),
        "accent2": ("accent2_soft", "accent2"),
        "success": ("success_soft", "success"),
        "warning": ("warning_soft", "warning"),
        "danger": ("danger_soft", "danger"),
        "cyan": ("cyan_soft", "cyan"),
        "pink": ("pink_soft", "pink"),
        "neutral": ("surface_hover", "text_secondary"),
    }

    def __init__(self, icon_name: str, role: str = "accent", size: int = 38,
                 icon_size: int | None = None, parent=None):
        super().__init__(parent)
        self._icon_name = icon_name
        self._role = role
        self._size = size
        self._icon_size = icon_size or int(size * 0.52)
        self.setFixedSize(size, size)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def set_role(self, role: str):
        self._role = role
        self.update()

    def set_icon_name(self, name: str):
        self._icon_name = name
        self.update()

    def paintEvent(self, event):
        bg_token, fg_token = self.ROLE_MAP.get(self._role, self.ROLE_MAP["accent"])
        bg = parse_color(theme_bus.color(bg_token))
        fg = parse_color(theme_bus.color(fg_token))
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(bg)
        radius = self._size * 0.28
        painter.drawRoundedRect(QRectF(0, 0, self.width(), self.height()), radius, radius)
        offset = (self._size - self._icon_size) / 2
        draw_icon(painter, self._icon_name,
                  QRectF(offset, offset, self._icon_size, self._icon_size), fg, 1.9)
        painter.end()


class LogoMark(QWidget):
    """Brand mark: rounded gradient tile with a forged sparkle."""

    def __init__(self, size: int = 34, parent=None):
        super().__init__(parent)
        self._size = size
        self.setFixedSize(size, size)
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        theme_bus.changed.connect(self._on_theme_changed)

    def _on_theme_changed(self, _name: str):
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        s = self._size
        rect = QRectF(0, 0, s, s)
        gradient = QLinearGradient(0, 0, s, s)
        gradient.setColorAt(0, parse_color(theme_bus.color("gradient_start")))
        gradient.setColorAt(1, parse_color(theme_bus.color("gradient_end")))
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QBrush(gradient))
        painter.drawRoundedRect(rect, s * 0.3, s * 0.3)

        # Soft inner highlight
        painter.setBrush(QColor(255, 255, 255, 24))
        painter.drawRoundedRect(QRectF(2, 2, s - 4, s * 0.44), s * 0.24, s * 0.24)

        painter.translate(s / 2, s / 2)
        scale = s / 34.0
        painter.scale(scale, scale)
        path = QPainterPath()
        path.moveTo(0, -10.5)
        path.cubicTo(1.4, -4.5, 3.7, -2.2, 9.7, -0.8)
        path.cubicTo(3.7, 0.6, 1.4, 2.9, 0, 8.9)
        path.cubicTo(-1.4, 2.9, -3.7, 0.6, -9.7, -0.8)
        path.cubicTo(-3.7, -2.2, -1.4, -4.5, 0, -10.5)
        path.closeSubpath()
        painter.setBrush(QColor("#FFFFFF"))
        painter.drawPath(path)
        painter.setBrush(QColor(255, 255, 255, 200))
        painter.drawEllipse(QPointF(7.2, 7.2), 1.7, 1.7)
        painter.end()
