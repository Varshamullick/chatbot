from flask import Flask, render_template, request, jsonify
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__, static_folder='static', template_folder='templates')

# In-memory chat history (simple global store)
chat_history = []

# Configure OpenAI client
openai_api_key = os.getenv('OPENAI_API_KEY')
if not openai_api_key:
    raise ValueError('OPENAI_API_KEY is not set. Please set it in your environment or .env file.')

client = OpenAI(api_key=openai_api_key)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json() or {}
    user_message = data.get('message', '').strip()

    if not user_message:
        return jsonify({'error': 'Empty message'}), 400

    # Save user message to history
    chat_history.append({ 'role': 'user', 'content': user_message })

    # Build messages for OpenAI using the conversation history
    messages = []
    for item in chat_history:
        messages.append({'role': item['role'], 'content': item['content']})

    try:
        # Use ChatCompletion API (adjust model as desired)
        resp = client.chat.completions.create(
            model='gpt-3.5-turbo',
            messages=messages,
            max_tokens=400,
            temperature=0.7,
        )

        assistant_text = resp.choices[0].message.content.strip()

        # Save assistant response to history
        chat_history.append({ 'role': 'assistant', 'content': assistant_text })

        return jsonify({
            'message': assistant_text,
            'history': chat_history
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/clear', methods=['POST'])
def clear_history():
    chat_history.clear()
    return jsonify({'status': 'cleared'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
