from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from langgraph.graph import StateGraph, START, MessagesState

from tools import web_search, multiply
from llm_config import get_llm

SYS = "필요한 도구를 모두 사용한 뒤 결과를 합쳐 짧은 한국어로 보고서로 답한다"
agent = create_agent(
    get_llm(), tools=[web_search, multiply], system_prompt=SYS
)

g = StateGraph(MessagesState)
g.add_node("agent", agent)
g.add_edge(START, "agent")
app = g.compile()

if __name__ == "__main__":
    task = "LangGraph를 조사하고, 4 곱하기 3을 계산한 뒤, 둘을 합쳐 짧은 보고서를 써줘"
    result = app.invoke({"messages":[HumanMessage(task)]}, {"recusion_limit":10})
    for m in result["messages"]:
        m.pretty_print()