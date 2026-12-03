# 阶段一：Embedding + 向量召回脚本实战

> 学习目标：从零完成一个最小可运行的语义检索程序。给定一组文本和一个用户问题，程序能够把文本转换成向量，计算语义相似度，并返回最相关的
> Top-K 条目。
>
> 建议用时：1～2 天。\
> 技术栈：Python 3.14、uv、sentence-transformers、NumPy。\
> 本阶段先不使用 LangChain、FAISS、Chroma、向量数据库，先理解底层原理。

------------------------------------------------------------------------

## 0. 最终要做出什么

最终程序具备以下能力：

1.  加载一个中文可用的 Embedding 模型。
2.  将多条文本转换为向量。
3.  将用户输入的问题转换为向量。
4.  计算问题向量与文本向量之间的余弦相似度。
5.  按相似度从高到低排序。
6.  返回 Top-K 条最相关文本。
7.  将向量保存到本地文件，下次运行时可以加载，不必重复计算。
8.  能通过几个测试用例验证召回效果。

最终流程：

``` text
知识文本 documents
       │
       ▼
Embedding 模型 ───────► 文本向量矩阵 (N, 384)
                              │
用户问题 query                │
       │                      │
       ▼                      │
Embedding 模型                │
       │                      │
       ▼                      ▼
问题向量 (384,) ─────► 计算余弦相似度
                              │
                              ▼
                         相似度排序
                              │
                              ▼
                       返回 Top-K 文本
```

## 1. 建立项目

### 1.1 确认 Python 环境

在终端执行：

``` bash
python3 --version
which python3
uv --version
```

确认项目使用的 Python 版本，以及 `python3` 是否指向项目虚拟环境。

进入项目目录：

``` bash
cd ~/Documents/youngs/AI-Full-Stack-Engineer
mkdir -p embedding-retrieval
cd embedding-retrieval
```

### 1.2 创建虚拟环境

``` bash
uv init
uv python pin 3.14
uv venv
```

如果项目已经有 `.venv`，不需要重复创建。

激活环境（可选）：

``` bash
source .venv/bin/activate
```

也可以不激活，后续统一使用 `uv run` 执行命令。

### 1.3 安装依赖

``` bash
uv add sentence-transformers numpy
```

检查依赖：

``` bash
uv run python -c "import torch, sentence_transformers, numpy; print('依赖正常')"
```

建议将项目依赖交给 `uv add` 管理，不要在同一个项目里混用多个 Python
环境安装命令。

### 1.4 创建目录结构

``` text
embedding-retrieval/
├── .venv/
├── data/
│   └── documents.json
├── artifacts/
│   ├── embeddings.npy
│   └── metadata.json
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── embedder.py
│   ├── indexer.py
│   ├── retriever.py
│   └── main.py
├── tests/
│   └── test_retrieval.py
├── pyproject.toml
└── README.md
```

先不必一次创建所有文件。按照下面的步骤逐个建立，逐步验证。

------------------------------------------------------------------------

## 2. 第一步：认识 Embedding 模型

### 2.1 Embedding 是什么

Embedding（嵌入/向量化）是把文本转换成一组数字的过程。

例如：

``` text
输入：FastAPI 是一个 Python Web 框架。
输出：[-0.41, -0.20, -0.24, ..., 0.12]
```

这组数字就是向量。模型会把语义相近的文本映射到相对接近的向量空间位置。

注意：

-   向量不是文本的 Unicode 编码。
-   向量中的每个数字通常没有可直接解释的单独含义。
-   不能只看某一个维度判断文本意思。
-   语义相似度是模型计算出的相关程度，不等于事实正确率。

### 2.2 选择模型

本练习使用：

``` text
sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
```

它支持多语言文本，输出维度为 384，适合先学习基础流程。

首次加载时需要下载模型文件；下载完成后通常可以使用本地缓存。

### 2.3 编写最小模型加载程序

创建 `src/embedder.py`：

``` python
from sentence_transformers import SentenceTransformer

MODEL_NAME = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"


def load_model():
    # 在当前 Mac 环境先使用 CPU，避开此前遇到的 MPS 后端崩溃
    model = SentenceTransformer(MODEL_NAME, device="cpu")
    return model


if __name__ == "__main__":
    model = load_model()
    print("模型加载成功")
    print("模型名称：", MODEL_NAME)
    print("向量维度：", model.get_sentence_embedding_dimension())
```

