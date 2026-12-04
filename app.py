import os
import sqlite3
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "students.db")


def query(sql, values=()):
    """Run one SQL command and return the rows."""
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    with con:
        rows = con.execute(sql, values).fetchall()
    con.close()
    return rows


query("""CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT, total INTEGER, percentage REAL, grade TEXT)""")

PAGE = """
<!doctype html>
<title>Student Result</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  body { font-family: Arial, sans-serif; background: #F8D7DA; color: #3A2329; margin: 0; padding: 30px 16px; }
  .card { max-width: 420px; margin: auto; background: #FFF5F6; padding: 28px; border-radius: 16px; }
  h2 { text-align: center; color: #9D3C5B; }
  input { display: block; width: 100%; box-sizing: border-box; padding: 10px; margin-top: 4px;
          border: 1px solid #D9A3AD; border-radius: 8px; }
  button { width: 100%; padding: 12px; background: #9D3C5B; color: white; border: 0;
           border-radius: 8px; font-size: 16px; cursor: pointer; }
  .result { margin-top: 20px; background: #F6CDD3; padding: 4px 18px; border-radius: 12px; text-align: center; }
  table { width: 100%; border-collapse: collapse; margin-bottom: 14px; font-size: 14px; }
  th, td { padding: 6px 2px; border-bottom: 1px solid #D9A3AD; }
  button.delete { width: auto; padding: 4px 9px; font-size: 12px; }
</style>
<div class="card">
<h2>Student Result</h2>
<form method="post">
  Name: <input name="name" required><br><br>
  Maths: <input name="maths" type="number" min="0" max="100" required><br><br>
  English: <input name="english" type="number" min="0" max="100" required><br><br>
  Computer: <input name="computer" type="number" min="0" max="100" required><br><br>
  <button>Save Result</button>
</form>
{% if students %}
<div class="result">
  <h3>Saved Results ({{ students|length }})</h3>
  <table>
    <tr><th>Name</th><th>Total</th><th>%</th><th>Grade</th><th></th></tr>
    {% for s in students %}
    <tr>
      <td>{{ s.name }}</td><td>{{ s.total }}</td><td>{{ s.percentage }}</td><td>{{ s.grade }}</td>
      <td>
        <form method="post" action="/delete/{{ s.id }}" onsubmit="return confirm('Delete this result?')">
          <button class="delete">X</button>
        </form>
      </td>
    </tr>
    {% endfor %}
  </table>
</div>
{% endif %}
</div>
"""


def get_grade(percentage):
    if percentage >= 80:
        return "A+"
    elif percentage >= 70:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= 40:
        return "D"
    return "Fail"


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        total = sum(int(request.form[s]) for s in ["maths", "english", "computer"])
        percentage = round(total / 300 * 100, 2)
        query("INSERT INTO students (name, total, percentage, grade) VALUES (?, ?, ?, ?)",
              (request.form["name"], total, percentage, get_grade(percentage)))
        return redirect("/")  # so that refresh does not save twice
    students = query("SELECT * FROM students ORDER BY id DESC")
    return render_template_string(PAGE, students=students)


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    query("DELETE FROM students WHERE id = ?", (student_id,))
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)