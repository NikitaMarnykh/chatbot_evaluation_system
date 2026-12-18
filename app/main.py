from fastapi import FastAPI

from app.policy_extractor.router import router as policy_extractor_router


app = FastAPI(title="Система автоматической оценки качества чат-ботов на базе LLM", version="0.1.0")

app.include_router(policy_extractor_router)