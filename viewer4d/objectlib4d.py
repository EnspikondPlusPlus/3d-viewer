"""
Library for preset Wireframe 4D objects.
"""

import numpy as np
from viewer4d.wireframe4d import Wireframe4D

def create_tesseract(slen: float=2.0, w_d: float=4.0):
    """
    Create a 4D tesseract Wireframe4D object
        slen: side length approximation
        w_d: w-coordinate offset for visual enhancment
    Returns Wireframe4D of tesseract
    """
    s = slen / 2.0
    w_b  = w_d - s
    w_f = w_d + s
    
    vertices = np.array([
        (s, s, s, w_b, 1),
        (s, s, -s, w_b, 1),
        (s, -s, -s, w_b, 1),
        (s, -s, s, w_b, 1),
        (-s, s, s, w_b, 1),
        (-s, s, -s, w_b, 1),
        (-s, -s, -s, w_b, 1),
        (-s, -s, s, w_b, 1),
        (s, s, s, w_f, 1),
        (s, s, -s, w_f, 1),
        (s, -s, -s, w_f, 1),
        (s, -s, s, w_f, 1),
        (-s, s, s, w_f, 1),
        (-s, s, -s, w_f, 1),
        (-s, -s, -s, w_f, 1),
        (-s, -s, s, w_f, 1)
    ])
    edges = np.array([
        (0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7), (8, 9), (9, 10), (10, 11), (11, 8),
        (12, 13), (13, 14), (14, 15), (15, 12), (8, 12), (9, 13), (10, 14), (11, 15),
        (0, 8), (1, 9), (2, 10), (3, 11), (4, 12), (5, 13), (6, 14), (7, 15)
    ])
    tesseract = Wireframe4D(vertices, edges) 
    return tesseract