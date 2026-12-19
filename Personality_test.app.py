import base64
from pathlib import Path
import streamlit as st

st.set_page_config(
    page_title="내 마음은 내가 제일 잘 알아!",
    page_icon="💗",
    layout="wide",
)

# ---------- 유틸: 로컬 이미지를 base64 Data URI로 변환 ----------
def get_img_src(filename: str) -> str:
    img_path = Path(__file__).parent / filename
    if img_path.exists():
        data = base64.b64encode(img_path.read_bytes()).decode("utf-8")
        return f"data:image/png;base64,{data}"
    return ""

# ---------- 데이터 ----------
TERM_DATA = {
    "stable": ("안정형 (애착 유형)", "상대와의 갈등을 두려워하지 않고 감정을 차분히 표현하며 대화로 해결하려는 유형입니다."),
    "anxious": ("불안형 (애착 유형)", "상대가 멀어질까 봐 마음이 쉽게 불안해지며 애정과 안심을 자주 확인하고 싶어 하는 유형입니다."),
    "avoidant": ("회피형 (애착 유형)", "감정적으로 부딪치는 것이 부담스러워 혼자만의 공간으로 거리를 두려 하는 유형입니다."),
    "adult": ("어른 자아 (교류분석)", "감정에 휩쓸리지 않고 현재 상황을 객관적으로 살펴 차분하게 조율하는 마음 상태입니다."),
    "parent": ("부모 자아 (교류분석)", "상대를 돌보고 보호하거나 옳고 그름의 기준을 세워 이끄는 마음 상태입니다."),
    "child": ("어린이 자아 (교류분석)", "기쁨·서운함 등 솔직한 감정을 드러내거나 주변의 눈치를 보며 반응하는 마음 상태입니다."),
}

