"""
Defines the Wireframe class which will define an object wireframe
using vertices and edges in homogeneous 3D coordinates.
"""

from viewer3d.matrixlib import rot_matrix, scale_matrix, trans_matrix

class Wireframe:
    def __init__(self, vertices: list, edges: list):
        """
        Defines a Wireframe object
            vertices: an ordered list of vertex homogeneous coordinates
            edges: an unordered list of tuples containing vertex pairs
        """
        # Define vertices and edges forming object
        self.vertices = vertices
        self.edges = edges
        # Define initial rotation and transformation matrices
        self.rotx = rot_matrix('x', 0)
        self.roty = rot_matrix('y', 0)
        self.rotz = rot_matrix('z', 0)
        self.scale = scale_matrix(1.0, 1.0, 1.0)
        self.trans = trans_matrix(0.0, 0.0, 0.0)

    def rotate(self, axis: str, rad: float, wp: bool=True):
        """
        Updates the rotation matrix around a certain axis
            axis: a string denoting the axis of rotation
            rad: angle of rotation in radians
            wp: flag for conducting relative or absolute rotation
        """
        rot = rot_matrix(axis, rad);
        # Change wireframe rotation based on axis and wp relativity flag
        match(axis):
            case('x'):
                self.rotx = self.rotx @ rot if wp else rot
            case('y'):
                self.roty = self.roty @ rot if wp else rot
            case('z'):
                self.rotz = self.rotz @ rot if wp else rot
    
    def scale(self, sx: float, sy: float, sz: float, wp: bool=True):
        """
        Updates the scaling matrix
            sx, sy, sz: floats for axis scaling factors
            wp: flag for conducting relative or absolute scaling
        """
        scale = scale_matrix(sx, sy, sz)
        self.scale = self.scale @ scale if wp else scale
    
    def translate(self, x: float, y: float, z: float, wp: bool=True):
        """
        Updates the translation matrix
            x, y, z: floats for translation distances
            wp: flag for conducting relative or absolute translation
        """
        trans = trans_matrix(x, y, z)
        if(not wp):
            self.trans = trans
        else:
            # Relative translations must be calculated directly
            self.trans[0, 3] = self.trans[0, 3] + trans[0, 3]
            self.trans[1, 3] = self.trans[1, 3] + trans[1, 3]
            self.trans[2, 3] = self.trans[2, 3] + trans[2, 3]