"""Sphinx configuration for GEOMETOR • altshiller-court."""

import os
import sys

sys.path.insert(0, os.path.abspath("../src"))

from photon_platform.publish.global_conf import *  # noqa: E402, F403
import geometor.altshiller_court as module  # noqa: E402

version = module.__version__

org = "geometor"
org_name = "GEOMETOR"

repo = "altshiller-court"
repo_name = "altshiller-court"

setup_globals(org, org_name, repo, repo_name)

autoapi_dirs = [os.path.abspath("../src/geometor")]
if "modules/api/geometor/altshiller_court/index.rst" not in exclude_patterns:
    exclude_patterns.append("modules/api/geometor/altshiller_court/index.rst")

site_title = "Nathan Altshiller-Court"
project = site_title
html_title = f"{site_title} • {org_name}"
author = "Nathan Altshiller-Court • Digital Edition GEOMETOR"
copyright = "1952 Nathan Altshiller-Court; 2007 Dover Publications • Digital Apparatus GEOMETOR"

# Restrict intersphinx_mapping strictly to offline local inventories present on disk
for _key in list(intersphinx_mapping.keys()):  # noqa: F405
    _entry = intersphinx_mapping[_key]  # noqa: F405
    _target = _entry[1] if isinstance(_entry, tuple) and len(_entry) >= 2 else None
    _local_file = _target[0] if isinstance(_target, tuple) and _target else _target
    if not (isinstance(_local_file, str) and os.path.isfile(_local_file)):
        intersphinx_mapping.pop(_key, None)  # noqa: F405

suppress_warnings = ["autoapi.python_import_resolution", "toc.not_included"]
