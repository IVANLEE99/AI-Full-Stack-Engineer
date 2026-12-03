from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


# 加载模型
def load_model():
    # 在当前 Mac 环境先使用 CPU，避开此前遇到的 MPS 后端崩溃
    model = SentenceTransformer(MODEL_NAME, device="cpu")
    return model
# 将文本转换为向量
def encode_text(model, text: str):
    vector = model.encode(text)
    return vector


if __name__ == "__main__":
    model = load_model()

    # text = "FastAPI 是一个 Python Web 框架"
    # vector = encode_text(model, text)

    # print("向量生成成功")
    # print("向量类型：", type(vector))
    # print("向量形状：", vector.shape)
    # print("向量维度：", len(vector))
    # print("向量内容：", vector)
    
    texts = [
        "我正在学习 Python 后端开发",
        "FastAPI 可以用来开发 API 服务",
        "今天广州的天气怎么样",
    ]

    for text in texts:
        vector = encode_text(model, text)
        print(text, vector.shape)
        