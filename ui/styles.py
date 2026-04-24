def get_stylesheet():
    return """
    QMainWindow {
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:1,
            stop:0 #081224,
            stop:0.5 #0f172a,
            stop:1 #0b1020
        );
    }

    QFrame#topCard {
        background-color: rgba(10, 20, 45, 235);
        border: 1px solid rgba(110, 140, 200, 0.14);
        border-radius: 22px;
    }

    QFrame#card {
        background-color: rgba(12, 20, 38, 235);
        border: 1px solid rgba(110, 140, 200, 0.12);
        border-radius: 22px;
    }

    QLabel#titleLabel {
        color: white;
        font-size: 28px;
        font-weight: 800;
    }

    QLabel#subtitleLabel {
        color: #95a3bd;
        font-size: 13px;
        font-weight: 500;
    }

    QLabel#sectionTitle {
        color: #f8fafc;
        font-size: 18px;
        font-weight: 700;
    }

    QLabel#videoArea {
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:1,
            stop:0 #020617,
            stop:1 #071121
        );
        border: 1px solid #18263d;
        border-radius: 18px;
        color: #66748f;
        font-size: 20px;
        font-weight: 600;
    }

    QLabel#gestureArea {
        background: qlineargradient(
            x1:0, y1:0, x2:1, y2:1,
            stop:0 #020617,
            stop:1 #091224
        );
        border: 1px solid #18263d;
        border-radius: 18px;
        color: #94a3b8;
        font-size: 18px;
        font-weight: 600;
        padding: 8px;
    }

    QLabel#infoText {
        color: #e2e8f0;
        font-size: 14px;
        font-weight: 600;
        padding: 4px 0px;
    }

    QLabel#infoHint {
        color: #94a3b8;
        font-size: 13px;
        padding-top: 6px;
    }

    QLabel#infoGuide {
    color: #c7d2fe;
    font-size: 13px;
    font-weight: 500;
    line-height: 18px;
    padding: 10px 12px;
    background-color: rgba(59, 130, 246, 0.08);
    border: 1px solid rgba(96, 165, 250, 0.18);
    border-radius: 10px;
    }

    QLabel#statusOff {
        color: #ff7a7a;
        font-size: 16px;
        font-weight: 700;
        padding: 8px 14px;
        background-color: rgba(120, 20, 35, 0.28);
        border-radius: 14px;
    }

    QLabel#statusOn {
        color: #5be38a;
        font-size: 16px;
        font-weight: 700;
        padding: 8px 14px;
        background-color: rgba(20, 90, 45, 0.30);
        border-radius: 14px;
    }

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
        text-align: center;
    }

    QPushButton:hover {
        background-color: #233552;
        border: 1px solid #4f678d;
    }

    QPushButton:pressed {
        background-color: #30425f;
    }

    QPushButton:disabled {
        color: #73839b;
        background-color: #0f172a;
        border: 1px solid #1d2a40;
    }

    QPushButton#startButton {
        background-color: #16a34a;
        border: 1px solid #22c55e;
        color: white;
        font-weight: 800;
    }

    QPushButton#startButton:hover {
        background-color: #15803d;
    }

    QPushButton#stopButton {
        background-color: #dc2626;
        border: 1px solid #ef4444;
        color: white;
        font-weight: 800;
    }

    QPushButton#stopButton:hover {
        background-color: #b91c1c;
    }
    """