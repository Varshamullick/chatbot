# Flask AI Chatbot

Simple Flask-based AI chatbot that uses the OpenAI API to generate responses.

## Features
- Modern chat UI with real-time responses (HTML + CSS)
- Accepts user messages and returns AI-generated responses using GPT-3.5-Turbo
- Stores chat history in memory for the running session
- Clear chat history functionality
- Responsive design for mobile and desktop

## API Routes
- `GET /` - Homepage with chat UI
- `POST /chat` - Accepts `{ message: string }` and returns `{ message: string, history: [...] }`
- `POST /clear` - Clears in-memory chat history

## Requirements
- Python 3.8+
- An OpenAI API key (get one at https://platform.openai.com/api-keys)

## Setup Instructions

### 1. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Set up your OpenAI API key

**Option A: Using .env file (recommended)**
- Create a `.env` file in the project root
- Add: `OPENAI_API_KEY=sk-your-api-key-here`

**Option B: Using environment variable (Windows PowerShell)**

```powershell
$env:OPENAI_API_KEY = "sk-your-api-key-here"
```

### 4. Run the application:

```bash
python app.py
```

### 5. Open in your browser:

Navigate to `http://127.0.0.1:5000` and start chatting!

## Important Notes
- Chat history is stored in memory only—it clears when the server restarts
- Keep your `OPENAI_API_KEY` private; never commit it to version control
- Use `.gitignore` to exclude `.env` files
- You can change the model in `app.py` line 33 (currently set to `gpt-3.5-turbo`)
- Adjust `max_tokens` and `temperature` for different response styles

## Troubleshooting

**Error: "OPENAI_API_KEY is not set"**
- Ensure your API key is set in the `.env` file or environment variable

**Error: "401 Unauthorized"**
- Check that your API key is correct and active

**Server won't start**
- Make sure port 5000 is not in use
- Try changing the port in `app.py` line 58
