from flask import Flask, render_template

app = Flask(__name__)

reportCard = [
    {
        "name": "legal",
        "grade": "B+",
        "research": "hello"
    },
    {
        "name": "economic",
        "grade": "B+",
        "research": "hello"
    },
    {
        "name": "ethical",
        "grade": "B+",
        "research": "hello"
    },
]

@app.route('/')
def index():
    return render_template("index.html")

if __name__ == '__main__':
    app.run(debug = True)
