"""
Library to generate transformation and projection matrices.
"""
import numpy as np

def rot_matrix(axis: str, rad: float):
    """
    Generate a 3D rotation matrix in homogeneous coordinates
        axis: a string denoting axis of rotation
        rad: angle of rotation
    Returns a np.matrix type rotation matrix
    """
    match(axis):
        case('x'):
            rot = np.matrix([[1, 0, 0, 0],
                             [0, np.cos(rad), -np.sin(rad), 0],
                             [0, np.sin(rad), np.cos(rad), 0],
                             [0, 0, 0, 1]])
        case('y'):
            rot = np.matrix([[np.cos(rad), 0, np.sin(rad), 0],
                             [0, 1, 0, 0],
                             [-np.sin(rad), 0, np.cos(rad), 0],
                             [0, 0, 0, 1]])
        case('z'):
            rot = np.matrix([[np.cos(rad), -np.sin(rad), 0, 0],
                             [np.sin(rad), np.cos(rad), 0, 0],
                             [0, 0, 1, 0],
                             [0, 0, 0, 1]])
    return rot

def scale_matrix(sx: float, sy: float, sz: float):
    """
    Generate a 3D scaling matrix in homogeneous coordinates
        sx, sy, sz: scaling factors
    Returns a np.matrix type scaling matrix
    """
    scale = np.matrix([[sx, 0, 0, 0],
                       [0, sy, 0, 0],
                       [0, 0, sz, 0],
                       [0, 0, 0, 1]])
    return scale

def trans_matrix(x: float, y: float, z: float):
    """
    Generate a 3D translation matrix in homogeneous coordinates
        x, y, z: translation distances
    Returns a np.matrix type translation matrix
    """
    trans = np.matrix([[1, 0, 0, x],
                       [0, 1, 0, y],
                       [0, 0, 1, z],
                       [0, 0, 0, 1]])
    return trans

def persp_matrix(fov: float, aspratio: float):
    """
    Generate a perspective projection matrix
        fov: field of view in radians
        aspratio: aspect ratio of y/x scale
    Returns a np.matrix type perspective projection matrix
    """
    flen = 1 / np.tan(fov / 2)
    proj = np.matrix([[flen / aspratio, 0, 0, 0],
                      [0, flen, 0, 0],
                      [0, 0, 0, 0],
                      [0, 0, -1, 0]])
    return proj

def ortho_matrix(ortho_size: float, aspratio: float):
    """
    Generate an orthographic projection matrix
        ortho_size: scaling factor of x and y axes
        aspratio: aspect ratio of y/x scale
    Returns a np.matrix type orthographic projection matrix
    """
    scale_y = 1 / ortho_size
    scale_x = scale_y / aspratio
    proj = np.matrix([[scale_x, 0, 0, 0],
                      [0, scale_y, 0, 0],
                      [0, 0, 0, 0],
                      [0, 0, 0, 1]])
    return proj

