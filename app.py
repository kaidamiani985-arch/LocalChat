import sqlite3
from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "subscribe"


@app.route("/")
def home():
    return render_template("homepage.html")

# Sign In and Sign Up

@app.route("/signIn", methods=["GET"])
def signIn():
    return render_template("signIn.html")

@app.route("/signUp", methods=["GET"])
def signUp():
    return render_template("signUp.html")


@app.route("/chat", methods=["POST"])
def signIn_post():
    user_name = request.form["user_name"]
    password = request.form["user_password"]

    connection = connect()
    cursor = connection.cursor()
    cursor.execute(
        f"SELECT * FROM users WHERE name = '{user_name}' AND password = '{password}'"
    )
    results = cursor.fetchall()
    connection.close()

    if len(results) > 0:
        session["userID"] = results[0][0]
        return render_template("Chat.html")
    else:
        return render_template("signIn.html", error="Invalid username or password.")

@app.route("/signUp", methods=["POST"])
def signUp_Post():
    user_name = request.form["user_name"]
    email = request.form["email"]
    password = request.form["user_password"]

    connection = connect()
    cursor = connection.cursor()
    cursor.execute(f"INSERT INTO users (email, password, name) VALUES ('{email}', '{password}', '{user_name}')")
    connection.commit()
    connection.close()

    return render_template("signIn.html")

# Chat Room...

@app.route("/send", methods=["POST"])
def send_message():
    userID = session["userID"]
    message = request.get_data(as_text=True)

    connection = connect()
    cursor = connection.cursor()
    cursor.execute(f"INSERT INTO chats (userID, message) VALUES ({userID}, '{message}')")
    connection.commit()
    connection.close()
    return {"status": "ok"}


@app.route("/messages", methods=["GET"])
def get_messages():
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("SELECT users.name, chats.message FROM chats, users WHERE chats.userID = users.userID ORDER BY chats.ID ASC")

    rows = cursor.fetchall()
    connection.close()
    return rows





def connect():
    connection = sqlite3.connect('database.sqlite')
    return connection

app.run(ssl_context=('localhost.crt', 'localhost.key'), port=443, host="0.0.0.0")
