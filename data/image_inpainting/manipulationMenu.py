"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces pyqt6 classes which carry out the settings of image
             manipulation.
"""

from PyQt6 import QtWidgets, QtGui

 
class ZoomSynchrounous(QtWidgets.QCheckBox):
    """Representing checkbox in Tools menu in Zoom and pan for switching between
    synchrounous and asynchrounous zoom and pan"""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setText("Synchronous zoom and pan")
        self.setChecked(True)

        self.stateChanged.connect(self.stateChange) 

    def stateChange(self):
        """If changed when some result is already inpained then it checks if
        inpainted image and original has same current zoom. If not then resize
        the smaller image to the size of the bigger one."""

        if self.isChecked() and (hasattr(self.parent, "result_inpainted") and self.parent.result_inpainted):
            
            # If result bigger, then resize original image with mask to the same dimensions
            if self.parent.layout_image01.image.current_zoom < self.parent.layout_image02.image.current_zoom:

                self.parent.layout_image01.image.current_zoom = self.parent.layout_image02.image.current_zoom

                self.parent.layout_image01.image.center_f = self.parent.layout_image02.image.last_center_f
                self.parent.layout_image01.image.last_center_f = self.parent.layout_image02.image.last_center_f

                new_pixmap02 = QtGui.QPixmap()
                new_mask = QtGui.QPixmap()
                new_pixmap02 = self.parent.layout_image01.image.original_pixmap.scaled(self.parent.layout_image01.image.original_pixmap.size() * 
                                                                                       self.parent.layout_image01.image.current_zoom)
                new_mask = self.parent.layout_image01.image.original_mask.scaled(self.parent.layout_image01.image.original_mask.size() * 
                                                                                 self.parent.layout_image01.image.current_zoom)

                self.parent.layout_image01.image.pixmap = new_pixmap02
                self.parent.layout_image01.image.mask = new_mask

                self.parent.layout_image01.image.update()
            
            # If result smaller, then resize result to the same dimensions
            if self.parent.layout_image01.image.current_zoom > self.parent.layout_image02.image.current_zoom:

                self.parent.layout_image02.image.current_zoom = self.parent.layout_image01.image.current_zoom

                self.parent.layout_image02.image.center_f = self.parent.layout_image01.image.last_center_f
                self.parent.layout_image02.image.last_center_f = self.parent.layout_image01.image.last_center_f

                new_pixmap02 = QtGui.QPixmap()
                new_mask = QtGui.QPixmap()
                new_pixmap02 = self.parent.layout_image02.image.original_pixmap.scaled(self.parent.layout_image02.image.original_pixmap.size() * 
                                                                                       self.parent.layout_image02.image.current_zoom)
                new_mask = self.parent.layout_image02.image.original_mask.scaled(self.parent.layout_image02.image.original_mask.size() * 
                                                                                 self.parent.layout_image02.image.current_zoom)

                self.parent.layout_image02.image.pixmap = new_pixmap02
                self.parent.layout_image02.image.mask = new_mask

                self.parent.layout_image02.image.update()


class ZoomFactor(QtWidgets.QComboBox):
    """Representing choice of zoom factor value in Tools menu in Zoom and pan"""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.addItems(["1.15", "1.25", "1.5", "1.75", "2.0"])
        self.setCurrentText("1.25")

        self.currentTextChanged.connect(self.textChanged) 

    def textChanged(self):
        self.parent.zoom_factor = float(self.currentText())