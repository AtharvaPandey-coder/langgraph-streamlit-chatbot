# LangGraph Streamlit Chatbot

A simple chatbot with a Streamlit chat interface and a LangGraph backend. It remembers the conversation within a session using LangGraph's `MemorySaver` checkpointer, and comes in three versions: a normal one and a streaming one and one with resume chat feature.

## Features

- Chat UI built with Streamlit
- LangGraph workflow (state, node, edges)
- Conversation memory per `thread_id`
- Two frontends: normal replies and token-by-token streaming
- Build with the help of 'gemini-2.5-flash'(easy to swap for another model)

## Project Structure

```
├── langgraph_backend.py            # LangGraph chatbot logic (shared by both frontends)
├── streamlit_frontend.py           # Streamlit UI, full reply at once
├── streamlit_streaming_chatbot.py  # Streamlit UI, streaming reply
├── .env                            # API key (not uploaded to GitHub)
└── README.md
```

## Setup

1. Clone the repo
   ```
   git clone https://github.com/<your-username>/langgraph-streamlit-chatbot.git
   cd langgraph-streamlit-chatbot
   ```

2. Install the dependencies
   ```
   pip install streamlit langgraph langchain-openai langchain-core python-dotenv
   ```

3. Create a `.env` file and add your key
   ```
   OPENAI_API_KEY=your_key_here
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

## How It Works

1. The user types a message in the Streamlit chat box.
2. The frontend sends it to the LangGraph `chatbot` in `langgraph_backend.py`.
3. The graph runs one node (`chat_node`), which calls the LLM with the full message history.
4. The reply is shown in the chat (all at once, or streamed token by token), and the checkpointer saves the conversation.

## Tech Stack

Python, Streamlit, LangGraph, LangChain, OpenAI

## Future Improvements
- Tools and RAG support
- Persistent memory with a database checkpointer
