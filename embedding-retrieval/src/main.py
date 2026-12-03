from src.embedder import load_model
from src.indexer import (
    load_documents,
    build_embeddings,
    save_index,
    load_index,
    EMBEDDINGS_PATH,
    METADATA_PATH,
)
from src.retriever import retrieve
import numpy as np


def main():
    model = load_model()
    documents = load_documents()
    # doc_vectors = build_embeddings(model, documents)
    if EMBEDDINGS_PATH.exists() and METADATA_PATH.exists():
        documents, doc_vectors = load_index()
    else:
        documents = load_documents()
        doc_vectors = build_embeddings(model, documents)
        save_index(documents, doc_vectors)
    # save_index(documents, doc_vectors)
    # loaded_documents, loaded_vectors = load_index()
    # print("原始矩阵：", doc_vectors.shape)
    # print("加载矩阵：", loaded_vectors.shape)
    # print("是否一致：", np.allclose(doc_vectors, loaded_vectors))

    query = input("请输入你的问题：").strip()

    if not query:
        print("问题不能为空")
        return

    top_k = int(input("请输入返回结果数量："))

    results = retrieve(
        model=model,
        query=query,
        documents=documents,
        doc_vectors=doc_vectors,
        top_k=top_k,
    )

    print("\n检索结果：")

    for rank, item in enumerate(results, start=1):
        print(f"\n第 {rank} 名")
        print("ID：", item["id"])
        print("相似度：", round(item["score"], 4))
        print("内容：", item["text"])


if __name__ == "__main__":
    main()
