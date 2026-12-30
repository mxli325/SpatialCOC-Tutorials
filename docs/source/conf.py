# Project information
project = 'SpatialCOC'
author = 'Mingxuan Li'
copyright = '2026, Mingxuan Li'

version = '2.0'
release = '2.0.0'

# General configuration
extensions = ['nbsphinx']

nbsphinx_execute = 'never'
nbsphinx_sections_depth = 1

# HTML output
html_theme = 'sphinx_rtd_theme'
html_title = 'SpatialCOC 2.0'

html_theme_options = {
    'navigation_depth': 1,
    'collapse_navigation': True,
    'sticky_navigation': True,
    'titles_only': True,
}
