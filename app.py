from flask import Flask, request, render_template_string
import time

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>LifeHelper AI</title>
    <style>
        body {
            background: linear-gradient(120deg, #0f2027, #203a43, #2c5364);
            font-family: Arial, sans-serif;
            color: white;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }

        .card {
            background: rgba(0,0,0,0.4);
            padding: 30px;
            border-radius: 15px;
            width: 350px;
            animation: fadeIn 1s ease;
        }

        h1 {
            text-align: center;
        }

        select, button {
            width: 100%;
            padding: 10px;
            margin-top: 10px;
            border-radius: 8px;
            border: none;
        }

        button {
            background: #00c6ff;
            font-size: 16px;
            cursor: pointer;
            transition: 0.3s;
        }

        button:hover {
            background: #0072ff;
        }

        .result {
            margin-top: 20px;
            padding: 15px;
            background: rgba(255,255,255,0.1);
            border-radius: 10px;
            animation: fadeIn 1s ease;
        }

        .thinking {
            text-align: center;
            animation: pulse 1s infinite;
        }

        @keyframes fadeIn {
            from {opacity: 0; transform: translateY(20px);}
            to {opacity: 1; transform: translateY(0);}
        }

        @keyframes pulse {
            0% {opacity: 0.5;}
            50% {opacity: 1;}
            100% {opacity: 0.5;}
        }
    </style>
</head>

<body>
    <div class="card">
        <h1>LifeHelper AI</h1>

        <form method="post">
            <label>Mood</label>
            <select name="mood">
                <option>happy</option>
                <option>sad</option>
                <option>stressed</option>
                <option>tired</option>
            </select>

            <label>Energy Level</label>
            <select name="energy">
                <option>low</option>
                <option>medium</option>
                <option>high</option>
            </select>

            <label>Main Goal Today</label>
            <select name="goal">
                <option>study</option>
                <option>relax</option>
                <option>decide</option>
            </select>

            <button type="submit">Ask AI</button>
        </form>

        {% if thinking %}
            <p class="thinking">AI is thinking...</p>
        {% endif %}

        {% if result %}
            <div class="result">{{ result }}</div>
        {% endif %}
    </div>
</body>
</html>
"""

def get_ai_advice(mood, energy, goal):
    if mood == "stressed" and energy == "low":
        return "You are overloaded. Take a short break, drink water, and slow down."

    if goal == "study":
        if energy == "high":
            return "Great time to study! Focus for 25 minutes, then take a break."
        else:
            return "Study lightly. Review notes instead of learning new topics."

    if goal == "relax":
        return "Relax your mind. Avoid screens for 10 minutes and breathe deeply."

    if goal == "decide":
        return "Write down your options. Choose the one that helps you long-term."

    return "Take care of yourself today. Small steps matter."

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        mood = request.form["mood"]
        energy = request.form["energy"]
        goal = request.form["goal"]

        time.sleep(1.5)  # AI thinking effect

        advice = get_ai_advice(mood, energy, goal)
        return render_template_string(HTML, result=advice)

    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
