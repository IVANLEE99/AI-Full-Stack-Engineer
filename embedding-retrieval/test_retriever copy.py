import numpy as np
from similarity import cosine_similarity
from retriever import retrieve
from sentence_transformers import SentenceTransformer
from documents import documents
from embedding import vectors

# vector = np.array([3.0, 4.0])

# normalized = vector / np.linalg.norm(vector)

# print(normalized)
# print(np.linalg.norm(normalized))

# a = np.array([1, 0])
# b = np.array([1, 0])
# c = np.array([0, 1])

# print(cosine_similarity(a, b))
# print(cosine_similarity(a, c))



# 加载模型
model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    device="cpu"
)
results = retrieve(
    query="Python 有哪些 Web 开发框架？",
    model=model,
    documents=documents,
    vectors=vectors,
    top_k=3,
)

for result in results:
    print(result)