运行：

``` bash
uv run python src/embedder.py
```

预期结果：

``` text
模型加载成功
模型名称：sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
向量维度：384
```

**验收点：** 模型能够正常加载，维度为 384。

------------------------------------------------------------------------

## 3. 第二步：把单条文本转换为向量

在 `src/embedder.py` 中增加一个函数：

``` python
def encode_text(model, text: str):
    vector = model.encode(text)
    return vector
```

临时测试：

``` python
if __name__ == "__main__":
    model = load_model()

    text = "FastAPI 是一个 Python Web 框架"
    vector = encode_text(model, text)

    print("向量生成成功")
    print("向量类型：", type(vector))
    print("向量形状：", vector.shape)
    print("向量维度：", len(vector))
    print("向量内容：", vector)
```

运行：

``` bash
uv run python src/embedder.py
```

预期：

``` text
向量生成成功
向量形状：(384,)
向量维度：384
```

### 3.1 理解输出

  输出             含义
  ---------------- --------------------------------
  `type(vector)`   通常是 NumPy ndarray
  `vector.shape`   `(384,)`，表示一维、384 个元素
  `len(vector)`    向量长度，即 384
  `vector[0]`      第 1 个维度的数值

### 3.2 练习

把下面三句话分别转换为向量：

``` python
texts = [
    "我正在学习 Python 后端开发",
    "FastAPI 可以用来开发 API 服务",
    "今天广州的天气怎么样",
]

for text in texts:
    vector = encode_text(model, text)
    print(text, vector.shape)
```

**验收点：** 三条文本都生成 `(384,)` 的向量。

------------------------------------------------------------------------

## 4. 第三步：多条文本批量向量化

实际检索时，知识库通常有很多文本，不能只处理一条。

### 4.1 准备知识文本

创建 `data/documents.json`：

``` json
[
  {
    "id": "doc-001",
    "text": "FastAPI 是一个用于构建 Python API 服务的 Web 框架。"
  },
  {
    "id": "doc-002",
    "text": "Vue 是一个用于构建用户界面的 JavaScript 框架。"
  },
  {
    "id": "doc-003",
    "text": "Python 常用于数据分析、机器学习和人工智能开发。"
  },
  {
    "id": "doc-004",
    "text": "向量检索通过计算向量相似度，找到语义相关的文本。"
  },
  {
    "id": "doc-005",
    "text": "Redis 是一个常用的内存数据存储系统，可以用于缓存。"
  },
  {
    "id": "doc-006",
    "text": "广州是广东省的省会城市。"
  },
  {
    "id": "doc-007",
    "text": "Embedding 模型可以把文本转换为固定维度的稠密向量。"
  }
]
```

### 4.2 读取 JSON

创建 `src/indexer.py`：

``` python
import json
from pathlib import Path

from embedder import load_model

ROOT = Path(__file__).resolve().parents[1]
DOCUMENT_PATH = ROOT / "data" / "documents.json"


def load_documents():
    with DOCUMENT_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def build_embeddings(model, documents):
    texts = [item["text"] for item in documents]

    # 一次性把多条文本转换成向量
    vectors = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True,
    )

    return vectors


if __name__ == "__main__":
    model = load_model()
    documents = load_documents()
    vectors = build_embeddings(model, documents)

    print("文本数量：", len(documents))
    print("向量矩阵形状：", vectors.shape)
```

运行：

``` bash
uv run python src/indexer.py
```

如果直接运行时遇到
`ModuleNotFoundError: No module named 'embedder'`，可以将导入改为包导入，并从项目根目录以模块方式运行：

``` python
from src.embedder import load_model
```

``` bash
uv run python -m src.indexer
```

预期：

``` text
文本数量：7
向量矩阵形状：(7, 384)
```

### 4.3 理解二维矩阵

``` text
(7, 384)
```

含义：

-   7：有 7 条文本。
-   384：每条文本对应 384 个数字。
-   每一行：一条文本的向量。

**验收点：** 能够生成 `(文本数量, 384)` 的矩阵。

------------------------------------------------------------------------

## 5. 第四步：理解余弦相似度

有了向量，还需要判断两个向量是否接近。

本阶段使用余弦相似度（Cosine Similarity）。

公式：

