import pytest

from src.chunker import split_text


def test_split_text_returns_chunks():
    text = "A" * 250

    chunks = split_text(
        text,
        chunk_size=100,
        overlap=20,
    )

    assert len(chunks) > 1
    assert all(len(chunk) <= 100 for chunk in chunks)


def test_split_text_keeps_overlap():
    text = "A" * 250

    chunks = split_text(
        text,
        chunk_size=100,
        overlap=20,
    )

    assert chunks[0][-20:] == chunks[1][:20]


def test_invalid_overlap_raises_error():
    with pytest.raises(ValueError):
        split_text(
            "hello",
            chunk_size=100,
            overlap=100,
        )