QUESTIONS = [
    {
        "category": "갈등 직후 반응",
        "text": "연인이나 부모님과 다툰 직후, 나의 첫 번째 반응은?",
        "options": [
            ("감정을 잠시 정리한 뒤 차분하게 대화로 풀려 한다.", {"hachiware": 2, "rakko": 1}),
            ("상대가 나를 싫어하게 될까 봐 계속 마음이 쓰이고 눈치가 보인다.", {"chiikawa": 2, "momonga": 1}),
            ("지금 당장 부딪치기 싫어서 혼자만의 공간으로 물러나고 싶다.", {"usagi": 2, "kurimanju": 1}),
        ],
    },
    {
        "category": "연락 및 거리감",
        "text": "상대방의 답장이 평소보다 오래 오지 않을 때 나는?",
        "options": [
            ("바쁜 일이 있겠거니 하고 내 할 일을 하며 편하게 기다린다.", {"kurimanju": 2, "hachiware": 1}),
            ("내가 뭔가 실수했나 싶어 대화창을 자주 확인하게 된다.", {"chiikawa": 2, "momonga": 1}),
            ("딱히 신경 쓰지 않거나, 나도 내 페이스대로 천천히 답장한다.", {"usagi": 2, "kurimanju": 1}),
        ],
    },
    {
        "category": "위로 방식",
        "text": "힘든 일이 생겼을 때 내가 가장 바라는 상대의 태도는?",
        "options": [
            ("내 이야기를 잘 들어주고 함께 현실적인 방법을 찾아주는 것", {"hachiware": 2, "rakko": 1}),
            ("언제나 내 편이라고 따뜻하게 말로 확인해 주고 안아 주는 것", {"momonga": 2, "chiikawa": 1}),
            ("꼬치꼬치 묻지 않고 조용히 혼자 쉴 수 있게 배려해 주는 것", {"kurimanju": 2, "usagi": 1}),
        ],
    },
    {
        "category": "서운함 대처",
        "text": "가까운 사람이 나에게 서운했다고 말할 때 나는?",
        "options": [
            ("어디서 서운했는지 먼저 묻고 내 의도도 차분하게 설명한다.", {"rakko": 2, "hachiware": 1}),
            ("미안함이 커져서 내 감정은 숨기고 무조건 맞춰 주려 한다.", {"chiikawa": 2, "hachiware": 1}),
            ("말이 길어지는 게 부담스러워 화제를 돌리거나 말을 아낀다.", {"usagi": 2, "kurimanju": 1}),
        ],
    },
    {
        "category": "애정 표현",
        "text": "평소 마음을 표현하는 나의 스타일은?",
        "options": [
            ("고마움이나 미안함을 말로 솔직하고 다정하게 전한다.", {"hachiware": 2, "rakko": 1}),
            ("상대에게 얼마나 소중한지 자주 확인하고 적극적으로 표현한다.", {"momonga": 2, "chiikawa": 1}),
            ("말로 길게 하기보다 행동으로 툭 챙겨 주고 선을 지킨다.", {"kurimanju": 2, "usagi": 1}),
        ],
    },
    {
        "category": "감정 해소",
        "text": "마음이 크게 상했을 때 내가 풀리는 방식은?",
        "options": [
            ("상대와 오해를 풀며 대화를 마무리하면 금방 괜찮아진다.", {"hachiware": 2, "rakko": 1}),
            ("상대가 먼저 다가와 다정하게 반응해 주어야 마음이 놓인다.", {"momonga": 2, "chiikawa": 1}),
            ("좋아하는 음식·취미로 혼자 기분을 환기해야 풀린다.", {"kurimanju": 2, "usagi": 1}),
        ],
    },
    {
        "category": "책임과 역할",
        "text": "가까운 사람이 위기나 고민에 빠졌을 때 나의 행동은?",
        "options": [
            ("내가 먼저 나서서 든든하게 방향을 잡아 주고 지켜 주려 한다.", {"rakko": 2, "hachiware": 1}),
            ("함께 걱정하며 상대의 감정에 크게 이입해 마음이 무거워진다.", {"chiikawa": 2, "momonga": 1}),
            ("필요한 것만 담백하게 돕고 각자의 시간은 존중한다.", {"kurimanju": 2, "usagi": 1}),
        ],
    },
    {
        "category": "관계의 기대",
        "text": "내가 가장 중요하게 생각하는 관계의 모습은?",
        "options": [
            ("서로 솔직하게 소통하며 안정감을 느낄 수 있는 관계", {"hachiware": 2, "rakko": 1}),
            ("나를 특별하게 아껴 주고 늘 관심과 애정을 보여 주는 관계", {"momonga": 2, "chiikawa": 1}),
            ("서로의 자유와 개인 시간을 구속하지 않는 편안한 관계", {"usagi": 2, "kurimanju": 1}),
        ],
    },
    {
        "category": "내면의 두려움",
        "text": "관계에서 가장 부담스럽거나 두려운 순간은?",
        "options": [
            ("내 진심이 오해받고 대화가 단절되는 상황", {"hachiware": 1, "rakko": 2}),
            ("상대가 나에게 실망하거나 멀어질 것 같은 느낌", {"chiikawa": 2, "momonga": 1}),
            ("내 개인 영역이 침범당하거나 과한 기대를 받는 상황", {"usagi": 2, "kurimanju": 1}),
        ],
    },
    {
        "category": "화해의 신호",
        "text": "다툰 뒤 화해하고 싶을 때 내가 주로 쓰는 방법은?",
        "options": [
            ("“아까 내가 이랬던 건…” 하며 먼저 솔직한 대화를 꺼낸다.", {"rakko": 2, "hachiware": 1}),
            ("작은 칭찬이나 귀여운 표현으로 상대의 반응을 슬쩍 살핀다.", {"momonga": 2, "chiikawa": 1}),
            ("어색하지 않게 먹을 것이나 일상을 공유하며 자연스럽게 넘어간다.", {"kurimanju": 2, "usagi": 1}),
        ],
    },
]

