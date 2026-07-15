# 🔎 AI Website Summarizer

Paste a website URL, get a short AI-generated summary. The page is scraped
with BeautifulSoup and summarized with OpenAI's `gpt-4o-mini`, wrapped in a
Gradio web UI.

## How it works

```
app.py         Gradio UI — a textbox in, rendered markdown out
summarizer.py  Sends the page text to gpt-4o-mini and returns the summary
scraper.py     Fetches the URL, strips scripts/nav/footers, extracts text
```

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

Copy `.env.example` to `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=sk-...
```

> **The account behind the key must have credit.** A valid key on a
> zero-balance account returns `429 insufficient_quota`. Add credit at
> [platform.openai.com](https://platform.openai.com/settings/organization/billing) —
> the $5 minimum lasts a long time at `gpt-4o-mini` rates.

## Run

```bash
python app.py
```

Serves at `http://127.0.0.1:7860` and also prints a public `share` link.

## Limitations

- **Only reads server-rendered HTML.** JavaScript-rendered pages return an
  empty shell, so single-page apps yield nothing useful. Sites behind bot
  protection or a login wall return their challenge/login page instead.
- **Failed fetches are still summarized.** When a page can't be loaded or
  extraction comes up empty, the model summarizes the error text or the
  login page rather than reporting a failure — so a summary is not proof
  the page was actually read.
- **No JavaScript, no cookies, no `robots.txt` handling.**
- **`share=True` publishes a public URL** for as long as the app runs, and
  it will fetch any URL it's given. Fine for a quick demo; don't leave it
  running unattended.
- **Long pages aren't truncated**, so a large article costs more per call.

## Windows note

If `venv\Scripts\activate` fails with *"running scripts is disabled on this
system"*, either call the interpreter directly:

```powershell
.\venv\Scripts\python.exe app.py
```

or allow local scripts for your user (no admin needed):

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```
