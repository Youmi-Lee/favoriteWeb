import streamlit as st

st.set_page_config(page_title='나의 첫 웹 서비스', layout='centered')

# Global CSS theme
st.markdown(
    """
    <style>
      /* App background */
      .stApp {
        background: linear-gradient(135deg, #f7f8fc 0%, #eef2ff 100%);
      }

      /* Main container card look */
      .block-container {
        max-width: 760px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
      }

      /* Title styling */
      h1 {
        text-align: center;
        font-weight: 800;
        letter-spacing: -0.02em;
        background: linear-gradient(90deg, #1e3a8a, #3b82f6);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        margin-bottom: 1.25rem;
      }

      /* Helper label under title */
      .subtitle {
        text-align: center;
        color: #475569;
        margin-bottom: 1.75rem;
        font-size: 0.95rem;
      }

      /* Field labels */
      label, .stSlider label, .stSelectbox label, .stTextInput label {
        font-weight: 700 !important;
        color: #0f172a !important;
      }

      /* Text input */
      .stTextInput > div > div > input {
        border: 1px solid #e2e8f0;
        background: #ffffff;
        border-radius: 12px;
        padding: 12px 14px;
        transition: box-shadow .2s, border-color .2s;
      }
      .stTextInput > div > div > input:focus {
        border-color: #93c5fd;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
        outline: none;
      }

      /* Select box */
      .stSelectbox > div > div {
        border: 1px solid #e2e8f0;
        background: #ffffff;
        border-radius: 12px;
        transition: box-shadow .2s, border-color .2s;
      }
      .stSelectbox > div > div:focus-within {
        border-color: #93c5fd;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
      }

      /* Slider track and thumb (best-effort across versions) */
      div[data-baseweb="slider"] {
        padding-top: 10px;
        padding-bottom: 4px;
      }
      [data-testid="stSlider"] .st-emotion-cache-16dg7zr, /* track (theme dependent) */
      [data-testid="stSlider"] .stSlider {
        color: #3b82f6;
      }

      /* Primary button */
      .stButton > button {
        background: linear-gradient(90deg, #2563eb, #3b82f6);
        color: #ffffff;
        border: 0;
        border-radius: 12px;
        padding: 0.7rem 1.1rem;
        font-weight: 700;
        letter-spacing: 0.2px;
        box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25);
        transition: transform .06s ease-out, box-shadow .2s ease, filter .2s ease;
      }
      .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 10px 22px rgba(37, 99, 235, 0.28);
        filter: brightness(1.05);
      }
      .stButton > button:active {
        transform: translateY(0);
        box-shadow: 0 4px 10px rgba(37, 99, 235, 0.22);
      }

      /* Result text */
      .result-box {
        margin-top: 1rem;
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 14px;
        padding: 1rem 1.1rem;
        box-shadow: 0 4px 12px rgba(2, 6, 23, 0.05);
      }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title('나의 첫 웹 서비스 만들기!!')
st.markdown('<div class="subtitle">나만의 인터페이스를 예쁘게 꾸며보세요 ✨</div>', unsafe_allow_html=True)

name = st.text_input('이름을 입력해주세요 : ')
menu = st.selectbox('가장 많이 쓰는 앱은? :', ['유튜브','인스타', '카톡','페이스북'])
time = st.slider('하루 사용 시간은?', 0,  24, 3)
if st.button('나의 디지털 습관') : 
  st.markdown(
    f'<div class="result-box">{name}님! {menu}를 {time}시간 사용 중이시군요. 균형 잡힌 사용이 중요해요!</div>',
    unsafe_allow_html=True,
  )