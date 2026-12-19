import base64
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).parent

def get_img_src(filename: str) -> str:
    img_path = BASE_DIR / filename
    if img_path.exists():
        data = base64.b64encode(img_path.read_bytes()).decode("utf-8")
        return f"data:image/png;base64,{data}"
    return ""

def inject_styles():
    st.markdown("""
    <style>
      @font-face {
        font-family: 'Recipekorea';
        src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2001@1.1/Recipekorea.woff') format('woff');
        font-weight: normal;
        font-style: normal;
        font-display: swap;
      }
      @font-face {
        font-family: 'NanumSquareRound';
        src: url('https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_two@1.0/NanumSquareRound.woff') format('woff');
        font-weight: normal;
        font-style: normal;
        font-display: swap;
      }
      html, body, [class*="css"], .stApp, p, div, span, label, textarea, input, button {
        font-family: 'NanumSquareRound', -apple-system, BlinkMacSystemFont, sans-serif !important;
      }
      h1, h2, .rec-title, .rec-title * {
        font-family: 'Recipekorea', sans-serif !important;
        font-weight: normal !important;
        color: #332b26;
      }
      .stApp {
        background: linear-gradient(180deg, #dff1ff 0%, #f4faff 54%, #fffaf0 78%, #e7f6d5 100%);
        color: #332b26;
      }
      .char-card {
        border-radius: 20px; padding: 14px 8px 12px; text-align: center;
        border: 2.5px solid transparent; box-shadow: 0 4px 12px rgba(130, 110, 95, 0.06);
        margin-bottom: 12px;
      }
      .avatar-circle {
        width: 92px; height: 92px; margin: 0 auto 8px; border-radius: 50%;
        overflow: hidden; background: #ffffff; border: 3px solid #ffffff;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.06);
        display: flex; align-items: center; justify-content: center; padding: 6px;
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
      .avatar-circle img, .res-circle img, .badge-circle img {
        width: 100%; height: 100%; object-fit: contain; background: #ffffff;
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
        text-decoration: underline; text-underline-offset: 4px;
        text-decoration-thickness: 1.5px; text-decoration-color: #7d6d63;
      }
      .stButton > button {
        border-radius: 16px !important; border: 2px solid #efe0d6 !important;
        font-size: 16px !important; padding: 10px 14px !important;
      }
    </style>
    """, unsafe_allow_html=True)

# 기존에 작성했던 TERM_DATA, QUESTIONS, RESULTS 딕셔너리를 여기에 그대로 복사해서 넣어 주세요.
TERM_DATA = { ... }
QUESTIONS = [ ... ]
RESULTS = { ... }