RESULTS = {
    "hachiware": {
        "name": "하치와레", "short_type": "안정형", "img": "hachiware.png",
        "bg": "#e8f1fd", "border": "#9dc2f5",
        "type": "안정형 · 솔직하고 다정한 소통가",
        "reason": "어려운 상황에서도 긍정적으로 버티고, 친구의 감정을 살뜰히 살피며 말로 다정하게 소통하는 모습에서 안정적인 기질이 드러나요.",
        "theory": "이 이론들을 적용하면, 하치와레는 안정 애착과 상황을 조율하는 어른 자아·돌보는 부모 자아가 고르게 발달한 유형이에요.",
        "tip": "타인을 배려하는 마음이 큰 만큼, 스스로 지칠 때는 “오늘은 조금 힘들어”라고 솔직하게 기대 보세요.",
        "solutions": {
            "화났을 때": ("상대 입장도 잘 알지만, 꾹 참기보다 숨을 세 번 고르고 “내가 화가 난 이유”를 한 문장으로 정리해 보세요.", "“아까 그 일 때문에 내가 마음이 좀 상하고 화가 났어. 서로 오해 쌓이기 전에 내 얘기도 잠깐만 들어 줄 수 있어?”"),
            "속상할 때": ("괜찮은 척 웃으며 넘기지 말고, 내가 지금 어떤 위로가 필요한지 다정하게 먼저 말해 보세요.", "“괜찮은 척하려 했는데 사실 조금 속상했어. 지금 잠깐만 내 이야기 들어 주고 응원해 주면 힘이 날 것 같아.”"),
            "서운할 때": ("서운함을 크게 키우기 전에 “다음엔 이렇게 해 주면 좋겠다”라는 바람으로 바꿔 전해 보세요.", "“내가 기대했던 부분이랑 달라서 살짝 서운했어. 다음에는 미리 한마디만 해 주면 훨씬 마음 편할 것 같아.”"),
            "지치고 부담될 때": ("항상 긍정적으로 버티지 않아도 돼요. 잠시 쉬어 가고 싶다는 신호를 솔직하게 보내세요.", "“오늘은 내 에너지가 조금 바닥났어. 잘 얘기하고 싶으니까 잠깐만 쉬었다가 다시 이야기해도 될까?”"),
        },
    },
    "chiikawa": {
        "name": "치이카와", "short_type": "불안형", "img": "chiikawa.png",
        "bg": "#ffeff4", "border": "#f9b5ca",
        "type": "불안형 · 마음이 여린 배려가",
        "reason": "작은 일에도 긴장하고 눈물을 보이면서도 소중한 친구를 지키려 용기를 내는 모습에서 민감하고 정이 깊은 기질이 나타나요.",
        "theory": "이 이론들을 적용하면, 치이카와는 불안 애착과 주변 눈치를 보며 맞추려는 순응하는 어린이 자아의 비중이 높은 편이에요.",
        "tip": "상대의 침묵을 거절로 단정 짓지 말고, “상대가 지금 피곤하거나 바쁠 수 있어”라고 한 번 더 여유 있게 생각해 보세요.",
        "solutions": {
            "화났을 때": ("화난 마음을 숨기고 혼자 앓으면 더 불안해져요. “내 탓인가?”는 내려놓고 내 감정을 작게라도 표현해 보세요.", "“이런 말 하면 불편할까 봐 망설였는데, 아까는 솔직히 조금 화가 났어. 잘 지내고 싶어서 용기 내서 말해 봐.”"),
            "속상할 때": ("눈물이 나거나 마음이 철렁할 때는 억지로 숨기지 말고 따뜻한 물 한 잔 마신 뒤 차근히 전해 보세요.", "“아까 말투가 조금 차갑게 느껴져서 나도 모르게 속상했어. 혹시 내가 오해한 걸까 봐 물어보고 싶었어.”"),
            "서운할 때": ("상대가 나를 싫어할까 먼저 단정 짓지 말고, 내가 느낀 서운함 자체에만 집중해 보세요.", "“요즘 서로 바빠서 그런지 나 혼자 조금 서운하게 느껴졌나 봐. 네가 소중한 사람이라서 솔직히 말해 보고 싶었어.”"),
            "지치고 부담될 때": ("눈치 보느라 에너지를 다 쓰기 쉬워요. “확인받고 싶은 한 가지”만 가볍게 요청해 보세요.", "“지금 마음이 조금 복잡하고 불안해. 복잡한 해결책 말고, 그냥 내 편이라고 한 번만 말해 주면 안심될 것 같아.”"),
        },
    },
    "usagi": {
        "name": "우사기", "short_type": "회피형", "img": "usagi.png",
        "bg": "#fff9db", "border": "#f7dc7a",
        "type": "회피형 · 자유로운 마이웨이",
        "reason": "남의 시선에 크게 얽매이지 않고 자기만의 리듬대로 움직이며, 감정적 얽힘보다 유쾌하고 즉흥적인 태도를 유지하는 독립적 기질이에요.",
        "theory": "이 이론들을 적용하면, 우사기는 갈등을 부담스러워해 거리를 두는 회피 애착과 자유로운 어린이 자아가 강하게 드러나는 유형이에요.",
        "tip": "혼자 정리할 시간이 필요할 땐 말없이 멀어지기보다 “잠깐 머리 식히고 다시 얘기하자”라고 한마디만 남겨 보세요.",
        "solutions": {
            "화났을 때": ("자리를 바로 피하기 전에 “감정을 식힐 시간이 필요하다”는 짧은 안내만 남겨 주면 상대도 덜 불안해해요.", "“지금 바로 얘기하면 감정이 앞설 것 같아. 나 잠깐만 혼자 정리하고 10분 뒤에 다시 이야기하자.”"),
            "속상할 때": ("장황하게 설명하지 않아도 괜찮아요. 딱 한 줄로라도 내 마음을 알려 주면 오해가 줄어듭니다.", "“말로 길게 하긴 좀 어렵지만, 아까 그 일은 솔직히 조금 속상했어. 그만큼 나도 신경 쓰고 있다는 뜻이야.”"),
            "서운할 때": ("서운할 때 화제를 돌리기보다, 내가 바라는 선을 담백하고 간단하게 말해 보세요.", "“아까는 내가 좀 서운했어. 크게 다투고 싶은 건 아니고, 다음엔 이런 부분만 맞춰 주면 훨씬 편할 것 같아.”"),
            "지치고 부담될 때": ("숨이 막힐 땐 혼자 시간이 꼭 필요해요. 대신 언제 다시 돌아올지 시간 약속을 곁들여 주세요.", "“지금은 생각이 너무 많아서 조금 버거워. 오늘 저녁까지만 나 혼자 쉬고, 밤에 다시 연락할게.”"),
        },
    },
    "kurimanju": {
        "name": "쿠리만쥬", "short_type": "독립형", "img": "kurimanju.png",
        "bg": "#eef9e4", "border": "#b4df8c",
        "type": "독립형 · 차분하고 여유로운 현실가",
        "reason": "묵묵히 자신만의 즐거움을 챙기면서 주변에 과한 간섭 없이 담백하게 배려하는 모습에서 자기 조절력이 뛰어난 독립적 기질이 보여요.",
        "theory": "이 이론들을 적용하면, 쿠리만쥬는 안정·독립 성향과 현실을 차분하게 다루는 어른 자아가 특히 탄탄한 유형이에요.",
        "tip": "혼자서도 잘 이겨내는 점이 큰 장점이지만, 가끔은 가까운 사람에게 속마음을 나누면 관계가 더 깊어져요.",
        "solutions": {
            "화났을 때": ("혼자 삭이고 넘겨 버리면 거리가 멀어질 수 있어요. 가라앉았을 때 담백하게 사실과 마음을 전해 보세요.", "“조금 정리하고 말하려 했는데, 아까 상황에서는 나도 솔직히 화가 났어. 앞으로는 서로 이렇게 조율하면 좋겠어.”"),
            "속상할 때": ("좋아하는 간식이나 휴식으로 기분을 조금 달랜 뒤, 차분하게 한 문장으로 속마음을 꺼내 보세요.", "“혼자 넘기려 했는데 살짝 속상한 마음이 남네. 오늘은 맛있는 거 먹으면서 잠깐 내 얘기도 들어 줄래?”"),
            "서운할 때": ("과한 기대 없이도 존중받는 게 중요하죠. 선을 지키는 선에서 구체적인 바람을 부드럽게 말해 보세요.", "“각자 바쁜 건 알지만 아까는 조금 서운했어. 거창한 건 아니고 미리 한마디만 공유해 주면 고마울 것 같아.”"),
            "지치고 부담될 때": ("스스로 해결하려다 무리하지 말고, 지금은 잠시 쉬어가도 된다고 가볍게 알려 두세요.", "“오늘은 혼자 좀 쉬면서 충전하는 시간이 필요할 것 같아. 잘 정리하고 나서 편하게 다시 얘기하자.”"),
        },
    },
    "momonga": {
        "name": "모몽가", "short_type": "애정확인형", "img": "momonga.png",
        "bg": "#eaf8ff", "border": "#9fd8f5",
        "type": "애정확인형 · 관심과 인정이 필요한 유형",
        "reason": "주변에 칭찬과 관심을 적극적으로 요구하는 모습에서, 타인의 반응을 통해 자신의 존재와 애정을 확인받고 싶어 하는 기질이 드러나요.",
        "theory": "이 이론들을 적용하면, 모몽가는 관심으로 안도감을 얻는 불안 애착의 한 측면과 욕구를 솔직히 드러내는 어린이 자아가 활발해요.",
        "tip": "관심을 받고 싶은 마음은 자연스러운 감정이에요. 서운할 때 뾰로통해지기보다 원하는 바를 담백하게 말해 보세요.",
        "solutions": {
            "화났을 때": ("뾰로통하게 쏘아붙이기 전에 “관심을 받고 싶어서 더 화가 났다”는 진짜 마음을 꺼내 보세요.", "“아까 좀 화났던 건 사실 내가 너한테 더 관심받고 싶어서 그랬나 봐. 나 좀 더 신경 써 주면 금방 풀릴 것 같아.”"),
            "속상할 때": ("마음이 상했을 땐 숨기기보다 “지금 나를 좀 토닥여 달라”고 솔직하게 요청해 보세요.", "“아까 일 때문에 나 진짜 많이 속상했어. 지금 나 괜찮다고 한 번만 따뜻하게 말해 주면 안 돼?”"),
            "서운할 때": ("상대가 마음을 몰라 줄 때 답답했다면, 힌트 대신 원하는 애정 표현을 구체적으로 말해 보세요.", "“내가 기대했던 것만큼 반응이 없어서 살짝 서운했어. 나한테도 예쁜 말 자주 해 주면 훨씬 힘이 날 것 같아.”"),
            "지치고 부담될 때": ("지칠 땐 휴대폰을 잠시 내려놓고, 메모장에 “나는 충분히 소중하다”고 먼저 적어 보세요.", "“오늘은 내가 유독 마음이 약해져서 네가 더 필요해. 잠깐이라도 나한테 집중해서 이야기 들어 줄 수 있어?”"),
        },
    },
    "rakko": {
        "name": "랏코", "short_type": "보호자형", "img": "rakko.png",
        "bg": "#fdedde", "border": "#efc49f",
        "type": "보호자형 · 듬직하고 책임감 있는 리더",
        "reason": "위험한 상황에서 앞장서고 후배들을 챙기는 모습에서 소중한 사람을 보호하고 책임을 다하려는 든든한 기질이 잘 나타나요.",
        "theory": "이 이론들을 적용하면, 랏코는 안정 애착과 상대를 돌보는 양육적 부모 자아·어른 자아가 균형을 이루는 유형이에요.",
        "tip": "항상 든든한 역할을 맡느라 애쓰고 있어요. 가끔은 책임을 잠시 내려놓고 돌봄받아도 괜찮아요.",
        "solutions": {
            "화났을 때": ("문제 해결부터 서두르기 전에, 나 역시 감정을 느끼는 사람이라는 걸 먼저 인정하고 꺼내 보세요.", "“항상 잘 풀려고 노력하는데, 아까 일은 솔직히 나도 화가 났어. 해결책 찾기 전에 내 기분도 잠깐만 알아 줘.”"),
            "속상할 때": ("든든하게 버텨야 한다는 부담을 잠깐 내려놓고, 솔직한 약한 모습도 보여 주세요.", "“괜찮은 척하려 했는데 사실 오늘은 나도 조금 속상했어. 이번에는 네가 나를 먼저 위로해 주면 좋겠어.”"),
            "서운할 때": ("내가 먼저 챙겨 준 만큼 서운함도 클 수 있어요. 부드럽게 전해야 오래 쌓이지 않아요.", "“내가 신경 많이 쓴 만큼 돌아오지 않아서 조금 서운했어. 우리 서로 조금씩만 더 표현해 주면 좋겠다.”"),
            "지치고 부담될 때": ("방패를 내려놓아도 관계는 무너지지 않아요. 내 휴식을 우선으로 두겠다고 말해 보세요.", "“계속 괜찮은 척 챙기려다 보니 오늘은 조금 지쳤어. 잠깐만 내 마음 먼저 돌보고 다시 힘낼게.”"),
        },
    },
}

