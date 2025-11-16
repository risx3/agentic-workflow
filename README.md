# Basic CrewAI Agentic App

This is a minimal agentic app using CrewAI with two simple agents (Researcher and Writer). It supports configuring Anthropic Claude Sonnet globally, including a toggle to enable Claude Sonnet 4.5 for all agents.

## Features

- Two agents: Researcher (gathers facts) and Writer (summarizes)
- Sequential process with two tasks
- Global LLM config via environment variables
- Toggle to enable Claude Sonnet 4.5 for all agents (if available)
- OpenAI provider support (e.g., `gpt-4o`) with `OPENAI_API_KEY`

## Requirements

- Python 3.10+
- An Anthropic API key (if running real LLM calls)

## Setup

```bash
# From the repo root
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env to add ANTHROPIC_API_KEY
# Optional: set ENABLE_CLAUDE_SONNET_4_5=true to force Claude Sonnet 4.5
# or set MODEL_NAME explicitly (e.g., claude-3-5-sonnet-20240620)

# For OpenAI instead, set:
# MODEL_PROVIDER=openai
# OPENAI_API_KEY=sk-...
# Optional model (defaults to gpt-4o):
# MODEL_NAME=gpt-4o
```

## Usage

Dry run (no LLM calls; just shows plan):

```bash
python main.py --topic "quantum computing" --dry-run
```

Run with LLM:

```bash
python main.py --topic "quantum computing"
```

## Global "Enable Claude Sonnet 4.5 for all clients"

To enable Claude Sonnet 4.5 for all agents (clients) in this app, set this in your `.env`:

```bash
ENABLE_CLAUDE_SONNET_4_5=true
```

This switches the model used by every agent to `claude-4-5-sonnet` if your Anthropic account has access. Alternatively, set a specific model name directly via:

```bash
MODEL_NAME=anthropic/claude-3-5-sonnet-20240620
```

## Notes

- If you don’t have credentials or want to test the wiring, use `--dry-run`.
- Model names depend on availability in your Anthropic account; if `claude-4-5-sonnet` isn't available, specify a model you can access via `MODEL_NAME`.
- When using OpenAI, set `MODEL_PROVIDER=openai` and `OPENAI_API_KEY`. Default model is `gpt-4o`; override with `MODEL_NAME` if desired.
