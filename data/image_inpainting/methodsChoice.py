"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 class representing the choice of individual inpainting
             methods.
"""

from . import utils, methodsParametres

from PyQt6 import QtWidgets, QtCore 

class ChoiceOfMethod(QtWidgets.QComboBox):
    """Combobox for choosing specific inpainting method or none. When chosen some method,
    the functionality for selecting its parametres is shown. When chosen none, the filler
    is places to fill the empty space and keep the proper spacing."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.addItems(["", "Recurrent Feature Reasoning", "Fast Marching method", "Bertalmio and Sapiro method"])
        self.setItemData(1, "Recurrent Feature Reasosing is method based on pretrained neural network.\nIts strong side is decent inpainting of larger masks.\nThe weak side is not drawing very thin masks.", QtCore.Qt.ItemDataRole.ToolTipRole)
        self.setItemData(2, "Fast Marching method is method based on propagating an image smoothness\nestimator along the image gradient.\nIts strong side is decent inpainting of small masks and quickness.\nThe weak side is bad inpainting of larger masks.", QtCore.Qt.ItemDataRole.ToolTipRole)
        self.setItemData(3, "Bertalmio and Sapiro method is method based on anisotropic diffusion\nIts strong side is decent inpainting of small masks.\nThe weak side is bad inpainting of larger masks and slowness.", QtCore.Qt.ItemDataRole.ToolTipRole)
        self.setStyleSheet("border: 0px; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff;")
        self.setMinimumSize(210, 25)
        self.setMaximumSize(250, 25)
        self.currentTextChanged.connect(self.textChange) 

    def textChange(self):

        # Delete all currently shown widgets
        while len(self.parent.curr_widgets_inpaint) != 0:

            widget = self.parent.curr_widgets_inpaint.pop(0)
            self.parent.sublayout_inpaint_options02.removeWidget(widget)
            widget.deleteLater()
            widget = None
    
        # Check if resume button is currently shown - it is in another layout to be deleted
        try: 
            if self.parent.resumeInpainting_button:

                self.parent.sublayout_inpaint_options03.removeWidget(self.parent.resumeInpainting_button)
                self.parent.resumeInpainting_button.deleteLater()
                self.parent.resumeInpainting_button = None
        except:
            pass
    
        # Delete current parametres choicers and put there a new empty filler
        if self.currentIndex() == 0:

            filler = utils.Filler(self.parent)
            self.parent.sublayout_inpaint_options02.addWidget(filler)
            self.parent.sublayout_inpaint_options02.setAlignment(filler, QtCore.Qt.AlignmentFlag.AlignHCenter)
            self.parent.curr_widgets_inpaint.append(filler)
            self.parent.inpaint_button.setEnabled(False)

        # Delete current parametres choicers or filler and show parametres choices for RFR method
        elif self.currentIndex() == 1:

            self.parent.inpaint_button.setEnabled(True)

            choose_model_label = utils.Label("Pretrained model: ", "font-size: 14px; font-style: italic; border: 0px;" , QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.sublayout_inpaint_options02.addWidget(choose_model_label)
            self.parent.sublayout_inpaint_options02.setAlignment(choose_model_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.curr_widgets_inpaint.append(choose_model_label)

            self.parent.model_choice = methodsParametres.ChoiseOfModel(self.parent)
            self.parent.sublayout_inpaint_options02.addWidget(self.parent.model_choice)
            self.parent.sublayout_inpaint_options02.setAlignment(self.parent.model_choice, QtCore.Qt.AlignmentFlag.AlignLeft)
            self.parent.curr_widgets_inpaint.append(self.parent.model_choice)

        # Delete current parametres choicers or filler and show parametres choices for FM method
        elif self.currentIndex() == 2:

            self.parent.inpaint_button.setEnabled(True)

            choose_neighbourhood_label = utils.Label("Size of neighbourhood: ", "font-size: 14px; font-style: italic; border: 0px;" , QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.sublayout_inpaint_options02.addWidget(choose_neighbourhood_label)
            self.parent.sublayout_inpaint_options02.setAlignment(choose_neighbourhood_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.curr_widgets_inpaint.append(choose_neighbourhood_label)
            
            self.parent.neighbourhood_size = methodsParametres.NeighbourhoodSize(self.parent)
            self.parent.sublayout_inpaint_options02.addWidget(self.parent.neighbourhood_size)
            self.parent.sublayout_inpaint_options02.setAlignment(self.parent.neighbourhood_size, QtCore.Qt.AlignmentFlag.AlignLeft)
            self.parent.curr_widgets_inpaint.append(self.parent.neighbourhood_size)

        # Delete current parametres choicers or filler and show parametres choices for Bertalmio method
        else:

            self.parent.inpaint_button.setEnabled(True)

            choose_num_iters_label = utils.Label("Iteration count: ", "font-size: 14px; font-style: italic; border: 0px; margin-left: 15px" , QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.sublayout_inpaint_options02.addWidget(choose_num_iters_label)
            self.parent.sublayout_inpaint_options02.setAlignment(choose_num_iters_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.curr_widgets_inpaint.append(choose_num_iters_label)

            self.parent.choose_num_iters = methodsParametres.ChoiceOfNumIters(self.parent)
            self.parent.sublayout_inpaint_options02.addWidget(self.parent.choose_num_iters)
            self.parent.sublayout_inpaint_options02.setAlignment(self.parent.choose_num_iters, QtCore.Qt.AlignmentFlag.AlignLeft)
            self.parent.curr_widgets_inpaint.append(self.parent.choose_num_iters)

            choose_tau_size_label = utils.Label("Size of tau: ", "font-size: 14px; font-style: italic; border: 0px;" , QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.sublayout_inpaint_options02.addWidget(choose_tau_size_label)
            self.parent.sublayout_inpaint_options02.setAlignment(choose_tau_size_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.curr_widgets_inpaint.append(choose_tau_size_label)

            self.parent.tau_size = methodsParametres.TauSize(self.parent)
            self.parent.sublayout_inpaint_options02.addWidget(self.parent.tau_size)
            self.parent.sublayout_inpaint_options02.setAlignment(self.parent.tau_size, QtCore.Qt.AlignmentFlag.AlignLeft)
            self.parent.curr_widgets_inpaint.append(self.parent.tau_size)

            choose_refresh_rate_label = utils.Label("Refresh rate: ", "font-size: 14px; font-style: italic; border: 0px;" , QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.sublayout_inpaint_options02.addWidget(choose_refresh_rate_label)
            self.parent.sublayout_inpaint_options02.setAlignment(choose_refresh_rate_label, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter)
            self.parent.curr_widgets_inpaint.append(choose_refresh_rate_label)

            self.parent.refresh_rate = methodsParametres.RefreshRate(self.parent)
            self.parent.sublayout_inpaint_options02.addWidget(self.parent.refresh_rate)
            self.parent.sublayout_inpaint_options02.setAlignment(self.parent.refresh_rate, QtCore.Qt.AlignmentFlag.AlignLeft)
            self.parent.curr_widgets_inpaint.append(self.parent.refresh_rate)

            self.parent.resumeInpainting_button = methodsParametres.ResumeInpaintingButton(self.parent)
            self.parent.sublayout_inpaint_options03.addWidget(self.parent.resumeInpainting_button)
            self.parent.sublayout_inpaint_options03.setAlignment(self.parent.resumeInpainting_button, QtCore.Qt.AlignmentFlag.AlignHCenter)
