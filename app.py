"""A magical birthday surprise for Sirigaa  -  run with:  python -m streamlit run app.py"""
import streamlit as st

import content as C
from components import cake, finale, global_fx, letter, memories, owner, surprises, welcome
from components.sisters import hero
from utils import data_uri, ensure_dirs, list_files, IMG_EXT, read_text

st.set_page_config(page_title=f"For {C.HER_NAME} ❤️", page_icon="🎂", layout="wide",
                   initial_sidebar_state="collapsed")
ensure_dirs()
ss = st.session_state
ss.setdefault("stage", "welcome")     # 'welcome' -> 'main'
ss.setdefault("run", 0)               # increases every time the experience is replayed

st.markdown(f"<style>{read_text('styles/style.css')}</style>", unsafe_allow_html=True)
bgs = list_files("backgrounds", IMG_EXT)
if bgs:  # optional custom background picture
    st.markdown("<style>.stApp{background-image:linear-gradient(rgba(255,245,250,.82),rgba(255,245,250,.82)),"
                f"url('{data_uri(bgs[0], 1800)}') !important;background-size:cover !important}}</style>",
                unsafe_allow_html=True)

is_owner = st.query_params.get("owner") == "1"

global_fx.render(ss.stage, ss.run)          # music, confetti, fireworks, 'I love you' button, counter

if ss.stage == "welcome":
    welcome.render_welcome()
    # hidden bridge: the gift box clicks this button for her (a visible fallback appears if that fails)
    if st.button("Enter the surprise 💖", key="enter_btn"):
        ss.stage = "main"
        st.rerun()
else:
    hero()
    cake.render_cake()
    letter.render_letter()
    surprises.render_cards()
    memories.render_gallery(is_owner)
    surprises.render_wishes()
    surprises.render_gift()
    surprises.render_dreams()
    surprises.render_quiz()
    finale.render_finale()
    if st.button("Replay the whole birthday experience 🔁", key="replay_btn"):
        ss.stage = "welcome"
        ss.run += 1
        st.rerun()

if is_owner:
    owner.owner_panel()
