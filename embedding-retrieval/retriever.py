import numpy as np


def retrieve(query, model, documents, vectors, top_k=3):
    # 1. 将 Query 转换为向量
    query_vector = model.encode(
        query,
        normalize_embeddings=True
    )

    # 2. 计算 Query 与所有文档的相似度
    scores = vectors @ query_vector

    # 3. 获取 Top-K 索引
    indices = np.argsort(scores)[::-1][:top_k]

    # 4. 返回召回结果
    results = []

    for index in indices:
        results.append({
            "text": documents[index],
            "score": float(scores[index]),
        })

    return results