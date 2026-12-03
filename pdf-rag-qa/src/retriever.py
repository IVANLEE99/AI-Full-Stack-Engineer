import numpy as np


def retrieve(
    model,
    query: str,
    chunks: list[dict],
    chunk_vectors: np.ndarray,
    top_k: int = 5,
) -> list[dict]:
    if not query.strip():
        return []

    if top_k <= 0:
        return []

    if len(chunks) != chunk_vectors.shape[0]:
        raise ValueError("Chunk 数量与向量数量不一致")

    query_vector = model.encode(
        query,
        convert_to_numpy=True,
    )

    # scores = model.similarity(
    #     query_vector,
    #     chunk_vectors,
    # )[0]

    # ranked_indices = np.argsort(scores)[::-1][:top_k]
    
    query_vector = model.encode(
        query,
        convert_to_numpy=True,
    )

    print("query_vector shape:", query_vector.shape)
    print("chunk_vectors shape:", chunk_vectors.shape)

    similarity_result = model.similarity(
        query_vector,
        chunk_vectors,
    )

    print("similarity_result:", similarity_result)
    print("similarity_result type:", type(similarity_result))
    print("similarity_result shape:", similarity_result.shape)

    scores = similarity_result[0]

    print("scores:", scores)
    print("scores type:", type(scores))
    print("scores shape:", scores.shape)
    print("top_k:", top_k)

    # ranked_indices = np.argsort(scores)[::-1][:top_k]
    ranked_indices = scores.argsort(descending=True)[:top_k]

    results = []

    for index in ranked_indices:
        chunk = chunks[int(index)]

        results.append({
            **chunk,
            "score": float(scores[index]),
        })

    return results
