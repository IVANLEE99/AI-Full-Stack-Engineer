from pathlib import Path

from src.document_loader import load_pdf_directory
from src.cleaner import clean_text
from src.chunker import build_chunks
from src.indexer import build_index, save_index


PDF_DIR = Path("data/pdfs")


def build_knowledge_base():
    # 1. 读取 PDF，提取正文和表格
    records = load_pdf_directory(PDF_DIR)

    print("原始记录数量：", len(records))

    # 2. 清洗文本
    cleaned_records = []

    for record in records:
        text = clean_text(record["text"])

        if not text:
            continue

        cleaned_records.append({
            **record,
            "text": text,
        })

    print("清洗后记录数量：", len(cleaned_records))

    # 3. Chunk 切分
    chunks = build_chunks(cleaned_records)

    print("Chunk 数量：", len(chunks))

    if not chunks:
        raise ValueError("没有生成任何 Chunk，请检查 PDF 提取结果")

    # 4. 生成 Embedding
    vectors = build_index(chunks)

    print("向量矩阵：", vectors.shape)

    # 5. 保存索引
    save_index(chunks, vectors)

    print("知识库构建完成")


if __name__ == "__main__":
    build_knowledge_base()