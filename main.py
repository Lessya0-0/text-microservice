import logging
import os
from fastapi import FastAPI
from pydantic import BaseModel


log_level = os.getenv("LOG_LEVEL", "INFO").upper()
logging.basicConfig(
    level=log_level,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("text-analyzer")

app = FastAPI(title="Text Analyzer Microservice", version="1.0.0")

class TextRequest(BaseModel):
    text: str

@app.get("/health")
def health_check():
    logger.debug("Healthcheck requested")
    return {"status": "healthy", "service": "text-analyzer"}

@app.post("/analyze")
def analyze_text(request: TextRequest):
    text = request.text
    logger.info(f"Analyzing text of length: {len(text)}")
    
    reversed_text = text[::-1]
    is_palindrome = text == reversed_text
    
    logger.info(f"Result: palindrome={is_palindrome}")
    
    return {
        "original": text,
        "length": len(text),
        "reversed": reversed_text,
        "is_palindrome": is_palindrome
    }