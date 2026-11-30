from flask import Flask, jsonify

app = Flask(__name__)

books = [
    {
        "id": 1,
        "title": "Learning Python",
        "author": "Mark Lutz",
        "year": 1999
    },
    {
        "id": 2,
        "title": "Black Hat Python",
        "author": "Justin Seitz",
        "year": 2014
    }
]

@app.route("/api/books")
def get_books():
    return jsonify(books)


@app.route("/")
def home():
    return "Welcome to  Books API"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
