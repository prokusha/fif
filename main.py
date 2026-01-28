import sys
import window
from PyQt6.QtWidgets import QApplication

app = QApplication(sys.argv)

window = window.MainWindow()
window.show()

sys.exit(app.exec())
