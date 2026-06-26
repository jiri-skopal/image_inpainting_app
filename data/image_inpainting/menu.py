"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces pyqt6 class representing the main menu in application.
"""

import os
from . import openingImages, savingImages, heatmap, randomMask, manipulationMenu, helpMenu

from PyQt6 import QtWidgets, QtGui


CURR_DIR = os.getcwd()


class MenuBar(QtWidgets.QMenuBar):
    """Represents the main menu bar at the top of the app with many functionality and settings"""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setStyleSheet("background-color: #ffffff;")
        
        # Three main sections in menu
        self.file_menu = self.addMenu("  &File  ")
        self.tools_menu = self.addMenu("  &Tools  ")
        self.help_menu = self.addMenu("  &Help  ")

        # File menu open section
        open_menu = self.file_menu.addMenu("  &Open  ")
        open_menu.setIcon(QtGui.QIcon(CURR_DIR + "/data/icons/blue-folder-import.png"))

        open_menu.addAction(openingImages.OpenImageAction(self.parent))
        
        self.parent.open_mask_action = openingImages.OpenMaskAction(self.parent)
        open_menu.addAction(self.parent.open_mask_action)

        # File menu save section
        save_menu = self.file_menu.addMenu("  &Save  ")
        save_menu.setIcon(QtGui.QIcon(CURR_DIR + "/data/icons/blue-folder-export.png"))

        save_menu.addAction(savingImages.SaveImageWithMaskAction(self.parent))

        self.parent.save_mask_action = savingImages.SaveMaskAction(self.parent)
        save_menu.addAction(self.parent.save_mask_action)

        self.parent.save_result_action = savingImages.SaveResult(self.parent)
        save_menu.addAction(self.parent.save_result_action)

        # Tools menu enable/disable synchrounous zoom and pan
        zoom_menu = self.tools_menu.addMenu("  &Zoom and pan  ")
        zoom_menu.setIcon(QtGui.QIcon(CURR_DIR + "/data/icons/magnifier-zoom.png"))

        self.parent.synchrounous_zoom = manipulationMenu.ZoomSynchrounous(self.parent)
        zoom_synchrounous_action = QtWidgets.QWidgetAction(zoom_menu)
        zoom_synchrounous_action.setDefaultWidget(self.parent.synchrounous_zoom)
        zoom_menu.addAction(zoom_synchrounous_action)

        # Tools menu choice of zoom factor
        zoom_factor_choice = zoom_menu.addMenu("  &Zoom factor  ")
        self.parent.zoom_factor = manipulationMenu.ZoomFactor(self.parent)
        zoom_factor_action = QtWidgets.QWidgetAction(zoom_factor_choice)
        zoom_factor_action.setDefaultWidget(self.parent.zoom_factor)
        zoom_factor_choice.addAction(zoom_factor_action)

        # Tools menu choice of heatmap color
        heatmap_color_choice = self.tools_menu.addMenu("  &Heatmap color  ")
        heatmap_color_choice.setIcon(QtGui.QIcon(CURR_DIR + "/data/icons/icons8-colors.png"))

        self.parent.heatmap_color = heatmap.HeatmapColor(self.parent)
        heatmap_color_action = QtWidgets.QWidgetAction(heatmap_color_choice)
        heatmap_color_action.setDefaultWidget(self.parent.heatmap_color)
        heatmap_color_choice.addAction(heatmap_color_action)

        # Tools menu random mask menu
        random_menu = self.tools_menu.addMenu("  &Random mask  ")
        random_menu.setIcon(QtGui.QIcon(CURR_DIR + "/data/icons/icons8-what.png"))

        self.parent.random_mask_width_same_as_pen = randomMask.RandomMaskWidthSameAsPen(self.parent)
        random_mask_width_same_as_pen_action = QtWidgets.QWidgetAction(random_menu)
        random_mask_width_same_as_pen_action.setDefaultWidget(self.parent.random_mask_width_same_as_pen)
        random_menu.addAction(random_mask_width_same_as_pen_action)

        self.parent.random_mask_width = random_menu.addMenu("  &Base line width of random mask  ")
        self.parent.random_mask_width_selector = randomMask.RandomMaskWidth(self.parent)
        random_mask_width_action = QtWidgets.QWidgetAction(self.parent.random_mask_width)
        random_mask_width_action.setDefaultWidget(self.parent.random_mask_width_selector)
        self.parent.random_mask_width.addAction(random_mask_width_action)
        self.parent.random_mask_width.setEnabled(False)

        random_mask_margin = random_menu.addMenu("  &Margin of line width of random mask  ")
        self.parent.random_mask_margin_selector = randomMask.RandomMaskMargin(self.parent)
        random_mask_margin_action = QtWidgets.QWidgetAction(random_mask_margin)
        random_mask_margin_action.setDefaultWidget(self.parent.random_mask_margin_selector)
        random_mask_margin.addAction(random_mask_margin_action)

        # Help menu
        self.help_menu.addAction(helpMenu.Documentation(self.parent))
        self.help_menu.addAction(helpMenu.helpAbout(self.parent))