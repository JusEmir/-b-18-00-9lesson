import random


from flask import Flask

app = Flask(__name__)

facts_list = [
    "The Eiffel Tower can be 15 cm taller during the summer.",
    "Bananas are berries, but strawberries aren't.",
    "Honey never spoils and can last indefinitely.",
    "Octopuses have three hearts and blue blood.",
    "A day on Venus is longer than a year on Venus.",]
@app.route("/")
def hello_world():
    return """<h1>Hello, World!</h1>
    <a href="/random_fact">Посмотреть случайный факт!</a>"""
@app.route("/random_fact")
def random_fact():
    return f"""<p>{random.choice(facts_list)}</p>"
    <a href="/">Назад на главную</a>"""
@app.route("/secret")
def secret():
    return "<h1>Ты нашёл тайную страницу!</h1>"
'<img src="политика-USA-страны-meme-8968758.jpeg" alt="Secret Image">'

app.run(debug=True)