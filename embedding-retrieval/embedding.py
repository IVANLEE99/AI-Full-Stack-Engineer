from sentence_transformers import SentenceTransformer
from documents import documents
import numpy as np

# 加载模型
model = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
    device="cpu"
)
print("模型加载成功")
# text = "FastAPI 是一个 Python Web 框架"


# vector = model.encode(text)

# print("向量生成成功")
# print("向量维度：", vector.shape)
# print("向量内容：", vector)

vectors = model.encode(documents,
                       normalize_embeddings=True)

# 保存向量矩阵
np.save("vectors.npy", vectors)

print("向量矩阵形状：", vectors.shape)

# 单个查询
query = "Python 有哪些 Web 开发框架？"

# 编码查询
query_vector = model.encode(
    query,
    normalize_embeddings=True
)

scores = vectors @ query_vector

indices = np.argsort(scores)[::-1]

top_k = 3

indices = np.argsort(scores)[::-1][:top_k]

for index in indices:
    print(documents[index])
    print(scores[index])
    
    
# queries = [
#     "Python 有哪些 Web 开发框架？",
#     "如何开发后端 API？",
#     "什么是内存数据库？",
#     "如何开发前端页面？",
#     "今天广州天气怎么样？",
# ]