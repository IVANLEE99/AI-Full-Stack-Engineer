from uuid import uuid4

from cleaner import clean_text


def find_split_position(
    text: str,
    start: int,
    target_end: int,
) -> int:
    """
    在目标位置附近优先寻找自然边界。
    """
    separators = ["\n", "。", "！", "？", ".", "!", "?", "；", ";"]

    search_start = start + 1
    search_end = target_end

    for separator in separators:
        position = text.rfind(
            separator,
            search_start,
            search_end,
        )

        if position != -1:
            return position + 1

    return target_end

def split_text(
    text: str,
    chunk_size: int = 500,
    overlap: int = 80,
) -> list[str]:
    """
    按字符数切分文本。

    这是入门版本，后续可以升级为按段落、标题和句子优先切分。
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size 必须大于 0")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap 必须大于等于 0 且小于 chunk_size")

    text = text.strip()

    if not text:
        return []

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        # end = min(start + chunk_size, text_length)
        target_end = min(start + chunk_size, text_length)
        if target_end < text_length:
            end = find_split_position(text, start, target_end)
        else:
            end = target_end

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= text_length:
            break

        start = end - overlap

    return chunks


def build_chunks(records: list[dict]) -> list[dict]:
    """
    将正文/表格记录转换为带元数据的 Chunk。
    """
    chunks = []

    for record in records:
        record_text = clean_text(record["text"])
        text_chunks = split_text(record_text, chunk_size=100, overlap=20)

        for chunk_index, text in enumerate(text_chunks):
            chunks.append({
                "chunk_id": str(uuid4()),
                "source": record["source"],
                "page": record["page"],
                "content_type": record["content_type"],
                "chunk_index": chunk_index,
                "text": text,
            })

    return chunks


if __name__ == "__main__":
    demo = "Python 是一种编程语言。" * 100

    chunks = split_text(
        demo,
        chunk_size=100,
        overlap=20,
    )

    print("Chunk 数量：", len(chunks))

    for index, chunk in enumerate(chunks):
        print(f"\nChunk {index + 1}")
        print("字符数：", len(chunk))
        print("内容：", chunk[:60])