from pathlib import Path

import pdfplumber


def extract_pdf_tables(pdf_path: str | Path) -> list[dict]:
    """
    提取 PDF 中的表格。

    返回示例：
    [
        {
            "source": "sample.pdf",
            "page": 3,
            "content_type": "table",
            "table_index": 1,
            "rows": [
                ["产品", "月费用", "用户数"],
                ["基础版", "99 元", "1"],
                ["专业版", "299 元", "10"]
            ]
        }
    ]
    """
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF 不存在：{pdf_path}")

    records = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_index, page in enumerate(pdf.pages):
            tables = page.extract_tables()

            for table_index, table in enumerate(tables):
                if not table:
                    continue

                records.append({
                    "source": pdf_path.name,
                    "page": page_index + 1,
                    "content_type": "table",
                    "table_index": table_index + 1,
                    "rows": table,
                })

    return records


if __name__ == "__main__":
    records = extract_pdf_tables("data/pdfs/sample.pdf")

    print("提取表格数量：", len(records))

    for record in records:
        print("\n来源：", record["source"])
        print("页码：", record["page"])
        print("表格序号：", record["table_index"])

        for row in record["rows"]:
            print(row)