"""
Flask web server for the Lawyr (Judicial Cortex) RAG system.

Run:
    python app.py
Then open http://localhost:5000 in your browser.
"""
from flask import Flask, request, jsonify, send_from_directory
import os
import sys
from pathlib import Path
from werkzeug.utils import secure_filename

# Ensure the project root is on the path so `rag` imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

app = Flask(__name__, static_folder="static", static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB limit

ALLOWED_EXTENSIONS = {".pdf", ".txt", ".json"}


def _allowed(filename: str) -> bool:
    return Path(filename).suffix.lower() in ALLOWED_EXTENSIONS


# ── Page Routes ──────────────────────────────────────────
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


# ── API Routes ───────────────────────────────────────────
@app.route("/api/status", methods=["GET"])
def status():
    """Return vector store stats."""
    try:
        from rag.vector_store import get_collection_count
        from rag.config import DOCUMENTS_DIR, DATA_DIR
        count = get_collection_count()

        # List ingested files
        files = []
        if DOCUMENTS_DIR.exists():
            for f in sorted(DOCUMENTS_DIR.iterdir()):
                if f.suffix.lower() in (".pdf", ".txt"):
                    files.append({"name": f.name, "size": f.stat().st_size})
        if DATA_DIR.exists():
            for f in sorted(DATA_DIR.iterdir()):
                if f.suffix.lower() == ".json":
                    files.append({"name": f.name, "size": f.stat().st_size})

        return jsonify({"chunk_count": count, "status": "ok", "files": files})
    except Exception as e:
        return jsonify({"chunk_count": 0, "status": "error", "error": str(e), "files": []})


@app.route("/api/query", methods=["POST"])
def query():
    """
    Accept a legal question, run the RAG pipeline, return the answer.
    Body: { "question": "...", "mode": "lawyer" | "citizen", "web_search": true|false }
    """
    data = request.get_json(force=True)
    question = data.get("question", "").strip()
    mode = data.get("mode", "lawyer")
    web_search = data.get("web_search", True)

    if not question:
        return jsonify({"error": "Question is required."}), 400

    if mode not in ("lawyer", "citizen"):
        mode = "lawyer"

    try:
        from rag.query import rag_query
        result = rag_query(question, mode=mode, web_search=bool(web_search))
        return jsonify({
            "answer": result["answer"],
            "sources": result["sources"],
            "web_references": result.get("web_references", []),
            "similar_cases": result.get("similar_cases", []),
            "legal_concepts": result.get("legal_concepts", []),
            "citations": result.get("citations", []),
            "mode": result["mode"],
            "model": result["model"],
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/upload", methods=["POST"])
def upload():
    """
    Upload one or more files, save them, and ingest into the vector store.
    Returns ingestion stats.
    """
    if "files" not in request.files:
        return jsonify({"error": "No files provided."}), 400

    uploaded_files = request.files.getlist("files")
    if not uploaded_files:
        return jsonify({"error": "No files selected."}), 400

    from rag.config import DOCUMENTS_DIR, DATA_DIR
    from rag.ingest import ingest_file
    from rag.vector_store import get_collection_count

    results = []
    total_chunks = 0

    for f in uploaded_files:
        if not f.filename:
            continue

        if not _allowed(f.filename):
            results.append({"name": f.filename, "status": "skipped", "reason": "Unsupported file type. Use PDF, TXT, or JSON."})
            continue

        safe_name = secure_filename(f.filename)
        ext = Path(safe_name).suffix.lower()

        # Save JSON to data/, others to documents/
        if ext == ".json":
            save_path = DATA_DIR / safe_name
        else:
            save_path = DOCUMENTS_DIR / safe_name

        try:
            f.save(str(save_path))
            chunks = ingest_file(save_path)
            total_chunks += chunks
            results.append({"name": safe_name, "status": "ingested", "chunks": chunks})
        except Exception as e:
            results.append({"name": safe_name, "status": "error", "reason": str(e)})

    return jsonify({
        "results": results,
        "total_chunks_added": total_chunks,
        "collection_count": get_collection_count(),
    })


if __name__ == "__main__":
    print("=" * 50)
    print("  LAWYR — Web Interface")
    print("  http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host="0.0.0.0", port=5000)
