# 🔗 Website Summarizer — the LangChain way

The same website summarizer from Class 1, rebuilt with LangChain. The page is
scraped with BeautifulSoup, then summarized by OpenAI's `gpt-4o-mini` through
a LangChain chain instead of a direct API call.

This is a command-line script — there's no web UI. For the Gradio version, see
[`../website_summarizer/`](../website_summarizer/).

## How it works

```
summarizer_langchain.py  Builds the chain and prints a summary
scraper.py               Fetches the URL, strips scripts/nav/footers, extracts text
```

The whole point is the chain — three pieces snapped together with `|`:

```python
chain = prompt | model | parser
```

| Piece    | What it does                                        |
| -------- | --------------------------------------------------- |
| `prompt` | A reusable template with a `{website}` blank         |
| `model`  | `gpt-4o-mini`, wrapped as a LangChain chat model     |
| `parser` | Unwraps the response object down to plain text       |

`chain.invoke({"website": ...})` fills the blank by name and runs all three in
order. Compared to Class 1's direct `client.chat.completions.create()` call,
the prompt and the model become swappable parts rather than one hardcoded
request.

## Setup

Requires Python 3.10+.

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate          # Windows (PowerShell)
source venv/bin/activate       # macOS / Linux
```

```bash
pip install -r requirements.txt
```

Create a `.env` file in this folder with your OpenAI API key:

```
OPENAI_API_KEY=sk-...
```

`ChatOpenAI` reads `OPENAI_API_KEY` from the environment on its own — you
never pass the key in code.

> **The account behind the key must have credit.** A valid key on a
> zero-balance account returns `429 insufficient_quota`. Add credit at
> [platform.openai.com](https://platform.openai.com/settings/organization/billing) —
> the $5 minimum lasts a long time at `gpt-4o-mini` rates.

## Run

```bash
python summarizer_langchain.py
```

It summarizes a hardcoded URL (`https://anthropic.com`) and prints the result.
To try another site, edit the call at the bottom of the file or import it:

```python
from summarizer_langchain import summarize
print(summarize("example.com"))     # scheme is optional
```

`scraper.py` also runs standalone to see the raw extracted text:

```bash
python scraper.py
```

## Limitations

- **Only reads server-rendered HTML.** JavaScript-rendered pages return an
  empty shell, so single-page apps yield nothing useful. Sites behind bot
  protection or a login wall return their challenge/login page instead.
- **Failed fetches are still summarized.** `fetch_website_contents()` returns
  its error message as a *string*, which flows into the chain like any other
  page text — so the model cheerfully summarizes the error, and a summary is
  never proof the page was actually read.
- **No JavaScript, no cookies, no `robots.txt` handling.**
- **Long pages aren't truncated**, so a large article costs more per call and
  can exceed the model's context window.
- **`scraper.py` is a copy, not a shared module.** Despite the "reuse Class 1's
  scraper" comment, this folder has its own duplicate. A fix to one won't reach
  the other.

## Windows note

If `venv\Scripts\activate` fails with *"running scripts is disabled on this
system"*, either call the interpreter directly:

```powershell
.\venv\Scripts\python.exe summarizer_langchain.py
```

or allow local scripts for your user (no admin needed):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
