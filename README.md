# Personal Daily Assistant AI Agent

An AI-powered personal daily assistant built with LangGraph, LangChain, and Streamlit. Manage your tasks, get weather updates, and interact with your assistant through a conversational interface.

## Features

- 🤖 **AI-Powered Conversations** - Built with LangGraph and OpenAI GPT models
- 📝 **Task Management** - Create, update, and list todos with due dates
- 🌤️ **Weather Updates** - Get weather information for any city
- 💬 **Streamlit UI** - Clean, modern web interface for easy interaction
- 🔄 **State Management** - Persistent conversation context and task tracking

## Tech Stack

- **LangGraph** - Agent orchestration and state management
- **LangChain** - LLM integration and tool calling
- **OpenAI GPT** - Language model (gpt-4o-mini)
- **Streamlit** - Web UI framework
- **Python 3.13+** - Runtime environment
- **uv** - Fast Python package manager

## Setup

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Set up environment variables:**
   Create a `.env` file:
   ```env
   OPENAI_API_KEY=your_openai_api_key
   OPENWEATHER_API_KEY=your_openweather_api_key
   ```

3. **Run the Streamlit app:**
   ```bash
   uv run streamlit run streamlit_app.py
   ```

   Or use the CLI interface:
   ```bash
   uv run python main.py
   ```

## Usage

### Creating Todos
- Create tasks with optional due dates and assignees
- Support for relative dates: "tomorrow", "next week", "next month", etc.

### Listing Tasks
- List all todos or filter by date
- Query tasks due on specific dates

### Weather Queries
- Ask for weather information for any city

## Project Structure

```
ai-agents/
├── nodes/
│   ├── assistant.py    # AI assistant node
│   └── tools.py        # Available tools (todos, weather, etc.)
├── graph.py            # LangGraph workflow definition
├── state.py            # State schema
├── streamlit_app.py    # Web UI
├── main.py             # CLI interface
└── pyproject.toml      # Dependencies
```

## License

Personal project - All rights reserved

