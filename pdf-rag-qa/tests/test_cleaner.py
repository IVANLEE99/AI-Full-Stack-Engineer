from src.cleaner import clean_text


def test_clean_text_removes_empty_lines():
    raw = " Python \n\n\n FastAPI \n"

    result = clean_text(raw)

    assert result == "Python\nFastAPI"


def test_clean_text_handles_empty_input():
    assert clean_text("") == ""