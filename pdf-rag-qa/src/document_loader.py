from pathlib import Path

from src.pdf_loader import extract_pdf_text
from src.table_extractor import extract_pdf_tables
from src.table_serializer import table_to_text



def load_pdf_records(pdf_path: str | Path) -> list[dict]:
    records = []

    # 1. 提取正文
    text_records = extract_pdf_text(pdf_path)
    records.extend(text_records)

    # 2. 提取表格
    table_records = extract_pdf_tables(pdf_path)

    for table in table_records:
        text = table_to_text(table["rows"])

        if not text:
            continue

        records.append({
            "source": table["source"],
            "page": table["page"],
            "content_type": "table",
            "text": text,
        })

    # 3. 按页码排序
    records.sort(key=lambda item: item["page"])

    return records


def load_pdf_directory(directory: str | Path) -> list[dict]:
    directory = Path(directory)
    all_records = []

    for pdf_path in sorted(directory.glob("*.pdf")):
        all_records.extend(load_pdf_records(pdf_path))

    return all_records
def extract_directory(directory: str | Path) -> list[dict]:
    directory = Path(directory)

    all_records = []

    for pdf_path in sorted(directory.glob("*.pdf")):
        records = extract_pdf_text(pdf_path)
        all_records.extend(records)

    return all_records


if __name__ == "__main__":
    records = extract_directory("data/pdfs")

    print("提取记录数量：", len(records))
    print("涉及文件：", sorted({item["source"] for item in records}))