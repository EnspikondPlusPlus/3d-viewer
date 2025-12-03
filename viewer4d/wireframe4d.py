"""
Defines the Wireframe4D class which will define an object wireframe
using vertices and edges in homogeneous 3D coordinates.
"""

from viewer4d.matrixlib4d import rot_matrix_4d, scale_matrix_4d, trans_matrix_4d, persp_proj_basic4d
from viewer3d.wireframe import Wireframe
import numpy as np

class Wireframe4D:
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
        self.rotxy = rot_matrix_4d('xy', 0)
        self.rotxz = rot_matrix_4d('xz', 0)
        self.rotyz = rot_matrix_4d('yz', 0)
        self.rotxw = rot_matrix_4d('xw', 0)
        self.rotyw = rot_matrix_4d('yw', 0)
        self.rotzw = rot_matrix_4d('zw', 0)
        self.scale = scale_matrix_4d(1.0, 1.0, 1.0, 1.0)
        self.trans = trans_matrix_4d(0.0, 0.0, 0.0, 0.0)

    def rotate(self, plane: str, rad: float, wp: bool=True):
        """
        Updates the rotation matrix around a certain plane
            plan: a string denoting the plane of rotation
            rad: angle of rotation in radians
            wp: flag for conducting relative or absolute rotation
        """
        rot = rot_matrix_4d(plane, rad);
        match(plane):
            case('xy'):
                self.rotxy = self.rotxy @ rot if wp else rot
            case('xz'):
                self.rotxz = self.rotxz @ rot if wp else rot
            case('yz'):
                self.rotyz = self.rotyz @ rot if wp else rot
            case('xw'):
                self.rotxw = self.rotxw @ rot if wp else rot
            case('yw'):
                self.rotyw = self.rotyw @ rot if wp else rot
            case('zw'):
                self.rotzw = self.rotzw @ rot if wp else rot
    
    def scale(self, sx: float, sy: float, sz: float, sw: float, wp: bool=True):
        """
        Updates the scaling matrix
            sx, sy, sz, sw: floats for axis scaling factors
            wp: flag for conducting relative or absolute scaling
        """
        scale = scale_matrix_4d(sx, sy, sz, sw)
        self.scale = self.scale @ scale if wp else scale
    
    def translate(self, x: float, y: float, z: float, w: float, wp: bool=True):
        """
        Updates the translation matrix
            x, y, z, w: floats for translation distances
            wp: flag for conducting relative or absolute translation
        """
        trans = trans_matrix_4d(x, y, z, w)
        if(not wp):
            self.trans = trans
        else:
            self.trans[0, 4] = self.trans[0, 4] + trans[0, 4]
            self.trans[1, 4] = self.trans[1, 4] + trans[1, 4]
            self.trans[2, 4] = self.trans[2, 4] + trans[2, 4]
            self.trans[3, 4] = self.trans[3, 4] + trans[3, 4]
        
    def _do_transforms(self):
        """
        Returns a list of transformed and projected vertices from 4D to 3D
        """
        transformed_vert = []
        # Define composite object rotation matrix
        full_rot_matrix = self.rotxy @ self.rotxz @ self.rotyz @ self.rotxw @ self.rotyw @ self.rotzw
        # Define composite object transform matrix
        model_matrix = self.trans @ full_rot_matrix @ self.scale
        # Create a simple 4D-to-3D projection matrix
        proj = persp_proj_basic4d(3)
        # Define a unified transformation and project matrix
        transform_matrix = proj @ model_matrix
        # Project each vertex
        for vert in self.vertices:
            transformed_vert.append((transform_matrix @ vert).T)
        return transformed_vert

    def proj_to_3D(self):
        """
        Returns a Wireframe object of this Wireframe4D projected to 3D
        """
        transformed_vert = self._do_transforms()
        projected_vert = []
        # Divide x, y, z coordinates of each vertex by w_H
        for vert in transformed_vert:
            vert = np.ravel(vert)
            w_H = vert[4]
            x = vert[0]/w_H if w_H != 0 else 0
            y = vert[1]/w_H if w_H != 0 else 0
            z = vert[2]/w_H if w_H != 0 else 0
            projected_vert.append(np.array([x, y, z, 1.0]))
        projected_vert = np.array(projected_vert)
        return Wireframe(projected_vert, self.edges)
        