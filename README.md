# AI Agent

A conversational AI agent with live web search, built on [LangGraph](https://github.com/langchain-ai/langgraph), [LangChain](https://github.com/langchain-ai/langchain), and the OpenAI API. Ships with both a CLI and a FastAPI-powered web chat UI.

## Features

- **Tool-using agent graph** — a `gpt-4o-mini` chat node wired through LangGraph, which autonomously decides when to call tools versus answer directly.
- **Live web search** — a `search_web` tool backed by the [Tavily](https://tavily.com/) search API for up-to-date, grounded answers.
- **Two front ends**
  - A terminal chat loop (`app.py`) for quick local testing.
  - A FastAPI server (`server.py`) with a minimal, cookie-based session chat UI (`static/index.html`).
- **Webpage content extraction** — a `trafilatura`-based utility (`retriever.py`) for pulling clean text out of a URL.

## Architecture

```
User input
    │
    ▼
 app.py / server.py
    │
    ▼
  graph.py  ── LangGraph StateGraph ──┐
    │                                 │
    ▼                                 ▼
starting_chat (gpt-4o-mini)   tools (search_web → Tavily API)
    │                                 │
    └───────────◄────────────────────┘
    │
    ▼
Final response
```

## Project structure

```
ai-agent/
├── app.py           # CLI chat loop
├── server.py         # FastAPI web server + chat endpoint
├── graph.py           # LangGraph agent definition
├── tools.py            # Tool definitions (web search via Tavily)
├── retriever.py         # Webpage text extraction utility
├── config.py              # Environment variable loading
├── static/index.html       # Web chat UI
├── test.py                  # Manual smoke test for the search tool
├── requirements.txt          # Python dependencies
└── .env.example                # Template for required environment variables
```

## Getting started

### Prerequisites

- Python 3.11+
- An [OpenAI API key](https://platform.openai.com/api-keys)
- A [Tavily API key](https://app.tavily.com/)

### Setup

1. Clone the repository and move into it:

   ```bash
   git clone https://github.com/<your-username>/ai-agent.git
   cd ai-agent
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # macOS/Linux
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables:

   ```bash
   cp .env.example .env
   ```

   Then fill in `.env` with your own keys:

   ```
   OPENAI_API_KEY=your-openai-api-key
   TAVILY_API_KEY=your-tavily-api-key
   ```

### Running

**CLI mode:**

```bash
python app.py
```

Type your questions, and `exit` to quit.

**Web server mode:**

```bash
uvicorn server:app --reload
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Tech stack

| Layer          | Technology              |
| -------------- | ------------------------ |
| Agent workflow | LangGraph                 |
| LLM            | OpenAI `gpt-4o-mini`        |
| Web search     | Tavily API                    |
| Web extraction | Trafilatura                     |
| Backend/API    | FastAPI + Uvicorn                 |
| Frontend       | Vanilla HTML/CSS/JS                 |

## Security note

Never commit your `.env` file — it's already excluded via `.gitignore`. Use `.env.example` as the template for required variables, and rotate any API keys that may have been exposed previously.

