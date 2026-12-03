from pathlib import Path

import fitz

PDF_PATH = Path("data/pdfs/sample.pdf")


def inspect_pdf():
    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF 不存在：{PDF_PATH}")

    doc = fitz.open(PDF_PATH)

    print("文件名称：", PDF_PATH.name)
    print("总页数：", len(doc))

    for page_index, page in enumerate(doc):
        text = page.get_text("text")

        print(f"\n第 {page_index + 1} 页")
        print("文字数量：", len(text))
        print("文字预览：")
        print(text[:300])


if __name__ == "__main__":
    inspect_pdf()