from flask import Flask, request, render_template_string

app = Flask(__name__)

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
</style>
<div class="card">
<h2>Student Result</h2>
<form method="post">
  Name: <input name="name" required><br><br>
  Maths: <input name="maths" type="number" min="0" max="100" required><br><br>
  English: <input name="english" type="number" min="0" max="100" required><br><br>
  Computer: <input name="computer" type="number" min="0" max="100" required><br><br>
  <button>Show Result</button>
</form>
{% if result %}
<div class="result">
  <h3>{{ result.name }}</h3>
  <p>Total: {{ result.total }} / 300</p>
  <p>Percentage: {{ result.percentage }}%</p>
  <p>Grade: {{ result.grade }}</p>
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
    result = None
    if request.method == "POST":
        total = sum(int(request.form[s]) for s in ["maths", "english", "computer"])
        percentage = round(total / 300 * 100, 2)
        result = {
            "name": request.form["name"],
            "total": total,
            "percentage": percentage,
            "grade": get_grade(percentage),
        }
    return render_template_string(PAGE, result=result)


if __name__ == "__main__":
    app.run(debug=True)