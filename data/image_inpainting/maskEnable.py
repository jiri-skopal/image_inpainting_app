"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 class for showing/hiding mask and its painting funcs.
"""

from . import maskPainting, randomMask, utils

from PyQt6 import QtWidgets, QtGui, QtCore


class PaintingMaskCheckBox(QtWidgets.QCheckBox):
    """Checkbox for showing or hiding mask if painted and enabling painting functionality."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Enable mask creation (hide or uncover existing mask)")
        self.setStyleSheet("border: 0px; font-size: 18px")
        self.stateChanged.connect(self.stateChange)

    def stateChange(self):

        # Delete all currently shown widgets
        while len(self.parent.curr_widgets_mask) != 0:

            widget = self.parent.curr_widgets_mask.pop(0)

            try:
                self.parent.sublayout_mask_options.removeWidget(widget)
            except TypeError:
                widget.removeWidget(self.parent.pen_size)
                self.parent.pen_size.deleteLater()
                self.parent.pen_size = None

                widget.removeWidget(self.parent.pen_size_label)
                self.parent.pen_size_label.deleteLater()
                self.parent.pen_size_label = None

                self.parent.sublayout_mask_options.removeItem(widget)

            widget.deleteLater()
            widget = None

        # Enabling functionality in mask operations menu and showing hided mask
        if self.isChecked():

            # Subsublayout in mask options selector for assembling pen size spinbox with label
            self.parent.layout_pen_size = QtWidgets.QHBoxLayout()
            self.parent.sublayout_mask_options.addLayout(self.parent.layout_pen_size)
            self.parent.curr_widgets_mask.append(self.parent.layout_pen_size )

            # Spinbox for setting of pen size 
            self.parent.pen_size = maskPainting.PenSize(self.parent)
            self.parent.pen_size_label = utils.Label("Pen size: ", "border: 0px; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; margin-left: 15px;",
            QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter, maxw=100, maxh=30, minw=70, minh=30)
            self.parent.layout_pen_size.addWidget(self.parent.pen_size_label)
            self.parent.layout_pen_size.setAlignment(self.parent.pen_size_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.layout_pen_size.addWidget(self.parent.pen_size)
            self.parent.layout_pen_size.setAlignment(self.parent.pen_size, QtCore.Qt.AlignmentFlag.AlignLeft)
        
            # Enable mask erasing instead of painting
            self.parent.enable_mask_erasing = maskPainting.ErasingMaskCheckBox(self.parent)
            self.parent.enable_mask_erasing.setToolTip("By checking this box the mask eraser is enabled and pressed mouse move over painted mask would erase a part of mask.")
            self.parent.sublayout_mask_options.addWidget(self.parent.enable_mask_erasing)
            self.parent.sublayout_mask_options.setAlignment(self.parent.enable_mask_erasing, QtCore.Qt.AlignmentFlag.AlignHCenter)
            self.parent.curr_widgets_mask.append(self.parent.enable_mask_erasing)
        
            # Fill mask button
            self.parent.fill_button = maskPainting.FillMaskButton(self.parent)
            self.parent.sublayout_mask_options.addWidget(self.parent.fill_button)
            self.parent.sublayout_mask_options.setAlignment(self.parent.fill_button, QtCore.Qt.AlignmentFlag.AlignHCenter)
            self.parent.curr_widgets_mask.append(self.parent.fill_button)

            # Create random mask button
            self.parent.random_mask_button = randomMask.CreateRandomMaskButton(self.parent)
            self.parent.sublayout_mask_options.addWidget(self.parent.random_mask_button)
            self.parent.sublayout_mask_options.setAlignment(self.parent.random_mask_button, QtCore.Qt.AlignmentFlag.AlignHCenter)
            self.parent.curr_widgets_mask.append(self.parent.random_mask_button)
        
            # Clear mask button
            self.parent.delete_mask_button = maskPainting.DeleteMaskButton(self.parent)
            self.parent.sublayout_mask_options.addWidget(self.parent.delete_mask_button)
            self.parent.sublayout_mask_options.setAlignment(self.parent.delete_mask_button, QtCore.Qt.AlignmentFlag.AlignHCenter)
            self.parent.curr_widgets_mask.append(self.parent.delete_mask_button)

            # Show mask if was some unhide
            if hasattr(self.parent.layout_image01.image, "temp_mask") and not self.parent.layout_image01.image.temp_mask.isNull():
                self.parent.layout_image01.image.mask = self.parent.layout_image01.image.temp_mask.scaled(self.parent.layout_image01.image.original_mask.size() *
                                                                                                         self.parent.layout_image01.image.current_zoom)
                self.parent.layout_image01.image.original_mask = self.parent.layout_image01.image.temp_mask
                self.parent.layout_image01.image.temp_mask = QtGui.QPixmap()
                self.parent.layout_image01.image.update()

        # Disabling functionality in mask operations menu and hiding shown mask
        else:
            filler_msk = utils.Filler(self.parent, 35)
            self.parent.sublayout_mask_options.addWidget(filler_msk)
            self.parent.sublayout_mask_options.setAlignment(filler_msk, QtCore.Qt.AlignmentFlag.AlignHCenter)
            self.parent.curr_widgets_mask.append(filler_msk)


            # Hide mask if some is painted
            if hasattr(self.parent.layout_image01.image, "temp_mask"):

                self.parent.layout_image01.image.temp_mask = self.parent.layout_image01.image.original_mask
                self.parent.layout_image01.image.mask = self.parent.layout_image01.image.empty_mask
                self.parent.layout_image01.image.original_mask = self.parent.layout_image01.image.empty_mask

                self.parent.layout_image01.image.update()
