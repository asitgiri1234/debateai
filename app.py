from flask import Flask, render_template, request, jsonify
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL

app = Flask(__name__)

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is missing! Check your .env file.")

client = Groq(api_key=GROQ_API_KEY)   # ← use variable, never hardcode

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


@app.route("/debug")
def debug():
    return {
        "key_loaded": GROQ_API_KEY is not None,
        "key_preview": GROQ_API_KEY[:10] + "..." if GROQ_API_KEY else "MISSING",
        "model": GROQ_MODEL
    }


@app.route("/api/debate", methods=["POST"])
def debate_api():
    data     = request.get_json()
    topic    = data.get("topic", "")
    stance   = data.get("stance", "")
    messages = data.get("messages", [])

    system = f"{SYSTEM_PROMPT}\nTopic: {topic}\nUser's stance: {stance}\nYour role: Argue AGAINST this stance."

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "system", "content": system}] + messages,
            max_tokens=300,
            temperature=0.85
        )
        reply = response.choices[0].message.content
        return jsonify({"reply": reply})

    except Exception as e:
        print(f"GROQ ERROR: {str(e)}")
        return jsonify({"reply": f"⚠️ Groq API error: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)