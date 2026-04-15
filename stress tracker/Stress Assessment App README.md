# MindPulse — Daily Stress Check-In

A minimal, beautiful Flask app that assesses your daily stress level using a 4-question form and generates personalised AI advice via OpenAI's `gpt-4o-mini`.

---

## 📁 Folder Structure

```
project/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

---

## 🚀 Setup (5 minutes)

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set your OpenAI API Key

**Mac / Linux:**
```bash
export OPENAI_API_KEY="sk-your-key-here"
```

**Windows (CMD):**
```cmd
set OPENAI_API_KEY=sk-your-key-here
```

**Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="sk-your-key-here"
```

> Get your key at: https://platform.openai.com/api-keys

### 3. Run the app
```bash
python app.py
```

### 4. Open in browser
```
http://127.0.0.1:5000
```

---

## 💰 Cost Estimate (OpenAI)

| Factor         | Value                         |
|----------------|-------------------------------|
| Model          | `gpt-4o-mini`                 |
| Max tokens     | 130 per request               |
| Prompt tokens  | ~50 per request               |
| Cost per call  | ~$0.00003  (nearly free)      |
| 1000 check-ins | ~$0.03                        |

The app calls the API **only once per form submission**, not on every input change.

---

## 🧠 Stress Scoring Logic

| Dimension      | Direction            |
|----------------|----------------------|
| Sleep quality  | Higher = less stress |
| Mood           | Higher = less stress |
| Pressure       | Higher = MORE stress |
| Energy level   | Higher = less stress |

**Score range:** 4 (highest stress) → 20 (lowest stress)

| Score | Level  |
|-------|--------|
| 15–20 | Low    |
| 10–14 | Medium |
| 4–9   | High   |

---

## ⚡ Key Design Decisions

- **No repeated API calls** — only fires on submit
- **Fallback messages** — if OpenAI is unavailable, users still get helpful advice
- **max_tokens=130** — keeps cost minimal while allowing meaningful responses
- **Modular code** — `calculate_stress()` and `get_ai_advice()` are separate functions
