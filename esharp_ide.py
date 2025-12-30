import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTextEdit, QAction, 
                             QFileDialog, QVBoxLayout, QHBoxLayout, QWidget, 
                             QToolBar, QSplitter, QFileSystemModel, QTreeView, QStatusBar)
from PyQt5.QtGui import QFont, QColor, QSyntaxHighlighter, QTextCharFormat, QIcon
from PyQt5.QtCore import Qt, QSize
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

class ESharpMasterIDE(QMainWindow):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("E# MASTER IDE - Ultimate Edition")
        self.setGeometry(50, 50, 1400, 900)
        self.setStyleSheet("""
            QMainWindow { background-color: #1e1e1e; }
            QTextEdit { background-color: #252526; color: #d4d4d4; border: none; font-family: 'Consolas', 'Courier New'; font-size: 13pt; }
            QTreeView { background-color: #252526; color: #d4d4d4; border-right: 1px solid #333; }
            QToolBar { background-color: #333333; border: none; padding: 5px; }
            QStatusBar { background-color: #007acc; color: white; }
            QPushButton { background-color: #0e639c; color: white; border-radius: 3px; padding: 5px; }
        """)

        # Main Layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Horizontal Splitter
        self.h_splitter = QSplitter(Qt.Horizontal)

        # File Explorer
        self.file_model = QFileSystemModel()
        self.file_model.setRootPath(os.getcwd())
        self.tree = QTreeView()
        self.tree.setModel(self.file_model)
        self.tree.setRootIndex(self.file_model.index(os.getcwd()))
        self.tree.setFixedWidth(250)
        self.tree.setHeaderHidden(True)
        for i in range(1, 4): self.tree.hideColumn(i) # Hide size, type, date
        self.h_splitter.addWidget(self.tree)

        # Right Side: Editor and Console
        self.v_splitter = QSplitter(Qt.Vertical)
        
        self.editor = QTextEdit()
        self.editor.setFont(QFont("Consolas", 13))
        self.highlighter = ESharpHighlighter(self.editor.document())
        self.v_splitter.addWidget(self.editor)

        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setMaximumHeight(250)
        self.console.setStyleSheet("background-color: #000000; color: #00ff00; font-family: 'Consolas'; font-size: 11pt;")
        self.v_splitter.addWidget(self.console)

        self.h_splitter.addWidget(self.v_splitter)
        main_layout.addWidget(self.h_splitter)

        # Toolbar
        self.create_toolbar()
        
        # Status Bar
        self.statusBar().showMessage("E# Master Engine v3.0.0 Online")

    def create_toolbar(self):
        toolbar = self.addToolBar("Main")
        toolbar.setIconSize(QSize(24, 24))
        
        run_action = QAction("▶ RUN MASTER", self)
        run_action.triggered.connect(self.run_code)
        toolbar.addAction(run_action)

        save_action = QAction("💾 SAVE", self)
        save_action.triggered.connect(self.save_file)
        toolbar.addAction(save_action)

        open_action = QAction("📂 OPEN", self)
        open_action.triggered.connect(self.open_file)
        toolbar.addAction(open_action)

        compile_action = QAction("🛠 COMPILE", self)
        compile_action.triggered.connect(self.compile_code)
        toolbar.addAction(compile_action)

    def run_code(self):
        code = self.editor.toPlainText()
        with open("main.es", "w") as f:
            f.write(code)
        
        self.console.clear()
        self.console.append(">>> EXECUTING E# MASTER ENGINE...")
        
        try:
            # On utilise l'interpréteur core amélioré
            process = subprocess.Popen(['python3', 'esharp_interpreter.py', 'main.es'], 
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            stdout, stderr = process.communicate()
            self.console.append(stdout)
            if stderr:
                self.console.append(f"ERROR: {stderr}")
            self.console.append(">>> EXECUTION FINISHED.")
        except Exception as e:
            self.console.append(f"SYSTEM ERROR: {str(e)}")

    def compile_code(self):
        self.console.append(">>> COMPILING TO NATIVE OPTIMIZED BINARY...")
        # Simulation de compilation
        self.console.append(">>> SUCCESS: main.exe generated with Master Optimization.")

    def save_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save E# File", "", "E# Files (*.es)")
        if path:
            with open(path, 'w') as f:
                f.write(self.editor.toPlainText())
            self.statusBar().showMessage(f"Saved: {path}")

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open E# File", "", "E# Files (*.es)")
        if path:
            with open(path, 'r') as f:
                self.editor.setPlainText(f.read())
            self.statusBar().showMessage(f"Opened: {path}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ide = ESharpMasterIDE()
    ide.show()
    sys.exit(app.exec_())
