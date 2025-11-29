from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    description: str
    price: float
    tax: float

Items = [
    {
        "id": 1,
        "name": "Foo",
        "description": "A very nice Item",
        "price": 35.4,
        "tax": 3.2
    },
    {
        "id": 2,
        "name": "Bar",
        "description": "The best Item",
        "price": 24.99,
        "tax": 1.5
    }
]

@app.get("/")
def read_root():
    return {"message": "Welcome to Synzx coding channel !"}

@app.get("/item")
def read_item():
    return Items

@app.post("/item")
def create_item(item: Item):
    new_id = len(Items) + 1
    data = item.dict()
    data["id"] = new_id
    Items.append(data)
    return data

@app.put("/item/{item_id}")
def add_item(item_id: int, item: Item):
    for index, old_item in enumerate(Items):
        if old_item["id"] == item_id:
            updated = item.dict()
            updated["id"] = item_id
            Items[index] = updated
            return updated
    return {"message": "Item not found"}

@app.delete("/item/{item_id}") 
def delete_item(item_id: int):
    for index, old_item in enumerate(Items):
        if old_item["id"] == item_id:
            del Items[index]
            return {"message": "Item deleted"}
    return {"message": "Item not found"}
