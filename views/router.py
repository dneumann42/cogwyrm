from PyQt5.QtWidgets import QStackedWidget, QWidget


class Router:
    def __init__(self, stack: QStackedWidget):
        self.stack = stack
        self.index_stack = []
        self.routes: dict[str, QWidget] = {}
        self.indices: dict[str, int] = {}

    def register(self, name: str, widget: QWidget):
        if name in self.routes:
            raise ValueError(f"Route {name} already registered.")
        index = self.stack.addWidget(widget)
        self.routes[name] = widget
        self.indices[name] = index

    def navigate(self, name: str):
        if name not in self.indices:
            raise ValueError(f"Route {name} not registered.")
        self.index_stack.append(self.stack.currentIndex())
        self.stack.setCurrentIndex(self.indices[name])

    def navigate_back(self):
        index = self.index_stack.pop()
        self.stack.setCurrentIndex(index)

    def widget_for(self, name: str) -> QWidget:
        return self.routes[name]