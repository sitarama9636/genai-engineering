**************************************

## Clone and Run the Project

### 1. Clone the GitHub repository

```bash
git clone https://github.com/sitarama9636/genai-engineering.git
```

### 2. Navigate to the Agentic-AI project

```bash
cd genai-engineering/Agentic-AI
```

### 3. Install dependencies

```bash
uv sync
```

### 4. Configure environment variables

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

For macOS/Linux:

```bash
cp .env.example .env
```

Update the `.env` file with your own Gemini and Google Cloud configuration. Ensure Vertex AI authentication and model access are configured.

### 5. Run the application

```bash
uv run main.py
```

Select your preferred memory mode:

- Option 1: No Memory
- Option 2: Temporary Memory (RAM)
- Option 3: Persistent Memory (SQLite)

### 6. Update to the latest version (Optional)

```bash
git pull origin main
uv sync
```

## GitHub Repository

https://github.com/sitarama9636/genai-engineering/tree/main/Agentic-AI


**************************************

# Agentic AI – Calculator Agent

A practical Agentic AI project demonstrating how an LLM can dynamically select tools, execute multi-step calculations and maintain conversation memory using LangChain, LangGraph and Google Gemini.

## Features

- Dynamic LLM-based tool selection
- Addition, subtraction, multiplication and division
- Multi-step mathematical calculations
- Decimal-based arithmetic
- ReAct-style agent execution
- Configurable conversation memory
- SQLite-based persistent memory
- Database structure and conversation inspection
- Tool execution logging and error handling

## Architecture

User → AI Agent → Gemini LLM → Tool Selection → Tool Execution → LLM → Final Response

The agent dynamically determines which tools are required and uses their results to complete calculations.

## Memory Modes

| Mode | Description |
|---|---|
| No Memory | Each question is processed independently |
| Temporary Memory | Conversation history is maintained until the application stops |
| Persistent Memory | Conversation history is stored in SQLite and retained across application restarts |

## Technologies

- Python 3.12+
- LangChain
- LangGraph
- Google Gemini
- Google Vertex AI
- SQLite
- UV package manager
- Tabulate

## Project Structure

| File | Purpose |
|---|---|
| main.py | Application entry point and memory selection |
| agent.py | LLM configuration and agent initialization |
| tools.py | Mathematical tools |
| memory.py | Memory configuration |
| inspect_db.py | SQLite database inspection |
| inspect_memory.py | Conversation history retrieval |
| pyproject.toml | Project dependencies |
| uv.lock | Locked dependency versions |
| .env.example | Environment configuration template |

## Installation

### 1. Prerequisites

Install Python 3.12+, Git and UV.

A Google Cloud project with Vertex AI access and supported Gemini model access is required.

### 2. Clone the repository

    git clone https://github.com/sitarama9636/genai-engineering.git
    cd genai-engineering/Agentic-AI

### 3. Install dependencies

    uv sync

### 4. Configure environment variables

Copy `.env.example` to `.env`.

For Windows PowerShell:

    Copy-Item .env.example .env

For macOS or Linux:

    cp .env.example .env

Update the environment variables with your own Google Cloud configuration and credentials.

Configure Google Cloud authentication as required by your Vertex AI setup.

The default model is configured in `agent.py`. Your Google Cloud project must have access to that model.

### 5. Run the application

    uv run main.py

Select one of the available memory modes and enter your question.

## Example Questions

- Calculate simple interest for Rs. 100000 at 8% for 3 years.
- Calculate the total maturity amount.
- Change the interest rate to 10%.
- What was my previous principal amount?

Follow-up questions require a memory-enabled mode.

## Database Inspection

View SQLite table structure and sample records:

    uv run inspect_db.py

View stored conversation messages:

    uv run inspect_memory.py

The SQLite database is automatically created when persistent memory is used.

## Security

Environment credentials, local databases and virtual environments are excluded from version control.

Never commit API keys, service account credentials or personal conversation data.

## Future Enhancements

- Multiple conversation threads
- Memory management
- Live execution streaming
- Custom LangGraph workflows
- MCP integration
- Agent observability and tracing
- Multi-agent architecture
- Agentic RAG
- Guardrails and evaluation

## Project Purpose

This project is designed for learning Agentic AI concepts through practical implementation, with a focus on enterprise architecture and production-oriented design patterns.
