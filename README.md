# LangGraph Streamlit Chatbot

A chatbot with a Streamlit chat interface and a LangGraph backend. It remembers conversations using LangGraph checkpointers, first in memory and then in a SQLite database so chats survive app restarts. It comes in four versions: normal replies, streaming replies, multi-chat with threading, and multi-chat with SQLite persistence.

## Features

- Chat UI built with Streamlit
- LangGraph workflow (state, node, edges)
- Conversation memory per `thread_id`
- Normal replies and token-by-token streaming
- Multiple chat threads with a sidebar to start new chats and switch between them
- Persistent chat history using a SQLite database (`chatbot.db`)
- Built with `gemini-2.5-flash` (easy to swap for another model)

## Project Structure

```
├── langgraph_backend.py              # LangGraph backend with in-memory checkpointer (MemorySaver)
├── langgraph_database_backend.py     # LangGraph backend with SQLite checkpointer
├── streamlit_frontend.py             # Streamlit UI, full reply at once
├── streamlit_streaming_chatbot.py    # Streamlit UI, streaming reply
├── streamlit_frontend_threading.py   # Streamlit UI, multiple chat threads (in-memory)
├── streamlit_database_frontend.py    #Streamlit UI, it has a sqlite database that stores messages
├── streamlit_threading_frontend.py   # Streamlit UI, multiple chat threads 
├── chatbot.db                        # SQLite database storing conversations
├── .env                              # API key (not uploaded to GitHub)
└── README.md
```

## Setup

1. Clone the repo
   ```
   git clone https://github.com/AtharvaPandey-coder/langgraph-streamlit-chatbot.git
   cd langgraph-streamlit-chatbot
   ```

2. Install the dependencies
   ```
   pip install streamlit langgraph langgraph-checkpoint-sqlite langchain-google-genai langchain-core python-dotenv
   ```

3. Create a `.env` file and add your key
   ```
   GOOGLE_API_KEY=your_key_here
   ```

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
2. The frontend sends it to the LangGraph `chatbot` in the backend file.
3. The graph runs one node (`chat_node`), which calls the LLM with the full message history.
4. The reply is shown in the chat (all at once, or streamed token by token).
5. The checkpointer saves the conversation under its `thread_id`:
   - `MemorySaver` keeps it in memory (lost when the app stops).
   - `SqliteSaver` stores it in `chatbot.db`, so old chats can be listed and resumed later.


## Tech Stack

Python, Streamlit, LangGraph, LangChain, Google Gemini, SQLite,LangSmith

## Future Improvements

- Tools and RAG support
- Chat titles instead of raw thread IDs
- Delete chat option
