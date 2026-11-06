from fastapi import APIRouter
from backend.app.api.v1.endpoints import (
    health,
    institutions,
    programmes,
    evaluation,
    chat,
    nlp,
    policy_documents,
    auth,
)

api_router = APIRouter()

api_router.include_router(health.router, tags=["Health"])
api_router.include_router(auth.router, prefix="/auth", tags=["Administrative Authentication"])
api_router.include_router(institutions.router, prefix="/institutions", tags=["Institutions"])
api_router.include_router(programmes.router, prefix="/programmes", tags=["Programmes"])
api_router.include_router(evaluation.router, tags=["Eligibility Evaluation"])
api_router.include_router(chat.router, prefix="/chat", tags=["Conversational Guidance"])
api_router.include_router(nlp.router, prefix="/nlp", tags=["NLP Policy Extraction & Verification"])
api_router.include_router(policy_documents.router, prefix="/policy-documents", tags=["Policy Documents Catalogue"])