\[ `\operatorname{similarity}`{=tex}(A,B)=
`\frac{A\cdot B}{\|A\|\|B\|}`{=tex} \]

直观理解：比较两个向量方向的接近程度。

通常：

-   越接近 `1`：方向越接近，语义通常越相似。
-   接近 `0`：方向关系较弱。
-   小于 `0`：方向相反。

这只是相似度指标，不是模型给出的概率。具体分布取决于模型和数据。

### 5.1 使用 NumPy 手动计算

新建 `src/similarity_demo.py`：

``` python
import numpy as np


def cosine_similarity(a, b):
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot_product / (norm_a * norm_b)


a = np.array([1.0, 0.0, 0.0])
b = np.array([0.9, 0.1, 0.0])
c = np.array([0.0, 1.0, 0.0])

print("a 和 b：", cosine_similarity(a, b))
print("a 和 c：", cosine_similarity(a, c))
```

运行：

``` bash
uv run python src/similarity_demo.py
```

观察 `a` 与 `b` 的相似度高于 `a` 与 `c`。

### 5.2 用模型向量计算相似度

`sentence-transformers` 也提供了
`model.similarity()`，后续检索时可以直接使用它，避免重复手写公式。

**验收点：** 理解点积、向量长度和余弦相似度的关系。

------------------------------------------------------------------------

## 6. 第五步：实现最简单的向量召回

这是本阶段的核心。

### 6.1 召回逻辑

``` text
用户输入问题
    ↓
问题 Embedding
    ↓
得到 query_vector (384,)
    ↓
与知识库的所有向量计算相似度
    ↓
得到 N 个相似度分数
    ↓
从高到低排序
    ↓
取前 K 条
    ↓
返回文本
```

### 6.2 编写检索函数

创建 `src/retriever.py`：

``` python
import numpy as np


def retrieve(model, query, documents, doc_vectors, top_k=3):
    # 1. 将用户问题转换为向量
    query_vector = model.encode(query, convert_to_numpy=True)

    # 2. 计算问题向量与所有文档向量的相似度
    scores = model.similarity(query_vector, doc_vectors)[0]

    # 3. 按分数从高到低排序
    ranked_indices = np.argsort(scores)[::-1]

    # 4. 取 Top-K
    results = []

    for index in ranked_indices[:top_k]:
        results.append({
            "id": documents[index]["id"],
            "text": documents[index]["text"],
            "score": float(scores[index]),
        })

    return results
```

### 6.3 编写入口程序

创建 `src/main.py`：

``` python
from src.embedder import load_model
from src.indexer import load_documents, build_embeddings
from src.retriever import retrieve


def main():
    model = load_model()
    documents = load_documents()
    doc_vectors = build_embeddings(model, documents)

    query = input("请输入你的问题：")

    results = retrieve(
        model=model,
        query=query,
        documents=documents,
        doc_vectors=doc_vectors,
        top_k=3,
    )

    print("\n检索结果：")

    for rank, item in enumerate(results, start=1):
        print(f"\n第 {rank} 名")
        print("ID：", item["id"])
        print("相似度：", round(item["score"], 4))
        print("内容：", item["text"])


if __name__ == "__main__":
    main()
```

运行：

``` bash
uv run python -m src.main
```

输入：

``` text
我想学习如何开发 Python 后端 API
```

观察返回的前三条文本，是否包含 FastAPI、Python 开发相关内容。

再测试：

``` text
什么技术可以用来做缓存？
```

观察 Redis 相关文本是否排在前面。

**验收点：** 输入不同问题，返回结果的相关性会随问题变化。

------------------------------------------------------------------------

## 7. 第六步：保存向量，避免重复计算

当前程序每次启动都会重新计算所有文档向量。数据量变大后，这会浪费时间。

先用 NumPy 的 `.npy` 文件保存向量，用 JSON 保存文档元数据。

### 7.1 保存向量

在 `src/indexer.py` 增加：

``` python
ARTIFACT_DIR = ROOT / "artifacts"
EMBEDDINGS_PATH = ARTIFACT_DIR / "embeddings.npy"
METADATA_PATH = ARTIFACT_DIR / "metadata.json"


def save_index(documents, vectors):
    ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

    np.save(EMBEDDINGS_PATH, vectors)

    with METADATA_PATH.open("w", encoding="utf-8") as file:
        json.dump(documents, file, ensure_ascii=False, indent=2)

    print("索引保存成功")
```

