from fastapi import APIRouter

adrouter = APIRouter()

@adrouter.get("/products/get_all")
async def get_productes():
    ...