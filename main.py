from fastapi import FastAPI
from app.api import questions, audit

app = FastAPI(title="Outcomatrix Backend")

@app.get("/")
def root():
    return {"status": "Outcomatrix backend running successfully"}

app.include_router(questions.router, prefix="/questions")
app.include_router(audit.router, prefix="/audit")
