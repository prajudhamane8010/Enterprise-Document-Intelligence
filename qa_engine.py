import requests

def generate_answer(question, matches, use_ollama=False, model="llama3.2:1b"):
    """Answer using retrieved passages; optionally ask a local Ollama model."""
    if not matches:
        return ("I couldn't find a relevant passage in the uploaded documents. "
                "Try asking a question using terms that appear in the files."), "Document search"

    context = "\n\n".join(
        f"Source: {item['source']}\nPassage: {item['text']}" for item in matches
    )

    if use_ollama:
        prompt = (
            "Answer the question using only the context below. "
            "If the answer is not in the context, say that the documents do not provide it. "
            "Do not invent facts.\n\n"
            f"CONTEXT:\n{context}\n\nQUESTION: {question}\n\nANSWER:"
        )
        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={"model": model, "prompt": prompt, "stream": False},
                timeout=120,
            )
            response.raise_for_status()
            answer = response.json().get("response", "").strip()
            if answer:
                return answer, f"Ollama ({model}) + document retrieval"
        except requests.RequestException as exc:
            return (
                "I couldn't connect to Ollama. Make sure Ollama is running and the selected "
                f"model is installed. Technical detail: {exc}"
            ), "Ollama connection error"

    # Safe baseline: show the best retrieved passages rather than inventing a summary.
    excerpts = "\n\n".join(
        f"**From {item['source']}:**\n{item['text']}" for item in matches[:3]
    )
    return (
        "I found these passages that may answer your question. "
        "Enable the Ollama option in the sidebar to generate a natural-language answer.\n\n"
        + excerpts
    ), "TF-IDF retrieval (no LLM)"
