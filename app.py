from flask import Flask, render_template, request
import os
from populate_database import load_documents, split_documents, add_to_chroma
from query_data import query_rag

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    answer = None
    message = None

    if request.method == "POST":
        # Save uploaded PDFs
        files = request.files.getlist("pdfs")
        if not files or files[0].filename == "":
            message = "Please upload at least one PDF file."
        else:
            for file in files:
                file.save(os.path.join(UPLOAD_FOLDER, file.filename))
            
            # Process PDFs and add to Chroma
            documents = load_documents()
            chunks = split_documents(documents)
            add_to_chroma(chunks)

            # Get user question
            question = request.form.get("question")
            if question:
                answer = query_rag(question)

    return render_template("index.html", answer=answer, message=message)

if __name__ == "__main__":
    app.run(debug=True)
