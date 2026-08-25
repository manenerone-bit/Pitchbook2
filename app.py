from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "dev"  # replace with a real secret key in production


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # TODO: verify credentials against a user store
        flash("Logged in successfully.")
        return redirect(url_for("home"))
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        # TODO: create the account in a user store
        flash("Account created. You can now log in.")
        return redirect(url_for("login"))
    return render_template("register.html")


@app.route("/book", methods=["GET", "POST"])
def book():
    if request.method == "POST":
        pitch = request.form.get("pitch", "this pitch")
        time = request.form.get("time")
        # TODO: persist the booking
        flash(f"Booked {pitch} for {time}.")
        return redirect(url_for("search"))

    pitch = request.args.get("pitch", "Green Field Arena")
    price = request.args.get("price", "20")
    return render_template("book.html", pitch=pitch, price=price)


@app.route("/search")
def search():
    location = request.args.get("location", "")
    sport = request.args.get("sport", "")
    return render_template("search.html", location=location, sport=sport)


@app.route("/teams")
def teams():
    return render_template("teams.html")


if __name__ == "__main__":
    app.run(debug=True)
