import json
import streamlit as st
import streamlit.components.v1 as components
from shared import RESULTS, get_img_src

if not st.session_state.winner:
    st.warning("심리 테스트(10문항)를 먼저 완료해야 감정 메모 · 대화 도우미에 들어갈 수 있어요!")
    if st.button("1. 내 마음 심리 테스트로 이동하기", type="primary"):
        st.switch_page("pages/1_test.py")
    st.stop()

# 라디오 버튼(화났을 때, 속상할 때 등) 중앙 정렬 CSS
st.markdown("""
<style>
  div[data-testid="stRadio"] > label {
    display: flex !important;
    justify-content: center !important;
    width: 100% !important;
    text-align: center !important;
  }
  div[data-testid="stRadio"] > div[role="radiogroup"] {
    display: flex !important;
    justify-content: center !important;
    flex-wrap: wrap !important;
    gap: 8px 14px !important;
  }
</style>
""", unsafe_allow_html=True)

def get_img_style(char_key: str) -> str:
    if char_key == "kurimanju":
        return "width:100%; height:100%; object-fit:contain; transform:scale(1.38);"
    return "width:100%; height:100%; object-fit:contain;"

EXTRA_SOLUTIONS = {
    "hachiware": (
        "오해를 풀려다 내 설명만 길어지기 쉬워요. 상대가 이해한 내용을 먼저 확인한 뒤 핵심만 부드럽게 정정해 보세요.",
        "내 의도가 다르게 전달된 것 같아서 조금 아쉬웠어. 내가 진짜 하고 싶었던 말은 이 부분이야. 다시 한번 이야기해 볼까?",
    ),
    "chiikawa": (
        "상대가 나를 나쁘게 생각할까 봐 먼저 겁먹지 마세요. 내 의도를 작고 솔직한 문장으로 천천히 전해 보세요.",
        "혹시 내 말 때문에 오해가 생겼을까 봐 계속 신경 쓰였어. 널 속상하게 하려던 건 정말 아니었어.",
    ),
    "usagi": (
        "오해를 그냥 넘기면 거리가 생길 수 있어요. 길게 해명하기보다 핵심 한 줄만 담백하게 알려 주세요.",
        "그런 뜻으로 말한 건 아니었어. 오해가 있었던 것 같아서 짧게라도 내 진짜 마음을 말해 두고 싶었어.",
    ),
    "kurimanju": (
        "감정이 섞이지 않도록 차분한 타이밍에 사실과 의도를 간단히 정리해서 전해 보세요.",
        "방금 상황은 서로 전달이 조금 어긋난 것 같아. 나는 이런 의도였는데, 네가 어떻게 받아들였는지 편하게 얘기해 줄래?",
    ),
    "momonga": (
        "오해받아서 억울한 마음이 클 수 있어요. 따지듯 말하기보다 내 진심을 솔직하게 먼저 꺼내 보세요.",
        "내 진심을 몰라주는 것 같아서 속상하고 억울했어. 사실은 너랑 잘 지내고 싶어서 한 말이었어.",
    ),
    "rakko": (
        "책임감 때문에 모든 걸 내 탓으로 돌리지 말고, 서로의 입장을 차분히 확인하며 균형을 잡아 보세요.",
        "내 표현이 부족해서 오해가 생겼다면 미안해. 다만 내 의도는 이러했으니까 서로 편하게 다시 맞춰 보자.",
    ),
}

winner_key = st.session_state.winner
ch = RESULTS[winner_key]
src = get_img_src(ch["img"])
img_style = get_img_style(winner_key)

all_solutions = dict(ch["solutions"])
all_solutions["오해가 생겼을 때"] = EXTRA_SOLUTIONS[winner_key]

