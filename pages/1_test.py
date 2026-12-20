import streamlit as st
from shared import QUESTIONS, RESULTS, TERM_DATA, get_img_src

if "selected_term" not in st.session_state:
    st.session_state.selected_term = None
if "selected_other" not in st.session_state:
    st.session_state.selected_other = None
if "selected_other_term" not in st.session_state:
    st.session_state.selected_other_term = None

# 핵심 용어를 본문 안에서 형광펜+굵게 강조해 주는 함수
def highlight_terms(text: str, terms: list[str]) -> str:
    highlighted = text
    for t in terms:
        highlighted = highlighted.replace(
            t,
            f"<span style='background:#fff3b8; border:1px solid #f2d98a; border-radius:6px; padding:1px 6px; font-weight:bold; color:#332b26; white-space:nowrap;'>{t}</span>"
        )
    return highlighted

# 쿠리만쥬처럼 여백이 큰 이미지만 살짝 확대해 다른 친구들과 크기 맞추기
def get_img_style(char_key: str) -> str:
    if char_key == "kurimanju":
        return "width:100%; height:100%; object-fit:contain; transform:scale(1.38);"
    return "width:100%; height:100%; object-fit:contain;"

stage = st.session_state.quiz_stage

if stage == "start":
    col_l, col_r = st.columns([1.15, 1.2], gap="large")
    with col_l:
        st.markdown(
            "<div class='rec-title' style='font-size:25px; margin-bottom:10px; line-height:1.3; white-space:nowrap;'>내 마음은 내가 제일 잘 알아!</div>",
            unsafe_allow_html=True,
        )
        st.write("연인이나 부모님과 다툴 때 나타나는 나의 반응을 살펴보고, 나와 닮은 기질의 친구와 딱 맞는 대화법을 찾아보세요.")
        nick = st.text_input("먼저 닉네임을 입력해 주세요", value=st.session_state.nickname, placeholder="예: 유진", max_chars=12)
        if st.button("테스트 시작하기 (10문항)", type="primary", use_container_width=True):
            if not nick.strip():
                st.warning("시작하기 전에 닉네임을 입력해 주세요!")
            else:
                st.session_state.nickname = nick.strip()
                st.session_state.q_idx = 0
                st.session_state.scores = {k: 0 for k in RESULTS}
                st.session_state.selected_term = None
                st.session_state.selected_other = None
                st.session_state.selected_other_term = None
                st.session_state.quiz_stage = "quiz"
                st.rerun()

    with col_r:
        keys = list(RESULTS.keys())
        for row_keys in [keys[:3], keys[3:]]:
            cols = st.columns(3)
            for c, k in zip(cols, row_keys):
                ch = RESULTS[k]
                src = get_img_src(ch["img"])
                img_style = get_img_style(k)
                with c:
                    card_html = (
                        f'<div class="char-card" style="background:{ch["bg"]}; border-color:{ch["border"]};">'
                        f'<div class="avatar-circle"><img src="{src}" alt="{ch["name"]}" style="{img_style}"/></div>'
                        f'<div class="rec-title" style="font-size:16px; margin-bottom:2px;">{ch["name"]}</div>'
                        f'<div style="font-size:13.5px; color:#5c5049;">{ch["short_type"]}</div>'
                        f'</div>'
                    )
                    st.markdown(card_html, unsafe_allow_html=True)

