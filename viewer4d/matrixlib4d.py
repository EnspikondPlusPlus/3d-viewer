"""
Library to generate transformation and projection matrices in 4D.
"""

import numpy as np

def rot_matrix_4d(plane: str, rad: float):
    """
    Generate a 4D rotation matrix in homogeneous coordinates
        plane: a string denoting plane of rotation
        rad: angle of rotation
    Returns a np.matrix type rotation matrix
    """
    match(plane):
        case('xy'):
            rot = np.matrix([[np.cos(rad), -np.sin(rad), 0, 0, 0],
                             [np.sin(rad), np.cos(rad), 0, 0, 0],
                             [0, 0, 1, 0, 0],
                             [0, 0, 0, 1, 0],
                             [0, 0, 0, 0, 1]])
        case('xz'):
            rot = np.matrix([[np.cos(rad), 0, np.sin(rad), 0, 0],
                             [0, 1, 0, 0, 0],
                             [-np.sin(rad), 0, np.cos(rad), 0, 0],
                             [0, 0, 0, 1, 0],
                             [0, 0, 0, 0, 1]])
        case('yz'):
            rot = np.matrix([[1, 0, 0, 0, 0],
                             [0, np.cos(rad), -np.sin(rad), 0, 0],
                             [0, np.sin(rad), np.cos(rad), 0, 0],
                             [0, 0, 0, 1, 0],
                             [0, 0, 0, 0, 1]])
        case('xw'):
            rot = np.matrix([[np.cos(rad), 0, 0, -np.sin(rad), 0],
                             [0, 1, 0, 0, 0],
                             [0, 0, 1, 0, 0],
                             [np.sin(rad), 0, 0, np.cos(rad), 0],
                             [0, 0, 0, 0, 1]])
        case('yw'):
            rot = np.matrix([[1, 0, 0, 0, 0],
                             [0, np.cos(rad), 0, np.sin(rad), 0],
                             [0, 0, 1, 0, 0],
                             [0, -np.sin(rad), 0, np.cos(rad), 0],
                             [0, 0, 0, 0, 1]])
        case('zw'):
            rot = np.matrix([[1, 0, 0, 0, 0],
                             [0, 1, 0, 0, 0],
                             [0, 0, np.cos(rad), -np.sin(rad), 0],
                             [0, 0, np.sin(rad), np.cos(rad), 0],
                             [0, 0, 0, 0, 1]])
    return rot

def scale_matrix_4d(sx: float, sy: float, sz: float, sw: float):
    """
    Generate a 4D scaling matrix in homogeneous coordinates
        sx, sy, sz, sw: scaling factors
    Returns a np.matrix type scaling matrix
    """
    scale = np.matrix([[sx, 0, 0, 0, 0],
                       [0, sy, 0, 0, 0],
                       [0, 0, sz, 0, 0],
                       [0, 0, 0, sw, 0],
                       [0, 0, 0, 0, 1]])
    return scale

def trans_matrix_4d(x: float, y: float, z: float, w: float):
    """
    Generate a 4D translation matrix in homogeneous coordinates
        x, y, z, w: translation distances
    Returns a np.matrix type translation matrix
    """
    trans = np.matrix([[1, 0, 0, 0, x],
                       [0, 1, 0, 0, y],
                       [0, 0, 1, 0, z],
                       [0, 0, 0, 1, w],
                       [0, 0, 0, 0, 1]])
    return trans

def persp_proj_basic4d(d: float):
    """
    Generate a perspective projection matrix
        d: focal distance
    Returns a np.matrix type perspective projection matrix
    """
    proj = np.matrix([[d, 0, 0, 0, 0],
                      [0, d, 0, 0, 0],
                      [0, 0, d, 0, 0],
                      [0, 0, 0, 0, 0],
                      [0, 0, 0, -1, 0]])
    return proj