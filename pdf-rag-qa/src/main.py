from src.embedder import load_model
from src.indexer import load_index
from src.retriever import retrieve
from src.llm import generate_answer


TOP_K = 5
SCORE_THRESHOLD = 0.35


def ask(question: str):
    question = question.strip()

    if not question:
        print("问题不能为空")
        return

    model = load_model()

    chunks, vectors, metadata = load_index()

    results = retrieve(
        model=model,
        query=question,
        chunks=chunks,
        chunk_vectors=vectors,
        top_k=TOP_K,
    )

    # 示例阈值，需要根据实际数据评估
    contexts = [
        item
        for item in results
        if item["score"] >= SCORE_THRESHOLD
    ]

    print("\n========== 检索结果 ==========")

    for item in contexts:
        print(
            f'{item["source"]} | '
            f'第 {item["page"]} 页 | '
            f'{item["content_type"]} | '
            f'{item["score"]:.4f}'
        )
        print(item["text"])

    if not contexts:
        print("\n当前文档中没有足够的信息回答这个问题。")
        return

    answer = generate_answer(
        question,
        contexts,
    )

    print("\n========== 答案 ==========")
    print(answer)

    print("\n========== 来源 ==========")

    seen = set()

    for item in contexts:
        key = (
            item["source"],
            item["page"],
            item["content_type"],
        )

        if key in seen:
            continue

        seen.add(key)

        print(
            f'- {item["source"]}，'
            f'第 {item["page"]} 页，'
            f'{item["content_type"]}'
        )


def main():
    print("PDF RAG 文档问答系统")
    print("输入 exit 退出")

    while True:
        question = input("\n请输入问题：").strip()

        if question.lower() in {"exit", "quit"}:
            print("再见")
            break

        try:
            ask(question)
        except Exception as error:
            print("处理失败：", error)


if __name__ == "__main__":
    main()