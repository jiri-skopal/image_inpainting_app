"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This module introduces PyQt6 class representing main inpainting button and function.
"""

import os
from queue import Queue
from threading import Thread

from skimage import io as skio
import numpy as np
import cv2 as cv

from ..inpainting_methods.BertalmioSapiro_inpainting import inpainting
from ..inpainting_methods.RFR_inpainting import run
from . import messages, utils

from PyQt6 import QtWidgets, QtCore, QtGui


class InpaintImageButton(QtWidgets.QPushButton):
    """Push button which carry out the inpainting process with selected method and its parameters."""

    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent

        self.setStyleSheet("border: 3px solid #666666; font-size: 14px; border-bottom-right-radius: 0px; border-bottom-left-radius: 0px; background-color: #ffffff; font-weight: 700;")
        self.setMinimumSize(150, 36)
        self.setMaximumSize(150, 36)
        self.setText("Inpaint image")
        self.pressed.connect(self.inpaintImage)

        self.setEnabled(False)


    def inpaintImage(self, resumed=False):
        # Operations with images are done in temporary directory which is then automatically destroyed
        temp_dir = QtCore.QTemporaryDir()

        if temp_dir.isValid():

            if hasattr(self.parent, "image_opened") and self.parent.image_opened:
                # Need to save current mask to pass its path to the methods
                self.parent.save_mask_action.saveMask(temp_dir.path() + "/mask.png")
                mask = cv.imread(temp_dir.path() + "/mask.png",0)

                # Check if mask not empty
                if np.sum(mask) > 0:
                    self.parent.progress_bar_label.setText("Inpainting in progress..")
                    self.parent.progress_bar.setValue(0)

                    # Hide current heatmap if shown
                    if self.parent.heatmap_checkbox.isChecked():
                        self.parent.heatmap_checkbox.setChecked(False)

                    self.parent.rmse_label.setText("RMSE of inpainted area = ")

                    # Change cursor to loading sign until inpainted
                    new_cursor = QtGui.QCursor(QtGui.QPixmap("./data/icons/icons8-loading-sign-32.png"))
                    self.parent.setCursor(new_cursor)

                    model = ""
                    size = str(self.parent.layout_image01.image.original_pixmap.width())
            
                    os.mkdir(temp_dir.path() + "/results")                

                    # Fast Marching method
                    if self.parent.method_choice.currentText() == "Fast Marching method":

                        img = cv.imread("{}".format(self.parent.path_to_image))

                        dst = cv.inpaint(img, mask, self.parent.neighbourhood_size.value(), cv.INPAINT_TELEA)
                        cv.imwrite(temp_dir.path() + "/results/img_1.png", dst)

                    # Recurrent feature reasoning
                    elif self.parent.method_choice.currentText() == "Recurrent Feature Reasoning":

                        # Set selected pretrained model
                        if self.parent.model_choice.currentText() == "Paris streetview":
                            model = "paris.pth"
        
                        if self.parent.model_choice.currentText() == "Places2":
                            model = "places.pth"
        
                        if self.parent.model_choice.currentText() == "CelebA":
                            model = "celeba.pth"
            
                        # Creating a list of command-line arguments
                        arguments = ["--data_root", "{}".format(self.parent.path_to_image), "--mask_root",
                                       "{}".format(temp_dir.path()) + "/mask.png", "--result_save_path", "{}".format(temp_dir.path()), "--model_path", 
                                       "./data/inpainting_methods/RFR_inpainting/checkpoint/" + "{}".format(model), "--target_size", "{}".format(size), "--mask_mode", "2", "--test"]

                        run.run(arguments)

                    # Bertalmio and Sapiro
                    else:
                        # Visualizing semiresults during inpainting. When semiresult inpainted, signal is passed to queue to be visualized
                        message_queue = Queue()

                        # Continue with iterations count from last inpainting if resumed
                        if resumed:
                            self.parent.total_count_iters += int(self.parent.choose_num_iters.text())
                        else:
                            self.parent.total_count_iters = int(self.parent.choose_num_iters.text())

                        # inpainting is done in individual thread and signal passed by the queue
                        bertalmiSapiro_thread = Thread(target=inpainting.bertalmioSapiro, args=(self.parent.tau_size.value(), int(self.parent.choose_num_iters.text()), self.parent.curr_refresh_rate, "{}".format(self.parent.path_to_image),
                                                                                               "{}".format(temp_dir.path()) + "/mask.png", "{}".format(temp_dir.path()), message_queue, resumed,))

                        bertalmiSapiro_thread.start()

                        while True:
                            message = message_queue.get()

                            # Display starting form of result but do not move progress bar
                            if message == 'Start':
                                utils.newResultImage(self.parent, temp_dir.path() + "/results/semiresult.png")
                                QtWidgets.QApplication.processEvents()

                            # Display semiresult from bertalmiSapiro when message is received that semiresult was saved and move progress bar
                            if message == 'Semiresult':
                                utils.newResultImage(self.parent, temp_dir.path() + "/results/semiresult.png")
                                QtWidgets.QApplication.processEvents()

                                self.parent.progress_bar.setValue(self.parent.progress_bar.value() + int((100 / int(self.parent.choose_num_iters.text())) * self.parent.curr_refresh_rate))
                                QtWidgets.QApplication.processEvents()                        

                            # Exit the loop when the bertalmiSapiro is finished
                            if message == 'Finished':
                                break

                        self.parent.resumeInpainting_button.setEnabled(True)

                    utils.newResultImage(self.parent, temp_dir.path() + "/results/img_1.png")

                    self.rescaleOriginal()

                    self.calculateRMSE(temp_dir)

                    if self.parent.method_choice.currentText() == "Bertalmio and Sapiro method":
                        self.parent.progress_bar_label.setText("Inpainting done, " + str(self.parent.total_count_iters) + " iterations in total. View heatmap of SD.")

                    else:
                        self.parent.progress_bar_label.setText("Inpainting done. View heatmap of SD.")

                else:
                    messages.noMaskPaintedInpainting()
                    self.parent.progress_bar_label.setText("Opening image done. Proceed with mask creation.")

            else:
                messages.noImageOpenedInpainting()
                self.parent.progress_bar_label.setText("Open an image to proceed.")

            self.parent.progress_bar.setValue(100)
            self.parent.unsetCursor()
            temp_dir.remove()

        else:
            messages.tempDirNotCreated()

    def rescaleOriginal(self):
        """Rescale original image with mask to default size."""

        self.parent.layout_image01.image.pixmap = self.parent.layout_image01.image.original_pixmap.scaled(self.parent.layout_image02.image.pixmap.size())
        self.parent.layout_image01.image.mask = self.parent.layout_image01.image.original_mask.scaled(self.parent.layout_image02.image.pixmap.size())

        self.parent.layout_image01.image.center_f = self.parent.layout_image01.image.original_center_f
        self.parent.layout_image01.image.last_center_f = self.parent.layout_image01.image.center_f

        self.parent.layout_image01.image.current_zoom = 1.0

        self.parent.layout_image01.image.update()

    def calculateRMSE(self, temp_dir):
        """Calculate and display RMSE of inpainted pixels."""

        original_image = self.parent.layout_image01.image.original_pixmap.toImage()
        original_image.save(temp_dir.path() + "/original_image.png")

        res_image = skio.imread(temp_dir.path() + "/results/img_1.png")
        res_image = np.asarray(res_image, dtype=np.float64)

        or_image = skio.imread(temp_dir.path() + "/original_image.png")
        or_image = np.asarray(or_image, dtype=np.float64)

        mask = skio.imread(temp_dir.path() + "/mask.png")
        mask_3D = mask > 0

        mask_1D = []
        for mask_row in mask_3D:
            new_row = []
            for triple in mask_row:
                if True in triple:
                    new_row.append(True)
                else:
                    new_row.append(False)
            mask_1D.append(new_row)
                            
        self.parent.squared_diff = np.square(or_image[mask_1D] - res_image[mask_1D])
        squared_diff_flat = np.sum(self.parent.squared_diff, axis=-1, keepdims=True)
        rmse = np.sqrt(np.mean(squared_diff_flat))

        if str(rmse)[::-1].find('.') > 4:
            self.parent.rmse_label.setText("RMSE of inpainted area = " + str(round(rmse, 4)))
        else:
            self.parent.rmse_label.setText("RMSE of inpainted area = " + str(rmse))

        self.parent.heatmap_checkbox.setEnabled(True)
        self.parent.last_mask = mask_1D