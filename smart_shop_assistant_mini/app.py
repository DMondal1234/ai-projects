# app.py
# the PROJECT: give your agent a chat UI with Gradio.
# Run:  python app.py     then open the local link it prints.
import gradio as gr
from agent import agent          # the function from agent.py


def chat(message, history):
    # Gradio fills in `message` (newest) and `history` (past turns) for you.
    # `history` is already openai-style dicts, so it goes straight to the agent.
    return agent(message, history)


demo = gr.ChatInterface(
    fn=chat,
    title="🛍️ Smart Shop Assistant",
    description="Ask me the price of shoes, hat, bag, shorts or pants — I'll look it up.",
)

if __name__ == "__main__":
    # share=True -> also prints a PUBLIC link you can post. It stays live while this
    # process runs, and every message on it spends your API key. Stop the app when done.
    demo.launch(share=True)
