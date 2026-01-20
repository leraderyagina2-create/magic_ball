from flask import Flask, render_template, request
import random

app = Flask(__name__)

answers = [
    "Бесспорно", "Мне кажется — да", "Пока неясно, попробуй снова", "Даже не думай",
    "Предрешено", "Вероятнее всего", "Спроси позже", "Мой ответ — нет",
    "Никаких сомнений", "Хорошие перспективы", "Лучше не рассказывать",
    "По моим данным — нет", "Можешь быть уверен в этом", "Да",
    "Сконцентрируйся и спроси опять", "Весьма сомнительно"
]

@app.route("/", methods=["GET", "POST"])
def index():
    answer = None
    if request.method == "POST":
        question = request.form.get("question")
        if question:
            answer = random.choice(answers)

    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(debug=True)
