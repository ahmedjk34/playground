# from fastapi import FastAPI
# from enum import StrEnum, auto
# app = FastAPI()
# from datetime import date, datetime

# @app.get("/health")
# async def health_check():
#     return {"status": "ok"}


# @app.get("/items/{item_id}")
# async def get_item_based_on_id(item_id: int , q : str | None = None):
#     if q: 
#         return {"item_id" : item_id, "q" : q}
#     return {"item_id": item_id}


# @app.get("/users/me")
# async def get_current_user():
#     return {"user_id": "the current user"}

# @app.get("/users/{user_id}")
# async def get_user_by_id(user_id: str):
#     return {"user_id": user_id}


# class ModelName(StrEnum):
#     alexnet = "alexnet"
#     resnet = "resnet"
#     lenet = "lenet"


# @app.get("/models/{model_name}")
# async def get_model(model_name: ModelName):
#     if model_name is ModelName.alexnet:
#         return {
#             "model_name": model_name,
#             "message": "model 1"
#         }
#     elif model_name is ModelName.resnet:
#         return {
#             "model_name": model_name,
#             "message" : "model 2"
#         } 

#     else:
#         return {"model_name": model_name}


# fake_items_db = [{
#     "item_1" :"Foo"
# }, {"item_2" : "Bar"}
# ]

# @app.get("/items/")
# async def get_items(skip : int = 0, limit: int = 10):
#     # Do standard list slicing, start from skip and end on skip + limit
#     return fake_items_db[skip: skip + limit]


# @app.get("/tickets/{ticket_id}")
# async def get_ticket_by_id(ticket_id: str, validity: datetime ,is_valid: bool = False):
#     return {
#         "ticket_id" : ticket_id,
#         "validity" : validity,
#         "is_valid" : is_valid
#     }





# from fastapi import FastAPI
# from pydantic import BaseModel

# class item(BaseModel):
#     item_id :str
#     description : str | None = None
#     price : int = 10
#     tax: int = 100


# app = FastAPI()

# @app.post("/item")
# async def post_item(item : item):
#     return {"item_id" : item.item_id ,"description" : item.description , "price" : item.price + item.tax }

# from typing import Annotated

# from fastapi import FastAPI, Path, Query

# app = FastAPI()


# @app.get("/items/")
# async def read_items(q: Annotated[str | None, Query(max_length=50)] = None):
#     results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
#     if q:
#         results.update({"q": q})
#     return results



# app = FastAPI()


# @app.get("/items/{item_id}")
# async def read_items(item_id: int = Path(title="The ID of the item to get") , q: str):
#     results = {"item_id": item_id}
#     if q:
#         results.update({"q": q})
#     return results


# from typing import Annotated
# from fastapi import Depends, FastAPI

# app = FastAPI()

# async def common_parameters(
#     q: str | None = None,
#     skip: int = 0,
#     limit: int = 100
# ):
#     return {"q": q, "skip": skip, "limit": limit}

# @app.get("/items/")
# async def read_items(commons: Annotated[dict, Depends(common_parameters)]):
#     return commons


# @app.get("/users/")
# async def read_users(commons: Annotated[dict, Depends(common_parameters)]):
#     return commons


# from typing import Annotated
# from fastapi import Depends, FastAPI

# app = FastAPI()

# fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]

# class CommonQueryParams:
#     def __init__(self, q: str | None = None, skip: int = 0, limit: int = 100):
#         self.q = q
#         self.skip = skip
#         self.limit = limit


# @app.get("/items/")
# async def read_items(commons: Annotated[CommonQueryParams, Depends(CommonQueryParams)]):
#     response = {}
#     if commons.q:
#         response.update({"q": commons.q})
#     items = fake_items_db[commons.skip : commons.skip + commons.limit]
#     response.update({"items": items})
#     return response

from typing import Annotated
from fastapi import FastAPI, Query, Path, HTTPException

app = FastAPI()

items = [1, 2, 3, 4, 5, 6]

@app.get("/items/{item_id}")
async def get_item_by_id(
    item_id: Annotated[int, Path(ge=0)],
    skip: Annotated[int, Query(ge=0)] = 0
):
    index = item_id + skip

    if index >= len(items):
        raise HTTPException(status_code=404, detail="Item not found")

    return items[index]