import csv
import io
import sqlite3

from flask import Flask, Response, render_template, request

app = Flask(__name__)
FILTERS = ["category", "provider", "duration", "price"]


def search(db):
    query = "SELECT * FROM courses WHERE title LIKE ?"
    values = [f"%{request.args.get('q', '')}%"]
    for name in FILTERS:
        if request.args.get(name):
            query += f" AND {name} = ?"
            values.append(request.args[name])
    return db.execute(query, values)


@app.route("/")
def home():
    db = sqlite3.connect("data/courses.db")
    db.row_factory = sqlite3.Row
    options = {}
    for name in FILTERS:
        rows = db.execute(f"SELECT DISTINCT {name} FROM courses ORDER BY 1")
        options[name] = [row[0] for row in rows]
    courses = search(db).fetchall()
    db.close()
    return render_template("index.html", courses=courses,
                           options=options, q=request.args.get("q", ""))


@app.route("/export")
def export():
    db = sqlite3.connect("data/courses.db")
    result = search(db)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([column[0] for column in result.description])
    writer.writerows(result.fetchall())
    db.close()
    return Response(
        "\ufeff" + output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=courses.csv"},
    )


if __name__ == "__main__":
    app.run(debug=True)