# ---------- CSS (레코체 제목 + 나눔스퀘어라운드 본문 + 순백 원형 전신 이미지) ----------
st.markdown("""
<style>
  @font-face {
    font-family: 'Recipekorea';
    src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/Recipekorea.woff') format('woff');
  }
  @font-face {
    font-family: 'NanumSquareRound';
    src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_two@1.0/NanumSquareRound.woff') format('woff');
  }

  .stApp {
    background: linear-gradient(180deg, #dff1ff 0%, #f4faff 54%, #fffaf0 78%, #e7f6d5 100%);
    font-family: 'NanumSquareRound', sans-serif;
    color: #332b26;
  }
  h1, h2, .rec-title {
    font-family: 'Recipekorea', sans-serif !important;
    font-weight: normal !important;
    color: #332b26;
  }
  p, div, span, label, button, textarea, input {
    font-family: 'NanumSquareRound', sans-serif;
  }
  .char-card {
    border-radius: 20px;
    padding: 14px 8px 12px;
    text-align: center;
    border: 2.5px solid transparent;
    box-shadow: 0 4px 12px rgba(130, 110, 95, 0.06);
    margin-bottom: 12px;
  }
  .avatar-circle {
    width: 92px; height: 92px; margin: 0 auto 8px; border-radius: 50%;
    overflow: hidden; background: #ffffff; border: 3px solid #ffffff;
    box-shadow: 0 3px 10px rgba(0, 0, 0, 0.06);
    display: flex; align-items: center; justify-content: center; padding: 6px;
  }
  .avatar-circle img, .res-circle img, .badge-circle img {
    width: 100%; height: 100%; object-fit: contain; background: #ffffff;
  }
  .res-circle {
    width: 140px; height: 140px; margin: 0 auto 12px; border-radius: 50%;
    overflow: hidden; background: #ffffff; border: 4px solid #ffffff;
    box-shadow: 0 5px 14px rgba(0, 0, 0, 0.08);
    display: flex; align-items: center; justify-content: center; padding: 8px;
  }
  .badge-circle {
    width: 60px; height: 60px; border-radius: 50%;
    overflow: hidden; background: #ffffff; border: 2.5px solid #ffffff;
    display: flex; align-items: center; justify-content: center; padding: 4px; flex-shrink: 0;
  }
  .info-box {
    background: #ffffff; border: 2px dashed #e9d4c6; border-radius: 18px;
    padding: 14px 16px; margin-bottom: 12px;
  }
  .sol-box {
    background: #f5faff; border: 2px solid #d1e5fa; border-radius: 18px;
    padding: 14px 16px; margin-bottom: 12px;
  }
  .quote-box {
    background: #fff8fb; border: 2px dashed #f5b8cb; border-radius: 18px;
    padding: 14px 16px;
  }
  .u-line {
    text-decoration: underline;
    text-underline-offset: 4px;
    text-decoration-thickness: 1.5px;
    text-decoration-color: #7d6d63;
  }
  .stButton > button {
    border-radius: 16px !important;
    border: 2px solid #efe0d6 !important;
    font-size: 16px !important;
    padding: 10px 14px !important;
  }
</style>
""", unsafe_allow_html=True)

