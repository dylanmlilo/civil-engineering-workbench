from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.beam_routes import beam_router

app = FastAPI()

# Allow frontend during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(beam_router)


@app.get("/")
def home():
    return {"message": "Backend is running"}
