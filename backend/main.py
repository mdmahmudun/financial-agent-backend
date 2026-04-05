from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes.analysis import router as analysis_router
from backend.routes.chat import router as chat_router
from backend.routes.files import router as files_router
from backend.routes.system import router as system_router


app = FastAPI(
    title="Financial Agent Backend",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(system_router)
app.include_router(chat_router)
app.include_router(analysis_router)
app.include_router(files_router)