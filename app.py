from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Warpfoot", layout="wide")
st.markdown(
    "<style>.block-container{padding:.5rem;max-width:100%}iframe{height:calc(100vh - 1rem)!important;height:calc(100dvh - 1rem)!important}"
    "header,footer,#MainMenu{display:none!important}</style>",
    unsafe_allow_html=True,
)

game = (Path(__file__).parent / "game.html").read_text(encoding="utf-8")
head = '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
st.iframe(head + game, height=640)
