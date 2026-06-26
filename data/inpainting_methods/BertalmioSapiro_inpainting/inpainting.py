"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: This is the main function of Bertalmio and Sapiro method. This implementation was
             overwrite to Python from original C++ impementation create by the supervisor of
             thesis for the subject PA166 at the Faculty of Informatics of Masaryk University.
"""

import cv2 as cv
import numpy as np
from . import tools
import math
from numba import njit


@njit
def inpaintExplicitStep(src, mask, dest, tau, border):

    # normalized Laplacian (not individual func because of numba)
    norm_laplacian = np.zeros(src.shape, dtype=np.float64)
    norm = 0.0
    j = 1
    while j < src.shape[1] - 1:
        i = 1
        while i < src.shape[0] - 1:
            norm_laplacian[i, j] = src[i, j - 1] + src[i, j + 1] + src[i - 1, j] + src[i + 1, j] - 4.0 * src[i, j]
            norm = max(norm, abs(norm_laplacian[i, j]))
            i += 1
        j += 1

    if not tools.almostZero(norm):
        j = 1
        while j < norm_laplacian.shape[0] - 1:
            i = 1
            while i < norm_laplacian.shape[1] - 1:
                norm_laplacian[i, j] /= norm
                i += 1
            j += 1

    tools.neumannBoundary(norm_laplacian)

    j = border
    while j < src.shape[1] - border:

        i = border
        while i < src.shape[0] - border:
            
            if mask[i, j] > 0:
                gx = 0.5 * (src[i + 1, j] - src[i - 1, j])
                gy = 0.5 * (src[i, j + 1] - src[i, j - 1])
                grad_mag = math.sqrt((gx**2 + gy**2))

                if not tools.almostZero(grad_mag):
                    beta = 0.5 * (gx * (norm_laplacian[i, j + 1] - norm_laplacian[i, j - 1]) - gy * (norm_laplacian[i + 1, j] - norm_laplacian[i - 1, j])) / grad_mag

                    if not tools.almostZero(beta):
                        bx = src[i, j] - src[i - 1, j]
                        fx = src[i + 1, j] - src[i, j]
                        by = src[i, j] - src[i, j - 1]
                        fy = src[i, j + 1] - src[i, j]
                        upwind_pos = math.sqrt(((max(fx, 0.0))**2 + (min(bx, 0.0))**2 + (max(fy, 0.0))**2 + (min(by, 0.0))**2))
                        upwind_neg = math.sqrt(((min(fx, 0.0))**2 + (max(bx, 0.0))**2 + (min(fy, 0.0))**2 + (max(by, 0.0))**2))
                        dest[i, j] = src[i, j] + tau * beta * (upwind_pos if beta > 0.0 else upwind_neg)
            i += 1
        j += 1


def bertalmioSapiro(tau, num_iter, refresh, path_to_image, path_to_mask, path_to_save, message_queue, resumed):

    src = cv.imread("{}".format(path_to_image))
    mask = cv.imread("{}".format(path_to_mask), cv.IMREAD_GRAYSCALE)

    b, g, r = cv.split(src)
    bgr_src = [b, g, r]

    bgr_src = [np.pad(image, pad_width=1, mode='constant', constant_values=0).astype(np.float64) for image in bgr_src]
    
    mask = np.pad(mask, pad_width=1, mode='constant', constant_values=0).astype(np.float64)

    if not resumed:
        j = 0
        while j < mask.shape[1]:
            i = 0
            while i < mask.shape[0]:
                if mask[i, j] > 0:
                    bgr_src[0][i, j] = 0
                    bgr_src[1][i, j] = 0
                    bgr_src[2][i, j] = 0
                i += 1
            j += 1

    rgb_result = [np.copy(image) for image in bgr_src]
    rgb_temp = [np.zeros(result.shape) for result in rgb_result]
    
    k = 0
    while k < num_iter:
        for i in range(3):
            tools.neumannBoundary(bgr_src[i])
            inpaintExplicitStep(bgr_src[i], mask, rgb_result[i], tau, 1)

            rgb_temp[i] = np.copy(bgr_src[i])
            bgr_src[i] = np.copy(rgb_result[i])
            rgb_result[i] = np.copy(rgb_temp[i])

        if k % refresh == 0:
            tmp = [image[1:(image.shape[0] - 1), 1:(image.shape[1] - 1)] for image in bgr_src]
            cv.imwrite(path_to_save + "/results/semiresult.png", cv.merge(tmp))
            if k != 0:
                message_queue.put('Semiresult')
            else:
                message_queue.put('Start')

        k += 1

    bgr_src = [image[1:(image.shape[0] - 1), 1:(image.shape[1] - 1)] for image in bgr_src]
    cv.imwrite(path_to_save + "/results/img_1.png", cv.merge(bgr_src))
    message_queue.put('Finished')
