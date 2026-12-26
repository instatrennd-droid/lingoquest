import os
from flask import Flask, render_template, jsonify

app = Flask(__name__)

LESSONS = {
    "russian_basics": {
        "title": "Russian Basics 1",
        "language": "Russian",
        "description": "Essential greetings & everyday words",
        "questions": [
            {
                "type": "mcq",
                "prompt": "What does 'Привет' mean?",
                "pronunciation": "Privet",
                "options": ["Goodbye", "Hello / Hi", "Thank you", "Please"],
                "answer": "Hello / Hi"
            },
            {
                "type": "mcq",
                "prompt": "How do you say 'Thank you' in Russian?",
                "pronunciation": "Спасибо",
                "options": ["Пожалуйста (Pozhaluysta)", "Да (Da)", "Спасибо (Spasibo)", "Нет (Net)"],
                "answer": "Спасибо (Spasibo)"
            },
            {
                "type": "mcq",
                "prompt": "What does 'Как дела?' mean?",
                "pronunciation": "Kak dela?",
                "options": ["How are you?", "What is your name?", "Where are you from?", "Good night"],
                "answer": "How are you?"
            },
            {
                "type": "mcq",
                "prompt": "Select the Russian word for 'Friend'",
                "pronunciation": "Друг",
                "options": ["Брат (Brat)", "Дом (Dom)", "Друг (Drug)", "Вода (Voda)"],
                "answer": "Друг (Drug)"
            },
            {
                "type": "mcq",
                "prompt": "What does 'Я учу русский' mean?",
                "pronunciation": "Ya uchu russkiy",
                "options": ["I speak English", "I am learning Russian", "I live in Russia", "I like music"],
                "answer": "I am learning Russian"
            }
        ]
    },
    "russian_phrases": {
        "title": "Daily Phrases",
        "language": "Russian",
        "description": "Useful phrases for chatting with friends",
        "questions": [
            {
                "type": "mcq",
                "prompt": "What does 'Доброе утро' mean?",
                "pronunciation": "Dobroye utro",
                "options": ["Good evening", "Good morning", "Good night", "See you later"],
                "answer": "Good morning"
            },
            {
                "type": "mcq",
                "prompt": "How do you say 'I don't understand'?",
                "pronunciation": "Я не понимаю",
                "options": ["Я не понимаю", "Я знаю", "Всё хорошо", "Извини"],
                "answer": "Я не понимаю"
            },
            {
                "type": "mcq",
                "prompt": "What does 'Извини' mean?",
                "pronunciation": "Izvini",
                "options": ["Welcome", "Sorry / Excuse me", "Yes", "Maybe"],
                "answer": "Sorry / Excuse me"
            },
            {
                "type": "mcq",
                "prompt": "Select the translation for 'See you soon'",
                "pronunciation": "До скорого",
                "options": ["До скорого (Do skorogo)", "Доброй ночи (Dobroy nochi)", "Приятно (Priyatno)", "Пока (Poka)"],
                "answer": "До скорого (Do skorogo)"
            }
        ]
    }
}

@app.route("/")
def home():
    lesson_list = [
        {
            "id": key,
            "title": val["title"],
            "language": val["language"],
            "description": val["description"],
            "count": len(val["questions"])
        }
        for key, val in LESSONS.items()
    ]
    return render_template("index.html", lessons=lesson_list)

@app.route("/api/lesson/<lesson_id>")
def get_lesson(lesson_id):
    lesson = LESSONS.get(lesson_id)
    if not lesson:
        return jsonify({"error": "Lesson not found"}), 404
    return jsonify(lesson)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
