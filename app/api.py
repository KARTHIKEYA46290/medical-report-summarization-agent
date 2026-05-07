from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import build_graph

app = FastAPI()

# Load graph once (efficient)
graph = build_graph()

# Request schema
class ReportRequest(BaseModel):
    text: str

# Health check
@app.get("/")
def home():
    return {"message": "Medical Report Summarization API is running"}

# Main endpoint
@app.post("/summarize")
def summarize_report(request: ReportRequest):
    result = graph.invoke({
        "text": request.text,
        "entities": "",
        "summary": {}
    })

    return {
        "entities": result["entities"],
        "summary": result["summary"]
    }