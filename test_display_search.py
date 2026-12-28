import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class CatalogueSearch(unittest.TestCase):
    def test_copying_a_joined_name_from_the_table(self):
        app = AppTest.from_file(str(Path(__file__).with_name("catalogue.py"))).run(timeout=30)
        self.assertFalse(app.exception)
        names = app.dataframe[-1].value["Display name"]
        displayed = next(name for name in names if " · " in name)
        for query in (displayed, displayed.replace(" · ", "")):
            app.text_input[0].set_value(query).run(timeout=30)
            self.assertFalse(app.exception)
            self.assertIn(displayed, app.dataframe[-1].value["Display name"].values)
