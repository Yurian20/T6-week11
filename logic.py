
# Nama  : Yurian Fathur Fajar
# NIM   : F1D02310097
# Kelas : Pemrograman Visual D

from PySide6.QtWidgets import *
from ui.worker import Worker

from ui.form_dialog import PostDialog
from api.api import (
    get_posts,
    create_post,
    update_post,
    delete_post
)


class Logic:

    def __init__(self, ui):

        self.ui = ui
        self.ui.btn_refresh.clicked.connect(self.load_posts)
        self.load_posts()
        self.ui.btn_add.clicked.connect(self.add_post)
        self.ui.btn_edit.clicked.connect(self.edit_post)
        self.ui.btn_delete.clicked.connect(self.delete_post)

    def load_posts(self):

        self.ui.statusBar().showMessage("Loading posts...")

        # SIMPAN worker jadi self
        self.worker = Worker(get_posts)

        self.worker.success.connect(self.show_posts)
        self.worker.error.connect(self.show_error)

        self.worker.start()

    def show_posts(self, data):

        print("DATA =", data)

        posts = data.get("data", [])

        self.ui.table.setRowCount(0)

        for post in posts:

            row = self.ui.table.rowCount()

            self.ui.table.insertRow(row)

            self.ui.table.setItem(
                row, 0,
                QTableWidgetItem(str(post.get("id", "")))
            )

            self.ui.table.setItem(
                row, 1,
                QTableWidgetItem(str(post.get("title", "")))
            )

            self.ui.table.setItem(
                row, 2,
                QTableWidgetItem(str(post.get("author", "")))
            )

            self.ui.table.setItem(
                row, 3,
                QTableWidgetItem(str(post.get("status", "")))
            )

        self.ui.statusBar().showMessage("Posts loaded")

    def show_error(self, error):

        QMessageBox.critical(
            self.ui,
            "Error",
            error
        )
    
    def add_post(self):

        dialog = PostDialog(self.ui)

        if dialog.exec():

            data = dialog.get_data()

            result = create_post(data)

            QMessageBox.information(
                self.ui,
                "Sukses",
                "Post berhasil ditambahkan"
            )

            self.load_posts()
    
    def edit_post(self):

        row = self.ui.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self.ui,
                "Peringatan",
                "Pilih data terlebih dahulu"
            )
            return

        post_id = self.ui.table.item(row, 0).text()

        data_lama = {
            "title": self.ui.table.item(row, 1).text(),
            "author": self.ui.table.item(row, 2).text(),
            "status": self.ui.table.item(row, 3).text(),
            "body": "Isi body...",
            "slug": self.ui.table.item(row, 1).text().lower().replace(" ", "-")
        }

        dialog = PostDialog(self.ui, data_lama)

        if dialog.exec():

            data_baru = dialog.get_data()

            result = update_post(post_id, data_baru)

            QMessageBox.information(
                self.ui,
                "Sukses",
                "Post berhasil diupdate"
            )

            self.load_posts()


    def delete_post(self):

        row = self.ui.table.currentRow()

        if row < 0:
            QMessageBox.warning(
                self.ui,
                "Peringatan",
                "Pilih data terlebih dahulu"
            )
            return

        post_id = self.ui.table.item(row, 0).text()

        title = self.ui.table.item(row, 1).text()

        konfirmasi = QMessageBox.question(
            self.ui,
            "Konfirmasi Hapus",
            f"Yakin ingin menghapus post '{title}' ?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:

            result = delete_post(post_id)

            QMessageBox.information(
                self.ui,
                "Sukses",
                "Post berhasil dihapus"
            )

            self.load_posts()