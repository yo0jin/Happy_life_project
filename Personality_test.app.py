import streamlit as st
from shared import RESULTS, inject_styles

st.set_page_config(
    page_title="내 마음은 내가 제일 잘 알아!",
    page_icon="💗",
    layout="wide",
)

inject_styles()

# 세션 상태 초기화 (페이지 이동 시에도 데이터 유지)
if "nickname" not in st.session_state:
    st.session_state.nickname = ""
if "quiz_stage" not in st.session_state:
    st.session_state.quiz_stage = "start"  # start, quiz, result
if "q_idx" not in st.session_state:
    st.session_state.q_idx = 0
if "scores" not in st.session_state:
    st.session_state.scores = {k: 0 for k in RESULTS}
if "winner" not in st.session_state:
    st.session_state.winner = None
if "memo" not in st.session_state:
    st.session_state.memo = ""

# 멀티페이지 정의 (상단 네비게이션 바)
helper_title = (
    "2. 감정 메모 · 대화 도우미"
    if st.session_state.winner
    else "2. 감정 메모 · 대화 도우미 🔒"
)

pages = [
    st.Page("pages/1_test.py", title="1. 내 마음 심리 테스트", icon="💗"),
    st.Page("pages/2_helper.py", title=helper_title, icon="📝"),
    st.Page("pages/3_about.py", title="과제 설명 보기", icon="📖"),
]

pg = st.navigation(pages, position="sidebar")
pg.run()
