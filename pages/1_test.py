import streamlit as st
from shared import QUESTIONS, RESULTS, TERM_DATA, get_img_src

stage = st.session_state.quiz_stage

if stage == "start":
    col_l, col_r = st.columns([1, 1.2], gap="large")
    with col_l:
        st.markdown("<h1 class='rec-title' style='font-size:34px; margin-bottom:10px;'>내 마음은 내가 제일 잘 알아!</h1>", unsafe_allow_html=True)
        st.write("연인이나 부모님과 다툴 때 나타나는 나의 반응을 살펴보고, 나와 닮은 기질의 친구와 딱 맞는 대화법을 찾아보세요.")
        nick = st.text_input("먼저 닉네임을 입력해 주세요", value=st.session_state.nickname, placeholder="예: 유진", max_chars=12)
        if st.button("테스트 시작하기 (10문항)", type="primary", use_container_width=True):
            if not nick.strip():
                st.warning("시작하기 전에 닉네임을 입력해 주세요!")
            else:
                st.session_state.nickname = nick.strip()
                st.session_state.q_idx = 0
                st.session_state.scores = {k: 0 for k in RESULTS}
                st.session_state.quiz_stage = "quiz"
                st.rerun()

    with col_r:
        keys = list(RESULTS.keys())
        for row_keys in [keys[:3], keys[3:]]:
            cols = st.columns(3)
            for c, k in zip(cols, row_keys):
                ch = RESULTS[k]
                src = get_img_src(ch["img"])
                with c:
                    st.markdown(f"""
                    <div class="char-card" style="background:{ch['bg']}; border-color:{ch['border']};">
                      <div class="avatar-circle"><img src="{src}" alt="{ch['name']}"/></div>
                      <div style="font-size:17px;">{ch['name']}</div>
                      <div style="font-size:14px; color:#5c5049;">{ch['short_type']}</div>
                    </div>
                    """, unsafe_allow_html=True)

elif stage == "quiz":
    idx = st.session_state.q_idx
    q = QUESTIONS[idx]
    hearts = "♥ " * (idx + 1) + "♡ " * (len(QUESTIONS) - idx - 1)

    st.markdown(f"""
    <div style="background:#fff7fa; border:2px solid #fde1ea; border-radius:20px; padding:12px 18px; display:flex; justify-content:space-between; align-items:center; margin-bottom:22px;">
      <div style="font-size:20px; color:#ff7fa4;">{hearts}</div>
      <div style="font-size:15px; color:#5c5049;">
        <span style="background:#fff0f5; color:#c75c7e; padding:3px 12px; border-radius:999px; border:1px solid #f7cddc; margin-right:8px;">{q['category']}</span>
        {idx + 1} / {len(QUESTIONS)}
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"<h2 class='rec-title' style='text-align:center; font-size:24px; margin-bottom:24px;'>{q['text']}</h2>", unsafe_allow_html=True)

    opts = st.columns(3, gap="medium")
    for c, (opt_text, opt_scores) in zip(opts, q["options"]):
        with c:
            if st.button(opt_text, key=f"q{idx}_{opt_text[:6]}", use_container_width=True):
                for char_k, pts in opt_scores.items():
                    st.session_state.scores[char_k] += pts
                if idx + 1 < len(QUESTIONS):
                    st.session_state.q_idx += 1
                else:
                    st.session_state.winner = max(st.session_state.scores, key=st.session_state.scores.get)
                    st.session_state.quiz_stage = "result"
                st.rerun()

elif stage == "result":
    winner_key = st.session_state.winner
    ch = RESULTS[winner_key]
    src = get_img_src(ch["img"])

    col_l, col_r = st.columns([1, 2.2], gap="large")
    with col_l:
        st.markdown(f"""
        <div style="background:{ch['bg']}; border:2.5px solid {ch['border']}; border-radius:22px; padding:20px 16px; text-align:center; margin-bottom:12px;">
          <div class="res-circle"><img src="{src}" alt="{ch['name']}"/></div>
          <h2 class="rec-title" style="font-size:20px; margin-bottom:6px;">{st.session_state.nickname}님의 성격유형은 '{ch['short_type']}'({ch['name']})입니다!</h2>
          <div style="font-size:15.5px; color:#5c4b42;">{ch['type']}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("감정 메모 · 대화 도우미 가기 →", type="primary", use_container_width=True):
            st.switch_page("pages/2_helper.py")
        if st.button("테스트 다시 하기", use_container_width=True):
            st.session_state.quiz_stage = "start"
            st.rerun()

    with col_r:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"""<div class="info-box"><strong>캐릭터 모습으로 보는 기질 특징</strong><p style="margin-top:6px;">{ch['reason']}</p></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="info-box"><strong>나를 위한 토닥임 한 마디</strong><p style="margin-top:6px;">{ch['tip']}</p></div>""", unsafe_allow_html=True)
        st.markdown(f"""<div class="info-box"><strong>심리 이론으로 이해하기</strong><p style="margin-top:6px;">{ch['theory']}</p></div>""", unsafe_allow_html=True)
        with st.expander("핵심 용어 한 줄 설명 보기"):
            for title, desc in TERM_DATA.values():
                st.markdown(f"- **{title}**: {desc}")

    st.markdown("---")
    st.write("다른 친구들의 성격·기질도 눌러서 확인해 보세요")
    others = [k for k in RESULTS if k != winner_key]
    ocols = st.columns(len(others))
    for c, k in zip(ocols, others):
        oc = RESULTS[k]
        with c:
            with st.expander(f"{oc['name']} ({oc['short_type']})"):
                st.write(oc["reason"])
                st.caption(oc["theory"])