elif stage == "quiz":
    idx = st.session_state.q_idx
    q = QUESTIONS[idx]

    stars_html = ""
    for i in range(len(QUESTIONS)):
        if i <= idx:
            stars_html += '<span style="font-size:26px; line-height:1; color:#ffd43b; text-shadow:0 1px 2px rgba(200,150,0,0.25);">★</span>'
        else:
            stars_html += '<span style="font-size:26px; line-height:1; color:#e6d5dc;">☆</span>'

    bar_html = (
        f'<div style="background:#fff7fa; border:2px solid #fde1ea; border-radius:20px; '
        f'padding:12px 18px; display:flex; justify-content:space-between; align-items:center; '
        f'flex-wrap:wrap; gap:10px; margin-bottom:22px;">'
        f'<div style="display:flex; align-items:center; gap:6px;">{stars_html}</div>'
        f'<div style="font-size:14.5px; color:#5c5049;">'
        f'<span style="background:#fff0f5; color:#c75c7e; padding:3px 12px; border-radius:999px; '
        f'border:1px solid #f7cddc; margin-right:8px;">{q["category"]}</span>'
        f'{idx + 1} / {len(QUESTIONS)}'
        f'</div></div>'
    )
    st.markdown(bar_html, unsafe_allow_html=True)

    st.markdown(f"<div class='rec-title' style='text-align:center; font-size:23px; margin-bottom:22px; width:100%;'>{q['text']}</div>", unsafe_allow_html=True)

    for opt_i, (opt_text, opt_scores) in enumerate(q["options"], start=1):
        if st.button(f"{opt_i}. {opt_text}", key=f"q{idx}_{opt_i}", use_container_width=True):
            for char_k, pts in opt_scores.items():
                st.session_state.scores[char_k] += pts
            if idx + 1 < len(QUESTIONS):
                st.session_state.q_idx += 1
            else:
                st.session_state.winner = max(st.session_state.scores, key=st.session_state.scores.get)
                st.session_state.quiz_stage = "result"
            st.rerun()

