import streamlit as st
from shared import inject_styles

st.set_page_config(
    page_title="내 마음은 내가 제일 잘 알아!",
    page_icon="💗",
    layout="wide",
    initial_sidebar_state="auto",
)

inject_styles()

if "quiz_stage" not in st.session_state:
    st.session_state.quiz_stage = "start"
if "nickname" not in st.session_state:
    st.session_state.nickname = ""
if "q_idx" not in st.session_state:
    st.session_state.q_idx = 0
if "scores" not in st.session_state:
    st.session_state.scores = {}
if "winner" not in st.session_state:
    st.session_state.winner = None
if "memo" not in st.session_state:
    st.session_state.memo = ""

pg = st.navigation(
    [
        st.Page("pages/1_test.py", title="1. 내 마음 심리 테스트", icon="💗"),
        st.Page("pages/2_helper.py", title="2. 감정 메모 · 대화 도우미", icon="💌"),
        st.Page("pages/3_about.py", title="3. 교수님 설명 · 과제 안내", icon="📘"),
    ],
    position="sidebar",
)
pg.run()
