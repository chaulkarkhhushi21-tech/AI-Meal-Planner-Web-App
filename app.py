from flask import Flask, render_template, request, redirect, session
import sqlite3
import pandas as pd
import random

app = Flask(__name__)
app.secret_key = "mealproject"


# LOAD DATA
breakfast = pd.read_excel("BREAKFAST DATA.xlsx")
lunch = pd.read_excel("LUNCH DATA.xlsx")
dinner = pd.read_excel("DINNER DATA.xlsx")

breakfast.columns = ["Recipe_Name","Ingredients","Type"]
lunch.columns = ["Recipe_Name","Ingredients","Type"]
dinner.columns = ["Recipe_Name","Ingredients","Type"]


# DATABASE
def get_db():
    conn = sqlite3.connect("users.db")
    return conn


# HOME
@app.route("/")
def home():
    return redirect("/login")


# SIGNUP
@app.route("/signup", methods=["GET","POST"])
def signup():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        conn.execute(
        "INSERT INTO users (name,email,password) VALUES (?,?,?)",
        (name,email,password)
        )

        conn.commit()
        conn.close()

        return redirect("/login")

    return render_template("signup.html")


# LOGIN
@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()

        user = conn.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email,password)
        ).fetchone()

        conn.close()

        if user:
            session["user"] = user[1]
            return redirect("/preference")

    return render_template("login.html")


# FOOD PREFERENCE
@app.route("/preference", methods=["GET","POST"])
def preference():

    if request.method == "POST":

        pref = request.form["food"]

        if pref == "veg":
            b = breakfast[breakfast["Type"]=="Veg"]

        elif pref == "nonveg":
            b = breakfast[breakfast["Type"]=="Non Veg"]

        else:
            b = breakfast

        meal_plan = {
            "breakfast": b.sample(31, replace=True).fillna("").to_dict(orient="records"),
            "lunch": lunch.sample(31, replace=True).fillna("").to_dict(orient="records"),
            "dinner": dinner.sample(31, replace=True).fillna("").to_dict(orient="records")
        }

        return render_template("meals.html", meals=meal_plan)

    return render_template("preference.html")


# RUN
if __name__ == "__main__":
    app.run(debug=True)