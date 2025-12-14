from fastapi import FastAPI

from artists.router import router as artists_router
from auth.router import router as auth_router

app = FastAPI(title="xano-rds-api")

app.include_router(artists_router, prefix="/artists", tags=["artists"])
app.include_router(auth_router, prefix="/auth", tags=["auth"])


@app.get("/")
async def root():
    return {"status": "ok", "message": "xano-rds-api running"}
