# LangGraph Streamlit Chatbot

A chatbot with a Streamlit chat interface and a LangGraph backend. It remembers conversations using LangGraph checkpointers, first in memory and then in a SQLite database so chats survive app restarts. Every chat thread is traced with LangSmith, so you can inspect each run. It comes in four versions: normal replies, streaming replies, multi-chat with threading, and multi-chat with SQLite persistence.

## Features

- Chat UI built with Streamlit
- LangGraph workflow (state, nodes, edges)
- Conversation memory per `thread_id`
- Normal replies and token-by-token streaming
- Multiple chat threads with a sidebar to start new chats and switch between them
- Persistent chat history using a SQLite database (`chatbot.db`)
- LangSmith tracing: every thread is tracked with its `thread_id`
- Tool calling: the LLM decides when to call a tool
- RAG: ask questions about your own documents
- MCP integration: connect the chatbot to MCP tools
- Async version of the chatbot
- Built with `gemini-2.5-flash` (easy to swap for another model)

## Project Structure

```
├── langgraph_backend.py              # Basic backend with in-memory checkpointer (MemorySaver)
├── langgraph_database_backend.py     # Backend with SQLite checkpointer
├── langhgraph_tool_backend.py        # Backend with tool calling
├── langhgraph_rag_backend.py         # Backend with RAG
├── streamlit_frontend.py             # UI, full reply at once
├── streamlit_streaming_chatbot.py    # UI, streaming reply
├── streamlit_frontend_threading.py   # UI, multiple chat threads (in-memory)
├── streamlit_database_frontend.py    # UI, multiple chats + SQLite (resume old chats)
├── streamlit_frontend_rag.py         # UI, chat with documents (RAG)
├── chatbot_async.py                  # Async chatbot
├── chatbot_mcp.py                    # Chatbot with MCP tools
├── main.py                           # Entry point
├── chatbot.db                        # SQLite database (not uploaded to GitHub)
├── .env                              # API keys (not uploaded to GitHub)
├── .gitignore
└── README.md
```

## Versions

| Version | Run this | What it adds |
|---|---|---|
| Basic | `streamlit run streamlit_frontend.py` | Full reply at once, memory per thread |
| Streaming | `streamlit run streamlit_streaming_chatbot.py` | Token-by-token replies |
| Threading | `streamlit run streamlit_frontend_threading.py` | Multiple chats in a sidebar |
| SQLite | `streamlit run streamlit_database_frontend.py` | Chats saved in `chatbot.db`, resume after restart |
| RAG | `streamlit run streamlit_frontend_rag.py` | Ask questions about your documents |
| Async | `python chatbot_async.py` | Async graph execution |
| MCP | `python chatbot_mcp.py` | Tools served through MCP |

## Setup

1. Clone the repo
   ```
   git clone https://github.com/AtharvaPandey-coder/langgraph-streamlit-chatbot.git
   cd langgraph-streamlit-chatbot
   ```

2. Install the dependencies
   ```
   pip install streamlit langgraph langgraph-checkpoint-sqlite langchain-google-genai langchain-core python-dotenv langsmith
   ```

3. Create a `.env` file and add your keys
   ```
   GOOGLE_API_KEY=your_google_key_here

   LANGSMITH_TRACING=true
   LANGSMITH_API_KEY=your_langsmith_key_here
   LANGSMITH_PROJECT=langgraph-streamlit-chatbot
   ```
   Get a free LangSmith key at https://smith.langchain.com. To turn tracing off, set `LANGSMITH_TRACING=false`.

## Run

## Run

Normal version:
```
streamlit run streamlit_frontend.py
```

Streaming version:
```
streamlit run streamlit_streaming_chatbot.py
```

Multi-chat version (in-memory):
```
streamlit run streamlit_frontend_threading.py
```

Multi-chat version with SQLite (chats are saved and can be resumed after restart):
```
streamlit run streamlit_threading_frontend.py
```

## How It Works

1. The user types a message in the Streamlit chat box.
2. The frontend sends it to the LangGraph `chatbot` in the backend file, along with a `CONFIG` that holds the `thread_id`.
3. The graph runs `chat_node`, which calls the LLM with the full message history.
4. In the tool version, the graph can also route to a tool node when the LLM asks for a tool, then return the tool result to the LLM.
5. In the RAG version, relevant chunks from your documents are retrieved and given to the LLM as context.
6. The reply is shown in the chat (all at once, or streamed token by token).
7. The checkpointer saves the conversation under its `thread_id`:
   - `MemorySaver` keeps it in memory (lost when the app stops).
   - `SqliteSaver` stores it in `chatbot.db`, so old chats can be listed and resumed later.
  
## Thread Tracking with LangSmith

The `CONFIG` passed to the chatbot does two jobs: it tells the checkpointer which thread to use, and it tags the run so LangSmith can group runs by thread.

```python
CONFIG = {
    "configurable": {"thread_id": st.session_state["thread_id"]},
    "metadata": {"thread_id": st.session_state["thread_id"]},
    "run_name": "chat_turn",
}

with st.chat_message("assistant"):
    ai_message = st.write_stream(
        message_chunk.text
        for message_chunk, metadata in chatbot.stream(
            {"messages": [HumanMessage(content=user_input)]},
            config=CONFIG,
            stream_mode="messages",
        )
    )
```

- `configurable.thread_id`: LangGraph uses this to load and save the right conversation in the checkpointer.
- `metadata.thread_id`: LangSmith stores this as a tag on the trace, so you can filter runs by thread.
- `run_name`: the label each trace shows in LangSmith (here, `chat_turn`).

Open your project on https://smith.langchain.com and you can:
- See every run with its input, output, latency and token usage
- Filter runs by `thread_id` to follow one conversation from start to end
- Debug a bad reply by opening the exact trace behind it

## Tech Stack

Python, Streamlit, LangGraph, LangChain, Google Gemini, SQLite,LangSmith,MCP

## Future Improvements

- Chat titles instead of raw thread IDs
- Delete chat option
- Deploy the app online
