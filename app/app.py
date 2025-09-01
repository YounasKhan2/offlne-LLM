# Flask backend for Offline LLM Web App
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return "Offline LLM Web App Backend is running."

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    prompt = data.get('prompt', '')
    # Placeholder for LLM response
    response = "[LLM response will appear here]"
    return jsonify({'response': response})

if __name__ == '__main__':
    app.run(debug=True)
