from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/items/{item_id}")
async def get_item_based_on_id(item_id: int):
    return {"item_id": item_id}
