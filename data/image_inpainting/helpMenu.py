"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces pyqt6 classes which carry out the functionality of Help menu.
"""

import webbrowser
import os

from PyQt6 import QtWidgets, QtGui, QtCore

CURR_DIR = os.getcwd()


class Documentation(QtGui.QAction):
    """Represents action for opening documentation of the application."""

    def __init__(self, parent):
        super().__init__(parent)

        self.setText("Documentation")
        self.triggered.connect(self.openDocs)

    def openDocs(self): 
        webbrowser.open_new_tab(CURR_DIR + "/docs/Image_inpainting_documentation.pdf")


class helpAbout(QtGui.QAction):
    """Represents action for opening new window/dialog with short information
    text about creation of the application. Using prepared .html file with rich text."""

    def __init__(self, parent):
        super().__init__(parent)

        self.setText("About")
        self.triggered.connect(self.openAbout)

    def openAbout(self):
        self.w = QtWidgets.QTextBrowser()
        self.w.setWindowTitle("About")
        self.w.setWindowIcon(QtGui.QIcon(CURR_DIR + "/data/icons/image.png"))
        self.w.resize(600, 100)
        self.w.setOpenExternalLinks(True)
        self.w.setSource(QtCore.QUrl.fromLocalFile(CURR_DIR + "/data/about.html"))
        self.w.show()
