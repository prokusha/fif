import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QListWidget, QTextEdit, QHBoxLayout, QLineEdit
from PyQt6.QtGui import QTextCharFormat, QColor, QTextCursor
import logic

# Создаем свой класс, наследуясь от QMainWindow (или QWidget)
class MainWindow(QMainWindow):
    dir_path: str
    files_paths: List[str]
    query_files: List[int]
    query: str

    def __init__(self):
        self.dir_path = ""
        self.files_paths = []
        self.query_files = []
        self.query = ""

        super().__init__()
        self.setWindowTitle("Выбрать папку")
        self.resize(1000, 800)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Введите текст для поиска в файлах...")
        self.search_input.textChanged.connect(self.search_text)

        self.button = QPushButton("Открыть проводник")
        self.button.clicked.connect(self.explorer_files)

        self.list_widget = QListWidget()
        self.list_widget.currentRowChanged.connect(self.select_file)
        self.text_preview = QTextEdit()
        self.text_preview.setReadOnly(True)

        l_layout = QVBoxLayout()
        l_layout.addWidget(self.button)
        l_layout.addWidget(self.search_input)
        l_layout.addWidget(self.list_widget, 1)

        content_layout = QHBoxLayout()
        content_layout.addLayout(l_layout)
        content_layout.addWidget(self.text_preview, 2)

        main_layout = QVBoxLayout()
        main_layout.addLayout(content_layout)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def explorer_files(self):
        self.dir_path = logic.open_explorer()
        self.files_paths = logic.scan_folder(self.dir_path)
        self.list_widget.clear()
        for data in self.files_paths:
            self.list_widget.addItem(data.name)

    def select_file(self, index: int):
        if index == -1:
            return
        if 0 <= index < len(self.files_paths):
            content = logic.read_file(self.files_paths[index])
            self.text_preview.setText(content)
            self.highlight_text()

    def search_text(self):
        self.query = self.search_input.text().lower()

        self.query_files = logic.get_query_files(self.files_paths, self.query)
        print(self.query_files)
        for i in range(self.list_widget.count()):
            item = self.list_widget.item(i)
            if i in self.query_files:
                item.setForeground(QColor("red"))
            else:
                item.setForeground(QColor("white"))
        self.highlight_text()

    def highlight_text(self):
        cursor = self.text_preview.textCursor()
        cursor.select(QTextCursor.SelectionType.Document)
        cursor.setCharFormat(QTextCharFormat())

        if not self.query:
            return

        fmt = QTextCharFormat()
        fmt.setBackground(QColor("yellow"))
        fmt.setForeground(QColor("red"))

        cursor = self.text_preview.document().find(self.query)
        while not cursor.isNull():
            cursor.mergeCharFormat(fmt)
            cursor = self.text_preview.document().find(self.query, cursor)