# ---------- 세션 상태 초기화 ----------
if "page" not in st.session_state:
    st.session_state.page = "start"  # start, quiz, result, helper
if "nickname" not in st.session_state:
    st.session_state.nickname = ""
if "q_idx" not in st.session_state:
    st.session_state.q_idx = 0
if "scores" not in st.session_state:
    st.session_state.scores = {k: 0 for k in RESULTS}
if "winner" not in st.session_state:
    st.session_state.winner = None
if "emotion" not in st.session_state:
    st.session_state.emotion = "화났을 때"
if "memo" not in st.session_state:
    st.session_state.memo = ""

# ---------- 상단 내비게이션 ----------
nav1, nav2, nav3 = st.columns([1.2, 1.4, 0.8])
with nav1:
    if st.button("1. 내 마음 심리 테스트", use_container_width=True):
        st.session_state.page = "start"
        st.rerun()
with nav2:
    label = "2. 감정 메모 · 대화 도우미" if st.session_state.winner else "2. 감정 메모 · 대화 도우미 🔒"
    if st.button(label, use_container_width=True):
        if st.session_state.winner:
            st.session_state.page = "helper"
            st.rerun()
        else:
            st.warning("심리 테스트(10문항)를 먼저 완료해야 들어갈 수 있어요!")
