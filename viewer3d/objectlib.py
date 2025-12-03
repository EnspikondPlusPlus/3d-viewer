"""
Library for preset Wireframe 3D objects and axes.
"""

import numpy as np
from viewer3d.wireframe import Wireframe

def _find_edges(vertices: list, slensq: float):
    """
    Find actual edges of a set of 3D vertices given a side length,
    useful for creating regular polygons.
        vertices: list of vertices in wireframe
        slensq: squared side length
    Returns np.array of edges
    """
    edges = []
    # For each pair of vertices
    for i in range(len(vertices)):
        for j in range(i + 1, len(vertices)):
            # Calculate the distance between vertices
            sqdist = np.sum((vertices[i][:3] - vertices[j][:3])**2)
            # Add an edge of distance matches side length
            if np.isclose(sqdist, slensq):
                edges.append((i, j))
    return np.array(edges)

def create_cube(slen: float=2.0):
    """
    Create a cube Wireframe class
        slen: side length approximation
    Return Wireframe of cube
    """
    s = slen / 2.0
    vertices = np.array([
        (s, s, s, 1), (s, s, -s, 1), (s, -s, -s, 1), (s, -s, s, 1),
        (-s, s, s, 1), (-s, s, -s, 1), (-s, -s, -s, 1), (-s, -s, s, 1)])
    edges = np.array([(0, 1), (1, 2), (2, 3), (3, 0),
             (0, 4), (1, 5), (2, 6), (3, 7),
             (4, 5), (5, 6), (6, 7), (7, 4)])
    cube = Wireframe(vertices, edges)
    return cube

def create_tetrahedron(slen: float=2.0):
    """
    Create a tetrahedron Wireframe class
        slen: side length approximation
    Return Wireframe of tetrahedron
    """
    s = slen / (2.0 * np.sqrt(2.0))
    vertices = np.array([
        (s, s, s, 1),
        (s, -s, -s, 1),
        (-s, s, -s, 1),
        (-s, -s, s, 1)])
    # Calculate true side length and find edges
    true_slensq = np.sum((vertices[0] - vertices[1])**2)
    edges = _find_edges(vertices, true_slensq)
    return Wireframe(vertices, edges)

def create_octahedron(slen: float=2.0):
    """
    Create a octahedron Wireframe class
        slen: side length approximation
    Return Wireframe of octahedron
    """
    s = slen / np.sqrt(2.0)
    vertices = np.array([
        (s, 0, 0, 1),
        (-s, 0, 0, 1),
        (0, s, 0, 1),
        (0, -s, 0, 1),
        (0, 0, s, 1),
        (0, 0, -s, 1)
    ])
    true_slensq = np.sum((vertices[0] - vertices[2])**2)
    edges = _find_edges(vertices, true_slensq)
    return Wireframe(vertices, edges)

def create_dodecahedron(slen: float=2.0):
    """
    Create a dodecahedron Wireframe class
        slen: side length approximation
    Return Wireframe of dodecahedron
    """
    s = slen / 2.0
    phi = (1.0 + np.sqrt(5.0)) / 2.0
    p = s * phi
    q = s / phi
    vertices = np.array([
        (s, s, s, 1), (-s, s, s, 1), (s, -s, s, 1), (s, s, -s, 1),
        (-s, -s, s, 1), (-s, s, -s, 1), (s, -s, -s, 1), (-s, -s, -s, 1),
        (0, p, q, 1), (0, p, -q, 1), (0, -p, q, 1), (0, -p, -q, 1),
        (q, 0, p, 1), (q, 0, -p, 1), (-q, 0, p, 1), (-q, 0, -p, 1),
        (p, q, 0, 1), (p, -q, 0, 1), (-p, q, 0, 1), (-p, -q, 0, 1)
    ])
    true_slensq = np.sum((vertices[0] - vertices[8])**2)
    edges = _find_edges(vertices, true_slensq)
    return Wireframe(vertices, edges)

def create_icosahedron(slen: float=2.0):
    """
    Create an icosahedron Wireframe class
        slen: side length approximation
    Return Wireframe of icosahedron
    """
    s = slen / 2.0
    phi = (1.0 + np.sqrt(5.0)) / 2.0
    p = s * phi
    vertices = np.array([
        (0, s, p, 1), (0, s, -p, 1), (0, -s, p, 1), (0, -s, -p, 1),
        (p, 0, s, 1), (p, 0, -s, 1), (-p, 0, s, 1), (-p, 0, -s, 1),
        (s, p, 0, 1), (s, -p, 0, 1), (-s, p, 0, 1), (-s, -p, 0, 1)
    ])
    true_slensq = np.sum((vertices[0] - vertices[8])**2)
    edges = _find_edges(vertices, true_slensq)
    return Wireframe(vertices, edges)

def axis_3d(axislen: float):
    """
    Generate axis bound vertex coordinates
        axislen: length of axis
    Return np.array of homogeneous coordinates
    """
    axes = np.array([(axislen, 0, 0, 1), (-axislen, 0, 0, 1),
                    (0, axislen, 0, 1), (0, -axislen, 0, 1),
                    (0, 0, axislen, 1), (0, 0, -axislen, 1)])
    return axes

def defaults():
    """
    Return viewer default parameters
    """
    return (np.array([0.0, 0.0, 0.0]), np.pi/4, np.pi/4, 3)

def iso_presets(preset: int):
    """
    Get view alt-az rotations for isometric views
        preset: octant of isometric view
    Returns tuple with alt-az rotations
    """
    iso_alt = np.arctan(1 / np.sqrt(2)) 
    isos = [(iso_alt, np.pi / 4),
            (iso_alt, 3 * np.pi / 4),
            (iso_alt, 5 * np.pi / 4),
            (iso_alt, 7 * np.pi / 4),
            (-iso_alt, np.pi / 4),
            (-iso_alt, 3 * np.pi / 4),
            (-iso_alt, 5 * np.pi / 4),
            (-iso_alt, 7 * np.pi / 4)]
    return isos[preset]