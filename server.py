from flask import Flask, render_template

app = Flask(__name__)

nav = [
    { "title": "Главная", "URL": "/" },
    { "title": "Команда", "URL": "/komanda" },
    { "title": "Глоссарий", "URL": "/glossary" },
    { "title": "Об авторе", "URL": "/about" },
]

@app.context_processor
def global_context():
    return {
        "nav": nav
    }

@app.route("/")
def home():
    return render_template("index.html", name="Главная")

@app.route("/komanda")
def komanda_view():
    return render_template("komanda.html", name="Команда")

@app.route("/glossary")
def glossary_view():
    return render_template("glossary.html", name="Глоссарий")

@app.route("/about")
def about_view():
    return render_template("about.html", name="Об авторе")

if __name__ == '__main__':
   app.run(debug=True, port = 5000)