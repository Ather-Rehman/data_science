from flask import Flask, request, render_template, redirect, jsonify, url_for

app = Flask(__name__)

items = [
    {"id": 1, "name" : "Item 1", "description": "This is item 1"},
    {"id": 2, "name" : "Item 2", "description": "This is item 2"},
]

@app.route("/")
def home():
    return "Welcome to sample toDo list"

@app.route("/items")
def get_items():
    return render_template("items.html", items= items)

@app.route("/items", methods = ["POST"])
def post_items():
    id = int(request.form["id"])
    name = request.form["name"]
    description = request.form["description"]
    item = {"id": id , "name": name, "description": description} 
    
    items.append(item)
    return redirect(url_for("get_items"))


@app.route("/items/new")
def add_item():
    return render_template("newForm.html")



@app.route("/item/<int:id>", methods = ["PUT", "GET"])
def update_items(id):
    item = next((i for i in items if i["id"] == id), None)
    if item is None:
        return {"error": "item not found"}, 404
            
    elif request.method == "PUT":
        data = request.get_json()
        item["name"] = data.get("name", item["name"])
        item["description"] = data.get("description", item["description"])
        
        return  {"message" : "item updated successfully"} ,200     
    
    return render_template("editform.html", item = item)             

@app.route("/delete/<int:id>", methods = ["DELETE"])
def delete_item(id):   
    global items
    global_len = len(items)
    items = [i for i in items if i["id"] != id]
    if global_len == len(items):
        return {"error": "Item not found"}, 404
    return {"message": "Item deleted successfully"}, 200     

if(__name__  == "__main__"):
    app.run(debug=True)