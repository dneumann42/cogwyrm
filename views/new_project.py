from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QWidget, QPushButton, QVBoxLayout, QFormLayout, QLineEdit, QHBoxLayout

from controllers.project_manager import ProjectManager
from models.projects import Project, VcsKind
from views.pages import Page


class NewProject(Page):
    submitted = pyqtSignal(Project)

    def __init__(self, project_manager: ProjectManager, parent=None):
        super().__init__(parent)

        self.remote_url_line = None
        self.name_line = None

        self.form = QFormLayout()
        self.setLayout(self.form)

        self.build_form()
        self.build_actions()

    def page_name(self):
        return "new_project"

    def build_project_from_form(self) -> Project:
        return Project(
            name=self.name_line.text(),
            remoteUrl=self.remote_url_line.text(),
            vcs=VcsKind.GIT
        )

    def build_form(self):
        self.name_line = QLineEdit()
        self.remote_url_line = QLineEdit()

        self.form.addRow("Name:", self.name_line)
        self.form.addRow("Remote URL:", self.remote_url_line)

        # TODO: Vcs picker

    def build_actions(self):
        hbox = QHBoxLayout()

        cancel = QPushButton("Cancel")
        cancel.clicked.connect(lambda: self.navigateBack.emit())

        # TODO: validate
        submit = QPushButton("Create")
        # submit.clicked.commect(lambda: self.)

        self.form.addRow(cancel, submit)
