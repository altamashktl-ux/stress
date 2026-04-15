import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

# ── Load your OpenAI key from the environment ──────────────────────────────
# Set it in your terminal before running:
#   export OPENAI_API_KEY="sk-..."          (Mac/Linux)
#   set    OPENAI_API_KEY=sk-...            (Windows CMD)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))


# ── Stress scoring ─────────────────────────────────────────────────────────
def calculate_stress(sleep, mood, pressure, energy):
    """
    Each slider is 1–5 where 5 = best condition.
    We invert 'pressure' because high pressure = more stress.
    Lower total score → higher stress.
    """
    inverted_pressure = 6 - int(pressure)   # 5→1, 1→5
    total = int(sleep) + int(mood) + inverted_pressure + int(energy)
    # Range: 4 (worst) – 20 (best)
    if total >= 15:
        return total, "Low"
    elif total >= 10:
        return total, "Medium"
    else:
        return total, "High"


# ── AI advice via OpenAI ───────────────────────────────────────────────────
def get_ai_advice(stress_level, user_input):
    """
    Calls gpt-4o-mini with a concise prompt.
    Falls back gracefully if the API is unavailable.
    """
    user_text = user_input.strip() if user_input else "No additional details provided."

    prompt = (
        f"You are a mental wellness assistant. "
        f"A user has {stress_level.lower()} stress. "
        f"They said: \"{user_text}\". "
        f"Give short, practical, supportive advice in under 100 words. "
        f"Use a warm, encouraging tone. No bullet points — write naturally."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=130,        # keep costs minimal
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        # Graceful fallback — no crash
        fallback = {
            "Low":    "You're doing well! Keep nurturing your good habits — a short walk or moment of gratitude can help maintain this positive momentum.",
            "Medium": "You're managing, but it's worth pausing. Try a 5-minute breathing exercise, step away from screens briefly, and drink a glass of water.",
            "High":   "Please be kind to yourself right now. Step away for 10 minutes, breathe slowly, and reach out to someone you trust. You don't have to handle everything alone.",
        }
        return fallback.get(stress_level, "Take a moment for yourself today. Small steps matter.")


# ── Routes ─────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()

    sleep    = data.get("sleep",    3)
    mood     = data.get("mood",     3)
    pressure = data.get("pressure", 3)
    energy   = data.get("energy",   3)
    user_input = data.get("user_input", "")

    score, stress_level = calculate_stress(sleep, mood, pressure, energy)
    advice = get_ai_advice(stress_level, user_input)

    return jsonify({
        "score":        score,
        "stress_level": stress_level,
        "advice":       advice,
    })


if __name__ == "__main__":
    app.run(debug=True)
