"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 classes representing images in application. It enables
             painting mask over the original image and images manipulation.
"""

import numpy as np

from PyQt6 import QtWidgets, QtGui, QtCore


class ImageAndMaskLabel(QtWidgets.QLabel):
    """Represents the original opened image and transarent mask over it which can be later painted."""

    def __init__(self, parent):
        super().__init__()
        self.parent = parent

        # Loading original image and keeping its copy for zooming in and out
        self.pixmap = QtGui.QPixmap(self.parent.path_to_image)
        self.original_pixmap = self.pixmap.copy()
        self.setPixmap(self.pixmap)

        # Keeping current level of zoom for zooming in and out
        self.current_zoom = 1.0
     
        self.drawing = self.parent.enable_mask_painting.isChecked()
        self.lastPoint = QtCore.QPoint(0, 0)
        self.fill_pos_img = None

        # Creating transparent mask shown over the image and keeping its copy for zooming in and out
        self.mask = QtGui.QPixmap(self.pixmap.width(), self.pixmap.height())
        self.mask.fill(QtGui.QColor(0, 0, 0, 0))
        self.original_mask = self.mask.copy()

        # Empty mask replaces original mask when function for hiding mask is called
        self.empty_mask = QtGui.QPixmap(self.pixmap.width(), self.pixmap.height())
        self.empty_mask.fill(QtGui.QColor(0, 0, 0, 0))

        # Temp mask keep the original mask when function for hiding mask is called
        self.temp_mask = QtGui.QPixmap()

        # current point where to paint current zoomed and panned original image
        self.center_f = QtCore.QPointF(self.parent.panel_image01.width()//2 - self.pixmap.width()//2 - 10,
                                      self.parent.panel_image01.height()//2 - self.pixmap.height()//2 - 10)
        self.last_center_f = self.center_f
        # original point where to paint original image
        self.original_center_f = QtCore.QPointF(self.parent.panel_image01.width()//2 - self.original_pixmap.width()//2 - 10,
                                               self.parent.panel_image01.height()//2 - self.original_pixmap.height()//2 - 10)

    def wheelEvent(self, event):
        """Zoom in or out the image (with mask) and result (with heatmap) if synchronous"""
        
        if event.angleDelta().y() >= 0:
            # Zoom in for original image. The point of where to visualize the image is properly changed.
            self.current_zoom *= self.parent.zoom_factor
            curr_size = self.pixmap.size() * self.parent.zoom_factor

            new_pixmap = QtGui.QPixmap()
            new_mask = QtGui.QPixmap()
            new_pixmap = self.original_pixmap.scaled(curr_size)
            new_mask = self.original_mask.scaled(curr_size)

            self.center_f = self.last_center_f - QtCore.QPointF((curr_size.width() - self.pixmap.size().width())//2,
                                                               (curr_size.height() - self.pixmap.size().height())//2)
            self.last_center_f = self.center_f

            self.pixmap = new_pixmap
            self.mask = new_mask

            # Synchronous zoom in for result image if result inpainted
            if self.parent.result_inpainted and self.parent.synchrounous_zoom.isChecked():

                self.parent.layout_image02.image.current_zoom *= self.parent.zoom_factor

                new_pixmap02 = QtGui.QPixmap()
                new_mask = QtGui.QPixmap()
                new_pixmap02 = self.parent.layout_image02.image.original_pixmap.scaled(curr_size)
                new_mask = self.parent.layout_image02.image.original_mask.scaled(curr_size)

                self.parent.layout_image02.image.center_f = self.center_f
                self.parent.layout_image02.image.last_center_f = self.center_f

                self.parent.layout_image02.image.pixmap = new_pixmap02
                self.parent.layout_image02.image.mask = new_mask
            
            # Call for new painting of image and result
            self.update()
            self.parent.layout_image02.image.update()

        else:
            # Zoom out for original image. The point of where to visualize the image is properly changed.
            self.current_zoom = max(1.0, self.current_zoom / self.parent.zoom_factor)
            curr_size = self.pixmap.size() / self.parent.zoom_factor

            new_pixmap = QtGui.QPixmap()
            new_mask = QtGui.QPixmap()
            
            self.center_f = self.last_center_f - QtCore.QPointF((curr_size.width() - self.pixmap.size().width())//2,
                                                               (curr_size.height() - self.pixmap.size().height())//2)
            self.last_center_f = self.center_f

            # Zooming out more than on original size is not possible
            if curr_size.width() <= self.original_pixmap.size().width():
                curr_size = self.original_pixmap.size()
                self.center_f = self.original_center_f
                self.last_center_f = self.center_f
                self.current_zoom = 1.0

            new_pixmap = self.original_pixmap.scaled(curr_size)
            new_mask = self.original_mask.scaled(curr_size)
            self.pixmap = new_pixmap
            self.mask = new_mask

            # Synchronous zoom out for result image
            if self.parent.result_inpainted and self.parent.synchrounous_zoom.isChecked():

                self.parent.layout_image02.image.current_zoom = max(1.0, self.parent.layout_image02.image.current_zoom / self.parent.zoom_factor)

                new_pixmap02 = QtGui.QPixmap()
                new_mask = QtGui.QPixmap()

                self.parent.layout_image02.image.center_f = self.center_f
                self.parent.layout_image02.image.last_center_f = self.center_f
                
                # Zooming out more than on original size is not possible
                if curr_size.width() <= self.parent.layout_image02.image.original_pixmap.size().width():
                    curr_size = self.parent.layout_image02.image.original_pixmap.size()
                    self.parent.layout_image02.image.center_f = self.parent.layout_image02.image.original_center_f
                    self.parent.layout_image02.image.last_center_f = self.parent.layout_image02.image.center_f
                    self.parent.layout_image02.image.current_zoom = 1.0            
                
                new_mask = self.parent.layout_image02.image.original_mask.scaled(curr_size)            
                new_pixmap02 = self.parent.layout_image02.image.original_pixmap.scaled(curr_size)
                self.parent.layout_image02.image.pixmap = new_pixmap02
                self.parent.layout_image02.image.mask = new_mask

            # Call for new painting of image and result
            self.update()
            self.parent.layout_image02.image.update()

    def mousePressEvent(self, event):
        """Mouse press event over image can signal three different actions. Left button click
        could be mask painting or mask filling. Middle button click means image panning."""

        # Prepare for mask painting
        if event.button() == QtCore.Qt.MouseButton.LeftButton:
            self.drawing = self.parent.enable_mask_painting.isChecked()
            self.lastPoint = event.position() - self.center_f

        # Prepare for mask filling
        if hasattr(self.parent, "fill_button") and self.parent.fill_button.filling:
            self.fill_pos_img = self.lastPoint / self.current_zoom

        # Prepare for image panning
        if event.button() == QtCore.Qt.MouseButton.MiddleButton:
            self.lastPoint = event.position() - self.center_f

            if self.parent.result_inpainted and self.parent.synchrounous_zoom.isChecked():
                self.parent.layout_image02.image.lastpoint = self.lastPoint

    def mouseMoveEvent(self, event):
        """Mouse move can have two different meanings. First is mask painting and second
        is image manipulation in form of panning."""
        
        # Mask painting
        if event.buttons() & QtCore.Qt.MouseButton.LeftButton:

            # Check if mask painting is enabled
            if self.drawing:
                
                painter = QtGui.QPainter(self.mask)
                painter_invisible = QtGui.QPainter(self.original_mask)

                pen_size = self.parent.pen_size.value()
                painter.setPen(QtGui.QPen(QtGui.QColor('#FFFFFF'), pen_size  * self.current_zoom, QtCore.Qt.PenStyle.SolidLine))
                painter_invisible.setPen(QtGui.QPen(QtGui.QColor('#FFFFFF'), pen_size, QtCore.Qt.PenStyle.SolidLine))

                # Case of mask erasing instead of painting. The painter pen is only set to overpaint
                # current mask with transparent color.
                if self.parent.enable_mask_erasing.isChecked():
                    painter.setCompositionMode(QtGui.QPainter.CompositionMode.CompositionMode_Clear)
                    painter_invisible.setCompositionMode(QtGui.QPainter.CompositionMode.CompositionMode_Clear)

                painter.drawLine(self.lastPoint, event.position() - self.center_f)
                painter_invisible.drawLine(self.lastPoint / self.current_zoom, (event.position() - self.center_f) / self.current_zoom)

                self.lastPoint = event.position() - self.center_f

                # Call for new painting of mask
                self.update()

        # Image panning
        if event.buttons() & QtCore.Qt.MouseButton.MiddleButton:

            # Panning is enabled only when some images is zoomed
            if self.current_zoom != 1:

                # Pan for original image. The point of where to visualize the image is properly changed.
                self.center_f -= (self.lastPoint - (event.position() - self.center_f))
                self.last_center_f = self.center_f
                self.lastPoint = event.position() - self.center_f
                
                # Synchronous pan for result image
                if self.parent.result_inpainted and self.parent.synchrounous_zoom.isChecked():
                    self.parent.layout_image02.image.center_f = self.center_f
                    self.parent.layout_image02.image.last_center_f = self.center_f
                    self.parent.layout_image02.image.lastPoint = self.lastPoint

                # Call for new painting of image and result
                self.update()
                self.parent.layout_image02.image.update()

    def paintEvent(self, event):
        """Painter which repaint current image and its mask and update it by that."""

        imagePainter = QtGui.QPainter(self)

        imagePainter.drawPixmap(self.center_f, self.pixmap)
        imagePainter.drawPixmap(self.center_f, self.mask)


class ImageResult(QtWidgets.QLabel):
    """Represents the inpainted image and transarent mask over from which is later created heatmap."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        # Loading inpainted image and keeping its copy for zooming in and out
        self.pixmap = QtGui.QPixmap(self.parent.path_to_result)
        self.original_pixmap = self.pixmap.copy()
        self.setPixmap(self.pixmap)

        # Captures mouse events withou some buttons being clicked (for heatmap)
        self.setMouseTracking(True)

        # Creating transparent mask shown over the image and keeping its copy for zooming in and out
        self.mask = QtGui.QPixmap(self.pixmap.width(), self.pixmap.height())
        self.mask.fill(QtGui.QColor(0, 0, 0, 0))
        self.original_mask = self.mask.copy()

        # Keeping current level of zoom for zooming in and out
        self.current_zoom = 1.0
        self.lastPoint = QtCore.QPoint(0, 0)

        # current point where to paint current zoomed and panned result image
        self.center_f = QtCore.QPointF(self.parent.panel_image02.width()//2 - self.pixmap.width()//2 - 10,
                                      self.parent.panel_image02.height()//2 - self.pixmap.height()//2 - 10)
        self.last_center_f = self.center_f
        # original point where to paint original result image
        self.original_center_f = QtCore.QPointF(self.parent.panel_image02.width()//2 - self.original_pixmap.width()//2 - 10,
                                               self.parent.panel_image02.height()//2 - self.original_pixmap.height()//2 - 10)

    def wheelEvent(self, event):
        """Zoom in or out the result (with heatmap) and image (with mask) if synchronous"""
        
        if event.angleDelta().y() >= 0:
            # Zoom in for inpainted image. The point of where to visualize the image is properly changed.
            self.current_zoom *= self.parent.zoom_factor
            curr_size = self.pixmap.size() * self.parent.zoom_factor

            new_pixmap01 = QtGui.QPixmap()
            new_mask = QtGui.QPixmap()
            new_pixmap01 = self.original_pixmap.scaled(curr_size)
            new_mask = self.original_mask.scaled(curr_size)

            self.center_f = self.last_center_f - QtCore.QPointF((curr_size.width() - self.pixmap.size().width())//2,
                                                               (curr_size.height() - self.pixmap.size().height())//2)
            self.last_center_f = self.center_f

            self.pixmap = new_pixmap01
            self.mask = new_mask

            # Synchronous zoom in for original image
            if self.parent.synchrounous_zoom.isChecked():

                self.parent.layout_image01.image.current_zoom *= self.parent.zoom_factor
                new_pixmap02 = QtGui.QPixmap()
                new_mask = QtGui.QPixmap()
                new_pixmap02 = self.parent.layout_image01.image.original_pixmap.scaled(curr_size)
                new_mask = self.parent.layout_image01.image.original_mask.scaled(curr_size)

                self.parent.layout_image01.image.center_f = self.center_f
                self.parent.layout_image01.image.last_center_f = self.center_f

                self.parent.layout_image01.image.pixmap = new_pixmap02
                self.parent.layout_image01.image.mask = new_mask

            # Call for new painting of inpainted image and original
            self.update()
            self.parent.layout_image01.image.update()

        else:
            # Zoom out for inpainted image. The point of where to visualize the image is properly changed. 
            self.current_zoom = max(1.0, self.current_zoom / self.parent.zoom_factor)
            curr_size = self.pixmap.size() / self.parent.zoom_factor

            new_pixmap01 = QtGui.QPixmap()
            new_mask = QtGui.QPixmap()
            
            self.center_f = self.last_center_f - QtCore.QPointF((curr_size.width() - self.pixmap.size().width())//2,
                                                               (curr_size.height() - self.pixmap.size().height())//2)
            self.last_center_f = self.center_f

            # Zooming out more than on original size is not possible
            if curr_size.width() <= self.original_pixmap.size().width():
                curr_size = self.original_pixmap.size()
                self.center_f = self.original_center_f
                self.last_center_f = self.center_f
                self.current_zoom = 1.0

            new_pixmap = self.original_pixmap.scaled(curr_size)
            new_mask = self.original_mask.scaled(curr_size)
            self.pixmap = new_pixmap
            self.mask = new_mask

            # Synchronous zoom out for original image
            if self.parent.synchrounous_zoom.isChecked():

                self.parent.layout_image01.image.current_zoom = max(1.0, self.parent.layout_image01.image.current_zoom / self.parent.zoom_factor)
               
                new_pixmap02 = QtGui.QPixmap()
                new_mask = QtGui.QPixmap()

                self.parent.layout_image01.image.center_f = self.center_f
                self.parent.layout_image01.image.last_center_f = self.center_f

                # Zooming out more than on original size is not possible
                if curr_size.width() <= self.parent.layout_image01.image.original_pixmap.size().width():
                    curr_size = self.parent.layout_image01.image.original_pixmap.size()
                    self.parent.layout_image01.image.center_f = self.parent.layout_image01.image.original_center_f
                    self.parent.layout_image01.image.last_center_f = self.parent.layout_image01.image.center_f
                    self.parent.layout_image01.image.current_zoom = 1.0

                new_mask = self.parent.layout_image01.image.original_mask.scaled(curr_size)            
                new_pixmap02 = self.parent.layout_image01.image.original_pixmap.scaled(curr_size)
                self.parent.layout_image01.image.pixmap = new_pixmap02
                self.parent.layout_image01.image.mask = new_mask

            # Call for new painting of inpainted image and original
            self.update()
            self.parent.layout_image01.image.update()

    def mousePressEvent(self, event):
        """Mouse press event over image can signal only image panning by
        middle button click."""

        if event.button() == QtCore.Qt.MouseButton.MiddleButton:
            self.lastPoint = event.position() - self.center_f
            
            if self.parent.synchrounous_zoom.isChecked():
                self.parent.layout_image01.image.lastPoint = self.lastPoint

    def mouseMoveEvent(self, event):
        """Mouse move can have two different meanings. First is monitoring move over
        heatmap and showing current pixel squared difference between heatmap legend
        and second is image manipulation in form of panning."""

        # Heatmap monitoring and showing current pixel squared difference
        if self.parent.heatmap_checkbox.isChecked():

            x = int((event.position().x() - self.center_f.x()) // self.current_zoom)
            y = int((event.position().y() - self.center_f.y()) // self.current_zoom)

            # Check if move within inpainted image coordinates
            if (x >= 0 and x < self.original_pixmap.width()) and (y >= 0 and y < self.original_pixmap.height()):
                
                # Showing only squared differences of inpainted pixels
                if self.parent.last_mask[y][x]:           
                    diff_value = self.parent.dict_of_pixels[(y, x)]
                    self.parent.curr_pixel_value.setText("Current pixel squared difference: " + np.array2string(diff_value, formatter={'float_kind':'{:.0f}'.format}))
                
                else:
                    self.parent.curr_pixel_value.setText("Current pixel squared difference: --")

            else:
                    self.parent.curr_pixel_value.setText("Current pixel squared difference: --")

        # Image panning
        if event.buttons() & QtCore.Qt.MouseButton.MiddleButton:

            # Panning is enabled only when some images is zoomed
            if self.current_zoom != 1:

                # Pan for inpainted image. The point of where to visualize the image is properly changed.
                self.center_f -= (self.lastPoint - (event.position() - self.center_f))
                self.last_center_f = self.center_f
                self.lastPoint = event.position() - self.center_f

                # Synchronous pan for original image
                if self.parent.synchrounous_zoom.isChecked():
                    self.parent.layout_image01.image.center_f = self.center_f
                    self.parent.layout_image01.image.last_center_f = self.center_f
                    self.parent.layout_image01.image.lastPoint = self.lastPoint

                # Call for new painting of inpainted image and original
                self.update()
                self.parent.layout_image01.image.update()

    def paintEvent(self, event):
        """Painter which repaint current image and its mask and update it by that."""

        imagePainter = QtGui.QPainter(self)

        imagePainter.drawPixmap(self.center_f, self.pixmap)
        imagePainter.drawPixmap(self.center_f, self.mask)
