from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QDockWidget, \
    QStackedWidget
from qtreload.install import install_hot_reload

from controllers.project_manager import ProjectManager
from views.dashboard import Dashboard
from views.new_project import NewProject
from views.router import Router


class Cogwyrm:
    def __init__(self):
        self.project_manager = ProjectManager()

    def load(self):
        self.project_manager.read()


class CogwyrmWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.router = None
        self.stack = None
        self.reloader = None
        self.dashboard = None
        self.state = Cogwyrm()

        self.pages = [
            NewProject(self.state.project_manager),
            Dashboard(self.state.project_manager)
        ]

        self.setWindowTitle("Cogwyrm")
        self.resize(800, 600)
        self.setup_reloader()
        self.build_ui()
        self.state.load()

    def setup_reloader(self):
        self.reloader = install_hot_reload()
        dock = QDockWidget("Hot Reload", self)
        dock.setWidget(self.reloader)
        self.addDockWidget(Qt.DockWidgetArea.RightDockWidgetArea, dock)

    def build_ui(self):
        self.stack = QStackedWidget(self)
        self.router = Router(self.stack)
        self.setCentralWidget(self.stack)
        self.build_pages()

    def build_pages(self):
        for page in self.pages:
            page.connect(self.router)

        self.router.navigate("dashboard")

def main():
    import sys
    app = QApplication(sys.argv)

    window = CogwyrmWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
