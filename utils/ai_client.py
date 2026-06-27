from flask import current_app
from google import genai

_client = None


def _get_client():
    global _client
    if _client is None:
        api_key = current_app.config["GEMINI_API_KEY"]
        _client = genai.Client(api_key=api_key)
    return _client


def build_prompt(document_text, question):
    return (
        "You are a helpful assistant answering questions about the document below.\n"
        "Use only the information in the document. If the answer is not in the "
        "document, say you could not find it.\n\n"
        "--- DOCUMENT ---\n"
        f"{document_text}\n"
        "--- END DOCUMENT ---\n\n"
        f"Question: {question}"
    )


def generate(prompt):
    """Send prompt to Gemini and return the answer string."""
    try:
        client = _get_client()
        model = current_app.config["GEMINI_MODEL"]
        response = client.models.generate_content(model=model, contents=prompt)
        return response.text
    except Exception as e:
        return (
            f"Sorry, I couldn't get an answer right now. "
            f"Please try again later. (Error: {type(e).__name__})"
        )
