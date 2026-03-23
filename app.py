import json
import os
import re
from flask import Flask, jsonify, render_template, request
from dotenv import load_dotenv

load_dotenv()

try:
    from openai import OpenAI
except Exception:
    OpenAI = None

app = Flask(__name__)

ALLOWED_LENGTHS = {"short", "medium", "long"}
MIN_CHARS = 80
MAX_CHARS = 12000


def get_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or OpenAI is None:
        return None
    return OpenAI(api_key=api_key)


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def build_demo_summary(text: str, length: str) -> tuple[str, list[str]]:
    sentences = re.split(r"(?<=[.!?])\s+", text)
    first_sentence = sentences[0] if sentences and sentences[0] else text[:180]
    topic_preview = text[:140] + ("..." if len(text) > 140 else "")

    summary_map = {
        "short": (
            f"This document appears to focus on: {first_sentence} "
            "The summary condenses the main idea into a brief overview for quick review."
        ),
        "medium": (
            f"This document discusses the following topic: {first_sentence} "
            "In demo mode, the app is simulating a medium-length summary by identifying the central theme "
            "and presenting the content as a concise overview rather than a full analysis."
        ),
        "long": (
            f"This document centers on: {first_sentence} "
            "In demo mode, the summarizer is producing an extended overview that highlights the topic, "
            "the likely purpose of the document, and the fact that supporting details would normally be "
            "compressed into a structured summary with takeaways."
        ),
    }

    takeaways = [
        f"Selected summary length: {length}.",
        f"Detected topic preview: {topic_preview}",
        "Demo mode is active; add OPENAI_API_KEY for model-generated summaries.",
    ]
    return summary_map[length], takeaways


def parse_model_response(content: str) -> tuple[str, list[str]]:
    try:
        data = json.loads(content)
        summary = str(data.get("summary", "")).strip()
        takeaways = data.get("takeaways", [])

        if not isinstance(takeaways, list):
            takeaways = []

        cleaned_takeaways = [
            str(item).strip()
            for item in takeaways
            if str(item).strip()
        ][:3]

        if summary:
            if not cleaned_takeaways:
                cleaned_takeaways = ["No structured takeaways were returned."]
            return summary, cleaned_takeaways
    except Exception:
        pass

    lines = [line.strip() for line in content.splitlines() if line.strip()]
    if not lines:
        return (
            "No summary content was returned.",
            ["No takeaways were detected in the response."],
        )

    summary = lines[0]
    takeaways = [line.lstrip("-•0123456789. ").strip() for line in lines[1:] if line.strip()][:3]

    if not takeaways:
        takeaways = ["Structured takeaways were not detected in the response."]

    return summary, takeaways


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/summarize", methods=["POST"])
def summarize():
    payload = request.get_json(force=True)
    raw_text = payload.get("text", "")
    length = payload.get("length", "medium")
    text = clean_text(raw_text)

    if length not in ALLOWED_LENGTHS:
        return jsonify({"error": "Invalid summary length selected."}), 400

    if not text:
        return jsonify({"error": "Please provide text to summarize."}), 400

    if len(text) < MIN_CHARS:
        return jsonify({"error": "Provide a longer document for better summarization."}), 400

    if len(text) > MAX_CHARS:
        return jsonify({"error": f"Document is too long. Maximum allowed length is {MAX_CHARS} characters."}), 400

    client = get_client()

    if client is None:
        summary, takeaways = build_demo_summary(text, length)
    else:
        prompt = f"""
    Summarize the user's document in {length} form.

    Return valid JSON only in this exact shape:
    {{
      "summary": "one concise paragraph",
      "takeaways": ["takeaway 1", "takeaway 2", "takeaway 3"]
    }}

    Rules:
    - Summary must be a single paragraph.
    - Provide exactly 3 takeaways.
    - Be clear, accurate, and concise.
    - Do not include markdown fences.
    - Do not include extra commentary.

    Document:
    {text}
    """.strip()

        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[
                {
                    "role": "system",
                    "content": "You summarize documents clearly and return structured JSON exactly as requested.",
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )

        content = response.choices[0].message.content.strip()
        summary, takeaways = parse_model_response(content)

    return jsonify(
        {
            "summary": summary,
            "takeaways": takeaways,
            "character_count": len(text),
            "length": length,
            "demo_mode": client is None,
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
