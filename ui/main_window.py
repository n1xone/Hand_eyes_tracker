import cv2

from PySide6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QGraphicsDropShadowEffect,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QVBoxLayout,
    QWidget,
)

from core.camera_thread import CameraThread
from ui.styles import get_stylesheet
from utils.image_helpers import cv_to_pixmap, fit_pixmap_to_label


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.camera_thread = None
        self.current_mode = "hands"

        self.photo_open = cv2.imread("assets/vsb.jpg")
        self.photo_close = cv2.imread("assets/osu.jpg")

        self._pix_open = cv_to_pixmap(self.photo_open)
        self._pix_close = cv_to_pixmap(self.photo_close)

        self.setWindowTitle("Tracker Pro")
        self.resize(1280, 780)
        self.setMinimumSize(920, 580)
        self.setStyleSheet(get_stylesheet())

        self._build_ui()
        self.set_mode_hands()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        root_layout = QVBoxLayout(central)
        root_layout.setContentsMargins(20, 20, 20, 20)
        root_layout.setSpacing(16)

        root_layout.addWidget(self._create_top_bar())

        content_layout = QHBoxLayout()
        content_layout.setSpacing(18)

        # Left side: camera
        left_panel = QVBoxLayout()
        left_panel.setSpacing(16)

        self.video_card, self.video_label = self._create_video_card()
        left_panel.addWidget(self.video_card, 1)

        # Right side: scrollable info + fixed controls
        right_side = QWidget()
        right_side.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)

        right_side_layout = QVBoxLayout(right_side)
        right_side_layout.setContentsMargins(0, 0, 0, 0)
        right_side_layout.setSpacing(16)

        # Scrollable upper section
        right_scroll = QScrollArea()
        right_scroll.setWidgetResizable(True)
        right_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        right_scroll.setFrameShape(QFrame.NoFrame)
        right_scroll.setStyleSheet("background: transparent; border: none;")
        right_scroll.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)

        right_scroll_content = QWidget()
        right_scroll_layout = QVBoxLayout(right_scroll_content)
        right_scroll_layout.setContentsMargins(0, 0, 0, 0)
        right_scroll_layout.setSpacing(16)

        self.info_card = self._create_info_card()
        self.gesture_card, self.gesture_label = self._create_gesture_card()

        right_scroll_layout.addWidget(self.info_card)
        right_scroll_layout.addWidget(self.gesture_card)
        right_scroll_layout.addStretch()

        right_scroll.setWidget(right_scroll_content)

        # Fixed bottom controls
        self.control_card = self._create_control_card()

        right_side_layout.addWidget(right_scroll, 1)
        right_side_layout.addWidget(self.control_card, 0)

        right_side.setMinimumWidth(320)
        right_side.setMaximumWidth(420)

        content_layout.addLayout(left_panel, 5)
        content_layout.addWidget(right_side, 2)

        root_layout.addLayout(content_layout, 1)

    def _create_top_bar(self):
        bar = QFrame()
        bar.setObjectName("topCard")
        bar.setFixedHeight(96)
        self._add_shadow(bar, blur=28, y_offset=6)

        layout = QHBoxLayout(bar)
        layout.setContentsMargins(22, 16, 22, 16)

        title_box = QVBoxLayout()

        title = QLabel("Tracker Pro")
        title.setObjectName("titleLabel")

        subtitle = QLabel("Hand & Eye Gesture Recognition Interface")
        subtitle.setObjectName("subtitleLabel")

        title_box.addWidget(title)
        title_box.addWidget(subtitle)

        layout.addLayout(title_box)
        layout.addStretch()

        self.status_label = QLabel("● Camera OFF")
        self.status_label.setObjectName("statusOff")
        layout.addWidget(self.status_label)

        return bar

    def _create_video_card(self):
        card = QFrame()
        card.setObjectName("card")
        self._add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        header = QLabel("Live Camera Feed")
        header.setObjectName("sectionTitle")
        layout.addWidget(header)

        label = QLabel("Click Start Camera")
        label.setObjectName("videoArea")
        label.setAlignment(Qt.AlignCenter)
        label.setMinimumSize(420, 260)
        label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        layout.addWidget(label, 1)
        return card, label

    def _create_info_card(self):
        card = QFrame()
        card.setObjectName("card")
        self._add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(10)

        title = QLabel("Session Info")
        title.setObjectName("sectionTitle")
        layout.addWidget(title)

        self.mode_label = QLabel("Mode: Hands")
        self.mode_label.setObjectName("infoText")

        self.state_label = QLabel("State: Idle")
        self.state_label.setObjectName("infoText")

        self.tip_label = QLabel(
            "How to use:\n"
            "• Open palm → OPEN\n"
            "• Closed fist → CLOSE"
        )
        self.tip_label.setObjectName("infoGuide")
        self.tip_label.setWordWrap(True)

        layout.addWidget(self.mode_label)
        layout.addWidget(self.state_label)
        layout.addWidget(self.tip_label)

        return card

    def _create_gesture_card(self):
        card = QFrame()
        card.setObjectName("card")
        self._add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(12)

        title = QLabel("Gesture Preview")
        title.setObjectName("sectionTitle")
        layout.addWidget(title)

        label = QLabel("No gesture")
        label.setObjectName("gestureArea")
        label.setAlignment(Qt.AlignCenter)
        label.setMinimumHeight(140)
        label.setMaximumHeight(200)
        label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        layout.addWidget(label)
        return card, label

    def _create_control_card(self):
        card = QFrame()
        card.setObjectName("card")
        self._add_shadow(card)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(10)

        title = QLabel("Controls")
        title.setObjectName("sectionTitle")
        layout.addWidget(title)

        self.btn_hands = QPushButton("✋ Hands Tracking")
        self.btn_hands.setCursor(Qt.PointingHandCursor)
        self.btn_hands.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_hands.clicked.connect(self.set_mode_hands)

        self.btn_eyes = QPushButton("👁 Eyes Tracking")
        self.btn_eyes.setCursor(Qt.PointingHandCursor)
        self.btn_eyes.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_eyes.clicked.connect(self.set_mode_eyes)

        self.btn_start = QPushButton("▶ Start Camera")
        self.btn_start.setObjectName("startButton")
        self.btn_start.setCursor(Qt.PointingHandCursor)
        self.btn_start.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_start.clicked.connect(self.start_camera)

        self.btn_stop = QPushButton("■ Stop Camera")
        self.btn_stop.setObjectName("stopButton")
        self.btn_stop.setCursor(Qt.PointingHandCursor)
        self.btn_stop.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.btn_stop.clicked.connect(self.stop_camera)
        self.btn_stop.setEnabled(False)

        layout.addWidget(self.btn_hands)
        layout.addWidget(self.btn_eyes)

        camera_row = QHBoxLayout()
        camera_row.setSpacing(8)
        camera_row.addWidget(self.btn_start)
        camera_row.addWidget(self.btn_stop)

        layout.addSpacing(4)
        layout.addLayout(camera_row)

        return card

    def _add_shadow(self, widget, blur=35, x_offset=0, y_offset=10):
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(blur)
        shadow.setXOffset(x_offset)
        shadow.setYOffset(y_offset)
        shadow.setColor(Qt.black)
        widget.setGraphicsEffect(shadow)

    def _style_mode_buttons(self, active):
        active_style = """
        QPushButton {
            background-color: #2f6df6;
            border: 1px solid #77a3ff;
            border-radius: 14px;
            color: white;
            font-size: 14px;
            font-weight: 800;
            padding: 10px 14px;
            min-height: 18px;
            max-height: 46px;
        }
        QPushButton:hover {
            background-color: #255ee0;
        }
        """

        inactive_style = """
        QPushButton {
            background-color: #1b2940;
            border: 1px solid #30425f;
            border-radius: 14px;
            color: #f3f6fb;
            font-size: 14px;
            font-weight: 700;
            padding: 10px 14px;
            min-height: 18px;
            max-height: 46px;
        }
        QPushButton:hover {
            background-color: #233552;
            border: 1px solid #4f678d;
        }
        """

        if active == "hands":
            self.btn_hands.setStyleSheet(active_style)
            self.btn_eyes.setStyleSheet(inactive_style)
        else:
            self.btn_hands.setStyleSheet(inactive_style)
            self.btn_eyes.setStyleSheet(active_style)

    def _animate_gesture_label(self):
        self.fade_anim = QPropertyAnimation(self.gesture_label, b"windowOpacity")
        self.fade_anim.setDuration(220)
        self.fade_anim.setStartValue(0.35)
        self.fade_anim.setEndValue(1.0)
        self.fade_anim.setEasingCurve(QEasingCurve.OutCubic)
        self.fade_anim.start()

    def _set_status_on(self):
        self.status_label.setText("● Camera ON")
        self.status_label.setObjectName("statusOn")
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)

    def _set_status_off(self):
        self.status_label.setText("● Camera OFF")
        self.status_label.setObjectName("statusOff")
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)

    def _set_status_error(self):
        self.status_label.setText("● Camera ERROR")
        self.status_label.setObjectName("statusOff")
        self.status_label.style().unpolish(self.status_label)
        self.status_label.style().polish(self.status_label)

    def start_camera(self):
        if self.camera_thread and self.camera_thread.isRunning():
            return

        self.video_label.clear()
        self.video_label.setText("Connecting to camera...")

        self.camera_thread = CameraThread(mode=self.current_mode, parent=self)
        self.camera_thread.frame_ready.connect(self.update_frame)
        self.camera_thread.gesture_open.connect(self.show_open)
        self.camera_thread.gesture_close.connect(self.show_close)
        self.camera_thread.gesture_none.connect(self.show_none)
        self.camera_thread.camera_error.connect(self.handle_camera_error)
        self.camera_thread.camera_started.connect(self.handle_camera_started)
        self.camera_thread.start()

        self.btn_start.setEnabled(False)
        self.btn_stop.setEnabled(True)
        self.state_label.setText("State: Starting camera")

    def handle_camera_started(self):
        self._set_status_on()
        self.state_label.setText("State: Running")

    def handle_camera_error(self, message: str):
        if self.camera_thread:
            try:
                self.camera_thread.frame_ready.disconnect()
                self.camera_thread.gesture_open.disconnect()
                self.camera_thread.gesture_close.disconnect()
                self.camera_thread.gesture_none.disconnect()
                self.camera_thread.camera_error.disconnect()
                self.camera_thread.camera_started.disconnect()
            except Exception:
                pass

            thread = self.camera_thread
            self.camera_thread = None
            thread.finished.connect(thread.deleteLater)
            thread.stop()

        self.video_label.clear()
        self.video_label.setText(message)

        self.gesture_label.clear()
        self.gesture_label.setText("No gesture")

        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)

        self._set_status_error()
        self.state_label.setText("State: Camera error")

    def stop_camera(self):
        if self.camera_thread:
            try:
                self.camera_thread.frame_ready.disconnect()
                self.camera_thread.gesture_open.disconnect()
                self.camera_thread.gesture_close.disconnect()
                self.camera_thread.gesture_none.disconnect()
                self.camera_thread.camera_error.disconnect()
                self.camera_thread.camera_started.disconnect()
            except Exception:
                pass

            thread = self.camera_thread
            self.camera_thread = None
            thread.finished.connect(thread.deleteLater)
            thread.stop()

        self.video_label.clear()
        self.video_label.setText("Camera Stopped")

        self.gesture_label.clear()
        self.gesture_label.setPixmap(QPixmap())
        self.gesture_label.setText("No gesture")

        self.btn_start.setEnabled(True)
        self.btn_stop.setEnabled(False)

        self._set_status_off()
        self.state_label.setText("State: Idle")

    def update_frame(self, qt_img):
        pix = QPixmap.fromImage(qt_img)
        self.video_label.setPixmap(
            pix.scaled(
                self.video_label.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )
        )

    def show_open(self):
        self.gesture_label.clear()

        if self._pix_open:
            self.gesture_label.setPixmap(
                fit_pixmap_to_label(self._pix_open, self.gesture_label)
            )
        else:
            self.gesture_label.setText("Open Palm")

        self.state_label.setText("State: Open detected")
        self._animate_gesture_label()

    def show_close(self):
        self.gesture_label.clear()

        if self._pix_close:
            self.gesture_label.setPixmap(
                fit_pixmap_to_label(self._pix_close, self.gesture_label)
            )
        else:
            self.gesture_label.setText("Fist")

        self.state_label.setText("State: Close detected")
        self._animate_gesture_label()

    def show_none(self):
        self.gesture_label.clear()
        self.gesture_label.setPixmap(QPixmap())
        self.gesture_label.setText("No stable gesture")
        self.state_label.setText("State: Waiting for gesture")
        self._animate_gesture_label()

    def set_mode_hands(self):
        self.current_mode = "hands"
        if self.camera_thread:
            self.camera_thread.set_mode("hands")

        self.mode_label.setText("Mode: Hands")
        self.tip_label.setText(
            "How to use:\n"
            "• Open palm → OPEN\n"
            "• Closed fist → CLOSE"
        )
        self._style_mode_buttons("hands")

    def set_mode_eyes(self):
        self.current_mode = "eyes"
        if self.camera_thread:
            self.camera_thread.set_mode("eyes")

        self.mode_label.setText("Mode: Eyes")
        self.tip_label.setText(
            "How to use:\n"
            "• Open eyes → OPEN\n"
            "• Closed eyes → CLOSE"
        )
        self._style_mode_buttons("eyes")

    def resizeEvent(self, event):
        super().resizeEvent(event)

        if self.gesture_label.pixmap() is not None and not self.gesture_label.pixmap().isNull():
            current_state = self.state_label.text()

            if "Open detected" in current_state and self._pix_open:
                self.gesture_label.setPixmap(
                    fit_pixmap_to_label(self._pix_open, self.gesture_label)
                )
            elif "Close detected" in current_state and self._pix_close:
                self.gesture_label.setPixmap(
                    fit_pixmap_to_label(self._pix_close, self.gesture_label)
                )

    def closeEvent(self, event):
        self.stop_camera()
        super().closeEvent(event)