import json, os
from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient

app = Flask(__name__)
client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017"))
items = client.todo_db.items

@app.route("/api")
def api():
    with open("data.json") as f:
        return jsonify(json.load(f))

# FRONTEND ROUTES

@app.route("/todo")
def todo():
    return render_template("todo.html")

@app.route("/")
def home():
    return "Flask Git assignment"

# BACKEND ROUTES

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    items.insert_one({
        "itemName": request.form["itemName"],
        "itemDescription": request.form["itemDescription"],
    })
    return "Item saved"

if __name__ == "__main__":
    app.run(debug=True)