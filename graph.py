from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from langchain_openai import ChatOpenAI
from tools import search_web

class data(TypedDict):
    messages: Annotated[list, add_messages]

graph_stater = StateGraph(data)

ai = ChatOpenAI(model="gpt-4o-mini").bind_tools([search_web])

def Chat(data1:data):
    return{"messages":[ai.invoke(data1["messages"])]
           }

graph_stater.add_node("starting_chat",Chat) 

tool_node = ToolNode(tools=[search_web])

graph_stater.add_node("tools", tool_node)

graph_stater.add_edge(START, "starting_chat")

graph_stater.add_conditional_edges(
    "starting_chat",
    tools_condition,
)

graph_stater.add_edge("tools", "starting_chat")

graph = graph_stater.compile()


