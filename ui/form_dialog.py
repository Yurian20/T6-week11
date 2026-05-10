# Nama  : Yurian Fathur Fajar
# NIM   : F1D02310097
# Kelas : Pemrograman Visual D

from PySide6.QtWidgets import *


class PostDialog(QDialog):

    def __init__(self, parent=None, data=None):
        super().__init__(parent)

        self.setWindowTitle("Form Post")
        self.resize(400, 350)

        layout = QVBoxLayout()

        form = QFormLayout()

        self.title_input = QLineEdit()
        self.author_input = QLineEdit()
        self.slug_input = QLineEdit()

        self.status_input = QComboBox()
        self.status_input.addItems([
            "published",
            "draft"
        ])

        self.body_input = QTextEdit()

        form.addRow("Title", self.title_input)
        form.addRow("Author", self.author_input)
        form.addRow("Slug", self.slug_input)
        form.addRow("Status", self.status_input)
        form.addRow("Body", self.body_input)

        layout.addLayout(form)

        btn_layout = QHBoxLayout()

        self.btn_save = QPushButton("Simpan")
        self.btn_cancel = QPushButton("Batal")

        btn_layout.addWidget(self.btn_save)
        btn_layout.addWidget(self.btn_cancel)

        layout.addLayout(btn_layout)

        self.setLayout(layout)

        self.btn_save.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)

        # mode edit
        if data:

            self.title_input.setText(data["title"])
            self.author_input.setText(data["author"])
            self.slug_input.setText(data["slug"])
            self.body_input.setText(data["body"])
            self.status_input.setCurrentText(data["status"])

    def get_data(self):

        return {
            "title": self.title_input.text(),
            "author": self.author_input.text(),
            "slug": self.slug_input.text(),
            "body": self.body_input.toPlainText(),
            "status": self.status_input.currentText()
        }