注意：文件顶部还需要增加：

``` python
import numpy as np
```

### 7.2 加载已保存的向量

继续增加：

``` python
def load_index():
    with METADATA_PATH.open("r", encoding="utf-8") as file:
        documents = json.load(file)

    vectors = np.load(EMBEDDINGS_PATH)

    return documents, vectors
```

### 7.3 验证保存与加载

可以先单独运行：

``` python
model = load_model()
documents = load_documents()
vectors = build_embeddings(model, documents)

save_index(documents, vectors)

loaded_documents, loaded_vectors = load_index()

print("原始矩阵：", vectors.shape)
print("加载矩阵：", loaded_vectors.shape)
print("是否一致：", np.allclose(vectors, loaded_vectors))
```

预期：

``` text
索引保存成功
原始矩阵：(7, 384)
加载矩阵：(7, 384)
是否一致：True
```

### 7.4 改造主程序

主程序启动时：

-   如果索引文件存在，就直接加载。
-   如果索引文件不存在，就读取文档、生成向量并保存。

示例：

``` python
from src.indexer import (
    load_documents,
    build_embeddings,
    save_index,
    load_index,
    EMBEDDINGS_PATH,
    METADATA_PATH,
)

if EMBEDDINGS_PATH.exists() and METADATA_PATH.exists():
    documents, doc_vectors = load_index()
else:
    documents = load_documents()
    doc_vectors = build_embeddings(model, documents)
    save_index(documents, doc_vectors)
```

**验收点：** 第二次运行程序时，不再执行文档向量化。

> 进阶注意：真实项目还需要记录模型名称、模型版本、向量维度、文档版本等信息。文档内容或
> Embedding 模型发生变化时，应重新构建索引。

------------------------------------------------------------------------

## 8. 第七步：增加命令行参数和结果展示

将检索能力做得更像一个小工具。

### 8.1 支持 Top-K

让用户决定返回多少条结果，例如：

``` python
top_k = 5
results = retrieve(model, query, documents, doc_vectors, top_k=top_k)
```

练习：分别设置 `top_k=1`、`top_k=3`、`top_k=5`，观察结果数量变化。

### 8.2 显示相似度分数

输出示例：

``` text
查询：什么技术可以用来做缓存？

1. score=0.72
   Redis 是一个常用的内存数据存储系统，可以用于缓存。

2. score=0.43
   Python 常用于数据分析、机器学习和人工智能开发。
```

上面的分数仅为格式示例，不是固定预期值。不要把某个固定分数当作所有模型的合格线。

### 8.3 增加空输入检查

``` python
query = input("请输入你的问题：").strip()

if not query:
    print("问题不能为空")
    return
```

**验收点：** 空输入不会触发无意义检索，Top-K 和分数展示正常。

------------------------------------------------------------------------

## 9. 第八步：编写测试用例

至少准备以下测试：

  用户问题                          预期优先召回的知识
  --------------------------------- --------------------
  如何开发 Python API？             FastAPI
  JavaScript 用户界面框架有哪些？   Vue
  哪种技术可以做缓存？              Redis
  什么是文本向量化？                Embedding
  如何根据语义查找文本？            向量检索

### 9.1 手动测试

每条问题都运行一次，记录：

-   第一名是否符合预期？
-   Top-3 是否包含相关文本？
-   是否出现明显无关的结果？
-   更换问法后结果是否稳定？

### 9.2 编写简单自动化测试

创建 `tests/test_retrieval.py`：

``` python
import numpy as np

from src.retriever import retrieve


class FakeModel:
    def encode(self, text, convert_to_numpy=True):
        return np.array([1.0, 0.0])

    def similarity(self, query_vector, doc_vectors):
        return np.array([[0.9, 0.2]])


def test_retrieve_returns_top_k():
    documents = [
        {"id": "1", "text": "相关文本"},
        {"id": "2", "text": "不太相关文本"},
    ]

    vectors = np.array([
        [1.0, 0.0],
        [0.0, 1.0],
    ])

    results = retrieve(
        FakeModel(),
        "测试问题",
        documents,
        vectors,
        top_k=1,
    )

    assert len(results) == 1
    assert results[0]["id"] == "1"
    assert results[0]["score"] == 0.9
```

安装测试工具：

``` bash
uv add --dev pytest
```

运行：

