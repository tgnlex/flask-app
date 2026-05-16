from flask import Flask 

app = Flask(__name__)

@app.route('/')
def index():
    return 'Index'

@app.route('/login')
def login():
    return 'Login'


@app.route('/user/<username>')
def profile(username):
    return f'{username}\s profile'


