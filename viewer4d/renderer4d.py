"""
Render a Wireframe4D object using a Projector class in matplotlib
and integrate interactive controls in the figure produced.
"""
import numpy as np
from viewer3d.projector import Projector
from viewer4d.objectlib4d import create_tesseract
from viewer3d.mousecontroller import MouseController
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.collections import LineCollection

for key in plt.rcParams:
    if key.startswith('keymap.'):
        plt.rcParams[key] = []

if __name__ == "__main__":
    # Create a tesseract Wireframe4D object and a Projector with the Wireframe
    tesseract = create_tesseract()
    projector = Projector(tesseract.proj_to_3D())

    # Set up matplotlib figure, scatterplot, and line collection
    fig, ax = plt.subplots()
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.set_aspect("equal")
    lc = LineCollection([], linewidths=1)
    ax.add_collection(lc)
    scat = ax.scatter([], [], s=6)

    # Connect a MouseController to the figure
    controller = MouseController(projector, fig)
    controller.connect()

    def update(frame):
        # Rotate the object each frame
        tesseract.rotate('zw', np.radians(0.2), True)
        # Get the object projection each frame
        projector.wf = tesseract.proj_to_3D()
        x_coord, y_coord, edge_lines, edge_colors, node_colors = projector.projection()

        scat.set_offsets(np.column_stack([x_coord, y_coord]))
        scat.set_color(node_colors)

        lc.set_segments(edge_lines)
        lc.set_colors(edge_colors)
        return lc, scat

    ani = FuncAnimation(fig, update, interval=30, cache_frame_data=False)  # ~33 FPS
    plt.show()