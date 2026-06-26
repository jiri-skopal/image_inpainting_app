"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 class representing all layouts in the app.
"""

from PyQt6 import QtWidgets, QtGui, QtCore


class LayoutCreator(QtWidgets.QVBoxLayout):
    """Represents and creates all layouts through the application which form and keep
    the structure of main app window."""

    def __init__(self, parent):
        super().__init__()
        self.parent = parent

        self.setContentsMargins(0, 0, 0, 0)

        # Main layout for the part of app where all images are shown
        layout_images = QtWidgets.QHBoxLayout()
        layout_images.setContentsMargins(0, 0, 0, 0)
        
        # Main layout for the part of app where the options for mask and inpainting are
        layout_options = QtWidgets.QHBoxLayout()
        layout_options.setSpacing(0)

        # Layout for progress bar above images
        self.parent.layout_progress_bar = QtWidgets.QHBoxLayout()
        self.parent.layout_progress_bar.setContentsMargins(0, 10, 0, 0)
        
        # Layout for titles under individual images
        self.parent.layout_labels = QtWidgets.QHBoxLayout()
        self.parent.layout_labels.setContentsMargins(0, 0, 0, 15)
        
        self.addLayout(layout_options, 3)
        self.addLayout(self.parent.layout_progress_bar)
        self.addLayout(layout_images, 15)
        self.addLayout(self.parent.layout_labels, 1)
        
        # Background panel for first images sector
        self.parent.panel_image01 = QtWidgets.QWidget()
        self.parent.panel_image01.setStyleSheet("background-color: #e6e6e6; margin: 60%; border: 0px")
        layout_images.addWidget(self.parent.panel_image01)

        # Background panel for second images sector
        self.parent.panel_image02 = QtWidgets.QWidget()
        self.parent.panel_image02.setStyleSheet("background-color: #e6e6e6; margin: 60%")
        layout_images.addWidget(self.parent.panel_image02)

        # Background panel for mask options selecting sector
        self.parent.panel_mask_options = QtWidgets.QWidget()
        self.parent.panel_mask_options.setStyleSheet("background-color: #999999; border-left: 20px solid #f2f2f2; border-right: 20px solid #f2f2f2;")
        layout_options.addWidget(self.parent.panel_mask_options)

        # Background panel for inpainting options selecting sector
        self.parent.panel_inpaint_options = QtWidgets.QWidget()
        self.parent.panel_inpaint_options.setStyleSheet("background-color: #999999; border-left: 20px solid #f2f2f2; border-right: 20px solid #f2f2f2;")
        layout_options.addWidget(self.parent.panel_inpaint_options)
        
        # Specific layout for first images sector
        self.parent.layout_image01 = QtWidgets.QVBoxLayout(self.parent.panel_image01)
        self.parent.layout_image01.setContentsMargins(10, 10, 10, 10)
        
        # Specific layout for second images sector
        self.parent.layout_image02 = QtWidgets.QVBoxLayout(self.parent.panel_image02)
        self.parent.layout_image02.setContentsMargins(10, 10, 10, 10)
        
        # Specific layout for mask options selector and inpainting options selector 
        self.parent.layout_mask_options = QtWidgets.QVBoxLayout(self.parent.panel_mask_options)
        self.parent.layout_inpaint_options = QtWidgets.QVBoxLayout(self.parent.panel_inpaint_options)

        # Sublayout in mask options selector for individual functionality
        self.parent.sublayout_mask_options = QtWidgets.QHBoxLayout()
        self.parent.sublayout_mask_options.setContentsMargins(0, 0, 0, 5)

        # Sublayouts in inpainting options selector for individual functionality
        self.parent.sublayout_inpaint_options01 = QtWidgets.QHBoxLayout()
        self.parent.sublayout_inpaint_options01.setContentsMargins(0, 0, 0, 5)

        self.parent.sublayout_inpaint_options02 = QtWidgets.QHBoxLayout()
        self.parent.sublayout_inpaint_options02.setContentsMargins(0, 0, 0, 5)

        self.parent.sublayout_inpaint_options03 = QtWidgets.QHBoxLayout()
        self.parent.sublayout_inpaint_options03.setContentsMargins(0, 0, 0, 5)

        # Temporary transparent image for first images sector, for right setting of layout
        self.parent.layout_image01.image = QtWidgets.QLabel()

        temp_pixmap01 = QtGui.QPixmap(256, 256)
        temp_pixmap01.fill(QtGui.QColor(0, 0, 0, 0))

        self.parent.layout_image01.image.setPixmap(temp_pixmap01)
        self.parent.layout_image01.image.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.parent.layout_image01.addWidget(self.parent.layout_image01.image)

        # Temporary transparent image for second images sector, for right setting of layout
        self.parent.layout_image02.image = QtWidgets.QLabel()

        temp_pixmap02 = QtGui.QPixmap(256, 256)
        temp_pixmap02.fill(QtGui.QColor(0, 0, 0, 0))

        self.parent.layout_image02.image.setPixmap(temp_pixmap02)
        self.parent.layout_image02.image.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.parent.layout_image02.addWidget(self.parent.layout_image02.image)
