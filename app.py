from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)
model = pickle.load(open("model/model.pkl", "rb"))

def get_grade(marks):
    if marks >= 90: return "A+", "Outstanding"
    elif marks >= 80: return "A", "Excellent"
    elif marks >= 70: return "B", "Good"
    elif marks >= 60: return "C", "Average"
    elif marks >= 50: return "D", "Below Average"
    else: return "F", "Fail"

def get_tips(study, attendance, sleep, assignment, previous):
    tips = []
    if study < 4: tips.append("📚 Study karo zyada — kam se kam 4-6 ghante roz")
    if attendance < 75: tips.append("🏫 Attendance badhao — 75% minimum zaroor honi chahiye")
    if sleep < 6: tips.append("😴 Neend poori lo — 7-8 ghante sona cognition improve karta hai")
    if assignment < 60: tips.append("✏️ Assignments seriously lo — ye GPA affect karta hai")
    if previous < 50: tips.append("🔁 Purane topics revise karo aur weak areas fix karo")
    if not tips: tips.append("🌟 Sab kuch theek hai! Keep it up!")
    return tips

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    features = np.array([[
        float(data["study_hours"]),
        float(data["attendance"]),
        float(data["previous_marks"]),
        float(data["assignment_score"]),
        float(data["sleep_hours"])
    ]])
    predicted = model.predict(features)[0]
    predicted = round(float(np.clip(predicted, 0, 100)), 1)
    grade, status = get_grade(predicted)
    tips = get_tips(
        float(data["study_hours"]),
        float(data["attendance"]),
        float(data["sleep_hours"]),
        float(data["assignment_score"]),
        float(data["previous_marks"])
    )
    return jsonify({
        "marks": predicted,
        "grade": grade,
        "status": status,
        "pass": predicted >= 50,
        "tips": tips
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)