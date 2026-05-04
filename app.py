from flask import Flask, request, jsonify, send_file
import httpx
import subprocess
import json

app = Flask(__name__)
import os
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    
    response = httpx.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [{"role": "user", "content": user_message}]
        }
    )
    
    data = response.json()
    return jsonify({"response": data["choices"][0]["message"]["content"]})

@app.route("/run", methods=["POST"])
def run_code():
    code = request.json.get("code")
    
    with open("temp.py", "w") as f:
        f.write(code)
    
    result = subprocess.run(
        ["python", "temp.py"],
        capture_output=True, text=True, timeout=30
    )
    
    return jsonify({
        "output": result.stdout,
        "error": result.stderr
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000, debug=True)