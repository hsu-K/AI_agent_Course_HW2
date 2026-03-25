# AI Agent Course — HW2: Reasoning & Action Taking

## Features

An ReAct Agent that answers questions.

## Project Structure

```
hw2/
├── main.py            # User Iteraction
├── tools.py           # Search tool wrapper
├── agent.py           # Agent loop 
├── pyproject.toml     # Project metadata & dependencies (uv)
├── requirements.txt   # Pip-compatible dependency list
├── .python-version    # Pinned Python version (3.13)
└── uv.lock            # Locked dependency versions
```

---

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) — fast Python package & project manager
- Python 3.13 (uv will install it automatically)
- An OpenAI API key
- An Tavily API key

---

## Setup with uv

### 1. Install uv (if not already installed)

https://docs.astral.sh/uv/

### 2. Clone / navigate to the project

```bash
cd [project_name]
```

### 3. Create the virtual environment and install dependencies

```bash
uv sync
```

> `uv sync` reads `pyproject.toml` and `uv.lock`, creates a `.venv/`, and installs all dependencies automatically.

### 4. Configure your API key

Create a `.env` file in the project root:

```bash
# .env
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=...
```

---

## Running the Agent

```bash
uv run main.py
```

Type your financial question at the `User:` prompt. Type `exit` to quit.

---

## Example Interactions

```
User: What is the USD to TWD exchange rate?
Answer: The current exchange rate for USD to TWD is 31.956.

User: exit
```

---
