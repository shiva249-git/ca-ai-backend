import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv

# -------------------------------
# Load Environment Variables
# -------------------------------
load_dotenv()

# Get API Key from .env
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Please set OPENAI_API_KEY in .env file")

# Initialize OpenAI Client
client = OpenAI(api_key=api_key)

# Initialize Flask app
app = Flask(__name__)
CORS(app)


# -------------------------------
# Home Route
# -------------------------------
@app.route("/")
def home():
    return "CA AI Server is Running"


# -------------------------------
# Chat API (AI Assistant)
# -------------------------------
@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_input = request.json.get("message")

        if not user_input:
            return jsonify({"reply": "Please enter a question."})

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"""
You are a professional Chartered Accountant in India.

Answer in structured format:
1. Legal Provision
2. Explanation
3. Practical Impact
4. Suggestion

Keep answers clear and simple.

Question:
{user_input}
"""
        )

        reply = response.output[0].content[0].text

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"reply": f"Error: {str(e)}"})


# -------------------------------
# Notice Analyzer API
# -------------------------------
@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        notice_text = request.json.get("text")

        if not notice_text:
            return jsonify({"result": "Please enter notice content."})

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=f"""
You are an expert Chartered Accountant handling GST and Income Tax notices.

Analyze the following notice and provide:

1. Issue involved
2. Relevant sections
3. Risk level (Low/Medium/High)
4. Suggested reply draft

Ensure the response is legally correct and professional.

Notice:
{notice_text}
"""
        )

        result = response.output[0].content[0].text

        return jsonify({"result": result})

    except Exception as e:
        return jsonify({"result": f"Error: {str(e)}"})


# -------------------------------
# Test Route
# -------------------------------
@app.route("/test")
def test():
    return "Test route working"


# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    print("Starting CA AI Server...")
    app.run(host="0.0.0.0", port=5000)
