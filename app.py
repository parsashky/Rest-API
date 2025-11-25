from flask import Flask , request
app = Flask(__name__)
stores = [
    {
        "name" : "my store" ,
        "item" : [
            {
                "name" : "chair" ,
                "price" : 17
            }
        ]
    }
]
@app.get("/store")
def getstore():
    return {"store" : stores}
@app.post("/store")
def create_store():
    request_data = request.get_json()
    new_store = {"name" : request_data["name"],"item" : []}
    stores.append(new_store)
    return new_store , 201
@app.post("/store/<string:name>/item")
def create_itme(name):
    request_data = request.get_json()
    for store in stores :
        if store["name"] == name:
            new_item = {"name":request_data["name"],"price": request_data["price"]}
            store["item"].append(new_item)
            return new_item , 201
    return {"massage" : "store not found"} , 404