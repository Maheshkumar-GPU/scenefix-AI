import numpy as np


def create_blank_mask(width, height):

    mask = np.zeros((height, width), dtype=np.uint8)

    return mask