"""One helper that wraps every section in the shared look + helper scripts."""
import streamlit as st

from utils import read_text

def embed(doc: str, height: int, scrolling: bool = False):
    """st.iframe on new Streamlit; falls back to the older components.html."""
    if hasattr(st, "iframe"):
        st.iframe(doc, height=max(int(height), 1))
    else:  # pragma: no cover - older Streamlit
        import streamlit.components.v1 as components
        components.html(doc, height=height, scrolling=scrolling)


_HEAD = ("<!doctype html><html><head><meta charset='utf-8'>"
         "<meta name='viewport' content='width=device-width,initial-scale=1'>")


def render(body: str, script: str = "", css: str = "", height: int = 500, scrolling: bool = False):
    doc = (f"{_HEAD}<style>{read_text('styles/frame.css')}{css}</style></head><body>{body}"
           f"<script>{read_text('scripts/frame.js')}</script><script>{script}</script></body></html>")
    embed(doc, height, scrolling)
