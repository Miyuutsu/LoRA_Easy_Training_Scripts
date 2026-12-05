import time
from pathlib import Path

from PySide6 import QtCore, QtGui, QtWidgets


class QueueItem(QtWidgets.QPushButton):
    QueueSelected = QtCore.Signal(object)

    def __init__(self, parent: QtWidgets.QWidget = None) -> None:
        super().__init__(parent)
        self.queue_file = Path(f"queue_store/{time.time_ns()}.toml")
        self.setCheckable(True)
        self.setChecked(False)
        self.setSizePolicy(
            QtWidgets.QSizePolicy.Policy.Minimum, QtWidgets.QSizePolicy.Policy.Maximum
        )
        self.clicked.connect(self.get_queue_file)

    @QtCore.Slot()
    def get_queue_file(self) -> None:
        if self.isChecked():
            self.QueueSelected.emit(self)

    def mousePressEvent(self, e: QtGui.QMouseEvent) -> None:
        if self.isChecked():
            return
        super().mousePressEvent(e)
