from flask import Flask, render_template, request, jsonify

from chatbot import ask_question
import os
from werkzeug.utils import secure_filename
from vector_store import create_vector_store

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    question = data.get("question", "")

    if not question:
        return jsonify({
            "answer": "Please enter a question."
        })

    response = ask_question(question)

    return jsonify(response)

@app.route("/upload", methods=["POST"])
def upload():

    upload_folder = "../uploads"

    os.makedirs(upload_folder, exist_ok=True)

    files = request.files.getlist("files")

    uploaded_files = []

    for file in files:

        filename = secure_filename(file.filename)

        path = os.path.join(upload_folder, filename)

        file.save(path)

        create_vector_store(path)

        uploaded_files.append(filename)

    return jsonify({

        "message": "Documents indexed successfully.",

        "files": uploaded_files

    })


if __name__ == "__main__":
    app.run(debug=True)