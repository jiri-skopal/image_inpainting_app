"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 classes representing individual parametres of
             inpainting methods and its functionality.
"""

from . import messages

from PyQt6 import QtWidgets, QtGui, QtCore


class NeighbourhoodSize(QtWidgets.QSpinBox):
    """Spinbox representing the choice of neighbourhood size in Fast Marching method."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setMinimum(3)
        self.setMaximum(30)
        self.setValue(5)
        self.setStyleSheet("border: 0px; font-size: 14px; background-color : #ffffff; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px;")
        self.setMaximumSize(150, 30)
        self.setMinimumSize(100, 30)


class ChoiceOfNumIters(QtWidgets.QLineEdit):
    """Choice of iterations number in Bertalmio and Sapiro method."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        validator = QtGui.QIntValidator()
        validator.setRange(0, 10000)
        self.setValidator(validator)
        self.setText("5000")
        self.setStyleSheet("border: 0px; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff;")
        self.setMinimumSize(80, 30)
        self.setMaximumSize(80, 30)


class TauSize(QtWidgets.QDoubleSpinBox):
    """Choice of tau size in Bertalmio and Sapiro method."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setMinimum(0.01)
        self.setMaximum(2.0)
        self.setValue(1.0)
        self.setSingleStep(0.01)
        self.setStyleSheet("border: 0px; font-size: 14px; background-color : #ffffff; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px;")
        self.setMaximumSize(80, 30)
        self.setMinimumSize(80, 30)


class RefreshRate(QtWidgets.QComboBox):
    """Choice of refresh rate in Bertalmio and Sapiro method."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.addItems(["500", "1000", "1500", "2000", "2500"])
        self.setCurrentText("1000")
        self.setStyleSheet("border: 0px; font-size: 14px; background-color : #ffffff; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px;")
        self.setMaximumSize(80, 30)
        self.setMinimumSize(80, 30)

        self.currentTextChanged.connect(self.textChanged)

    def textChanged(self):
        self.parent.curr_refresh_rate = int(self.currentText())


class ChoiseOfModel(QtWidgets.QComboBox):
    """Combo box for choosing specific pretrained model when inpainting by RFR method."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.addItems(["CelebA", "Places2", "Paris streetview"])
        self.setItemData(0, "CelebA is model trained on a dataset focusing on human face.", QtCore.Qt.ItemDataRole.ToolTipRole)
        self.setItemData(1, "Places2 is model trained on a dataset of many natural scenes.", QtCore.Qt.ItemDataRole.ToolTipRole)
        self.setItemData(2, "Paris streetview is model trained on a dataset collected from street views in Paris.", QtCore.Qt.ItemDataRole.ToolTipRole)
        self.setStyleSheet("border: 0px; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff;")
        self.setMinimumSize(150, 30)
        self.setMaximumSize(150, 30)


class ResumeInpaintingButton(QtWidgets.QPushButton):
    """Representing button which resumes inpainting the image by method bertalmioSapiro.
    Not exactly methods parameter, but its funcionality."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setStyleSheet("border: 3px solid #666666; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff;")
        self.setMinimumSize(150, 36)
        self.setMaximumSize(150, 36)
        self.setText("Resume inpainting")
        self.pressed.connect(self.resumeInpainting)
        self.setEnabled(False)

    def resumeInpainting(self):
        """Starts inpainting with Bertalmio and Sapiro on the currently inpainted image."""

        temp_dir = QtCore.QTemporaryDir()

        if temp_dir.isValid():

            self.parent.last_path_to_image = self.parent.path_to_image
            self.parent.path_to_image = temp_dir.path() + "/inpainted_image.png"

            self.parent.save_result_action.saveResult(temp_dir.path())

            self.parent.inpaint_button.inpaintImage(True)

            self.parent.path_to_image = self.parent.last_path_to_image

        else:
            messages.tempDirNotCreated()