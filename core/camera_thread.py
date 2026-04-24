import cv2

from PySide6.QtCore import QThread, Signal
from PySide6.QtGui import QImage

from mediapipe.python.solutions import drawing_utils
from mediapipe.python.solutions import hands as mp_hands
from mediapipe.python.solutions import face_mesh as mp_face_mesh


class CameraThread(QThread):
    frame_ready = Signal(QImage)
    gesture_open = Signal()
    gesture_close = Signal()
    gesture_none = Signal()
    camera_error = Signal(str)
    camera_started = Signal()

    def __init__(self, mode="hands", parent=None):
        super().__init__(parent)
        self.mode = mode
        self._running = False

    def set_mode(self, mode: str):
        self.mode = mode

    def run(self):
        try:
            face_mesh = mp_face_mesh.FaceMesh(refine_landmarks=True)

            hands = mp_hands.Hands(
                static_image_mode=False,
                max_num_hands=2,
                min_detection_confidence=0.5
            )
        except Exception as error:
            self.camera_error.emit(f"MediaPipe initialization failed: {error}")
            return

        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            self.camera_error.emit("Failed to open camera.")
            hands.close()
            face_mesh.close()
            return

        self._running = True
        self.camera_started.emit()

        while self._running and cap.isOpened():
            success, img = cap.read()
            if not success or img is None:
                continue

            img = cv2.flip(img, 1)
            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

            try:
                if self.mode == "hands":
                    results = hands.process(img_rgb)

                    if results.multi_hand_landmarks:
                        for hand_landmarks in results.multi_hand_landmarks:
                            drawing_utils.draw_landmarks(
                                img,
                                hand_landmarks,
                                mp_hands.HAND_CONNECTIONS
                            )

                            lm = hand_landmarks.landmark

                            thumb_up = lm[4].y < lm[0].y
                            index_up = lm[4].y < lm[8].y
                            middle_up = lm[4].y < lm[12].y
                            ring_up = lm[4].y < lm[16].y
                            pinky_up = lm[4].y < lm[20].y

                            if thumb_up and index_up and middle_up and ring_up and pinky_up:
                                self.gesture_open.emit()
                            elif (
                                not thumb_up and not index_up and not middle_up
                                and not ring_up and not pinky_up
                            ):
                                self.gesture_close.emit()
                            else:
                                self.gesture_none.emit()
                    else:
                        self.gesture_none.emit()

                elif self.mode == "eyes":
                    results_face = face_mesh.process(img_rgb)

                    if results_face.multi_face_landmarks:
                        for face_landmarks in results_face.multi_face_landmarks:
                            drawing_utils.draw_landmarks(
                                img,
                                face_landmarks,
                                mp_face_mesh.FACEMESH_CONTOURS
                            )

                            pts = face_landmarks.landmark

                            left_eye_top = pts[159].y
                            left_eye_bottom = pts[145].y
                            right_eye_top = pts[386].y
                            right_eye_bottom = pts[374].y

                            eyelid_distance = (
                                (left_eye_bottom - left_eye_top) +
                                (right_eye_bottom - right_eye_top)
                            ) / 2

                            if eyelid_distance < 0.012:
                                self.gesture_close.emit()
                            else:
                                self.gesture_open.emit()
                    else:
                        self.gesture_none.emit()

            except Exception:
                self.gesture_none.emit()

            img_rgb_display = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            height, width, channels = img_rgb_display.shape

            qt_img = QImage(
                img_rgb_display.data,
                width,
                height,
                channels * width,
                QImage.Format_RGB888
            )
            self.frame_ready.emit(qt_img.copy())

        cap.release()
        hands.close()
        face_mesh.close()

    def stop(self):
        self._running = False
        self.wait()