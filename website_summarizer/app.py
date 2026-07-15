# pip install gradio
import gradio as gr
from summarizer import summarize

demo = gr.Interface(
    fn=summarize,                                  # your function
    inputs=gr.Textbox(label="Website URL"),
    outputs=gr.Markdown(label="Summary"),
    title="🔎 AI Website Summarizer",
)

if __name__ == "__main__":
    demo.launch(share=True)   # share=True → a public link you can post! 🎉
