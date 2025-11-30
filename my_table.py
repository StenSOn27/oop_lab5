from PyQt6.QtWidgets import QDialog, QVBoxLayout, QTableWidget, QTableWidgetItem
from PyQt6.QtCore import Qt, pyqtSignal

class TableWindow(QDialog):
    row_selected = pyqtSignal(object)
    row_deleted = pyqtSignal(object)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Список об'єктів")
        self.setMinimumSize(500, 400)

        self.shapes_list = []

        layout = QVBoxLayout(self)

        self.table = QTableWidget(0, 5, self)
        self.table.setHorizontalHeaderLabels(["Name", "x1", "y1", "x2", "y2"])
        self.table.setColumnWidth(0, 140)
        self.table.setColumnWidth(1, 70)
        self.table.setColumnWidth(2, 70)
        self.table.setColumnWidth(3, 70)
        self.table.setColumnWidth(4, 70)
        self.table.setVerticalScrollMode(QTableWidget.ScrollMode.ScrollPerPixel)

        layout.addWidget(self.table)
        self.setWindowModality(Qt.WindowModality.NonModal)

        self.table.itemSelectionChanged.connect(self.on_selection_changed)

    def add_row(self, shape):
        row = self.table.rowCount()
        self.table.insertRow(row)

        self.shapes_list.append(shape)

        self.table.setItem(row, 0, QTableWidgetItem(shape.__class__.__name__))
        self.table.setItem(row, 1, QTableWidgetItem(str(shape.x1)))
        self.table.setItem(row, 2, QTableWidgetItem(str(shape.y1)))
        self.table.setItem(row, 3, QTableWidgetItem(str(shape.x2)))
        self.table.setItem(row, 4, QTableWidgetItem(str(shape.y2)))

        self.table.scrollToBottom()

    def on_selection_changed(self):
        selected_row = self.table.currentRow()
        if selected_row < 0 or selected_row >= len(self.shapes_list):
            return

        shape = self.shapes_list[selected_row]
        self.row_selected.emit(shape)