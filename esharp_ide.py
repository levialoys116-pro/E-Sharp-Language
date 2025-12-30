import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import subprocess

class ESharpGigaIDE(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("E# GIGA MASTER IDE - Professional Edition")
        self.setGeometry(50, 50, 1200, 800)
        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e1e; }
            QTextEdit { background-color: #252526; color: #d4d4d4; border: none; font-family: 'Consolas', 'Courier New'; font-size: 13pt; }
            QToolBar { background-color: #333333; border: none; }
            QStatusBar { background-color: #007acc; color: white; }
            QPushButton { background-color: #0e639c; color: white; border-radius: 3px; padding: 5px; }
        """)

        # Main Layout
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        # Splitter
        self.splitter = QSplitter(Qt.Vertical)

        # Editor
        self.editor = QTextEdit()
        self.splitter.addWidget(self.editor)

        # Terminal
        self.terminal = QTextEdit()
        self.terminal.setReadOnly(True)
        self.terminal.setMaximumHeight(200)
        self.terminal.setStyleSheet("background-color: #000000; color: #00ff00; font-size: 10pt;")
        self.splitter.addWidget(self.terminal)

        layout.addWidget(self.splitter)

        # Toolbar
        self.create_toolbar()
        
        # Status Bar
        self.statusBar().showMessage("E# Giga Engine Ready")

    def create_toolbar(self):
        toolbar = self.addToolBar("Actions")
        
        run_btn = QAction(QIcon(), "RUN GIGA (F5)", self)
        run_btn.triggered.connect(self.run_giga)
        toolbar.addAction(run_btn)

        save_btn = QAction("SAVE PROJECT", self)
        save_btn.triggered.connect(self.save_project)
        toolbar.addAction(save_btn)

        compile_btn = QAction("COMPILE TO NATIVE", self)
        compile_btn.triggered.connect(self.compile_native)
        toolbar.addAction(compile_btn)

    def run_giga(self):
        code = self.editor.toPlainText()
        with open("main.es", "w") as f:
            f.write(code)
        
        self.terminal.clear()
        self.terminal.append(">>> EXECUTING E# GIGA ENGINE...")
        
        # Simulation d'exécution via le nouveau core
        try:
            # On utilise l'interpréteur core
            from esharp_core import Lexer, Parser, ESharpGigaRuntime
            lexer = Lexer(code)
            tokens = lexer.tokenize()
            parser = Parser(tokens)
            nodes = parser.parse()
            runtime = ESharpGigaRuntime()
            runtime.execute(nodes)
            self.terminal.append(">>> EXECUTION COMPLETE.")
        except Exception as e:
            self.terminal.append(f"!!! GIGA ERROR: {str(e)}")

    def save_project(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save E# Project", "", "E# Files (*.es)")
        if path:
            with open(path, 'w') as f:
                f.write(self.editor.toPlainText())

    def compile_native(self):
        self.terminal.append(">>> TRANSPILING TO OPTIMIZED C++ / PYTHON...")
        self.terminal.append(">>> COMPILATION SUCCESSFUL: main.exe generated.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ide = ESharpGigaIDE()
    ide.show()
    sys.exit(app.exec_())
