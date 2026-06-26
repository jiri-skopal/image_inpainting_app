"""
This file is part of the Image inpainting application created as part of a bachelor's thesis
entitled <Desktopova aplikace na interaktivni dokreslovani obrazu> at the Faculty of Informatics
of Masaryk University in 2023 by Jiri Skopal.

Copyright (C) 2023 Jiri Skopal <xskopal@fi.muni.cz>

Description: These are auxiliary functions of Bertalmio and Sapiro method. This implementation was
             overwrite to Python from original C++ impementation create by the supervisor of
             thesis for the subject PA166 at the Faculty of Informatics of Masaryk University.
"""

import numpy as np
from numba import njit

@njit
def almostZero(value):
    return abs(value) < np.finfo(np.float64).eps


@njit
def neumannBoundary(src):

    assert (src.shape[0] >= 3) and (src.shape[1] >= 3), "The Neumann boundary conditions cannot be applied to an image with less than three pixels in each dimension!"

    src[:, 0] = src[:, 1]
    src[:, src.shape[1] - 1] = src[:, src.shape[1] - 2]

    src[0, :] = src[1, :]
    src[src.shape[0] - 1, :] = src[src.shape[0] - 2, :]
