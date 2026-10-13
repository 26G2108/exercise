from random import choice, random

from flask import Flask, redirect, render_template, request
from flask_migrate import Migrate
from models import Task, db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://db_user:db_password@localhost/app_db"


db.init_app(app)
Migrate(app, db)


@app.route("/")
def index():
    tasks =Task.query.all()
    return render_template("index.html", title="ホーム" ,tasks=tasks)

@app.route("/create", methods=["POST"])
def create():
    task = Task(name=request.form["name"],deadline=request.form["deadline"])
    db.session.add(task)
    db.session.commit()
    return f"{task.id=}, {task.name=}, {task.deadline=}, {task.created_at=}"

@app.route("/update/<int:task_id>", methods=["GET", "POST"])
def update(task_id):
    task = Task.query.get(task_id)
    if request.method == "GET":
        return render_template("update.html",title="更新",task=task)
    task.name = request.form["name"]
    task.deadline =request.form["deadline"]
    db.session.commit()
    return redirect("/")

@app.route("/delete/<int:task_id>", methods=["GET","POST"])
def delete(task_id):
    task = Task.query.get(task_id)
    if request.method =="POST":
        db.session.delete(task)
        db.session.commit()
        return redirect("/")
    else:
      return render_template("delete.html" ,titlel="削除",task=task)



@app.route("/rand")
def rand():
    r = random()
    if r < 0.3:
        return f"{r=:.3f} smaller"
    elif r <= 0.7:
        return f"{r=:.3f} medium"
    else:
        return f"{r=:.3f} larger"


@app.route("/template")
def template():
    return render_template("template.html", greeting="hello", title="あいさつ")


@app.route("/template_list")
def template_list():
    students = []
    for n in range(1, 101):
        students.append(f"2xG2{n:03d}")
    return render_template("template_list.html", students=students, title="学生番号リスト")


@app.route("/template_dict")
def template_dict():
    students = {}
    for n in range(1, 101):
        students[f"2xG2{n:03d}"] = choice(["A", "B", "C"])

    return render_template("template_dict.html", classes=["A", "C"], students=students, title="学生ごとのクラス分け")
