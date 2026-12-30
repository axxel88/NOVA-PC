from PySide6.QtWidgets import QMainWindow, QLabel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('NOVA PC')
        self.resize(1200, 700)
        self.setCentralWidget(QLabel('Bienvenue dans NOVA PC'))
