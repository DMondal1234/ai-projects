# memory_chat

A terminal chatbot that remembers the conversation. Version 2 of the memory exercise: the
history builds itself as you talk — nothing is hardcoded.

The point of this version is to show *where memory actually lives*. There is no magic memory
object. It's a plain Python list that you append to after every turn, and re-send on the next
one.

## Setup

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Then create a `.env` file in this folder with your OpenAI key:

```
OPENAI_API_KEY=sk-...
```

`load_dotenv()` reads that file into the environment at startup. If `OPENAI_API_KEY` is already
set as a system environment variable, that takes priority and the `.env` file is optional —
`load_dotenv()` never overwrites a variable that's already set.

## Run

```powershell
python memory_chat.py
```

Type `quit` or `exit` to stop.

## How it works

The chain is three pieces joined with `|`:

```
prompt | model | parser
```

- **prompt** — a `ChatPromptTemplate` holding a system message, a `MessagesPlaceholder("history")`,
  and the current `{question}`.
- **model** — `ChatOpenAI`, returns an `AIMessage`.
- **parser** — `StrOutputParser`, unwraps that into plain text so you don't need `.content`.

The loop is five beats:

1. `history = []` starts empty.
2. Read a question with `input()`.
3. `chain.invoke({"history": history, "question": question})` — the whole history so far goes
   with every request.
4. Append the question as a `HumanMessage`.
5. Append the reply as an `AIMessage`.

The ordering in steps 3–5 matters. The invoke happens *before* the appends, so the current
question reaches the model exactly once — via the `{question}` slot. Appending first would send
it twice.

## Known limits

**History grows without bound.** Every turn re-sends the entire conversation, so cost grows
quadratically rather than linearly: turn 1 sends 1 message, turn 10 sends 19, turn 50 sends 99.
A long enough session will exceed the model's context window and start failing. Fixing this —
with `trim_messages` or by summarizing older turns — is the natural next version.

**No error handling.** A network blip or rate-limit during `chain.invoke` raises, exits the loop,
and discards the entire history. The thing this script exists to build is lost to a single hiccup.

**No persistence.** History lives in memory only. Quitting loses the conversation.

**Empty input still costs money.** Pressing Enter on a blank line isn't caught by the quit check,
so it goes out as a real API call.
