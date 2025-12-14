from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health():
    return {"status": "ok"}


@router.post("/login")
async def login():
    # Dummy login for example purposes
    return {"access_token": "fake-token", "token_type": "bearer"}
