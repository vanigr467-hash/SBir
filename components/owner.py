"""Owner's corner: upload photos / music / cake image without touching any code.
Open the site with  http://localhost:8501/?owner=1  to see it (she won't see it by default)."""
from pathlib import Path

import streamlit as st

from utils import (ASSETS, AUDIO_EXT, IMG_EXT, list_files, load_captions, save_captions)

_img_types = [e.strip(".") for e in sorted(IMG_EXT)]
_aud_types = [e.strip(".") for e in sorted(AUDIO_EXT)]


def _save(file, folder: str, name: str | None = None) -> Path:
    dest = ASSETS / folder / (name or Path(file.name).name)
    dest.write_bytes(file.getbuffer())
    return dest


def owner_panel():
    n = st.session_state.setdefault("owner_n", 0)
    with st.expander("🔧 Owner's corner - add photos, music, cake picture (only you see this)"):
        t1, t2, t3, t4, t5 = st.tabs(["📸 Memories", "👭 Our picture", "🎵 Music", "🎂 Cake", "🗑 Manage"])
        with t1:
            ups = st.file_uploader("Add photos of you two", type=_img_types, accept_multiple_files=True, key=f"ph{n}")
            caps = {u.name: st.text_input(f"Caption for {u.name}", key=f"cap{n}{u.name}") for u in ups or []}
            if ups and st.button("Save photos", key="sv_ph"):
                saved = load_captions()
                for u in ups:
                    _save(u, "photos"); saved[Path(u.name).name] = caps.get(u.name, "")
                save_captions(saved); st.session_state.owner_n += 1; st.rerun()
        with t2:
            st.caption("Replaces the cartoon sisters on the first screen with your real picture or GIF.")
            u = st.file_uploader("Our two-sisters picture", type=_img_types, key=f"hero{n}")
            if u and st.button("Use this picture", key="sv_hero"):
                for p in list_files("photos", IMG_EXT):
                    if p.stem.lower() == "sisters": p.unlink()
                _save(u, "photos", "sisters" + Path(u.name).suffix.lower()); st.session_state.owner_n += 1; st.rerun()
        with t3:
            u = st.file_uploader("Background music", type=_aud_types, key=f"mu{n}")
            if u and st.button("Use this music", key="sv_mu"):
                for p in list_files("music", AUDIO_EXT): p.unlink()
                _save(u, "music"); st.session_state.owner_n += 1; st.rerun()
        with t4:
            u = st.file_uploader("Birthday cake image (PNG with transparent background looks best)", type=_img_types, key=f"ck{n}")
            if u and st.button("Use this cake", key="sv_ck"):
                for p in list_files("cake", IMG_EXT): p.unlink()
                _save(u, "cake"); st.session_state.owner_n += 1; st.rerun()
        with t5:
            caps = load_captions(); changed = {}
            for p in list_files("photos", IMG_EXT):
                c1, c2 = st.columns([4, 1])
                changed[p.name] = c1.text_input(p.name, value=caps.get(p.name, ""), key=f"mc{n}{p.name}")
                if c2.button("Delete", key=f"del{n}{p.name}"):
                    p.unlink(); st.session_state.owner_n += 1; st.rerun()
            if changed and st.button("Save captions", key="sv_caps"):
                save_captions(changed); st.rerun()
            if not changed:
                st.caption("No photos yet.")
