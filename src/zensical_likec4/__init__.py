"""Render ```likec4-view fences as LikeC4 web components in Zensical.

Zensical runs no MkDocs plugins, so this replaces the fence part of mkdocs-likec4 with a pymdownx.superfences custom
fence. The fence body is a view ID; IDs the LikeC4 model does not declare fail the build. Each diagram gets buttons
that copy or open its view in the full-screen LikeC4 app, resolved at click time by likec4-links.js.

LIKEC4_MODEL_DIR (default c4) is the model directory, relative to where Zensical runs. LIKEC4_APP_PATH (default c4/)
is the full-screen app's path relative to the site root.
"""

import os
import re
from functools import lru_cache
from html import escape
from pathlib import Path

from pymdownx.superfences import SuperFencesException

# Lucide icons "link" and "maximize-2".
LINK_ICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/>'
    '<path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>'
)
OPEN_ICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6"/><path d="M9 21H3v-6"/><path d="M21 3l-7 7"/>'
    '<path d="M3 21l7-7"/></svg>'
)
VIEW_ID = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")
VIEW_DECLARATION = re.compile(r"^\s*(?:(?:deployment|dynamic)\s+)?view\s+([A-Za-z_][A-Za-z0-9_-]*)", re.MULTILINE)


@lru_cache(maxsize=1)
def model_views(model_dir: Path) -> frozenset[str]:
    return frozenset(name for path in model_dir.rglob("*.c4") for name in VIEW_DECLARATION.findall(path.read_text()))


def fence_format(source, language, css_class, options, md, **kwargs):
    """Return the web component for the view named in the fence body."""
    model_dir = Path(os.environ.get("LIKEC4_MODEL_DIR", "c4"))
    app_path = os.environ.get("LIKEC4_APP_PATH", "c4/")
    view_id = source.strip()
    # Superfences swallows other exceptions and would render the fence as plain code.
    if not VIEW_ID.fullmatch(view_id):
        raise SuperFencesException(f"likec4-view fence needs exactly one view ID, got {source!r}")
    views = model_views(model_dir.resolve())
    if view_id not in views:
        raise SuperFencesException(f"likec4-view {view_id!r} is not a view in {model_dir}/: {', '.join(sorted(views))}")
    route = escape(f"{app_path}#/view/{view_id}/")
    # likec4-links.js resolves data-likec4-route against the site root of the open page at click time, so links work
    # on localhost, in previews and on the published site. data-clipboard-text hands copying to the theme, including
    # its "Copied" message. A block element keeps Python-Markdown from wrapping the custom element in <p>.
    return (
        f'<div class="likec4-view"><likec4-view view-id="{escape(view_id)}"></likec4-view>'
        '<div class="likec4-view__actions">'
        f'<button class="likec4-view__action" type="button" data-likec4-route="{route}" data-clipboard-text="/{route}" '
        f'title="Copy link to this diagram">{LINK_ICON}</button>'
        f'<a class="likec4-view__action" data-likec4-route="{route}" href="/{route}" title="Open full screen">{OPEN_ICON}</a>'
        "</div></div>"
    )
