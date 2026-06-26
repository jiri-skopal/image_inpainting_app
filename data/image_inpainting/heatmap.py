"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces pyqt6 classes which carry out the functionality of creating
             heatmap, its legend and color changer.
"""

from PyQt6 import QtWidgets, QtGui


class ShowHeatmapCheckBox(QtWidgets.QCheckBox):
    """Checkbox representing creation of heatmap. When checked the heatmap is visualize over
    the inpainted result."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setEnabled(False)
        self.setText("Show SD heatmap")
        self.setStyleSheet("border: 0px; font-size: 16px;")
        self.setMaximumWidth(200)
        self.stateChanged.connect(self.stateChange)

    def stateChange(self):
        """Creates heatmap and heatmap with legend if checked. Hide heatmap with legend otherwise."""

        if self.isChecked():
            self.parent.progress_bar_label.setText("Creating a heatmap of SD.")
            self.parent.progress_bar.setValue(0)

            self.createSDdict()

            new_mask = self.setColorsToPixels()
                    
            new_pixmap = QtGui.QPixmap()
            new_pixmap = QtGui.QPixmap.fromImage(new_mask)
            self.parent.layout_image02.image.original_mask = new_pixmap
            # Rescaling the new mask to last size when using fill button
            self.parent.layout_image02.image.mask = new_pixmap.scaled(new_pixmap.size() * self.parent.layout_image02.image.current_zoom)
            self.parent.layout_image02.image.update()  
            
            self.createLegend()

            self.parent.progress_bar_label.setText("Heatmap of SD created.")
            self.parent.progress_bar.setValue(100)

        else:
            self.hideHeatmap()

    def createSDdict(self):
        """Creates sorted list of pixels squared difference and its coordinates."""

        pixel_list = []
        k = 0
        for i in range(self.parent.layout_image02.image.original_mask.width()):
            for j in range(self.parent.layout_image02.image.original_mask.height()):
                if not self.parent.last_mask[i][j]:
                    continue
                else:
                    pixel_list.append(((i, j), self.parent.squared_diff[k]))
                    k += 1

        pixel_list_flat = [(x[0], sum(x[1])) for x in pixel_list]
        self.sorted_pixel_list = sorted(pixel_list_flat, key=lambda x: x[1])

        self.parent.dict_of_pixels = dict(pixel_list)

    def setColorsToPixels(self):
        """Sets correspoding colors in new mask to inpainted pixels by its squared difference."""

        new_mask = QtGui.QImage()
        new_mask = self.parent.layout_image02.image.original_mask.toImage()

        num_colors = 32
        best_value = self.sorted_pixel_list[0][1]
        value_range = self.sorted_pixel_list[-1][1] - best_value

        for pixel in range(len(self.sorted_pixel_list)):
            i, j = self.sorted_pixel_list[pixel][0]

            if value_range == 0:
                color_index = 0
            else:
                color_index = min(int(num_colors * (self.sorted_pixel_list[pixel][1] - best_value) / value_range), num_colors - 1)

            new_mask.setPixelColor(j, i, QtGui.QColor(self.parent.curr_heatmap_color[color_index]))

        return new_mask

    def createLegend(self):
        """Creates legend for heatmap."""
        
        path = "./data/legend/" + self.parent.heatmap_color.currentText() + ".png"

        pixmap = QtGui.QPixmap(path)
        self.parent.legend.setPixmap(pixmap)

        self.parent.best_label.setText("{:.2f}".format(round(self.sorted_pixel_list[0][1], 2)))
        self.parent.worst_label.setText("{:.2f}".format(round(self.sorted_pixel_list[-1][1], 2)))

        self.parent.curr_pixel_value.setText("Current pixel squared difference: --")

    def hideHeatmap(self):
        """Hide current heatmap and its legend."""

        self.parent.layout_image02.image.mask = QtGui.QPixmap(self.parent.layout_image02.image.pixmap.width(), self.parent.layout_image02.image.pixmap.height())
        self.parent.layout_image02.image.mask.fill(QtGui.QColor(0, 0, 0, 0))
        self.parent.layout_image02.image.original_mask.fill(QtGui.QColor(0, 0, 0, 0))
        self.parent.layout_image02.image.update()

        pixmap = QtGui.QPixmap(448, 32)
        pixmap.fill(QtGui.QColor(0, 0, 0, 0))
        self.parent.legend.setPixmap(pixmap)

        self.parent.best_label.setText("")
        self.parent.worst_label.setText("")
        self.parent.curr_pixel_value.setText("")


class HeatmapColor(QtWidgets.QComboBox):
    """Combobox in Tools menu in heatmap menu. Represents choice of color of heatmap."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.addItems(["viridis", "magma", "plasma"])
        self.setCurrentText("viridis")
        self.viridis = ["#fde725", "#eae51a", "#d5e21a", "#c0df25", "#a8db34", "#93d741", "#7fd34e", "#6ccd5a", "#58c765", "#48c16e", "#3aba76", "#2eb37c",
                        "#25ab82", "#20a386", "#1e9c89", "#1f948c", "#228c8d", "#25848e", "#287d8e", "#2b758e", "#2e6d8e", "#32658e", "#365d8d", "#3a548c",
                        "#3e4a89", "#424186", "#453882", "#472e7c", "#482374", "#48186a", "#470d60", "#440154"]

        self.plasma = ["#f0f921", "#f5eb27", "#f9dd25", "#fcd025", "#fdc229", "#fdb52e", "#fca934", "#fa9e3b", "#f79143", "#f3874a", "#ef7c51", "#e97257",
                       "#e3685f", "#dd5e66", "#d6556d", "#cf4c74", "#c7427c", "#bf3984", "#b6308b", "#ad2793", "#a21d9a", "#9814a0", "#8d0ba5", "#8104a7",
                       "#7401a8", "#6700a8", "#5b01a5", "#4e02a2", "#3f049c", "#310597", "#220690", "#0d0887"]

        self.magma = ["#fcfdbf", "#fceeb0", "#fde0a1", "#fed194", "#fec185", "#feb27a", "#fea36f", "#fd9467", "#fb835f", "#f8745c", "#f3655c", "#ec5860",
                      "#e24d66", "#d6456c", "#ca3e72", "#bd3977", "#ae347b", "#a1307e", "#942c80", "#882781", "#792282", "#6d1d81", "#601880", "#54137d",
                      "#451077", "#38106c", "#2a115c", "#1e1149", "#130d34", "#0a0822", "#030312", "#000004"]

        self.parent.curr_heatmap_color = self.viridis

        self.currentTextChanged.connect(self.textChanged) 

    def textChanged(self):
        """Changes the current color of heatmap."""

        if self.currentText() == "magma":
            self.parent.curr_heatmap_color = self.magma
        elif self.currentText() == "plasma":
            self.parent.curr_heatmap_color = self.plasma
        else:
            self.parent.curr_heatmap_color = self.viridis

        if self.parent.heatmap_checkbox.isChecked():
            # Hide current heatmap and visualize it again with new color
            self.parent.heatmap_checkbox.setChecked(False)
            self.parent.heatmap_checkbox.setChecked(True)