``` bash
uv run pytest -q
```

**验收点：** 自动化测试通过，检索排序逻辑符合预期。

------------------------------------------------------------------------

## 10. 第九步：理解常见问题

### 10.1 为什么向量是 384 维？

因为当前选用的 Embedding 模型输出维度是 384。不同模型可能是
384、768、1024 或其他维度。维度不是越大就一定越好。

### 10.2 为什么语义相似不等于关键词相同？

例如：

``` text
问题：我想做一个 Python 接口服务
文本：FastAPI 是用于构建 Python API 的框架
```

两句话不一定共享很多关键词，但语义接近，Embedding
模型有机会把它们映射到相近的位置。

### 10.3 为什么不能只用向量检索解决所有搜索？

向量检索擅长语义匹配，但可能不擅长：

-   精确编号、订单号、代码符号检索。
-   必须完全匹配的专有名词。
-   对数字、日期、版本号要求严格的查询。

真实系统常结合关键词检索与向量检索，也就是混合检索（Hybrid Search）。

### 10.4 为什么召回结果可能不准确？

常见原因：

1.  知识文本切分不合理。
2.  文本内容本身不完整。
3.  Embedding 模型不适合当前语言或领域。
4.  知识库数据量太少或噪声太多。
5.  Top-K 设置不合适。
6.  仅凭相似度排序，缺少后续重排（Rerank）。

### 10.5 为什么本阶段先不用向量数据库？

当前数据只有几条到几千条时，可以先用 NumPy
理解核心原理。后续数据量增大，再学习 FAISS、Chroma
或其他向量数据库，理解索引、持久化、过滤和检索性能。

------------------------------------------------------------------------

## 11. 最终项目验收清单

完成一项勾选一项：

-   [ ] 能创建并使用项目虚拟环境。
-   [ ] 能使用 uv 安装和管理依赖。
-   [ ] 能加载 SentenceTransformer 模型。
-   [ ] 能将单条文本转换为 384 维向量。
-   [ ] 能将多条文本转换为 `(N, 384)` 矩阵。
-   [ ] 理解余弦相似度的基本原理。
-   [ ] 能把用户问题转换为向量。
-   [ ] 能计算问题与知识文本的相似度。
-   [ ] 能按相似度降序排序。
-   [ ] 能返回 Top-K 召回结果。
-   [ ] 能将向量保存到 `.npy` 文件。
-   [ ] 能从文件重新加载向量和元数据。
-   [ ] 能用至少 5 个问题测试召回质量。
-   [ ] `pytest` 自动化测试通过。

### 本阶段最终交付物

``` text
embedding-retrieval/
├── data/
│   └── documents.json
├── artifacts/
│   ├── embeddings.npy
│   └── metadata.json
├── src/
│   ├── embedder.py
│   ├── indexer.py
│   ├── retriever.py
│   └── main.py
└── tests/
    └── test_retrieval.py
```

------------------------------------------------------------------------

## 12. 建议的实际学习节奏

  顺序   学习任务              完成标准
  ------ --------------------- -------------------
  1      创建项目和虚拟环境    依赖安装成功
  2      加载 Embedding 模型   输出模型维度 384
  3      单条文本向量化        得到 `(384,)`
  4      多条文本批量向量化    得到 `(N, 384)`
  5      理解余弦相似度        手动计算示例成功
  6      实现 Top-K 召回       返回相关文本
  7      保存和加载向量        重启后可复用索引
  8      测试召回效果          至少 5 个测试问题
  9      自动化测试            pytest 通过

**建议学习方式：每完成一步就运行一次，不要一次性复制全部代码。**
遇到报错先定位当前步骤，不要急着引入新的框架。

## 13. 完成本阶段后学什么

阶段一完成后，进入阶段二：

**PDF（包含表格）文档问答。**

届时需要补充：

1.  PDF 文本提取。
2.  PDF 表格提取。
3.  文本清洗。
4.  Chunk 文本切分。
5.  Chunk 元数据管理（页码、文件名、标题）。
6.  对 Chunk 批量生成 Embedding。
7.  检索相关 Chunk。
8.  将检索结果交给大语言模型生成答案。
9.  答案引用来源页码，避免无依据回答。

阶段一的核心不是背会某个库的 API，而是能够独立解释并实现：

**文本 → 向量 → 相似度 → 排序 → Top-K 召回。**
