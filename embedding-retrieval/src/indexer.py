import json
from pathlib import Path
import numpy as np


from embedder import load_model

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT_PATH = ROOT / "data" / "documents.json"



ARTIFACT_DIR = ROOT / "artifacts"
EMBEDDINGS_PATH = ARTIFACT_DIR / "embeddings.npy"
METADATA_PATH = ARTIFACT_DIR / "metadata.json"


def save_index(documents, vectors):
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

    np.save(EMBEDDINGS_PATH, vectors)

    with METADATA_PATH.open("w", encoding="utf-8") as file:
        json.dump(documents, file, ensure_ascii=False, indent=2)

    print("索引保存成功")

def load_index():
    with METADATA_PATH.open("r", encoding="utf-8") as file:
        documents = json.load(file)

    vectors = np.load(EMBEDDINGS_PATH)

    return documents, vectors

def load_documents():
    with DOCUMENT_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_embeddings(model, documents):
    texts = [item["text"] for item in documents]

    # 一次性把多条文本转换成向量
    vectors = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True,
    )

    return vectors


if __name__ == "__main__":
    model = load_model()
    documents = load_documents()
    vectors = build_embeddings(model, documents)

    print("文本数量：", len(documents))
    print("向量矩阵形状：", vectors.shape)