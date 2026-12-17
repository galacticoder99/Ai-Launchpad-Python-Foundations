import sys
from pathlib import Path
 
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
 
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import FeedbackRequest, AnalysisResponse
from app.ai_service import generate_summary
 
app = FastAPI(
    title="AI Customer Feedback Intelligence API",
    description="Analyse customer feedback using Generative AI",
    version="1.0.0"
)
 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
 
@app.get("/")
def home():
    return {
        "message": "AI Customer Feedback Intelligence API is running"
    }
 
@app.post("/analyze", response_model=AnalysisResponse)
def analyze_feedback(request: FeedbackRequest):
    try:
        result = generate_summary(request.feedback)
 
        return AnalysisResponse(
            sentiment=result["sentiment"],
            positive_points=result["positive_points"],
            negative_points=result["negative_points"],
            suggested_improvement=result["suggested_improvement"]
        )
 
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"AI analysis failed: {str(error)}"
        )
 
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
 