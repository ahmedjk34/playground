from fastapi import FastAPI
from enum import StrEnum, auto
app = FastAPI()
from datetime import date, datetime

@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.get("/items/{item_id}")
async def get_item_based_on_id(item_id: int , q : str | None = None):
    if q: 
        return {"item_id" : item_id, "q" : q}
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


fake_items_db = [{
    "item_1" :"Foo"
}, {"item_2" : "Bar"}
]

@app.get("/items/")
async def get_items(skip : int = 0, limit: int = 10):
    # Do standard list slicing, start from skip and end on skip + limit
    return fake_items_db[skip: skip + limit]


@app.get("/tickets/{ticket_id}")
async def get_ticket_by_id(ticket_id: str, validity: datetime ,is_valid: bool = False):
    return {
        "ticket_id" : ticket_id,
        "validity" : validity,
        "is_valid" : is_valid
    }