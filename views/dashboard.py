from PyQt5.QtCore import pyqtSignal, pyqtBoundSignal
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton

from controllers.project_manager import ProjectManager
from views.pages import Page


class Dashboard(Page):
    def __init__(self, project_manager: ProjectManager, parent = None):
        super().__init__(parent)
        self.vbox = QVBoxLayout()
        self.setLayout(self.vbox)

        self.new_project_button = QPushButton("New Project")
        self.new_project_button.clicked.connect(lambda: self.navigate.emit("new_project"))
        self.vbox.addWidget(self.new_project_button)

    def page_name(self):
        return "dashboard"