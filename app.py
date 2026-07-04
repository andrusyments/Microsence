from flask import Flask, render_template, request
from tools.media import calculate_media
from tools.bacterial import identify_bacteria
from tools.sequence import analyze_sequence

app = Flask(__name__)


# =========================
# Home
# =========================
@app.route("/")
def home():
    return render_template("home.html")


# =========================
# Bacterial Identification
# =========================
@app.route("/bacterial", methods=["GET", "POST"])
def bacterial():

    if request.method == "POST":

        data = {
            "gram": request.form["gram"],
            "shape": request.form["shape"],
            "arrangement": request.form["arrangement"],
            "indole": request.form["indole"],
            "mr": request.form["mr"],
            "vp": request.form["vp"],
            "citrate": request.form["citrate"],
            "motility": request.form["motility"],
            "catalase": request.form["catalase"]
        }

        results = identify_bacteria(data)

        return render_template(
            "bacterialResult.html",
            results=results
        )

    return render_template("bacterial.html")

# =========================
# Media Calculator
# =========================
@app.route("/media", methods=["GET", "POST"])
def media():

    from flask import request

    if request.method == "POST":

        media_name = request.form["media"]

        volume = request.form["volume"]

        result = calculate_media(media_name, volume)

        return render_template(
            "mediaResult.html",
            title=media_name,
            result=result,
            volume=volume
        )

    return render_template("media.html")

# =========================
# Sequence Analyzer
# =========================
@app.route("/sequence", methods=["GET", "POST"])
def sequence():

    if request.method == "POST":

        file = request.files["fasta"]

        result = analyze_sequence(file)

        return render_template(
            "sequenceResult.html",
            result=result
        )

    return render_template("sequence.html")


# =========================
# BLAST
# =========================
@app.route("/manual")
def manual():
    return render_template("user_manual.html")

# =========================
# About
# =========================
@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)