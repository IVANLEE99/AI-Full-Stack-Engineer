import numpy as np

from src.retriever import retrieve


class FakeModel:
    def encode(self, text, convert_to_numpy=True):
        return np.array([1.0, 0.0])

    def similarity(self, query_vector, doc_vectors):
        return np.array([[0.9, 0.2]])


def test_retrieve_returns_top_k():
    chunks = [
        {
            "chunk_id": "1",
            "source": "a.pdf",
            "page": 1,
            "content_type": "text",
            "text": "相关内容",
        },
        {
            "chunk_id": "2",
            "source": "b.pdf",
            "page": 2,
            "content_type": "table",
            "text": "无关内容",
        },
    ]

    vectors = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
    ])

    results = retrieve(
        model=FakeModel(),
        query="测试问题",
        chunks=chunks,
        chunk_vectors=vectors,
        top_k=1,
    )

    assert len(results) == 1
    assert results[0]["chunk_id"] == "1"
    assert results[0]["score"] == 0.9
    assert results[0]["page"] == 1