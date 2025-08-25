from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from chatbot_nlp import get_response, get_suggestions

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    suggestions = get_suggestions()
    return render_template('index.html', suggestions=suggestions)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_name = data.get('name', 'User')
    user_message = data.get('message', '')

    if not user_message:
        return jsonify({"response": "Please enter a message."}), 400

    bot_response = get_response(user_message)
    bot_response = f"Hi {user_name}, {bot_response}"  # personalize response

    return jsonify({"response": bot_response})

if __name__ == '__main__':
    app.run(debug=True, port=8000)
