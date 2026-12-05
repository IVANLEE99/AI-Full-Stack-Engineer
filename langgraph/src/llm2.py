
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import MessagesState

from dotenv import load_dotenv
load_dotenv(override=True)


# =========================
# 1. 初始化模型
# =========================

import os

model = ChatOpenAI(
    model=os.getenv("LLM_MODEL", "gpt-4.1-mini"),
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL") or None,
    temperature=0,
)


# =========================
# 2. 定义 State
# =========================

class OverAllState(MessagesState):
    username: str
    output: str


# =========================
# 3. 定义节点
# =========================

def node_a(state: OverAllState) -> OverAllState:
    return {
        "messages": [
            HumanMessage(
                content="你好，我是 " + state["username"]
            )
        ]
    }


def llm_node(state: OverAllState) -> OverAllState:

    # 调用 LangChain 模型
    res = model.invoke(state["messages"])

    # res 本身就是 LangChain AIMessage
    return {
        "messages": [res],
        "output": res.content,
    }


# =========================
# 4. 创建 LangGraph
# =========================

builder = StateGraph(state_schema=OverAllState)

builder.add_node("node_a", node_a)
builder.add_node("llm_node", llm_node)

builder.add_edge(START, "node_a")
builder.add_edge("node_a", "llm_node")
builder.add_edge("llm_node", END)

graph = builder.compile()


# =========================
# 5. 执行工作流
# =========================

response = graph.invoke({
    "username": "小黄"
})

print(response)
print("\n最终回答：", response["output"])
