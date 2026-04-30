from flask import Flask, render_template, jsonify
from data import QUESTIONS

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/questions')
def get_questions():
    # Sending questions to frontend; answers are checked client-side for this project
    return jsonify(QUESTIONS)

if __name__ == '__main__':
    app.run(debug=True)