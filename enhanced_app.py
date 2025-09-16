from flask import Flask, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "secret"  # keep simple for demo

@app.route("/", methods=["GET", "POST"])
def index():
    if "number" not in session:
        session["number"] = random.randint(1, 100)

    message = ""
    if request.method == "POST":
        guess = int(request.form["guess"])
        if guess < session["number"]:
            message = "Too low!"
        elif guess > session["number"]:
            message = "Too high!"
        else:
            message = f"Correct! The number was {session['number']}."
            session.pop("number")  # reset game

    return f"""
        <h1>Guess the Number (1–100)</h1>
        <p>{message}</p>
        <form method="post">
            <input type="number" name="guess" min="1" max="100" required>
            <button type="submit">Guess</button>
        </form>
    """

@app.route("/reset")
def reset():
    session.pop("number", None)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
