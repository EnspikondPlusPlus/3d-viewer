"""
Defines the MouseController class which connects mouse and cursor controls
to matplotlib figure, and provides interactive viewer controls and hotkeys.
"""
from viewer3d.projector import Projector
from viewer3d.objectlib import defaults, iso_presets
from matplotlib.figure import Figure
from matplotlib.backend_bases import Event

class MouseController:
    def __init__(self, projector: Projector, fig: Figure):
        """
        Defines a MouseController object
            projector: associated Projector object
            fig: associated matplotlib figure
        """
        self.projector = projector
        self.fig = fig
        self.canvas = fig.canvas

        self.dragging_left = False
        self.dragging_mid = False
        self.last_x = 0
        self.last_y = 0

        self.orbit_sense = 0.01
        self.pan_sense = 0.01
        self.zoom_sense = 0.2

    def connect(self):
        """
        Connects MouseController functions to matplotlib figure canvas
        """
        self.canvas.mpl_connect('button_press_event', self.on_mouse_press)
        self.canvas.mpl_connect('button_release_event', self.on_release)
        self.canvas.mpl_connect('key_press_event', self.on_key_press)
        self.canvas.mpl_connect('motion_notify_event', self.on_motion)
        self.canvas.mpl_connect('scroll_event', self.on_scroll)

    def on_key_press(self, event: Event):
        """
        Handles key press events
        """
        # Toggle between perspective and orthographic projection mode
        if event.key == 'o':
            self.projector.toggle_proj()
        # Reset to default view
        elif event.key == 'r':
            default = defaults()
            self.projector.focalp = default[0]
            self.projector.alt = default[1]
            self.projector.az = default[2]
            self.projector.radius = default[3]
        # Snap to octant isometric view
        elif event.key.isdigit():
            self.projector.perspective = False
            number = int(event.key)
            if (1 <= number and number <= 8):
                print(f"Projection switched to: Isometric View {number}")
                iso_preset = iso_presets(number - 1)
                self.projector.alt = iso_preset[0]
                self.projector.az = iso_preset[1]
        self.canvas.draw_idle()

    def on_mouse_press(self, event: Event):
        """
        Handles mouse button press events
        """
        # State machine to activate control states
        if event.button == 1:
            self.dragging_left = True
        elif event.button == 2:
            self.dragging_mid = True

        self.last_x = event.x
        self.last_y = event.y

    def on_release(self, event: Event):
        """
        Handles mouse button release events
        """
        # State machine to deactivate control states
        if event.button == 1:
            self.dragging_left = False
        elif event.button == 2:
            self.dragging_mid = False

    def on_motion(self, event: Event):
        """
        Handles cursor movement events
        """
        # If mouse buttons not pressed, disregard cursor movement
        if not self.dragging_left and not self.dragging_mid:
            return
        
        # Calculate cursor motion from last cursor position
        dx = event.x - self.last_x
        dy = event.y - self.last_y
        
        # Execute camera orbit or pan as controlled
        if self.dragging_left:
            self.projector.cam_orbit(dx, dy, self.orbit_sense)
        elif self.dragging_mid:
            self.projector.cam_pan(dx, dy, self.pan_sense)

        self.last_x = event.x
        self.last_y = event.y
        self.canvas.draw_idle()

    def on_scroll(self, event: Event):
        """
        Handles mouse scrollwheel events
        """
        # If scrollwheel moved, change camera zoom
        self.projector.cam_zoom(-event.step * self.zoom_sense, True)
        self.canvas.draw_idle()