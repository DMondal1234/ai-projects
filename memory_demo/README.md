# memory_demo

Block 10 — Version 1: conversational "memory" with the history typed by hand.

## The idea

An LLM is stateless. It has no recollection of your previous messages. The only
reason a chatbot appears to remember your name is that the past turns are
**re-sent with every request** as part of the prompt.

This demo makes that mechanism explicit by hardcoding the history:

```python
history = [HumanMessage("My name is Aarav."), AIMessage("Hi Aarav!")]
```

`MessagesPlaceholder("history")` is the slot in the prompt template where those
past turns get injected. Ask "What's my name?" and the model answers "Aarav" —
not because it remembered, but because we handed it the transcript.

Later versions automate this: instead of typing the list by hand, a memory class
appends each turn as the conversation goes.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file in this folder with your OpenAI key:

```
OPENAI_API_KEY=sk-...
```

## Run

```powershell
python memory_demo.py
```

Expected output:

```
Your name is Aarav.
```

## Things to try

- Delete the `history` list (pass `[]`) and re-run — the model no longer knows
  the name. That's the whole point.
- Add more turns to `history` and ask a question that depends on the later ones.
- Print the rendered prompt with `prompt.invoke({"history": history, "question": "What's my name?"})`
  to see exactly what gets sent to the API.

## Notes

- Uses `gpt-4o-mini`. Each run makes one real API call and costs a fraction of a cent.
- The venv lives in `.venv/` and is gitignored, as is `.env`.
