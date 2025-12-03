"""
Define the Projector class which handles camera view transformations
and orthogonal and perspective projection of a given Wireframe object.
"""

import numpy as np
from viewer3d.wireframe import Wireframe
from viewer3d.matrixlib import rot_matrix, trans_matrix, persp_matrix, ortho_matrix
from viewer3d.objectlib import axis_3d

class Projector:
    def __init__(self, wireframe: Wireframe):
        """
        Defines a Projector object
            wireframe: associated Wireframe object
        """
        self.wf = wireframe
        self.alt = 0
        self.az = np.pi/4
        self.focalp = np.array([0.0, 0.0, 0.0])
        self.radius = 3
        self.perspective = True

        self.fov = np.radians(45)
        self.aspratio = 1
        self.axislen = 3

    def toggle_proj(self):
        """
        Change projection between perspective and orthogonal
        """
        self.perspective = not self.perspective
        print(f"Projection switched to: {'Perspective' if self.perspective else 'Orthographic'}")
    
    def _cam_pos(self):
        """
        Returns the position of the camera
        """
        # Calculate rotation matrices based on altitude and azimuth angles
        rot_alt = rot_matrix('y', abs(self.alt - np.radians(90)))
        rot_az = rot_matrix('z', self.az)
        # Calculate camera offset from origin
        init_offset = np.array([0.0, 0.0, self.radius, 1.0])
        final_offset = (rot_az @ rot_alt @ init_offset)
        # Calculate true camera position
        cam_pos = self.focalp + final_offset[0, 0:3]
        return cam_pos
    
    def _cam_view(self, cam_pos: np.array):
        """
        Generates a camera view matrix
            cam_pos: camera position vector
        Returns a np.matrix format view matrix
        """
        # Calculate the forward, up, and right camera vectors
        f = cam_pos - self.focalp
        f = f / np.linalg.norm(f)
        r = np.cross([0, 0, 1], f)
        r = r / np.linalg.norm(r)
        # No need to normalize, since f, r are already normalized
        u = np.cross(f, r)

        # Define the change of basis matrix
        cb_matrix = np.eye(4)
        cb_matrix[0, 0:3] = r
        cb_matrix[1, 0:3] = u
        cb_matrix[2, 0:3] = f

        # Construct the translation and full view matrices
        trans = trans_matrix(-cam_pos[0, 0], -cam_pos[0, 1], -cam_pos[0, 2])
        view_matrix = cb_matrix @ trans
        return view_matrix
    
    def cam_zoom(self, radius: float, wp: bool=True):
        """
        Change camera zoom
        """
        self.radius = self.radius + radius if wp else radius
    
    def cam_orbit(self, dx: float, dy: float, orbit_speed: float=0.2):
        """
        Orbit the camera around its focal point
            dx: change in cursor x position
            dy: change in cursor y position
            orbit_speed: orbit speed modifier
        """
        # Change altitude and azimuth angles by input
        self.alt -= dy * orbit_speed
        self.az -= dx * orbit_speed
        self.alt = np.clip(self.alt, np.radians(-89.999), np.radians(89.999))

    def cam_pan(self, dx: float, dy: float, pan_speed: float=0.2):
        """
        Pan the camera by moving its focal point
            dx: change in cursor x position
            dy: change in cursor y position
            pan_speed: pan speed modifier
        """
        # Calculate camera to world coordinate change-of-basis matrix
        inv_view = self._cam_view(self._cam_pos())[0:3, 0:3].T
        # Calculate world translation vectors of camera perspective translations
        cam_right_world = inv_view[:, 0].A1
        cam_up_world = inv_view[:, 1].A1
        # Apply translations to the focal point
        self.focalp -= cam_right_world * dx * pan_speed
        self.focalp -= cam_up_world * dy * pan_speed

    def _do_transforms(self):
        """
        Return an array of transformed wireframe vertices
        """
        transformed_vert = []
        # Define a composite object transformation matrix
        model_matrix = self.wf.trans @ (self.wf.rotz @ self.wf.roty @ self.wf.rotx) @ self.wf.scale
        # Define the view matrix using the camera position
        view_matrix = self._cam_view(self._cam_pos())
        # Generate a correct projection matrix given the projection type
        if (self.perspective):
            proj = persp_matrix(self.fov, self.aspratio)
        else:
            proj = ortho_matrix(self.radius * np.tan(self.fov / 2.0), self.aspratio)
        # Define a unified transformation matrix using previous matrices
        transform_matrix = proj @ view_matrix @ model_matrix
        # Add transformed vertices to new list
        for vert in self.wf.vertices:
            transformed_vert.append((transform_matrix @ vert).T)
        # Add axes bounding vertices
        for vert in axis_3d(self.axislen):
            transformed_vert.append((proj @ view_matrix @ vert).T)
        return transformed_vert
    
    def _draw_edges(self, x_coord: list, y_coord: list, w_coord: list):
        """
        Draw the edges of wireframe object
            x_coord: list of projected vertex x coordinates
            y_coord: list of projected vertex y coordinates
            w_coord: list of projected vertex w coordinates
        Returns an array of edges of a wireframe
        """
        edge_data = []
        
        # Determine shading limits and range for edges
        min_shade = 0.0
        max_shade = 0.9
        depth_range = max(w_coord[:-6]) - min(w_coord[:-6])
        
        for i, j in self.wf.edges:
            # Generate edge
            edge = [(x_coord[i], y_coord[i]), (x_coord[j], y_coord[j])]
            # Calculate edge depth based on edge vertex closest to camera
            edge_depth = min(w_coord[i], w_coord[j])
            norm_depth = np.clip(((edge_depth - min(w_coord[:-6])) / (depth_range if depth_range != 0 else 1.0)), 0.0, 1.0)
            # Shade the edge
            shade = (max_shade - min_shade) * norm_depth + min_shade
            edge_data.append((edge_depth, edge, str(shade)))

        # Sort the edges by w-coordinates to ensure proper layering
        edge_data.sort(key=lambda item: item[0], reverse=True)
        edge_lines = []
        edge_colors = []

        # Add axes
        ref = len(x_coord)
        edge_lines.append([(x_coord[ref-6], y_coord[ref-6]), (x_coord[ref-5], y_coord[ref-5])])
        edge_colors.append("red")
        edge_lines.append([(x_coord[ref-4], y_coord[ref-4]), (x_coord[ref-3], y_coord[ref-3])])
        edge_colors.append("blue")
        edge_lines.append([(x_coord[ref-2], y_coord[ref-2]), (x_coord[ref-1], y_coord[ref-1])])
        edge_colors.append("green")

        for _, line, color in edge_data:
            edge_lines.append(line)
            edge_colors.append(color)
        return edge_lines, edge_colors
    
    def projection(self):
        """
        Returns the vertex coordinates, edges, and colors to render a projected wireframe
        """
        transformed_vert = self._do_transforms()
        x_coord = []
        y_coord = []

        w_coord = []
        node_colors = []
        min_shade = 0.0
        max_shade = 0.9

        # Divide x, y by w (previous z) coordinate
        # No need to check for orthographic projection, since if so, w=-1 always
        for i, vert in enumerate(transformed_vert):
            w = vert[3].item()
            x_coord.append((vert[0]/w).item() if vert[3] != 0 else 0)
            y_coord.append((vert[1]/w).item() if vert[3] != 0 else 0)
            w_coord.append(w)

        # Color the vertices using normalized w-coordinates
        depth_range = max(w_coord[:-6]) - min(w_coord[:-6])
        for i in range(len(self.wf.vertices)):
            norm_depth = np.clip((w_coord[i] - min(w_coord[:-6])) / (depth_range if depth_range != 0 else 1.0), 0.0, 1.0)
            shade = (max_shade - min_shade) * norm_depth + min_shade
            node_colors.append(str(shade))

        # Generate edges
        edge_lines, edge_colors = self._draw_edges(x_coord, y_coord, w_coord)
        # Sort coordinates by w-coordinate to ensure correct layering
        _, x_new, y_new, nc_new = zip(*sorted(zip(w_coord[:-6], x_coord[:-6], y_coord[:-6], node_colors), reverse=True))
        x_coord = x_coord[-6:] + list(x_new)
        y_coord = y_coord[-6:] + list(y_new)
        node_colors = [str(1.0)] * 6 + list(nc_new)

        return x_coord, y_coord, edge_lines, edge_colors, node_colors