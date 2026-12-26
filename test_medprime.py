import unittest
from streamlit.testing.v1 import AppTest


class MedPrimeTests(unittest.TestCase):
    def test_filter(self):
        app = AppTest.from_file("app.py").run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(len(app.dataframe[0].value), 9720)
        app.selectbox[0].select("Acne").run(timeout=20)
        self.assertEqual(len(app.dataframe[0].value), 204)
        app.text_input[0].set_value("no-match-xyz123").run(timeout=20)
        self.assertFalse(app.exception)
        self.assertTrue(app.info)

    def test_review_sample(self):
        app = AppTest.from_file("pages/1_Review_language.py").run(timeout=30)
        self.assertFalse(app.exception)
        self.assertEqual(app.dataframe[0].value["Comments"].sum(), 8)
        self.assertTrue(app.dataframe[1].value["score"].between(-1, 1).all())
        app.text_input[0].set_value("I hated the terrible service.").run()
        self.assertIn("Negative", app.metric[0].value)
        app.text_input[0].set_value("I loved the excellent service!").run()
        self.assertIn("Positive", app.metric[0].value)
