"""Helpers: finding your files in /assets, embedding them, and nice fallbacks."""
from __future__ import annotations

import base64
import io
import json
import mimetypes
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"
FOLDERS = ["photos", "animations", "music", "cake", "backgrounds"]
IMG_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
AUDIO_EXT = {".mp3", ".wav", ".ogg", ".m4a"}
MAX_AUDIO_MB = 20


def ensure_dirs() -> None:
    for f in FOLDERS:
        (ASSETS / f).mkdir(parents=True, exist_ok=True)


def read_text(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def js(value) -> str:
    """Safe JSON for dropping inside a <script> tag."""
    return json.dumps(value, ensure_ascii=False).replace("</", "<\\/")


def list_files(folder: str, exts: set[str]) -> list[Path]:
    d = ASSETS / folder
    if not d.exists():
        return []
    return sorted(p for p in d.iterdir() if p.is_file() and p.suffix.lower() in exts
                  and not p.name.startswith("."))


@st.cache_data(show_spinner=False)
def _embed(path: str, mtime: float, max_side: int) -> str:
    p = Path(path)
    mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    raw = p.read_bytes()
    if max_side and p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}:
        try:  # shrink big phone photos so the page stays fast
            from PIL import Image, ImageOps
            im = ImageOps.exif_transpose(Image.open(io.BytesIO(raw)))
            im.thumbnail((max_side, max_side))
            buf = io.BytesIO()
            if im.mode in ("RGBA", "LA", "P") and p.suffix.lower() == ".png":
                im.save(buf, "PNG", optimize=True); mime = "image/png"
            else:
                im.convert("RGB").save(buf, "JPEG", quality=84); mime = "image/jpeg"
            raw = buf.getvalue()
        except Exception:
            pass
    return f"data:{mime};base64," + base64.b64encode(raw).decode()


def data_uri(path: Path, max_side: int = 1100) -> str:
    return _embed(str(path), path.stat().st_mtime, max_side)


def svg_uri(svg: str) -> str:
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# ----------------------------------------------------------------- captions
def captions_path() -> Path:
    return ASSETS / "photos" / "captions.json"


def load_captions() -> dict:
    try:
        return json.loads(captions_path().read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_captions(caps: dict) -> None:
    captions_path().write_text(json.dumps(caps, ensure_ascii=False, indent=2), encoding="utf-8")


# ----------------------------------------------------------------- placeholders
_PLACEHOLDER_CAPTIONS = [
    "Our little world 💞", "Laughing till it hurts 😂", "Your photo goes here 📸",
    "Another favourite memory ✨", "Sister goals 🌸", "Add our picture here 💖",
]
_GRADS = [("#ffd1dc", "#cdb4f6"), ("#ffd8be", "#ffc1d6"), ("#e3d0ff", "#ffe3ec"),
          ("#ffe9dc", "#f6b8cc"), ("#d9c9ff", "#ffd6e3"), ("#ffd6c9", "#e8c7ff")]


def placeholder(i: int, caption: str = "") -> str:
    a, b = _GRADS[i % len(_GRADS)]
    svg = f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 400'>
<defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{a}'/>
<stop offset='1' stop-color='{b}'/></linearGradient></defs>
<rect width='400' height='400' fill='url(#g)'/>
<g fill='#fff' opacity='.55'><circle cx='70' cy='80' r='28'/><circle cx='330' cy='320' r='40'/>
<circle cx='320' cy='70' r='14'/><circle cx='60' cy='330' r='18'/></g>
<path d='M200 245 C150 200 150 150 185 150 C197 150 200 160 200 160 C200 160 203 150 215 150
C250 150 250 200 200 245Z' fill='#fff' opacity='.9'/>
<text x='200' y='305' text-anchor='middle' font-family='Georgia,serif' font-size='22' fill='#fff'>
Your photo here</text></svg>"""
    return svg_uri(svg)


# ----------------------------------------------------------------- lookups
def gallery_items() -> list[dict]:
    caps = load_captions()
    files = [p for p in list_files("photos", IMG_EXT)
             if p.stem.lower() not in {"sisters", "sisters_photo", "hero"}]
    if files:
        return [{"src": data_uri(p), "caption": caps.get(p.name, ""), "name": p.name} for p in files]
    return [{"src": placeholder(i), "caption": c, "name": ""}
            for i, c in enumerate(_PLACEHOLDER_CAPTIONS)]


def hero_media() -> str | None:
    """Your real two-sisters picture: photos/sisters.* , or any GIF in animations/."""
    for p in list_files("photos", IMG_EXT):
        if p.stem.lower() in {"sisters", "sisters_photo", "hero"}:
            return data_uri(p, 1400)
    gifs = list_files("animations", IMG_EXT)
    return data_uri(gifs[0], 0) if gifs else None


def cake_image() -> str | None:
    files = list_files("cake", IMG_EXT)
    return data_uri(files[0], 900) if files else None


def music_url() -> str | None:
    for p in list_files("music", AUDIO_EXT):
        if p.stat().st_size <= MAX_AUDIO_MB * 1024 * 1024:
            return _embed(str(p), p.stat().st_mtime, 0)
    return None
