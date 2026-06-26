"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces functionality regarding opening images.
"""

from skimage import io as skio
from . import messages, images

from PyQt6 import QtWidgets, QtGui


class OpenImageAction(QtGui.QAction):
    """Action for opening image, user chooses specific image from file explorer. Image size
    must satisfy certain restrictions."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Open image...")
        self.setShortcut("Ctrl+O")
        self.triggered.connect(self.openImage)

    def openImage(self):
        """Open file dialog and visualize selected image if satisfies size restrictions."""

        self.parent.progress_bar_label.setText("Opening image in progress..")
        self.parent.progress_bar.setValue(0)

        path_to_image, _ = QtWidgets.QFileDialog.getOpenFileName(None, "Select image to be inpainted", "", "Images (*.png *.jpg *.jpeg *.tiff *.bmp)")

        # Checking if path valid
        if path_to_image:
            self.parent.path_to_image = path_to_image

            # Checking image size
            size_checker = QtGui.QPixmap(self.parent.path_to_image)
            if (size_checker.width() != 256 or size_checker.height() != 256) and (size_checker.width() != 512 or size_checker.height() != 512):

                messages.invalidSizeOpeningImage()

                if hasattr(self.parent, "image_opened") and self.parent.image_opened:
                    self.parent.progress_bar_label.setText("Opening image canceled.")
                else:
                    self.parent.progress_bar_label.setText("Open an image to proceed.")
                self.parent.progress_bar.setValue(100)
           
            else:
                if size_checker.width() == 512 and size_checker.height() == 512:
                    messages.bigImageSize()
                
                # Removing previous image and replacing it with new, there is temporary transparent image in the start for keeping the size of widget
                self.parent.layout_image01.removeWidget(self.parent.layout_image01.image)
                self.parent.layout_image01.image.setParent(None)
                new_image = images.ImageAndMaskLabel(self.parent)
        
                self.parent.layout_image01.addWidget(new_image)
                self.parent.layout_image01.image = new_image
                self.parent.image_opened = True
                if not hasattr(self.parent, "result_inpainted"):
                    self.parent.result_inpainted = False

                self.parent.progress_bar_label.setText("Opening image done. Proceed with mask creation.")
                self.parent.progress_bar.setValue(100)

        else:
            if hasattr(self.parent, "image_opened") and self.parent.image_opened:
                self.parent.progress_bar_label.setText("Opening image canceled.")
            else:
                self.parent.progress_bar_label.setText("Open an image to proceed.")
            self.parent.progress_bar.setValue(100)


class OpenMaskAction(QtGui.QAction):
    """Action for opening mask, user chooses specific mask image from file explorer. Mask size
    must be same as opened image size. And some image has to be already opened."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Open mask...")
        self.setShortcut("Ctrl+M")
        self.triggered.connect(self.openMask)

    def openMask(self, path=""):
        """Open file dialog and visualize selected mask if satisfies size restrictions."""
        
        if hasattr(self.parent, "image_opened") and self.parent.image_opened:

            if path:
                # Used in some another function, no open dialog and no real saving for user
                self.parent.path_to_mask = path
            else:
                self.parent.progress_bar_label.setText("Opening mask in progress..")
                self.parent.progress_bar.setValue(0)
                self.parent.path_to_mask, _ = QtWidgets.QFileDialog.getOpenFileName(None, "Select a mask for the image", "", "Images (*.png *.jpg *.jpeg *.tiff *.bmp)")

                if not self.parent.path_to_mask:
                    self.parent.progress_bar_label.setText("Opening mask canceled.")
                    self.parent.progress_bar.setValue(100)

            # Checking if path valid
            if self.parent.path_to_mask:
                new_mask = skio.imread(self.parent.path_to_mask, as_gray=True, plugin="pil")
                new_mask = new_mask > 0

                # Checking image size
                if new_mask.shape[0] == self.parent.layout_image01.image.original_pixmap.width() and new_mask.shape[1] == self.parent.layout_image01.image.original_pixmap.height():

                    new_pixmap = QtGui.QPixmap(new_mask.shape[0], new_mask.shape[1])
                    new_pixmap.fill(QtGui.QColor(0, 0, 0, 0))
                    temp_mask = new_pixmap.toImage()
                    for y in range(new_mask.shape[1]):
                        for x in range(new_mask.shape[0]):
                            if new_mask[x, y]:
                                temp_mask.setPixelColor(y, x, QtGui.QColor('#FFFFFF'))
                            else:
                                continue

                    new_pixmap = QtGui.QPixmap.fromImage(temp_mask)
                    self.parent.layout_image01.image.original_mask = new_pixmap
                    self.parent.layout_image01.image.mask = new_pixmap.scaled(new_pixmap.size() * self.parent.layout_image01.image.current_zoom)

                    if hasattr(self.parent.layout_image01.image, "temp_mask") and not self.parent.layout_image01.image.temp_mask.isNull():
                        self.parent.layout_image01.image.temp_mask = new_pixmap

                    self.parent.layout_image01.image.update()
                    self.parent.enable_mask_painting.setChecked(True) 

                    if not path:
                        self.parent.progress_bar_label.setText("Opening mask done. Proceed with inpainting.")
                        self.parent.progress_bar.setValue(100)

                else:
                    messages.invalidSizeOpeningMask()
                    self.parent.progress_bar_label.setText("Opening mask canceled.")
                    self.parent.progress_bar.setValue(100)

        else:
            messages.noImageOpenedMaskOpening()
        
        
