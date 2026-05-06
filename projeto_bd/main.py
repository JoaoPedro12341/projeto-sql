from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.secret_key = '123'


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cards.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(30), nullable=False)

class Card(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    subtitle = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=False)
    user_email = db.Column(db.String(80), nullable=False)

@app.route('/', methods=['GET', 'POST'])
def login():
    error = ''
    if request.method == 'POST':
        email = request.form['email']  
        password = request.form['password']

        users = User.query.all()

        for user in users:
            if user.email == email and user.password == password:
                session['user_email'] = user.email
                return redirect('/index')
            
        error = 'Credenciais inválidas. Tente novamente.'

    return render_template('login.html', error=error)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)