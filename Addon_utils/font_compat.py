"""Font size compatibility for Blender 3.x and 4.x."""

import blf
import bpy


def set_font_size(font_id, size, dpi=72):
    """Set a font size while preserving the 3.x DPI scaling on Blender 4.x."""
    if bpy.app.version >= (4, 0, 0):
        blf.size(font_id, size * dpi / 72)
    else:
        blf.size(font_id, size, dpi)
