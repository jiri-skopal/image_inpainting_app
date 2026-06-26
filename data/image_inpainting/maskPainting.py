"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 classes representing functionality for mask painting.
"""

import os
from . import messages, utils
from queue import Queue

from PyQt6 import QtWidgets, QtCore, QtGui

CURR_DIR = os.getcwd()


class PenSize(QtWidgets.QSpinBox):
    """Represents spinbox for choosing current pen size during mask painting."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setMinimum(1)
        self.setMaximum(100)
        self.setValue(10)
        self.setStyleSheet("border: 0px; font-size: 14px; background-color : #ffffff; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px;")
        self.setMaximumSize(50, 30)
        self.setMinimumSize(50, 30)


class ErasingMaskCheckBox(QtWidgets.QCheckBox):
    """Represents checkbox for switching mask painting and erasing"""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Mask erasing")
        self.setStyleSheet("border: 0px; font-size: 14px;")


class DeleteMaskButton(QtWidgets.QPushButton):
    """Represents push button for deleting current mask."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setMinimumSize(120, 34)
        self.setMaximumSize(120, 34)
        self.setText("Delete mask")
        self.setStyleSheet("border: 2px solid #666666; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff")
        self.pressed.connect(self.deleteMask)

    def deleteMask(self):

        if hasattr(self.parent, "image_opened") and self.parent.image_opened:

            self.parent.layout_image01.image.mask.fill(QtGui.QColor(0, 0, 0, 0))
            self.parent.layout_image01.image.original_mask.fill(QtGui.QColor(0, 0, 0, 0)) # invisible mask of original size
            self.parent.layout_image01.image.update()


class FillMaskButton(QtWidgets.QPushButton):
    """Represents push button for fill mask functionality, if clicked into an image with mask
    (after pressing the fill button) then the bordered part in mask is filled. If clicked anywhere
    else where is no mask, then the this operation is canceled."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setMinimumSize(120, 34)
        self.setMaximumSize(120, 34)
        self.setText("Fill")
        self.setStyleSheet("border: 2px solid #666666; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff")
        self.filling = False
        self.pressed.connect(self.floodFill)

    def floodFill(self):
        if hasattr(self.parent, "image_opened") and self.parent.image_opened:

            self.filling = True
            new_cursor = QtGui.QCursor(QtGui.QPixmap(CURR_DIR + "/data/icons/icons8-fill-color-32.png"))

            self.parent.layout_image01.image.setCursor(new_cursor)

            # Waiting for another mouse click after pressing the fill button
            while self.parent.fill_pos_screen is None and self.parent.layout_image01.image.fill_pos_img is None:
                QtCore.QCoreApplication.processEvents()         

            if self.parent.layout_image01.image.fill_pos_img is not None:
                self.parent.progress_bar_label.setText("Filling in progress..")
                self.parent.progress_bar.setValue(0)

                # Floodfill with use of queue in mask with original size
                seed = self.parent.layout_image01.image.fill_pos_img

                new_mask = QtGui.QImage()
                new_mask = self.parent.layout_image01.image.original_mask.toImage()

                w = new_mask.width()
                h = new_mask.height()

                coordinates = Queue()
                coordinates.put(utils.Pixel(int(seed.x()), int(seed.y())))

                while not coordinates.empty():

                    curr_pixel = coordinates.get()

                    if curr_pixel.x >= 0 and curr_pixel.y >= 0 and curr_pixel.x < w and curr_pixel.y < h and new_mask.pixelColor(curr_pixel.x, curr_pixel.y) != QtGui.QColor('#FFFFFF'):

                        new_mask.setPixelColor(curr_pixel.x, curr_pixel.y, QtGui.QColor('#FFFFFF'))

                        if curr_pixel.x - 1 >= 0 and new_mask.pixelColor(curr_pixel.x - 1, curr_pixel.y) != QtGui.QColor('#FFFFFF'):
                            coordinates.put(utils.Pixel(curr_pixel.x - 1, curr_pixel.y))

                        if curr_pixel.x + 1 < w and new_mask.pixelColor(curr_pixel.x + 1, curr_pixel.y) != QtGui.QColor('#FFFFFF'):
                            coordinates.put(utils.Pixel(curr_pixel.x + 1, curr_pixel.y))

                        if curr_pixel.y - 1 >= 0 and new_mask.pixelColor(curr_pixel.x, curr_pixel.y - 1) != QtGui.QColor('#FFFFFF'):
                            coordinates.put(utils.Pixel(curr_pixel.x, curr_pixel.y - 1))

                        if curr_pixel.y + 1 < h and new_mask.pixelColor(curr_pixel.x, curr_pixel.y + 1) != QtGui.QColor('#FFFFFF'):
                            coordinates.put(utils.Pixel(curr_pixel.x, curr_pixel.y + 1))
                
                new_pixmap = QtGui.QPixmap()
                new_pixmap = QtGui.QPixmap.fromImage(new_mask)

                self.parent.layout_image01.image.original_mask = new_pixmap
                # Rescaling the new mask to last size when using fill button
                self.parent.layout_image01.image.mask = new_pixmap.scaled(new_pixmap.size() * self.parent.layout_image01.image.current_zoom)
                self.parent.layout_image01.image.update()

            self.parent.fill_pos_screen = None
            self.parent.layout_image01.image.fill_pos_img = None
            self.filling = False

            self.parent.progress_bar_label.setText("Filling done. Proceed with inpainting.")
            self.parent.progress_bar.setValue(100)

            self.parent.layout_image01.image.unsetCursor()

        else:
            messages.noImageOpenedFilling()
