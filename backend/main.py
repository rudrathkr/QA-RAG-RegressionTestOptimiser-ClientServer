from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from recommender import recommend_tests

app = FastAPI(title="QA Regression Optimizer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class RecommendationRequest(BaseModel):
    story: str
    top_k: int = 5


@app.get("/")
def health_check():
    return {"status": "QA Regression Optimizer API is running"}


@app.post("/recommend")
def recommend(request: RecommendationRequest):
    recommendations = recommend_tests(
        new_story=request.story,
        top_k=request.top_k
    )

    return {
        "input_story": request.story,
        "recommended_test_cases": recommendations
    }