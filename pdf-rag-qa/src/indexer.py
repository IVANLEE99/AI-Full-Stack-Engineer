import json
from pathlib import Path

import numpy as np

from src.embedder import load_model, encode_texts

ROOT = Path(__file__).resolve().parents[1]

ARTIFACT_DIR = ROOT / "artifacts"
CHUNKS_PATH = ARTIFACT_DIR / "chunks.json"
EMBEDDINGS_PATH = ARTIFACT_DIR / "embeddings.npy"
INDEX_META_PATH = ARTIFACT_DIR / "index_meta.json"


def build_index(chunks: list[dict]):
    if not chunks:
        raise ValueError("没有可建立索引的 Chunk")

    model = load_model()

    texts = [item["text"] for item in chunks]
    vectors = encode_texts(model, texts)

    return vectors


def save_index(chunks: list[dict], vectors):
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

    np.save(EMBEDDINGS_PATH, vectors)

    with CHUNKS_PATH.open("w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    metadata = {
        "model_name": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        "vector_dimension": int(vectors.shape[1]),
        "chunk_count": len(chunks),
    }

    with INDEX_META_PATH.open("w", encoding="utf-8") as file:
        json.dump(metadata, file, ensure_ascii=False, indent=2)

    print("索引保存成功")


def load_index():
    with CHUNKS_PATH.open("r", encoding="utf-8") as file:
        chunks = json.load(file)

    vectors = np.load(EMBEDDINGS_PATH)

    with INDEX_META_PATH.open("r", encoding="utf-8") as file:
        metadata = json.load(file)

    if len(chunks) != vectors.shape[0]:
        raise ValueError("Chunk 数量与向量数量不一致")

    if metadata["vector_dimension"] != vectors.shape[1]:
        raise ValueError("向量维度与索引元数据不一致")

    return chunks, vectors, metadata


if __name__ == "__main__":
    # 临时使用两条数据验证保存逻辑
    demo_chunks = [
        {
            "chunk_id": "demo-1",
            "source": "sample.pdf",
            "page": 1,
            "content_type": "text",
            "chunk_index": 0,
            "text": "Python 是一种编程语言。",
        },
        {
            "chunk_id": "demo-2",
            "source": "sample.pdf",
            "page": 2,
            "content_type": "text",
            "chunk_index": 0,
            "text": "FastAPI 是一个 Python Web 框架。",
        },
    ]

    vectors = build_index(demo_chunks)
    save_index(demo_chunks, vectors)

    loaded_chunks, loaded_vectors, metadata = load_index()

    print("Chunk 数量：", len(loaded_chunks))
    print("向量形状：", loaded_vectors.shape)
    print("索引元数据：", metadata)