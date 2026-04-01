from flask import Flask, render_template, request, jsonify
import requests
from config import GROQ_API_KEY, GROQ_MODEL
from config import GROQ_API_KEY, GROQ_MODEL
print("KEY LOADED:", GROQ_API_KEY)   # ← add this temporarily
app = Flask(__name__)

SYSTEM_PROMPT = """You are a world-class debate opponent. 
The user will give you a topic and take one side. 
You ALWAYS argue the opposing side with strong, structured arguments.
Use evidence, logic, and rhetorical skill. Keep responses under 150 words.
Format: Start with a counter-argument, then give 2-3 supporting points."""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/debate")
def debate():
    topic = request.args.get("topic", "")
    stance = request.args.get("stance", "")
    return render_template("debate.html", topic=topic, stance=stance)


@app.route("/api/debate", methods=["POST"])
def debate_api():
    data = request.get_json()
    topic    = data.get("topic", "")
    stance   = data.get("stance", "")
    messages = data.get("messages", [])

    system = f"{SYSTEM_PROMPT}\nTopic: {topic}\nUser's stance: {stance}\nYour role: Argue AGAINST this stance."

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": GROQ_MODEL,
        "messages": [{"role": "system", "content": system}] + messages,
        "max_tokens": 300,
        "temperature": 0.85
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=payload)
    result   = response.json()

    reply = result["choices"][0]["message"]["content"]
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)