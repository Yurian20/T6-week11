# Nama  : Yurian Fathur Fajar
# NIM   : F1D02310097
# Kelas : Pemrograman Visual D

import sys

from PySide6.QtWidgets import QApplication

from ui.ui_main import MainUI
from logic import Logic


app = QApplication(sys.argv)

with open("styles/style.qss", "r") as f:
    app.setStyleSheet(f.read())

ui = MainUI()

logic = Logic(ui)

ui.show()

sys.exit(app.exec())