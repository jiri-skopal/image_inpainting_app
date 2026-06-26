"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces functionality regarding saving images.
"""

from . import messages

from PyQt6 import QtWidgets, QtGui


class SaveImageWithMaskAction(QtGui.QAction):
    """Action for saving masked image, user chooses specific saving location and name in file 
    explorer. Some image has to be already opened."""
        
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Save image with mask...")
        self.triggered.connect(self.saveImageWithMask)

    def saveImageWithMask(self):
        """Open file dialog and let user choose destination and file name to be saved."""

        if hasattr(self.parent, "image_opened") and self.parent.image_opened:

            self.parent.progress_bar_label.setText("Saving masked image in progress..")
            self.parent.progress_bar.setValue(0)
            
            self.parent.path_to_save, _ = QtWidgets.QFileDialog.getSaveFileName(None, "Select a file to save the masked image", "masked_image.png", "Images (*.png *.jpg *.jpeg *.tiff *.bmp)")
            
            # Checking if path valid
            if self.parent.path_to_save:
                # Paint mask pixels into the original image
                new_image = QtGui.QImage()
                new_image = self.parent.layout_image01.image.original_pixmap.toImage()
                temp_mask = QtGui.QImage()
                temp_mask = self.parent.layout_image01.image.original_mask.toImage()
                for y in range(temp_mask.height()):
                    for x in range(temp_mask.width()):
                        if temp_mask.pixelColor(x, y) == QtGui.QColor('#FFFFFF'):
                            new_image.setPixelColor(x, y, QtGui.QColor('#FFFFFF'))
                        else:
                            continue

                new_image.save(self.parent.path_to_save)

                self.parent.progress_bar_label.setText("Masked image saved.")
                self.parent.progress_bar.setValue(100)

            else:
                self.parent.progress_bar_label.setText("Saving masked image canceled.")
                self.parent.progress_bar.setValue(100)

        else:
            messages.noImageToSaveWithMask()


class SaveMaskAction(QtGui.QAction):
    """Action for saving mask, user chooses specific saving location and name in file 
    explorer. Some image has to be already opened."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Save mask...")
        self.triggered.connect(self.saveMask)

    def saveMask(self, path=""):
        """Open file dialog and let user choose destination and file name to be saved."""

        if hasattr(self.parent, "image_opened") and self.parent.image_opened:

            if path:
                # Used in some another function, no open dialog and no real saving for user
                self.parent.path_to_save = path
            else:
                self.parent.progress_bar_label.setText("Saving mask in progress..")
                self.parent.progress_bar.setValue(0)

                self.parent.path_to_save, _ = QtWidgets.QFileDialog.getSaveFileName(None, "Select a file to save the mask", "mask.png", "Images (*.png *.jpg *.jpeg *.tiff *.bmp)")

                if not self.parent.path_to_save:
                    self.parent.progress_bar_label.setText("Saving mask canceled.")
                    self.parent.progress_bar.setValue(100)

            # Checking if path valid
            if self.parent.path_to_save:
                # Paint transaparent mask pixels to black
                new_image = QtGui.QImage()
                new_image = self.parent.layout_image01.image.original_mask.toImage()
                for y in range(new_image.height()):
                    for x in range(new_image.width()):
                        if new_image.pixelColor(x, y) == QtGui.QColor('#FFFFFF'):
                            continue
                        else:
                            new_image.setPixelColor(x, y, QtGui.QColor(0, 0, 0))
                new_image.convertTo(QtGui.QImage.Format.Format_RGB888)

                if not path:
                    self.parent.progress_bar_label.setText("Mask saved.")
                    self.parent.progress_bar.setValue(100)

                new_image.save(self.parent.path_to_save)

        else:
            messages.noImageToSaveMask()


class SaveResult(QtGui.QAction):
    """Action for saving inpainted image, user chooses specific saving location and name
    in file explorer. Some result has to be already inpainted."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Save result...")
        self.setShortcut("Ctrl+S")
        self.triggered.connect(self.saveResult)

    def saveResult(self, path=""):
        """Open file dialog and let user choose destination and file name to be saved."""

        if hasattr(self.parent, "result_inpainted") and self.parent.result_inpainted:

            if path:
                # Used in some another function, no open dialog and no real saving for user
                self.parent.path_to_save = path
            else:
                self.parent.progress_bar_label.setText("Saving result in progress..")
                self.parent.progress_bar.setValue(0)

                self.parent.path_to_save, _ = QtWidgets.QFileDialog.getSaveFileName(None, "Select a file to save the result", "inpainted_image.png", "Images (*.png *.jpg *.jpeg *.tiff *.bmp)")

                if not self.parent.path_to_save:
                    self.parent.progress_bar_label.setText("Saving result canceled.")
                    self.parent.progress_bar.setValue(100)
            
            # Checking if path valid
            if self.parent.path_to_save:
                result = QtGui.QImage()
                result = self.parent.layout_image02.image.original_pixmap.toImage()
                result.convertTo(QtGui.QImage.Format.Format_RGB888) 

                if not path:
                    self.parent.progress_bar_label.setText("Result saved.")
                    self.parent.progress_bar.setValue(100)
                    result.save(self.parent.path_to_save)

                else:
                    result.save(self.parent.path_to_save + "/inpainted_image.png")

        else:
            messages.noInpaintedImageToSave()