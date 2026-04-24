import cv2

from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPixmap


def cv_to_pixmap(cv_img):
    if cv_img is None:
        return None

    rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    height, width, channels = rgb.shape

    qimg = QImage(
        rgb.data,
        width,
        height,
        channels * width,
        QImage.Format_RGB888
    )

    return QPixmap.fromImage(qimg.copy())


def fit_pixmap_to_label(pixmap: QPixmap, label):
    if pixmap is None:
        return None

    target_size = label.contentsRect().size()
    if target_size.width() <= 0 or target_size.height() <= 0:
        target_size = label.size()

    return pixmap.scaled(
        target_size,
        Qt.KeepAspectRatio,
        Qt.SmoothTransformation
    )