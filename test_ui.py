from streamlit.testing.v1 import AppTest


def test_demo():
    app = AppTest.from_file("app.py").run(timeout=30)
    assert not app.exception
    assert app.metric
