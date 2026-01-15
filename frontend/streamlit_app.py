# frontend/streamlit_app.py
# Streamlit 프론트엔드 예제 (한글 주석 포함)
import os
from dotenv import load_dotenv
import streamlit as st
import requests

# .env 파일이 있으면 로드 (API 주소 등 환경변수 설정을 편하게 하기 위함)
load_dotenv()
API_BASE = os.getenv("API_BASE", "http://127.0.0.1:8000")

st.title("Streamlit + FastAPI 예제")
st.write("간단한 합계 계산 API 호출 예제입니다. 한글 주석 포함")

# 숫자 입력 위젯 (정수)
a = st.number_input("값 A", value=1, step=1)
b = st.number_input("값 B", value=2, step=1)

if st.button("서버에 전송하여 합 구하기"):
    try:
        # POST 요청으로 합 계산
        resp = requests.post(f"{API_BASE}/sum", json={"a": int(a), "b": int(b)}, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        st.success(f"서버 응답: result = {data['result']}")
    except Exception as e:
        st.error(f"요청 실패: {e}")

# 헬스 체크 버튼
if st.button("헬스체크"):
    try:
        resp = requests.get(f"{API_BASE}/health", timeout=3)
        resp.raise_for_status()
        st.write("헬스 상태:", resp.json())
    except Exception as e:
        st.error(f"헬스 체크 실패: {e}")
