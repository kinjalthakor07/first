from flask import Flask, render_template, request
import re

app = Flask(__name__)

STOPWORDS = {
    "with","and","or","a","an","the","in","for","to","of","on","at","by",
    "is","are","was","were","this","that","it"
}

NOISE_WORDS = {
    "developer","engineer","experience","knowledge","project","projects",
    "work","worked","using","based","build","built","candidate","responsible"
}

def extract_words(text):
    if not text:
        return []

    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    words = text.split()

    words = [
        w for w in words
        if w not in STOPWORDS and w not in NOISE_WORDS
    ]

    return words


@app.route("/", methods=["GET", "POST"])
def home():

    score = 0
    matched = []
    missing = []

    if request.method == "POST":

        job_text = request.form.get("job", "")
        resume_text = request.form.get("resume", "")

        job_words = set(extract_words(job_text))
        resume_words = set(extract_words(resume_text))

        if job_words:
            matched = list(job_words & resume_words)
            missing = list(job_words - resume_words)

            score = (len(matched) / len(job_words)) * 100

    return render_template(
        "index.html",
        score=round(score, 2),
        matched=matched,
        missing=missing
    )


if __name__ == "__main__":
    app.run(debug=True)