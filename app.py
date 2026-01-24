from flask import Flask, jsonify
import os

app = Flask(__name__)

# ---------- LOGIC ----------
def convert_to_grade(mark):
    if 75 <= mark <= 100:
        return 'A'
    elif 65 <= mark <= 74:
        return 'B'
    elif 50 <= mark <= 64:
        return 'C'
    elif 0 <= mark < 50:
        return 'F'
    return 'Invalid'


def read_students(filename):
    students = []
    if not os.path.exists(filename):
        return students

    with open(filename, 'r') as file:
        for line in file:
            sid, name, course, mark = line.strip().split(',')
            mark = int(mark)
            students.append({
                "id": sid,
                "name": name,
                "course": course,
                "mark": mark,
                "grade": convert_to_grade(mark)
            })
    return students


# ---------- ROUTES ----------
@app.route("/")
def home():
    return "✅ Exam Result System API is running"


@app.route("/students")
def students():
    data = read_students("students.txt")
    return jsonify(data)


@app.route("/report")
def report():
    students = read_students("students.txt")
    marks = [s["mark"] for s in students]

    passed = len([m for m in marks if m >= 50])
    failed = len(marks) - passed

    return jsonify({
        "total_students": len(marks),
        "passed": passed,
        "failed": failed,
        "average": round(sum(marks) / len(marks), 2),
        "highest": max(marks),
        "lowest": min(marks)
    })
