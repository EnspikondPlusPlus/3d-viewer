# Wireframe Viewer (3D & 4D)

A Python application for visualizing and transforming 3D and 4D wireframe objects using homogeneous coordinates.

## Features
* **3D & 4D Projection:** Visualize wireframes in perspective, orthographic, or isometric views.
* **Interactive Controls:** Turntable camera, node/edge depth shading, and dimensional axes.
* **Transformation Engine:** Uses composite matrices for object manipulation and camera views.

## Usage

### To Run
```bash
# Run the 3D Viewer
python -m viewer3d.renderer

# Run the 4D Viewer
python -m viewer4d.renderer4d
```

### To Configure
* Mouse Sensitivity: Edit `viewer3d/mousecontroller.py`
* Rendering, Animations, & Posing: Edit `renderer*.py` files