with nav3:
    with st.expander("과제 설명 보기"):
        t1, t2, t3 = st.tabs(["앱 소개", "적용 이론", "사회복지 연관성"])
        with t1:
            st.write("연인이나 부모님 등 가까운 사람과 갈등이 생겼을 때 자신의 감정과 대처 기질을 부담 없이 점검하고, 직후에 감정을 정리해 상대를 존중하며 솔직하게 대화할 수 있도록 제작한 자가 이해·소통 지원 앱입니다.")
        with t2:
            st.markdown("""
            * <span class="u-line">존 볼비의 애착 이론</span>: 가까운 사람과의 정서적 유대 경험을 바탕으로 형성된 대처 패턴(안정형, 불안형, 회피형)을 설명합니다.
            * <span class="u-line">에릭 번의 교류분석 자아상태 이론</span>: 대화할 때 작동하는 마음 상태를 어른 자아(현실 조율), 부모 자아(돌봄·보호), 어린이 자아(솔직함·눈치 보기)로 나누어 봅니다.
            """, unsafe_allow_html=True)
        with t3:
            st.markdown("""
            함께 행복한 세상을 만들기 위해서는 본인의 감정과 행동 패턴을 알아차리는 <span class="u-line">자기 인식</span>과 건강한 의사소통 기술이 매우 중요합니다. 이 테스트와 메모장은 친근한 캐릭터를 활용해 자신의 애착 경향을 편하게 파악하고, <span class="u-line">나-전달법</span> 기반의 대화를 연습하도록 돕는 도구로서 갈등 예방과 일상 속 정신건강 증진에 기여할 수 있습니다.
            """, unsafe_allow_html=True)

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

