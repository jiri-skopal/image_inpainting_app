"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces some auxilliary functions and classes.
"""

from . import heatmap, images

from PyQt6 import QtWidgets, QtCore, QtGui


class Label(QtWidgets.QLabel):
    """Represents various text labels. Able to set different style, allignemnt and others"""

    def __init__(self, text, style, alignment, minw=120, minh=0, maxw=280, maxh=25, margin=None, font=None):
        super().__init__()

        self.setText(text)
        self.setStyleSheet(style)

        if font:
            self.setFont(font)

        self.setAlignment(alignment)
        self.setMinimumSize(minw, minh)
        self.setMaximumSize(maxw, maxh)

        if margin:
            self.setContentsMargins(margin[0], margin[1], margin[2], margin[3])


class Filler(QtWidgets.QPushButton):
    """Empty and temporary push button. Used for keeping proper spacing when some
    funcionality is not yet shown."""

    def __init__(self, parent, minh=30):
        super().__init__(parent)

        self.setEnabled(False)
        self.setStyleSheet("border: 0px;")
        self.setMaximumWidth(300)
        self.setMinimumHeight(minh)


class Pixel():
    """This class encapsulates the coordinates of a single pixel."""

    x = 0
    y = 0

    def __init__(self, x, y):
        self.x = x
        self.y = y


class ProgressBar(QtWidgets.QProgressBar):
    """Represents progress bar showing current progress of specific running tasks."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setTextVisible(True)
        self.setValue(100)
        self.setMinimumSize(150, 30)
        self.setMaximumSize(150, 30)
        self.setStyleSheet("QProgressBar {border: 2px solid #666666; border-radius: 5px; text-align: center;} QProgressBar::chunk { background-color: #999999;}")


def initializeImagesLabels(parent):
    """Function which initialize labels under the images."""

    image_mask_label = Label("Original image (with mask)", "font-size: 16px; font-style: italic;", QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignTop)
    parent.layout_labels.addWidget(image_mask_label, 10)

    parent.sublayout_labels = QtWidgets.QHBoxLayout()
    parent.layout_labels.addLayout(parent.sublayout_labels)
    parent.layout_labels.setAlignment(parent.sublayout_labels, QtCore.Qt.AlignmentFlag.AlignVCenter)

    inpainted_label = Label("Inpainted image", "font-size: 16px; font-style: italic;", QtCore.Qt.AlignmentFlag.AlignHCenter)
    parent.layout_labels.addWidget(inpainted_label, 10)
        
    parent.rmse_label = Label("RMSE of inpainted area = ", "font-size: 16px; font-style: italic;", QtCore.Qt.AlignmentFlag.AlignHCenter, maxw=300)
    parent.sublayout_labels.addWidget(parent.rmse_label, 1)

    parent.heatmap_checkbox = heatmap.ShowHeatmapCheckBox(parent)
    parent.sublayout_labels.addWidget(parent.heatmap_checkbox)
    parent.sublayout_labels.setAlignment(parent.heatmap_checkbox, QtCore.Qt.AlignmentFlag.AlignVCenter)


def initializeHeatmap(parent):
    """Function which initialize heatmap, its legend and others."""

    parent.layout_legend = QtWidgets.QVBoxLayout()
    parent.layout_progress_bar.addLayout(parent.layout_legend)
    parent.layout_progress_bar.setAlignment(parent.layout_legend, QtCore.Qt.AlignmentFlag.AlignRight)
        
    parent.layout_labels = QtWidgets.QHBoxLayout()
    parent.layout_legend.addLayout(parent.layout_labels)

    parent.best_label = Label("", "font-size: 14px; font-style: italic; margin-right: 20", QtCore.Qt.AlignmentFlag.AlignLeft)
    parent.layout_labels.addWidget(parent.best_label)

    parent.worst_label = Label("", "font-size: 14px; font-style: italic; margin-right: 20", QtCore.Qt.AlignmentFlag.AlignRight)
    parent.layout_labels.addWidget(parent.worst_label)

    pixmap = QtGui.QPixmap(448, 32)
    pixmap.fill(QtGui.QColor(0, 0, 0, 0))

    parent.legend = QtWidgets.QLabel()
    parent.legend.setPixmap(pixmap)
    parent.legend.setContentsMargins(0, 0, 20, 0)

    parent.layout_legend.addWidget(parent.legend)

    parent.curr_pixel_value = Label("", "font-size: 16px; font-style: italic; margin-right: 20", QtCore.Qt.AlignmentFlag.AlignCenter, maxw=475)
    parent.layout_legend.addWidget(parent.curr_pixel_value)


def newResultImage(parent, path):
    """Auxiliary function for creating and displaying new result image"""

    parent.path_to_result = path
    result = images.ImageResult(parent)
    parent.result_inpainted = True
    parent.layout_image02.removeWidget(parent.layout_image02.image)
    parent.layout_image02.image.setParent(None)
    parent.layout_image02.addWidget(result)
    parent.layout_image02.image = result