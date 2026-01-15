# backend/main.py
# FastAPI 백엔드 예제 (한글 주석 포함)
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# CORS 설정: 개발환경에서 Streamlit(다른 포트)에서 호출 가능하도록 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 개발용: 실제 배포 시 도메인으로 제한하세요
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 요청/응답 모델 정의 (Pydantic)
class SumRequest(BaseModel):
    a: int
    b: int

class SumResponse(BaseModel):
    result: int

@app.get("/health")
def health():
    # 헬스 체크용 엔드포인트
    return {"status": "ok"}

@app.post("/sum", response_model=SumResponse)
def compute_sum(payload: SumRequest):
    # a + b 계산하여 반환
    return {"result": payload.a + payload.b}

if __name__ == "__main__":
    # 직접 실행용 (개발 편의)
    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
