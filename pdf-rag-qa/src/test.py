# =============================================================================
# PDF 文档处理测试
# =============================================================================
#
from document_loader import load_pdf_directory
from chunker import build_chunks

from src.embedder import load_model, encode_texts
from src.retriever import retrieve
from src.indexer import build_index, save_index, load_index

model = load_model()


# 加载PDF文档
records = load_pdf_directory("data/pdfs")

# 构建chunks
chunks = build_chunks(records)

# 建立索引
vectors = build_index(chunks)
save_index(chunks, vectors)

loaded_chunks, loaded_vectors, metadata = load_index()

print("Chunk 数量：", len(loaded_chunks))
print("向量形状：", loaded_vectors.shape)
print("索引元数据：", metadata)


# query = "sku 的定义是什么？"
query = "云仓智能库存管理系统"
results = retrieve(
    model=model,
    query=query,
    chunks=chunks,
    chunk_vectors=vectors,
    top_k=5,
)
for index, item in enumerate(results, start=1):
    print(f"\n第 {index} 名")
    print("相似度：", round(item["score"], 4))
    print("文件：", item["source"])
    print("页码：", item["page"])
    print("类型：", item["content_type"])
    print("内容：", item["text"])