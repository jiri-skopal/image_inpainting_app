"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces pyqt6 classes which carry out the functionality of creating
             random mask and its settings.
"""

import numpy as np

from ..inpainting_methods.RFR_inpainting import dataset
from . import messages
from PyQt6 import QtWidgets, QtGui, QtCore


class CreateRandomMaskButton(QtWidgets.QPushButton):
    """Pushable button in mask painting menu. Generates and then visualize random mask when clicked.
    Using functin for creating random mask from GitHub repository of RFR method."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setMinimumSize(120, 34)
        self.setMaximumSize(120, 34)
        self.setText("Random mask")
        self.setStyleSheet("border: 2px solid #666666; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff")
        self.pressed.connect(self.createRandomMask)

    def createRandomMask(self):
        if hasattr(self.parent, "image_opened") and self.parent.image_opened:
            self.parent.progress_bar_label.setText("Generating a random mask in progress..")
            self.parent.progress_bar.setValue(0)

            temp_dir = QtCore.QTemporaryDir()
            if temp_dir.isValid():
                if self.parent.random_mask_width_same_as_pen.isChecked():
                    new_mask = dataset.generate_stroke_mask([self.parent.layout_image01.image.original_pixmap.width(), self.parent.layout_image01.image.original_pixmap.height()],
                                                           maxBrushWidth=self.parent.pen_size.value(), margin=self.parent.random_mask_margin_selector.value())
                else:
                    new_mask = dataset.generate_stroke_mask([self.parent.layout_image01.image.original_pixmap.width(), self.parent.layout_image01.image.original_pixmap.height()],
                                                           maxBrushWidth=self.parent.random_mask_width_selector.value(), margin=self.parent.random_mask_margin_selector.value())
                new_mask = (new_mask>0).astype(np.uint8) * 255

                height, width, channel = new_mask.shape
                bytesPerLine = 3 * width
                new_img = QtGui.QImage(new_mask.data, width, height, bytesPerLine, QtGui.QImage.Format.Format_RGB888)
                new_img.save(temp_dir.path() + "/random_mask.png")

                self.parent.open_mask_action.openMask(temp_dir.path() + "/random_mask.png")

            else:
                messages.tempDirNotCreated()

            self.parent.progress_bar_label.setText("Generating a random mask done. Proceed with inpainting.")
            self.parent.progress_bar.setValue(100)

        else:
            messages.noImageOpenedMaskCreate()


class RandomMaskWidthSameAsPen(QtWidgets.QCheckBox):
    """Checkbox in Tools menu in random mask settings. When checked the base line
    width of random mask will be same as current pen size chosen in mask painting
    settings."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.setText("Base line width of random\nmask same as current pen size")
        self.setChecked(True)
        self.stateChanged.connect(self.stateChange)

    def stateChange(self):

        if self.isChecked():
            self.parent.random_mask_width.setEnabled(False)

        else:
            self.parent.random_mask_width.setEnabled(True)


class RandomMaskWidth(QtWidgets.QSpinBox):
    """Spinbox in Tools menu in random mask settings. Enables to change and set
    the base line width of random mask when checkbox for same base line width as
    pen size is not checked."""

    def __init__(self, parent):
        super().__init__(parent)

        self.setMinimum(1)
        self.setMaximum(20)
        self.setValue(5)


class RandomMaskMargin(QtWidgets.QSpinBox):
    """Spinbox in Tools menu in random mask settings. Enables to choose margin
    of base line width of random mask so that each line width would randomly differ
    by some pixels from 0 to this margin."""

    def __init__(self, parent):
        super().__init__(parent)

        self.setMinimum(0)
        self.setMaximum(10)
        self.setValue(3)
