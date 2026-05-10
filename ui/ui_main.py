# Nama  : Yurian Fathur Fajar
# NIM   : F1D02310097
# Kelas : Pemrograman Visual D

from PySide6.QtWidgets import *
from PySide6.QtCore import Qt


class MainUI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Post Manager")
        self.resize(1000, 600)

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()

        title = QLabel("Post Manager API")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("title")

        layout.addWidget(title)

        # BUTTON
        btn_layout = QHBoxLayout()

        self.btn_add = QPushButton("➕ Tambah")
        self.btn_edit = QPushButton("✏ Edit")
        self.btn_delete = QPushButton("🗑 Hapus")
        self.btn_refresh = QPushButton("🔄 Refresh")

        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_delete)
        btn_layout.addWidget(self.btn_refresh)

        layout.addLayout(btn_layout)

        # TABLE
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels([
            "ID", "Title", "Author", "Status"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(self.table)

        # DETAIL
        self.detail = QTextEdit()
        self.detail.setReadOnly(True)

        layout.addWidget(self.detail)

        central.setLayout(layout)