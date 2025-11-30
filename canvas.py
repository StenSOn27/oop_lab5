import threading
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPen
from PyQt6.QtCore import Qt, pyqtSignal
from shape_factory import ShapeFactory

class Canvas(QWidget):
    shape_added = pyqtSignal(object)

    __singleton_lock = threading.Lock()
    __singleton_instance = None

    @classmethod
    def instance(cls):
        if not cls.__singleton_instance:
            with cls.__singleton_lock:
                if not cls.__singleton_instance:
                    cls.__singleton_instance = cls()
        return cls.__singleton_instance

    def __init__(self, parent=None, max_shapes=132):
        super().__init__(parent)
        self.N = max_shapes
        self.pcshape = [None] * self.N
        self.obj_count = 0

        self.current_type = None
        self.temp_shape = None
        self.drawing = False

        self.highlighted_index = -1
        self.deleted_index = -1

    def set_shape_type(self, t):
        self.current_type = t

    def mousePressEvent(self, e):
        if e.button() == Qt.MouseButton.LeftButton and self.current_type:
            self.drawing = True
            self.temp_shape = ShapeFactory.create_shape(self.current_type)
            self.temp_shape.set_start(e.position().x(), e.position().y())
            self.temp_shape.set_end(e.position().x(), e.position().y())

    def mouseMoveEvent(self, e):
        if self.drawing:
            self.temp_shape.set_end(e.position().x(), e.position().y())
            self.update()

    def mouseReleaseEvent(self, e):
        if self.drawing:
            self.temp_shape.set_end(e.position().x(), e.position().y())
            self.pcshape[self.obj_count] = self.temp_shape
            self.obj_count += 1

            self.shape_added.emit(self.pcshape[self.obj_count-1])

            self.temp_shape = None
            self.drawing = False
            self.update()

    def highlight_shape(self, shape_to_highlight):
        for i, shape in enumerate(self.pcshape[:self.obj_count]):
            if shape is shape_to_highlight:
                self.highlighted_index = i
                break
        self.update()

    def paintEvent(self, e):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)

        for i, shape in enumerate(self.pcshape[:self.obj_count]):
            if shape is not None:
                if i == self.highlighted_index:
                    pen = QPen(Qt.GlobalColor.red, 3)
                    p.setPen(pen)
                    shape.draw(p, filled=True)
                else:
                    pen = QPen(Qt.GlobalColor.black, 1)
                    p.setPen(pen)
                    shape.draw(p, filled=True)

        if self.temp_shape is not None:
            pen = QPen(Qt.GlobalColor.black, 2)
            pen.setStyle(Qt.PenStyle.CustomDashLine)
            pen.setDashPattern([6, 3])
            p.setPen(pen)
            self.temp_shape.draw(p, filled=False)