# ---------- [1단계] 시작 화면 ----------
if st.session_state.page == "start":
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
                st.session_state.page = "quiz"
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

# ---------- [1단계] 질문 화면 ----------
elif st.session_state.page == "quiz":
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
                    st.session_state.page = "result"
                st.rerun()

# ---------- [1단계] 결과 화면 ----------
elif st.session_state.page == "result":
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
            st.session_state.page = "helper"
            st.rerun()
        if st.button("테스트 다시 하기", use_container_width=True):
            st.session_state.page = "start"
            st.rerun()

    with col_r:
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"""<div class="info-box"><strong>캐릭터 모습으로 보는 기질 특징</strong><p style="margin-top:6px;">{ch['reason']}</p></div>""", unsafe_allow_html=True)
        with c2:
            st.markdown(f"""<div class="info-box"><strong>나를 위한 토닥임 한 마디</strong><p style="margin-top:6px;">{ch['tip']}</p></div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="info-box">
          <strong>심리 이론으로 이해하기</strong>
          <p style="margin-top:6px;">{ch['theory']}</p>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("핵심 용어 한 줄 설명 보기 (안정형 · 불안형 · 회피형 / 어른 · 부모 · 어린이 자아)"):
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

# ---------- [2단계] 감정 메모 · 대화 도우미 ----------
elif st.session_state.page == "helper":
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
            st.session_state.page = "result"
            st.rerun()
