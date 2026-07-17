# 🛍️ Smart Shop Assistant (mini)

A tiny **AI agent**: an LLM plus one tool and a loop. The model decides on its own
when to call the tool to look up a shop item's price, and answers in plain language.
Comes with a Gradio chat UI.

## How it works

- [`agent.py`](agent.py) — the agent: an LLM (`gpt-4o-mini`) with a single `get_price`
  tool. It sends your message plus the tool menu to the model; if the model asks for
  the tool, the code runs it and sends the result back so the model can answer.
- [`app.py`](app.py) — wraps the agent in a [Gradio](https://gradio.app) `ChatInterface`
  so you can chat with it in the browser. Conversation history is passed back each turn
  to keep answers consistent.

The "database" is just a Python dict of prices for `shoes`, `hat`, `bag`, `shorts`,
and `pants`.

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   # source .venv/bin/activate # macOS/Linux
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in this folder with your OpenAI key:

   ```
   OPENAI_API_KEY = sk-...
   ```

   > The `.env` file is git-ignored — never commit your API keys.

## Run

**Command line** (a couple of sample questions):

```bash
python agent.py
```

**Chat UI:**

```bash
python app.py
```

Then open the local link it prints.

> ⚠️ `app.py` launches with `share=True`, which also prints a **public** link.
> That link stays live while the process runs and every message on it spends your
> API key. Stop the app (`Ctrl+C`) when you're done, or set `share=False` for
> local-only use.
