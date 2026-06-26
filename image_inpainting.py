"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This is the main function of the application, which build main window of the app and
             initialize other parts with specific functionality.
"""

import sys

from data.image_inpainting import menu, utils, methodsChoice, maskEnable, layout, inpainting

from PyQt6 import QtWidgets, QtGui, QtCore

class MainWindow(QtWidgets.QMainWindow):
    """Represents main window of application which gather all other widgets and its functionality."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Image inpainting")
        self.setStyleSheet("background-color: #f2f2f2;")

        # Menubar
        self.setMenuBar(menu.MenuBar(self))        

        # Layout
        self.layout_main = layout.LayoutCreator(self)

        # Menus titles
        mask_options_label = utils.Label("Mask drawing options", "border: 0px;", QtCore.Qt.AlignmentFlag.AlignHCenter, maxw=16777215, maxh=50,
                                        minw=0, minh=0, margin=(0, 0, 0, 0), font=QtGui.QFont("Courier", 20, 700))
        self.layout_mask_options.addWidget(mask_options_label)
        self.layout_mask_options.setAlignment(mask_options_label, QtCore.Qt.AlignmentFlag.AlignHCenter)

        inpainting_options_label = utils.Label("Inpainting options", "border: 0px;", QtCore.Qt.AlignmentFlag.AlignHCenter, maxw=500, maxh=50,
                                              minw=0, minh=0, margin=(0, 0, 0, 0), font=QtGui.QFont("Courier", 20, 700))
        self.layout_inpaint_options.addWidget(inpainting_options_label)
        self.layout_inpaint_options.setAlignment(inpainting_options_label, QtCore.Qt.AlignmentFlag.AlignHCenter)

        self.layout_inpaint_options.addLayout(self.sublayout_inpaint_options01)
        
        # Checkbox which enables mask painting and mask operations, or show/hide current mask
        self.enable_mask_painting = maskEnable.PaintingMaskCheckBox(self)
        self.layout_mask_options.addWidget(self.enable_mask_painting)
        self.layout_mask_options.setAlignment(self.enable_mask_painting, QtCore.Qt.AlignmentFlag.AlignHCenter | QtCore.Qt.AlignmentFlag.AlignTop)

        self.layout_mask_options.addLayout(self.sublayout_mask_options)

        # Filler in mask creating menu while mask painting disabled
        self.filler_msk = utils.Filler(self, 35)
        self.sublayout_mask_options.addWidget(self.filler_msk)
        self.sublayout_mask_options.setAlignment(self.filler_msk, QtCore.Qt.AlignmentFlag.AlignHCenter)

        self.curr_widgets_mask = [self.filler_msk]

        # Titles under individual images
        utils.initializeImagesLabels(self)

        # Choice of model combobox
        self.choose_method_label = utils.Label("Choose inpainting method: ", "font-size: 14px; font-style: italic; border: 0px;",
                                              QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
        self.sublayout_inpaint_options01.addWidget(self.choose_method_label)
        self.sublayout_inpaint_options01.setAlignment(self.choose_method_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)

        self.method_choice = methodsChoice.ChoiceOfMethod(self)
        self.sublayout_inpaint_options01.addWidget(self.method_choice)
        self.sublayout_inpaint_options01.setAlignment(self.method_choice, QtCore.Qt.AlignmentFlag.AlignLeft)

        self.layout_inpaint_options.addLayout(self.sublayout_inpaint_options02)

        # Filler in inpainting menu
        self.filler = utils.Filler(self)
        self.sublayout_inpaint_options02.addWidget(self.filler)
        self.sublayout_inpaint_options02.setAlignment(self.filler, QtCore.Qt.AlignmentFlag.AlignHCenter)

        self.curr_widgets_inpaint = [self.filler]
        
        self.layout_inpaint_options.addLayout(self.sublayout_inpaint_options03)

        # Inpaint image button
        self.inpaint_button = inpainting.InpaintImageButton(self)
        self.sublayout_inpaint_options03.addWidget(self.inpaint_button)
        self.sublayout_inpaint_options03.setAlignment(self.inpaint_button, QtCore.Qt.AlignmentFlag.AlignHCenter)

        # Progress bar with label
        self.progress_bar_label = utils.Label("Open an image to proceed.", "font-size: 18px; font-style: italic;", QtCore.Qt.AlignmentFlag.AlignCenter, 350, 30, 700, 30)
        self.progress_bar_label.setContentsMargins(0, 4, 0, 0)
        self.layout_progress_bar.addWidget(self.progress_bar_label)
        self.layout_progress_bar.setAlignment(self.progress_bar_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)

        self.progress_bar = utils.ProgressBar(self)
        self.layout_progress_bar.addWidget(self.progress_bar)
        self.layout_progress_bar.setAlignment(self.progress_bar, QtCore.Qt.AlignmentFlag.AlignVCenter)

        # Legend of heatmap in progress bar
        utils.initializeHeatmap(self)

        widget = QtWidgets.QScrollArea()
        widget.setLayout(self.layout_main)
        self.setCentralWidget(widget)
        self.showMaximized()

        self.fill_pos_screen = None
        self.zoom_factor = 1.25
        self.curr_refresh_rate = 1000
        self.total_count_iters = 0
    
    def mousePressEvent(self, event):
        """Monitoring mouse press event over the whole application - usage espicially in fill mask function"""

        self.last_pos = event.position()
        if hasattr(self, "fill_button") and self.fill_button.filling:
            self.fill_pos_screen = self.last_pos

    def resizeEvent(self, event):
        """Event when main window resized - points where to visualize original image and result are properly
        changed according to new resized window."""

        QtWidgets.QMainWindow.resizeEvent(self, event)

        if hasattr(self, "image_opened") and self.image_opened:

            self.layout_image01.image.center_f = QtCore.QPointF(self.panel_image02.width()//2 - self.layout_image01.image.pixmap.width()//2 - 10,
                                                               self.panel_image02.height()//2 - self.layout_image01.image.pixmap.height()//2 - 10)
            self.layout_image01.image.last_center_f = self.layout_image01.image.center_f
            self.layout_image01.image.original_center_f = QtCore.QPointF(self.panel_image01.width()//2 - self.layout_image01.image.original_pixmap.width()//2 - 10,
                                                                        self.panel_image01.height()//2 - self.layout_image01.image.original_pixmap.height()//2 - 10)
            self.layout_image01.image.update()

        if hasattr(self, "result_inpainted") and self.result_inpainted:

            self.layout_image02.image.center_f = QtCore.QPointF(self.panel_image02.width()//2 - self.layout_image02.image.pixmap.width()//2 - 10,
                                                               self.panel_image02.height()//2 - self.layout_image02.image.pixmap.height()//2 - 10)
            self.layout_image02.image.last_center_f = self.layout_image02.image.center_f
            self.layout_image02.image.original_center_f = QtCore.QPointF(self.panel_image02.width()//2 - self.layout_image02.image.original_pixmap.width()//2 - 10,
                                                                        self.panel_image02.height()//2 - self.layout_image02.image.original_pixmap.height()//2 - 10)
            self.layout_image02.image.update()


app = QtWidgets.QApplication(sys.argv)

# Setting style for items in QMenu, for QtWidgets.QPushButton when pressed and items in QtWidgets.QComboBox when selected
app.setStyleSheet("QMenu::item:selected {background-color : #f8f8f8; color : #000000;} QPushButton::pressed {color: #666666} QComboBox::item:selected {background-color : #f8f8f8; color : #000000;}")

window = MainWindow()
window.setWindowIcon(QtGui.QIcon("./data/icons/image.png"))
window.show()

app.exec()