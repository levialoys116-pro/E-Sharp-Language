from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QVBoxLayout, QWidget
import sys

class ESharpGUI:
    def __init__(self):
        self.app = QApplication.instance()
        if not self.app:
            self.app = QApplication(sys.argv)
        self.windows = []

    def createWindow(self, title="E# Window", width=400, height=300):
        window = QMainWindow()
        window.setWindowTitle(title)
        window.resize(width, height)
        
        central_widget = QWidget()
        window.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        
        # Stockage pour accès ultérieur
        window.esharp_layout = layout
        self.windows.append(window)
        return window

    def addButton(self, window, text, callback):
        btn = QPushButton(text)
        btn.clicked.connect(callback)
        window.esharp_layout.addWidget(btn)
        return btn

    def addLabel(self, window, text):
        label = QLabel(text)
        window.esharp_layout.addWidget(label)
        return label

    def run(self):
        for window in self.windows:
            window.show()
        self.app.exec_()

# Instance globale pour le module
gui = ESharpGUI()
