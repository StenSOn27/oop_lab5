import importlib

class ShapeFactory:
    SHAPE_CLASSES = {
        "point": "shapes.point.PointShape",
        "line": "shapes.line.LineShape",
        "rect": "shapes.rect.RectShape",
        "ellipse": "shapes.ellipse.EllipseShape",
        "linecirc": "shapes.line_with_circles.LineOOShape",
        "cube": "shapes.cube.CubeFrame",
    }

    @classmethod
    def create_shape(cls, shape_type: str):
        path = cls.SHAPE_CLASSES.get(shape_type)
        if not path:
            return None

        module_name, class_name = path.rsplit(".", 1)
        module = importlib.import_module(module_name)
        shape_cls = getattr(module, class_name)
        return shape_cls()
