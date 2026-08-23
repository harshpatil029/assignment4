from flask import Flask, jsonify, render_template, request, redirect
from pymongo import MongoClient
import json

app = Flask(__name__)

# MongoDB Connection
client = MongoClient("mongodb+srv://charlieechaplin266_db_user:ZDmvXcNYBzFeX4zl@cluster0.rmdkua3.mongodb.net/studentdb?retryWrites=true&w=majority")

db = client.studentdb
collection = db.students


# Question 1
@app.route("/api")
def api():

    with open("data.json", "r") as file:
        data = json.load(file)

    return jsonify(data)


# Question 2
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        try:

            collection.insert_one({
                "name": request.form["name"],
                "age": request.form["age"]
            })

            return redirect("/success")

        except Exception as e:

            return render_template("index.html", error=str(e))

    return render_template("index.html")


@app.route("/success")
def success():
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True)