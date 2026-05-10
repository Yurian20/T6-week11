# Nama  : Yurian Fathur Fajar
# NIM   : F1D02310097
# Kelas : Pemrograman Visual D

from PySide6.QtCore import QThread, Signal
import traceback


class Worker(QThread):

    success = Signal(object)
    error = Signal(str)

    def __init__(self, fn):
        super().__init__()

        self.fn = fn

    def run(self):

        try:
            result = self.fn()

            self.success.emit(result)

        except Exception:
            self.error.emit(traceback.format_exc())