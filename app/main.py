from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field


app = FastAPI(title="MMS", description="My first FastAPI Demo Project", version='1.1', contact={'name': 'Hafiza', 'email': "hafizarshmah@gmail.com"})

class Item(BaseModel):
    item: str = Field(description="name of the food item", example= "Biryani")

order = ['pani puri', 'chai', 'lassi']

@app.get('/', tags=["ROOT"])
def root():
    """ this is the root of my project """
    return 'hello! welcome to the root. please enter /docs in url for swagger documentation'

@app.get('/menu', summary="Get all menu items", description="retrive the complete list of items",tags=["CRUD"])
def show_menu():
    return order

@app.get('/menu/{item_id}',tags=["CRUD"]) #specific resource --> path parameter
def show_item(item_id: int = Path(description="Enter the id of the item to fetch", example= '1')):
    if -3 < item_id < len(order): #-4 or lesss and 3 or greater
        return order[item_id]
    raise HTTPException(
        status_code = 404,
        detail = f"No item found at your required index {item_id}" 
    )

@app.get('/search',tags=["CRUD"]) # query parameter
def search_item(name: str = Query(description="search an item by name", example= "Coffee")):
    for item in order:
        if item == name:
            return item
    return 'item not found'

# post 
# request body
@app.post('/add_item',tags=["CRUD"])
def new_item(item: Item):
    order.append(item.item)
    return order

# put
# index position
# parameter to update
@app.put('/update/{item_number}',tags=["CRUD"])
def update(item_number: int, item: Item ):
    if -3 < item_number < len(order):
        order[item_number] = item.item
        return {"updated menu": order}
    raise HTTPException(
        status_code = 404,
        detail = f"caanot update beacause item does not exit at {item_number}"
    )

#delete
@app.delete('/order/{item_index}',tags=["CRUD"])
def delete(item_index: int):
    deleted_item = order.pop(item_index)
    return {
        "deleted item": deleted_item,
        "updated order": order
    }