"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces functions which creates various QMessageBox informing user in
             some way - e.g. informational, critical, and others.
"""

from PyQt6 import QtWidgets


def tempDirNotCreated():
    """Message box informing about fact that temporary directory could not be created during computation."""

    return QtWidgets.QMessageBox.critical(None, "Error", "The temporary directory for temporary savings and \nloadings of images could not be created!", QtWidgets.QMessageBox.StandardButton.Ok)


def noImageOpenedMaskCreate():
    """Message box informing about fact that no image is opened when wanting to create a mask."""

    return QtWidgets.QMessageBox.information(None, "No image opened", "Please open some image before creating a mask.", QtWidgets.QMessageBox.StandardButton.Ok)


def invalidSizeOpeningImage():
    """Message box informing about invalid size of image to be opened."""

    return QtWidgets.QMessageBox.information(None, "Invalid size", "Please select an image of size 256x256 or 512x512!", QtWidgets.QMessageBox.StandardButton.Ok)


def bigImageSize():
    """Message box informing about longer computation time if opened image with big size."""

    return QtWidgets.QMessageBox.information(None, "Image size comment", "Inpainting methods will take more time due to the bigger size of the image!", QtWidgets.QMessageBox.StandardButton.Ok)


def noImageOpenedMaskOpening():
    """Message box informing about fact that no image is opened when wanting to open a mask."""

    return QtWidgets.QMessageBox.information(None, "No image opened", "Please open some image before opening a mask.", QtWidgets.QMessageBox.StandardButton.Ok)


def invalidSizeOpeningMask():
    """Message box informing about invalid size of mask to be opened."""

    return QtWidgets.QMessageBox.information(None, "Error", "The size of the mask is not the same as the size of the image! \nPlease open mask with the same size.", QtWidgets.QMessageBox.StandardButton.Ok)


def noImageToSaveWithMask():
    """Message box informing about fact that no image is opened when wanting to save masked image."""

    return QtWidgets.QMessageBox.information(None, "No image opened", "Please open some image before saving a masked image.", QtWidgets.QMessageBox.StandardButton.Ok)


def noImageToSaveMask():
    """Message box informing about fact that no image is opened when wanting to save mask."""

    return QtWidgets.QMessageBox.information(None, "No image opened", "Please open some image before saving a mask.", QtWidgets.QMessageBox.StandardButton.Ok)


def noInpaintedImageToSave():
    """Message box informing about fact that no image is inpainted when wanting to save result."""

    return QtWidgets.QMessageBox.information(None, "No result inpainted", "Please inpaint some image before saving a result.", QtWidgets.QMessageBox.StandardButton.Ok)


def noImageOpenedFilling():
    """Message box informing about fact that no image is opened when wanting to fill in the mask."""

    return QtWidgets.QMessageBox.information(None, "No image opened", "Please open an image before mask filling.", QtWidgets.QMessageBox.StandardButton.Ok)


def noImageOpenedInpainting():
    """Message box informing about fact that no image is opened when wanting to inpaint."""

    return QtWidgets.QMessageBox.information(None, "No image opened", "Please open some image before inpainting.", QtWidgets.QMessageBox.StandardButton.Ok)


def noMaskPaintedInpainting():
    """Message box informing about fact that no mask is created when wanting to inpaint."""

    return QtWidgets.QMessageBox.information(None, "No mask painted", "Please paint some mask before inpainting.", QtWidgets.QMessageBox.StandardButton.Ok)