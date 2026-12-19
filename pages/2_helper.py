import streamlit as st
from shared import RESULTS, get_img_src

if not st.session_state.winner:
    st.warning("심리 테스트(10문항)를 먼저 완료해야 감정 메모 · 대화 도우미에 들어갈 수 있어요!")
    if st.button("1. 내 마음 심리 테스트로 이동하기", type="primary"):
        st.switch_page("pages/1_test.py")
    st.stop()

ch = RESULTS[st.session_state.winner]
src = get_img_src(ch["img"])

col_l, col_r = st.columns([1, 1.1], gap="large")
with col_l:
    st.markdown(f"""
    <div style="display:flex; align-items:center; gap:14px; background:{ch['bg']}; border:2px solid {ch['border']}; border-radius:20px; padding:12px 16px; margin-bottom:14px;">
      <div class="badge-circle"><img src="{src}" alt="{ch['name']}"/></div>
      <div>
        <div style="font-size:17px;">{st.session_state.nickname}님의 성격유형: {ch['short_type']} ({ch['name']})</div>
        <div style="font-size:14.5px; color:#5c5049;">{ch['type']}</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    emo = st.radio("지금 어떤 감정이 드나요?", list(ch["solutions"].keys()), horizontal=True)
    tip, quote = ch["solutions"][emo]

    st.markdown(f"""
    <div class="sol-box">
      <strong>{st.session_state.nickname}님({ch['name']} 기질) · 직후에는 이렇게 해 보세요</strong>
      <p style="margin-top:6px;">{tip}</p>
    </div>
    <div class="quote-box">
      <strong>기분 안 나쁘게 솔직하게 말하는 예시</strong>
      <p style="margin-top:6px;">{quote}</p>
    </div>
    """, unsafe_allow_html=True)

with col_r:
    st.markdown("**내 감정 솔직하게 적어 두는 메모장**")
    memo_text = st.text_area(
        "메모장",
        value=st.session_state.memo,
        height=240,
        placeholder="지금 어떤 일이 있었고, 어떤 마음이 들었는지 편하게 적어 보세요.",
        label_visibility="collapsed",
    )
    b1, b2 = st.columns(2)
    with b1:
        if st.button("메모 저장하기", type="primary", use_container_width=True):
            st.session_state.memo = memo_text
            st.success("내 마음 메모가 저장되었어요!")
    with b2:
        if st.button("메모 비우기", use_container_width=True):
            st.session_state.memo = ""
            st.rerun()

    if st.button("← 내 결과 화면 다시 보기", use_container_width=True):
        st.session_state.quiz_stage = "result"
        st.switch_page("pages/1_test.py")