col_l, col_r = st.columns([1.05, 1.1], gap="large")
with col_l:
    badge_html = (
        f'<div style="display:flex; align-items:center; gap:14px; background:{ch["bg"]}; '
        f'border:2.5px solid {ch["border"]}; border-radius:20px; padding:14px 18px; margin-bottom:14px;">'
        f'<div class="badge-circle"><img src="{src}" alt="{ch["name"]}" style="{img_style}"/></div>'
        f'<div style="flex:1; text-align:center;">'
        f'<div class="rec-title" style="font-size:18px; line-height:1.35; margin-bottom:4px;">'
        f'{st.session_state.nickname}님의 성격유형<br/>{ch["short_type"]} ({ch["name"]})'
        f'</div>'
        f'<div style="font-size:14px; color:#5c5049; text-align:center;">{ch["type"]}</div>'
        f'</div></div>'
    )
    st.markdown(badge_html, unsafe_allow_html=True)

    emo = st.radio("지금 어떤 감정이 드나요?", list(all_solutions.keys()), horizontal=True)
    tip, quote = all_solutions[emo]

    sol_html = (
        f'<div class="sol-box">'
        f'<strong>{st.session_state.nickname}님({ch["name"]} 기질) · 직후에는 이렇게 해 보세요</strong>'
        f'<p style="margin-top:6px; margin-bottom:0;">{tip}</p>'
        f'</div>'
    )
    st.markdown(sol_html, unsafe_allow_html=True)

    # 분홍 점선 박스 안에 글씨체 통일 + 줄바꿈 + 원클릭 복사 버튼
    clean_quote = quote.strip("“”")
    js_quote = json.dumps(clean_quote, ensure_ascii=False)
    copy_box_html = f"""
    <style>
      @font-face {{
        font-family: 'NanumSquareRound';
        src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_two@1.0/NanumSquareRound.woff') format('woff');
      }}
      body {{
        margin: 0;
        padding: 0;
        font-family: 'NanumSquareRound', sans-serif;
        background: transparent;
      }}
      .quote-card {{
        background: #fff8fb;
        border: 2px dashed #f5b8cb;
        border-radius: 18px;
        padding: 14px 16px;
        box-sizing: border-box;
      }}
      .quote-title {{
        font-size: 14.5px;
        font-weight: bold;
        color: #332b26;
        margin-bottom: 6px;
      }}
      .quote-text {{
        font-size: 14.5px;
        line-height: 1.55;
        color: #332b26;
        word-break: keep-all;
        margin: 0 0 10px 0;
      }}
      .copy-btn {{
        width: 100%;
        background: #ffffff;
        border: 1.5px solid #f2a7be;
        color: #b84b6e;
        border-radius: 12px;
        padding: 7px 12px;
        font-family: 'NanumSquareRound', sans-serif;
        font-size: 13.5px;
        font-weight: bold;
        cursor: pointer;
        transition: background 0.15s;
      }}
      .copy-btn:hover {{
        background: #ffeef4;
      }}
    </style>
    <div class="quote-card">
      <div class="quote-title">기분 안 나쁘게 솔직하게 말하는 예시</div>
      <p class="quote-text">“{clean_quote}”</p>
      <button class="copy-btn" id="copyBtn" onclick="copyText()">📋 문장 복사하기</button>
    </div>
    <script>
      function copyText() {{
        const text = {js_quote};
        navigator.clipboard.writeText(text).then(() => {{
          const btn = document.getElementById('copyBtn');
          btn.innerText = '✅ 복사 완료!';
          setTimeout(() => {{ btn.innerText = '📋 문장 복사하기'; }}, 1500);
        }});
      }}
    </script>
    """
    components.html(copy_box_html, height=165)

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
        st.switch_page("pages/1_test.py")import streamlit as st
from shared import RESULTS, get_img_src

if not st.session_state.winner:
    st.warning("심리 테스트(10문항)를 먼저 완료해야 감정 메모 · 대화 도우미에 들어갈 수 있어요!")
    if st.button("1. 내 마음 심리 테스트로 이동하기", type="primary"):
        st.switch_page("pages/1_test.py")
    st.stop()

# 라디오 버튼(화났을 때, 속상할 때 등) 중앙 정렬 CSS
st.markdown("""
<style>
  div[data-testid="stRadio"] > label {
    display: flex !important;
    justify-content: center !important;
    width: 100% !important;
    text-align: center !important;
  }
  div[data-testid="stRadio"] > div[role="radiogroup"] {
    display: flex !important;
    justify-content: center !important;
    flex-wrap: wrap !important;
    gap: 8px 14px !important;
  }
</style>
""", unsafe_allow_html=True)

def get_img_style(char_key: str) -> str:
    if char_key == "kurimanju":
        return "width:100%; height:100%; object-fit:contain; transform:scale(1.38);"
    return "width:100%; height:100%; object-fit:contain;"

EXTRA_SOLUTIONS = {
    "hachiware": (
        "오해를 풀려다 내 설명만 길어지기 쉬워요. 상대가 이해한 내용을 먼저 확인한 뒤 핵심만 부드럽게 정정해 보세요.",
        "내 의도가 다르게 전달된 것 같아서 조금 아쉬웠어. 내가 진짜 하고 싶었던 말은 이 부분이야. 다시 한번 이야기해 볼까?",
    ),
    "chiikawa": (
        "상대가 나를 나쁘게 생각할까 봐 먼저 겁먹지 마세요. 내 의도를 작고 솔직한 문장으로 천천히 전해 보세요.",
        "혹시 내 말 때문에 오해가 생겼을까 봐 계속 신경 쓰였어. 널 속상하게 하려던 건 정말 아니었어.",
    ),
    "usagi": (
        "오해를 그냥 넘기면 거리가 생길 수 있어요. 길게 해명하기보다 핵심 한 줄만 담백하게 알려 주세요.",
        "그런 뜻으로 말한 건 아니었어. 오해가 있었던 것 같아서 짧게라도 내 진짜 마음을 말해 두고 싶었어.",
    ),
    "kurimanju": (
        "감정이 섞이지 않도록 차분한 타이밍에 사실과 의도를 간단히 정리해서 전해 보세요.",
        "방금 상황은 서로 전달이 조금 어긋난 것 같아. 나는 이런 의도였는데, 네가 어떻게 받아들였는지 편하게 얘기해 줄래?",
    ),
    "momonga": (
        "오해받아서 억울한 마음이 클 수 있어요. 따지듯 말하기보다 내 진심을 솔직하게 먼저 꺼내 보세요.",
        "내 진심을 몰라주는 것 같아서 속상하고 억울했어. 사실은 너랑 잘 지내고 싶어서 한 말이었어.",
    ),
    "rakko": (
        "책임감 때문에 모든 걸 내 탓으로 돌리지 말고, 서로의 입장을 차분히 확인하며 균형을 잡아 보세요.",
        "내 표현이 부족해서 오해가 생겼다면 미안해. 다만 내 의도는 이러했으니까 서로 편하게 다시 맞춰 보자.",
    ),
}

winner_key = st.session_state.winner
ch = RESULTS[winner_key]
src = get_img_src(ch["img"])
img_style = get_img_style(winner_key)

all_solutions = dict(ch["solutions"])
all_solutions["오해가 생겼을 때"] = EXTRA_SOLUTIONS[winner_key]

col_l, col_r = st.columns([1.05, 1.1], gap="large")
with col_l:
    # 상단 배지: 이름 끊김 없이 두 줄로 깔끔하게 중앙 정렬 + 레코체
    badge_html = (
        f'<div style="display:flex; align-items:center; gap:14px; background:{ch["bg"]}; '
        f'border:2.5px solid {ch["border"]}; border-radius:20px; padding:14px 18px; margin-bottom:14px;">'
        f'<div class="badge-circle"><img src="{src}" alt="{ch["name"]}" style="{img_style}"/></div>'
        f'<div style="flex:1; text-align:center;">'
        f'<div class="rec-title" style="font-size:18px; line-height:1.35; margin-bottom:4px;">'
        f'{st.session_state.nickname}님의 성격유형<br/>{ch["short_type"]} ({ch["name"]})'
        f'</div>'
        f'<div style="font-size:14px; color:#5c5049; text-align:center;">{ch["type"]}</div>'
        f'</div></div>'
    )
    st.markdown(badge_html, unsafe_allow_html=True)

    emo = st.radio("지금 어떤 감정이 드나요?", list(all_solutions.keys()), horizontal=True)
    tip, quote = all_solutions[emo]

    sol_html = (
        f'<div class="sol-box">'
        f'<strong>{st.session_state.nickname}님({ch["name"]} 기질) · 직후에는 이렇게 해 보세요</strong>'
        f'<p style="margin-top:6px; margin-bottom:0;">{tip}</p>'
        f'</div>'
    )
    st.markdown(sol_html, unsafe_allow_html=True)

    # 분홍 점선 네모 박스 안에 글씨체 통일 + 줄바꿈 깔끔하게 표시
    clean_quote = quote.strip("“”")
    quote_html = (
        f'<div class="quote-box">'
        f'<strong>기분 안 나쁘게 솔직하게 말하는 예시</strong>'
        f'<p style="margin-top:8px; margin-bottom:0; font-size:15px; line-height:1.6; color:#332b26; word-break:keep-all;">“{clean_quote}”</p>'
        f'</div>'
    )
    st.markdown(quote_html, unsafe_allow_html=True)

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
