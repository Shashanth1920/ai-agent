import uuid

from fastapi import FastAPI, Request, Response
from fastapi.responses import FileResponse
from langchain_core.messages import HumanMessage
from pydantic import BaseModel

from graph import graph

app = FastAPI()

sessions: dict[str, list] = {}


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def index():
    return FileResponse("static/index.html")


@app.post("/chat")
def chat(payload: ChatRequest, request: Request, response: Response):
    session_id = request.cookies.get("session_id")

    if session_id is None or session_id not in sessions:
        session_id = str(uuid.uuid4())
        sessions[session_id] = []
        response.set_cookie("session_id", session_id, httponly=True)

    history = sessions[session_id]
    history.append(HumanMessage(payload.message))

    result = graph.invoke({"messages": history})

    sessions[session_id] = result["messages"]

    reply = result["messages"][-1].content

    return {"reply": reply}
