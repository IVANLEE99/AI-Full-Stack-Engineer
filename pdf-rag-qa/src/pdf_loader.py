from pathlib import Path

import fitz


def extract_pdf_text(pdf_path: str | Path) -> list[dict]:
    """
    提取 PDF 每一页的正文。

    返回示例：
    [
        {
            "source": "sample.pdf",
            "page": 1,
            "content_type": "text",
            "text": "第一页正文..."
        }
    ]
    """
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF 不存在：{pdf_path}")

    records = []

    with fitz.open(pdf_path) as doc:
        for page_index, page in enumerate(doc):
            text = page.get_text("text")

            if not text.strip():
                continue

            records.append({
                "source": pdf_path.name,
                "page": page_index + 1,
                "content_type": "text",
                "text": text,
            })

    return records


if __name__ == "__main__":
    records = extract_pdf_text("data/pdfs/sample.pdf")

    print("提取页面数量：", len(records))

    for record in records:
        print(
            record["source"],
            record["page"],
            len(record["text"]),
        )