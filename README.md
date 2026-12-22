# complaint-agent — MVP

A beginner-friendly AI agent that handles customer complaints, built on the
Ollama via Deepseek model r1:8b. 

## Setup

### Prerequisites

- Python 3.14 or later
- [Ollama](https://ollama.com/) installed and running

### 1. Download the model

```bash
    ollama pull deepseek-r1:8b
```
Keep Ollama running at its default address: `http://localhost:11434`.

### 2. Create a virtual environment and install dependencies

 ```bash
        python3 -m venv .venv
        source .venv/bin/activate
        python -m pip install --upgrade pip
        pip install -e .
   ```
   The project uses Ollama's OpenAI-compatible API. 

## Files (run in order)


## Architecture

complaint in -> LLM (classify) -> [optional: tools: ticket, refund] -> reply out
state: one `messages` list per complaint | storage: none yet (add SQLite when needed)

## Evaluation

- Model: deepseek-r1:8b via Ollama
- Temperature: 0
- Evaluation data: first ten rows from hblim/customer-complaints, manually relabeled
- Baseline: 8/10 correct classifications (80%)
Run command:
   ```bash
     PYTHONPATH=. .venv/bin/python tests/tests_sample.py
   ```
- The score applies only to the current prompt and curated 10 row dataset, [hblim/customer-complaints](https://huggingface.co/datasets/hblim/customer-complaints), instead of representing general model performance. 