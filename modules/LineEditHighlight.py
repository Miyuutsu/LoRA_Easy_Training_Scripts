from PySide6 import QtCore, QtGui, QtWidgets


class LineEditWithHighlight(QtWidgets.QLineEdit):
    def __init__(self, parent: QtWidgets.QWidget = None) -> None:
        super().__init__(parent)
        self.highlight = True

    def focusInEvent(self, arg__1: QtGui.QFocusEvent) -> None:
        if not self.highlight or len(self.text()) == 0:
            super().focusInEvent(arg__1)
        else:
            QtCore.QTimer.singleShot(0, self.selectAll)
