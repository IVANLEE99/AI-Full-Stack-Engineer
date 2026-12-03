import numpy as np


def cosine_similarity(a, b):
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


a = np.array([1.0, 0.0, 0.0])
b = np.array([0.9, 0.1, 0.0])
c = np.array([0.0, 1.0, 0.0])

print("a 和 b：", cosine_similarity(a, b))
print("a 和 c：", cosine_similarity(a, c))
