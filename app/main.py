from fastapi import FastAPI
from app.models import ReviewRequest, ReviewResponse
from app.reviewer import CodeReviewAgent

app = FastAPI(title="AI Code Review Agent", version="1.0.0")
agent = CodeReviewAgent()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/review", response_model=ReviewResponse)
def review_code(request: ReviewRequest):
    return agent.review(request.diff)
