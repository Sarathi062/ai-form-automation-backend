from fastapi import FastAPI

from app.routes.auth import router as auth_router

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Server Running"}


app.include_router(auth_router, prefix="/auth", tags=["auth"])
