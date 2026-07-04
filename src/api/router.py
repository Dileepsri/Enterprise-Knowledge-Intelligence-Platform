from fastapi import APIRouter

from src.api.batch_evaluation import router as batch_router
from src.api.chat import router as chat_router
from src.api.documents import router as document_router
from src.api.evaluation import router as evaluation_router
from src.api.health import router as health_router

api_router = APIRouter()

# ======================================================
# Health API
# ======================================================

api_router.include_router(
    health_router,
    tags=["Health"],
)

# ======================================================
# Chat API
# ======================================================

api_router.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"],
)

# ======================================================
# Document API
# ======================================================

api_router.include_router(
    document_router,
    prefix="/documents",
    tags=["Documents"],
)

# ======================================================
# Evaluation API
# ======================================================

api_router.include_router(
    evaluation_router,
    prefix="/evaluation",
    tags=["Evaluation"],
)

# ======================================================
# Batch Evaluation API
# ======================================================

api_router.include_router(
    batch_router,
    prefix="/evaluation/batch",
    tags=["Batch Evaluation"],
)