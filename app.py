from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from zoneinfo import ZoneInfo
import os

app = Flask(__name__)

# ✅ FIXED DATABASE PATH (Render safe)
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'todo.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ✅ TIME FUNCTION
def ist_now():
    return datetime.now(ZoneInfo("Asia/Kolkata"))

# ✅ MODEL
class Todo(db.Model):
    sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(1000), nullable=False)
    date_created = db.Column(db.DateTime, default=ist_now)

    def __repr__(self):
        return f"{self.sno} - {self.title}"

# ✅ CREATE DB + TABLES (IMPORTANT FIX)
with app.app_context():
    db.create_all()

# ✅ HOME
@app.route("/", methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        title = request.form['title']
        desc = request.form['desc']
        todo = Todo(title=title, desc=desc)
        db.session.add(todo)
        db.session.commit()
        return redirect(url_for('home'))

    allTodo = Todo.query.all()
    return render_template('index.html', allTodo=allTodo)

# ✅ EDIT
@app.route("/edit/<int:sno>", methods=['GET', 'POST'])
def edit(sno):
    todo = Todo.query.get_or_404(sno)

    if request.method == 'POST':
        todo.title = request.form['title']
        todo.desc = request.form['desc']
        db.session.commit()
        return redirect('/')

    return render_template('edit.html', todo=todo)

# ✅ DELETE
@app.route("/delete/<int:sno>")
def delete(sno):
    todo = Todo.query.get_or_404(sno)
    db.session.delete(todo)
    db.session.commit()
    return redirect('/')

# ✅ ABOUT PAGE
@app.route("/about")
def about():
    return render_template("about.html")

# ✅ RUN (LOCAL ONLY)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)