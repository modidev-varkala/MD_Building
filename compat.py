"""Qt5/Qt6 and QGIS 3/QGIS 4 compatibility helpers.

Everything here works on both QGIS 3 (PyQt5) and QGIS 4 (PyQt6).
"""
from qgis.core import Qgis, QgsWkbTypes

# QAction lives in QtWidgets on Qt5 and in QtGui on Qt6.
try:
    from qgis.PyQt.QtGui import QAction
except ImportError:  # Qt5 / QGIS 3
    from qgis.PyQt.QtWidgets import QAction

# Geometry type constants: Qgis.GeometryType exists from QGIS 3.30; the old
# QgsWkbTypes.*Geometry names are removed in QGIS 4.
try:
    GEOM_LINE = Qgis.GeometryType.Line
    GEOM_POLYGON = Qgis.GeometryType.Polygon
except AttributeError:  # QGIS < 3.30
    GEOM_LINE = QgsWkbTypes.LineGeometry
    GEOM_POLYGON = QgsWkbTypes.PolygonGeometry

# Message levels: Qgis.MessageLevel.* is the scoped form needed by QGIS 4.
try:
    MSG_INFO = Qgis.MessageLevel.Info
    MSG_WARNING = Qgis.MessageLevel.Warning
except AttributeError:  # older QGIS 3
    MSG_INFO = Qgis.Info
    MSG_WARNING = Qgis.Warning


def event_point(event):
    """Pixel position (QPoint) of a mouse event on both Qt5 and Qt6."""
    try:
        return event.position().toPoint()  # Qt6
    except AttributeError:
        return event.pos()  # Qt5
