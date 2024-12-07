from flask import Flask
from config import Config
from flask import render_template
from flask_wtf import CSRFProtect

app = Flask(__name__,template_folder='templates')
app.config.from_object(Config)

CSRFProtect(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/form")
def form():
    return render_template("form.html")

if __name__ == '__main__':
    app.run()