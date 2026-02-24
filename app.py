from flask import Flask, request, jsonify, render_template
import sqlite3
from scraper import search_web
from wiki_search import search_wikipedia

app = Flask(__name__)

def get_answer(user_question):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT question, answer FROM knowledge")
    rows = cursor.fetchall()

    stopwords = {"what", "is", "the", "about", "define", "explain", "tell", "me"}

    user_words = [word for word in user_question.split() if word not in stopwords]

    for db_question, db_answer in rows:
        db_words = [word for word in db_question.split() if word not in stopwords]

        match_count = sum(word in user_words for word in db_words)

        if match_count >= 1:   # at least one meaningful word match
            conn.close()
            return db_answer

    conn.close()
    return None

def save_answer(question, answer):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("INSERT OR IGNORE INTO knowledge VALUES (?,?)", (question, answer))
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_question = request.json["question"].lower().strip()

    # 1️⃣ DATABASE SEARCH
    db_answer = get_answer(user_question)
    if db_answer:
        return jsonify({"answer": db_answer, "source": "database"})

    # 2️⃣ WIKIPEDIA SEARCH
    wiki_answer = search_wikipedia(user_question)
    if wiki_answer:
        save_answer(user_question, wiki_answer)
        return jsonify({"answer": wiki_answer, "source": "wikipedia"})

    # 3️⃣ WEB SEARCH (fallback)
    web_answer = search_web(user_question)

    if web_answer and "couldn't find" not in web_answer.lower():
        save_answer(user_question, web_answer)
        return jsonify({"answer": web_answer, "source": "web"})

    # 4️⃣ FINAL FALLBACK RESPONSE
    return jsonify({
        "answer": "Sorry, I couldn't find information about that.",
        "source": "bot"
    })

if __name__ == "__main__":
    app.run(debug=True)