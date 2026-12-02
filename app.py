
from flask import Flask, render_template, request, flash
from werkzeug.exceptions import RequestEntityTooLarge

from analyzer.validator import validate_resume
from analyzer.resume_parser import extract_resume_text
from analyzer.analyzer import analyze_resume

app = Flask(__name__)

app.secret_key = "change-this-secret-key"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.route("/", methods=["GET", "POST"])
def index():
    results = None

    if request.method == "POST":
        try:
            resume_file = request.files.get("resume")

            is_valid, message = validate_resume(resume_file)

            if not is_valid:
                flash(message, "error")
                return render_template("index.html")

            resume_text = extract_resume_text(resume_file)
            results = analyze_resume(resume_text)

        except ValueError as error:
            flash(str(error), "error")

        except Exception:
            app.logger.exception("Unexpected resume analysis error")
            flash(
                "Something went wrong. Please try again.",
                "error"
            )

    return render_template("index.html", results=results)


@app.errorhandler(413)
@app.errorhandler(RequestEntityTooLarge)
def file_too_large(error):
    flash("File size must not exceed 5 MB.", "error")
    return render_template("index.html"), 413


@app.errorhandler(404)
def page_not_found(error):
    return "Page not found (404)", 404


if __name__ == "__main__":
    app.run(debug=True)
