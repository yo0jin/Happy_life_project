import streamlit as st

st.markdown("<h1 class='rec-title' style='font-size:30px; margin-bottom:14px;'>과제 기획 및 이론 안내</h1>", unsafe_allow_html=True)

t1, t2, t3 = st.tabs(["앱 소개", "적용 이론 (2종)", "사회복지 연관성"])
with t1:
    st.markdown("""
    <div class="info-box">
      연인이나 부모님 등 가까운 사람과 갈등이 생겼을 때 자신의 감정과 대처 기질을 부담 없이 점검하고,
      직후에 감정을 정리해 상대를 존중하며 솔직하게 대화할 수 있도록 제작한 자가 이해·소통 지원 앱입니다.
    </div>
    """, unsafe_allow_html=True)

with t2:
    st.markdown("""
    <div class="info-box">
      <ul>
        <li><span class="u-line">존 볼비의 애착 이론</span>: 가까운 사람과의 정서적 유대 경험을 바탕으로 형성된 대처 패턴(안정형, 불안형, 회피형)을 설명합니다.</li>
        <li><span class="u-line">에릭 번의 교류분석 자아상태 이론</span>: 대화할 때 작동하는 마음 상태를 어른 자아(현실 조율), 부모 자아(돌봄·보호), 어린이 자아(솔직함·눈치 보기)로 나누어 봅니다.</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

with t3:
    st.markdown("""
    <div class="info-box">
      함께 행복한 세상을 만들기 위해서는 본인의 감정과 행동 패턴을 알아차리는 <span class="u-line">자기 인식</span>과 건강한 의사소통 기술이 매우 중요합니다.
      이 테스트와 메모장은 친근한 캐릭터를 활용해 자신의 애착 경향을 편하게 파악하고, <span class="u-line">나-전달법</span> 기반의 대화를 연습하도록 돕는 도구로서 갈등 예방과 일상 속 정신건강 증진에 기여할 수 있습니다.
    </div>
    """, unsafe_allow_html=True)
