import os
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from google import genai

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
  data = request.get_json() or {}
  prompt = data.get("prompt", "").strip()
  if not prompt:
    return jsonify({"error": "Prompt tidak boleh kosong"}), 400

  response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
)
  return jsonify({"reply": response.text})


if __name__ == "__main__":
  app.run(debug=True)