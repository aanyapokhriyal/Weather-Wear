import os
from flask import Flask, render_template, request
from recommendations import get_outfit_recommendation

app = Flask(__name__)

MAX_LOCATION_LENGTH = 100


@app.route("/", methods=["GET", "POST"])
def index():
    recommendation = None
    weather = None
    location = ""
    error = None

    if request.method == "POST":
        location = request.form.get("location", "").strip()
        style = request.form.get("style")

        # Basic input validation
        if not location:
            error = "Please enter a location."
        elif len(location) > MAX_LOCATION_LENGTH:
            error = "Location name is too long. Please enter a valid city name."
        else:
            try:
                weather, recommendation = get_outfit_recommendation(location, style)
            except Exception as e:
                error = f"Something went wrong. Please try again. ({e})"

    return render_template(
        "index.html",
        recommendation=recommendation,
        weather=weather,
        location=location,
        error=error
    )


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode)