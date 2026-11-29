"""
Visual constants shared by app.py, the pages and assets/theme.css.
Colours are mirrored as CSS variables at the top of assets/theme.css - change them in both places.
All fonts are system fonts, so nothing has to be downloaded.
"""
import plotly.io as pio

SYSTEM_FONT = ('system-ui, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", "Noto Sans", '
               'Arial, sans-serif')
SERIF_FONT = 'Charter, "Iowan Old Style", "Palatino Linotype", Georgia, "Times New Roman", serif'

ACCENT = "#1c7ed6"      # same as --accent in theme.css (also Mantine's "blue")

# passed to dmc.MantineProvider so the date picker matches the rest of the page
MANTINE_THEME = {
    "fontFamily": SYSTEM_FONT,
    "primaryColor": "blue",
}


def apply_figure_font(template_name):
    """Use the system font in all Plotly figures that use this template
    (the dash-bootstrap-templates themes ask for the theme's web font)."""
    pio.templates[template_name].layout.font.family = SYSTEM_FONT
