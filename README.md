# AI-agents

Build an AI agent from scratch with Python.

## Overview

This repository is a hands-on starting point for building an AI agent in Python.

## Requirements

- Python 3.10+ (recommended)
- `pip` (or `uv`/`poetry` if you use those)

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

Install dependencies:

### `requirements.txt`
```bash
pip install -r requirements.txt
```

## Usage

Run the agent (update the command to match your entrypoint):

```bash
python main.py
```

### Configuration

If your agent requires API keys (e.g., OpenAI, Anthropic, etc.), store them in environment variables.

Example:

```bash
export OPENAI_API_KEY="..."
```

Or create a `.env` file (and make sure it is gitignored):

```env
OPENAI_API_KEY=...
```