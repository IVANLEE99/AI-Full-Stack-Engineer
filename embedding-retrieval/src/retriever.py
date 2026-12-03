import numpy as np


def retrieve(model, query, documents, doc_vectors, top_k=3):
    # 1. 将用户问题转换为向量
    query_vector = model.encode(
        query,
        convert_to_numpy=True
    )

    # 2. 计算问题向量与所有文档向量的相似度
    scores = model.similarity(
        query_vector,
        doc_vectors
    )[0]

    # 3. 确保 scores 是 NumPy 数组
    if hasattr(scores, "detach"):
        scores = scores.detach().cpu().numpy()
    else:
        scores = np.asarray(scores)

    # 4. 按相似度从高到低排序
    ranked_indices = np.argsort(scores)[::-1]

    # 5. 取 Top-K
    results = []

    for index in ranked_indices[:top_k]:
        results.append({
            "id": documents[index]["id"],
            "text": documents[index]["text"],
            "score": float(scores[index]),
        })

    return results