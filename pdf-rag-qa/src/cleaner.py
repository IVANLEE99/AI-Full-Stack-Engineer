import re


def clean_text(text: str) -> str:
    """
    基础文本清洗。
    不在这里做复杂的语义改写。
    """
    if not text:
        return ""

    # 统一换行符
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # 去除每行首尾空白
    lines = [line.strip() for line in text.split("\n")]

    # 去除空行
    lines = [line for line in lines if line]

    # 合并连续空格和 Tab
    lines = [re.sub(r"[ \t]+", " ", line) for line in lines]

    return "\n".join(lines).strip()


if __name__ == "__main__":
    raw = """
    Python 是一种

       广泛使用的编程语言。


    """

    print("清洗结果：")
    print(clean_text(raw))