import os
import tempfile
import unittest
import unittest.mock
from pathlib import Path

import markdown
from pymdownx.superfences import SuperFencesException

import zensical_likec4
from zensical_likec4.__main__ import main

FENCE = {"name": "likec4-view", "class": "likec4-view", "format": zensical_likec4.fence_format}
MODEL = """
views {
  view index {
  }
  deployment view clusters {
  }
}
"""


def render(text):
    return markdown.markdown(text, extensions=["pymdownx.superfences"], extension_configs={"pymdownx.superfences": {"custom_fences": [FENCE]}})


class FenceTest(unittest.TestCase):
    def setUp(self):
        self.cwd = os.getcwd()
        self.tmp = tempfile.TemporaryDirectory()
        os.chdir(self.tmp.name)
        Path("c4").mkdir()
        Path("c4/views.c4").write_text(MODEL)
        zensical_likec4.model_views.cache_clear()

    def tearDown(self):
        os.chdir(self.cwd)
        self.tmp.cleanup()

    def test_renders_web_component_for_declared_views(self):
        for view_id in ("index", "clusters"):
            with self.subTest(view_id=view_id):
                html = render(f"```likec4-view\n{view_id}\n```")
                route = f"c4/#/view/{view_id}/"
                self.assertTrue(html.startswith(f'<div class="likec4-view"><likec4-view view-id="{view_id}"></likec4-view>'))
                self.assertEqual(html.count(f'data-likec4-route="{route}"'), 2)
                self.assertIn(f'data-clipboard-text="/{route}"', html)
                self.assertIn(f'href="/{route}"', html)

    def test_model_dir_and_app_path_come_from_the_environment(self):
        Path("architecture").mkdir()
        Path("architecture/views.c4").write_text("views {\n  dynamic view login {\n  }\n}\n")
        with unittest.mock.patch.dict(os.environ, {"LIKEC4_MODEL_DIR": "architecture", "LIKEC4_APP_PATH": "diagrams/"}):
            html = render("```likec4-view\nlogin\n```")
        self.assertIn('data-likec4-route="diagrams/#/view/login/"', html)

    def test_rejects_malformed_and_unknown_view_ids(self):
        for body in ("", "two views", '"><script>', "indx"):
            with self.subTest(body=body), self.assertRaises(SuperFencesException):
                render(f"```likec4-view\n{body}\n```")


class AssetsCommandTest(unittest.TestCase):
    def test_copies_script_and_stylesheet(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "assets" / "likec4"
            with unittest.mock.patch("sys.argv", ["zensical-likec4", "assets", str(target)]), unittest.mock.patch("builtins.print"):
                main()
            self.assertEqual(sorted(path.name for path in target.iterdir()), ["likec4-links.js", "likec4.css"])
            self.assertIn("data-likec4-route", (target / "likec4-links.js").read_text())


if __name__ == "__main__":
    unittest.main()
