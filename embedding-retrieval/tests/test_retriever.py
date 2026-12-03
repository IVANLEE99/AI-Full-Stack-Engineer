import numpy as np

from src.retriever import retrieve


class FakeModel:
    def encode(self, text, convert_to_numpy=True):
        return np.array([1.0, 0.0])

    def similarity(self, query_vector, doc_vectors):
        return np.array([[0.9, 0.2]])


def test_retrieve_returns_top_k():
    documents = [
        {"id": "1", "text": "相关文本"},
        {"id": "2", "text": "不太相关文本"},
    ]

    vectors = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
    ])

    results = retrieve(
        FakeModel(),
        "测试问题",
        documents,
        vectors,
        top_k=1,
    )

    assert len(results) == 1
    assert results[0]["id"] == "1"
    assert results[0]["score"] == 0.9