elif stage == "result":
    # 표시하신 빨간 영역처럼 위쪽 적당한 여백 + 아래 핵심 용어 박스까지 여유 있게 보이도록 조정
    st.markdown("""
    <style>
      .block-container {
        padding-top: 4.5rem !important;
        padding-bottom: 3rem !important;
        justify-content: flex-start !important;
      }
    </style>
    """, unsafe_allow_html=True)

    winner_key = st.session_state.winner
    ch = RESULTS[winner_key]
    src = get_img_src(ch["img"])
    res_style = get_img_style(winner_key)

    col_l, col_r = st.columns([1, 1.8], gap="medium")
    with col_l:
        result_card_html = (
            f'<div style="background:{ch["bg"]}; border:2.5px solid {ch["border"]}; '
            f'border-radius:22px; padding:22px 14px; text-align:center; margin-bottom:10px;">'
            f'<div class="res-circle"><img src="{src}" alt="{ch["name"]}" style="{res_style}"/></div>'
            f'<div class="rec-title" style="font-size:19px; line-height:1.45; margin-bottom:6px; '
            f'text-align:center; width:100%; padding:0;">'
            f'{st.session_state.nickname}님의 성격유형은<br/>\'{ch["short_type"]}\'({ch["name"]})입니다!'
            f'</div>'
            f'<div style="font-size:14.5px; color:#5c4b42; text-align:center;">{ch["type"]}</div>'
            f'</div>'
        )
        st.markdown(result_card_html, unsafe_allow_html=True)
        if st.button("감정 메모 · 대화 도우미 가기 →", type="primary", use_container_width=True):
            st.switch_page("pages/2_helper.py")
        if st.button("테스트 다시 하기", use_container_width=True):
            st.session_state.quiz_stage = "start"
            st.rerun()

    with col_r:
        top_boxes_html = (
            f'<div style="display:flex; gap:12px; align-items:stretch; margin-bottom:12px;">'
            f'<div class="info-box" style="flex:1; margin-bottom:0; display:flex; flex-direction:column;">'
            f'<strong>캐릭터 모습으로 보는 기질 특징</strong>'
            f'<p style="margin-top:6px; margin-bottom:0;">{ch["reason"]}</p>'
            f'</div>'
            f'<div class="info-box" style="flex:1; margin-bottom:0; display:flex; flex-direction:column;">'
            f'<strong>나를 위한 토닥임 한 마디</strong>'
            f'<p style="margin-top:6px; margin-bottom:0;">{ch["tip"]}</p>'
            f'</div>'
            f'</div>'
        )
        st.markdown(top_boxes_html, unsafe_allow_html=True)

        highlighted_theory = highlight_terms(ch["theory"], ch["terms"])
        st.markdown(f'<div class="info-box"><strong>심리 이론으로 이해하기</strong><p style="margin-top:6px; margin-bottom:0;">{highlighted_theory}</p></div>', unsafe_allow_html=True)

        st.markdown("<div style='font-size:13.5px; color:#5c5049; margin-bottom:4px;'>핵심 용어를 눌러 보세요:</div>", unsafe_allow_html=True)
        tcols = st.columns(len(ch["terms"]))
        for tc, term in zip(tcols, ch["terms"]):
            with tc:
                if st.button(f"📌 {term}", key=f"term_{term}", use_container_width=True):
                    st.session_state.selected_term = None if st.session_state.selected_term == term else term

        if st.session_state.selected_term in ch["terms"]:
            t_name = st.session_state.selected_term
            st.markdown(f'<div class="term-desc-box"><strong>{t_name}</strong>: {TERM_DATA[t_name]}</div>', unsafe_allow_html=True)

    st.markdown("<hr style='margin:16px 0 12px; border:none; border-top:1px solid #e6ddd5;'/>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:14.5px; margin-bottom:8px;'>다른 친구들의 성격·기질도 눌러서 확인해 보세요</div>", unsafe_allow_html=True)
    others = [k for k in RESULTS if k != winner_key]
    ocols = st.columns(len(others))
    for c, k in zip(ocols, others):
        oc = RESULTS[k]
        with c:
            if st.button(f"{oc['name']} ({oc['short_type']})", key=f"other_{k}", use_container_width=True):
                if st.session_state.selected_other == k:
                    st.session_state.selected_other = None
                    st.session_state.selected_other_term = None
                else:
                    st.session_state.selected_other = k
                    st.session_state.selected_other_term = None

    if st.session_state.selected_other and st.session_state.selected_other != winner_key:
        oc_key = st.session_state.selected_other
        oc = RESULTS[oc_key]
        osrc = get_img_src(oc["img"])
        o_style = get_img_style(oc_key)
        o_theory = highlight_terms(oc["theory"], oc["terms"])
        other_box_html = (
            f'<div style="background:{oc["bg"]}; border:2.5px solid {oc["border"]}; border-radius:20px; '
            f'padding:16px 18px; margin-top:10px; display:flex; align-items:center; gap:16px;">'
            f'<div class="badge-circle" style="width:70px; height:70px;"><img src="{osrc}" alt="{oc["name"]}" style="{o_style}"/></div>'
            f'<div>'
            f'<div style="font-size:16.5px; font-weight:bold; margin-bottom:4px;">{oc["name"]} · {oc["type"]}</div>'
            f'<div style="font-size:14px; margin-bottom:4px;">{oc["reason"]}</div>'
            f'<div style="font-size:13.5px; color:#524740;">{o_theory}</div>'
            f'</div></div>'
        )
        st.markdown(other_box_html, unsafe_allow_html=True)

        st.markdown("<div style='font-size:13px; color:#5c5049; margin:8px 0 4px;'>핵심 용어를 눌러 한 줄 설명을 확인하세요:</div>", unsafe_allow_html=True)
        otcols = st.columns(len(oc["terms"]))
        for tc, term in zip(otcols, oc["terms"]):
            with tc:
                if st.button(f"📌 {term}", key=f"other_term_{oc_key}_{term}", use_container_width=True):
                    st.session_state.selected_other_term = None if st.session_state.selected_other_term == term else term

        if st.session_state.selected_other_term in oc["terms"]:
            ot_name = st.session_state.selected_other_term
            st.markdown(f'<div class="term-desc-box"><strong>{ot_name}</strong>: {TERM_DATA[ot_name]}</div>', unsafe_allow_html=True)
