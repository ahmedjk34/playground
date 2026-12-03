from fastapi import FastAPI
from enum import StrEnum, auto
app = FastAPI()


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/items/{item_id}")
async def get_item_based_on_id(item_id: int):
    return {"item_id": item_id}


@app.get("/users/me")
async def get_current_user():
    return {"user_id": "the current user"}

@app.get("/users/{user_id}")
async def get_user_by_id(user_id: str):
    return {"user_id": user_id}


class ModelName(StrEnum):
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.alexnet:
        return {
            "model_name": model_name,
            "message": "model 1"
        }
    elif model_name is ModelName.resnet:
        return {
            "model_name": model_name,
            "message" : "model 2"
        } 

    else:
        return {"model_name": model_name}
