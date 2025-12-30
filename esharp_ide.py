import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTextEdit, QAction, 
                             QFileDialog, QVBoxLayout, QWidget, QToolBar, QSplitter)
from PyQt5.QtGui import QFont, QColor, QSyntaxHighlighter, QTextCharFormat
from PyQt5.QtCore import Qt
import subprocess

class ESharpHighlighter(QSyntaxHighlighter):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.highlighting_rules = []

        # Mots-clés
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor("#C678DD"))
        keyword_format.setFontWeight(QFont.Bold)
        keywords = ["func", "class", "import", "from", "if", "else", "elif", "for", "while", "return", "let"]
        for word in keywords:
            pattern = f"\\b{word}\\b"
            self.highlighting_rules.append((pattern, keyword_format))

        # Strings
        string_format = QTextCharFormat()
        string_format.setForeground(QColor("#98C379"))
        self.highlighting_rules.append(("\"[^\"]*\"", string_format))
        self.highlighting_rules.append(("'[^']*'", string_format))

        # Commentaires
        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor("#5C6370"))
        self.highlighting_rules.append(("#.*", comment_format))

    def highlightBlock(self, text):
        for pattern, format in self.highlighting_rules:
            import re
            for match in re.finditer(pattern, text):
                self.setFormat(match.start(), match.end() - match.start(), format)

class ESharpIDE(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("E# Master IDE")
        self.setGeometry(100, 100, 1000, 700)

        # Layout principal
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Splitter pour éditeur et console
        splitter = QSplitter(Qt.Vertical)

        # Éditeur de code
        self.editor = QTextEdit()
        self.editor.setFont(QFont("Courier New", 12))
        self.highlighter = ESharpHighlighter(self.editor.document())
        splitter.addWidget(self.editor)

        # Console de sortie
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setStyleSheet("background-color: #1e1e1e; color: #ffffff;")
        self.console.setFont(QFont("Courier New", 10))
        splitter.addWidget(self.console)

        layout.addWidget(splitter)

        # Barre d'outils
        toolbar = self.addToolBar("Main")
        
        run_action = QAction("Run (F5)", self)
        run_action.triggered.connect(self.run_code)
        toolbar.addAction(run_action)

        save_action = QAction("Save", self)
        save_action.triggered.connect(self.save_file)
        toolbar.addAction(save_action)

        open_action = QAction("Open", self)
        open_action.triggered.connect(self.open_file)
        toolbar.addAction(open_action)

    def run_code(self):
        code = self.editor.toPlainText()
        with open("temp_run.es", "w") as f:
            f.write(code)
        
        self.console.clear()
        self.console.append("--- Running E# Code ---")
        
        # Exécution via l'interpréteur
        try:
            process = subprocess.Popen(['python3', 'esharp_interpreter.py', 'temp_run.es'], 
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            stdout, stderr = process.communicate()
            self.console.append(stdout)
            if stderr:
                self.console.append(f"Error: {stderr}")
        except Exception as e:
            self.console.append(f"System Error: {str(e)}")

    def save_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save E# File", "", "E# Files (*.es)")
        if path:
            with open(path, 'w') as f:
                f.write(self.editor.toPlainText())

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open E# File", "", "E# Files (*.es)")
        if path:
            with open(path, 'r') as f:
                self.editor.setPlainText(f.read())

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ide = ESharpIDE()
    ide.show()
    sys.exit(app.exec_())
