# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import sys
import datetime
from pathlib import Path

SRC_DIR = Path(__file__).parent.parent / 'src'
SRC_DIR = SRC_DIR.resolve()
sys.path.insert(0, str(SRC_DIR))

import textual_effects

project = 'Textual Effects'
author = 'Christopher Trudeau'

year = datetime.datetime.now().year
if year > 2025:
    copyright = f'2025-{year}, Christopher Trudeau'
else:
    copyright = '2025, Christopher Trudeau'

version = textual_effects.__version__
release = version

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.autodoc',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'sphinx_rtd_theme'
html_static_path = ['_static']
html_sidebars = {
    '**': [
        'globaltoc.html', 'relations.html', 'sourcelink.html', 'searchbox.html'
    ]
}
