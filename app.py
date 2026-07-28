from flask import Flask, render_template, request, jsonify
from database import engine, metadata
import models


app = Flask(__name__)


metadata.create_all(engine)


@app.route("/")
def login_page():
    return render_template("login.html")


@app.route("/register")
def register_page():
    return render_template("register.html")


@app.route("/todos")
def todo_list():
    return render_template("todo_list.html")


@app.route("/todo/<int:id>")
def todo_details(id):
    return render_template("todo_details.html")



@app.route("/auth/register", methods=["POST"])
def register():

    data = request.form

    name = data["name"]
    email = data["email"]
    password = data["password"]


    return jsonify({
        "message": "User registered",
        "name": name,
        "email": email
    })



@app.route("/auth/login", methods=["POST"])
def login():

    data = request.form

    email = data["email"]
    password = data["password"]


    return jsonify({
        "message": "Login successful",
        "email": email
    })



if __name__ == "__main__":
    app.run(debug=True)