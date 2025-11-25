from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import QWidget

from views.router import Router


class Page(QWidget):
    navigate = pyqtSignal(str)
    navigateBack = pyqtSignal()

    def page_name(self):
        raise NotImplementedError

    def connect(self, router: Router):
        router.register(self.page_name(), self)
        self.navigate.connect(router.navigate)
        self.navigateBack.connect(router.navigate_back)