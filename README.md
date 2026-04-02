# DebateAI

A web-based AI debate partner built with Flask and powered by Groq's ultra-fast LLM inference. Enter any topic, choose your stance, and engage in a structured back-and-forth debate against an AI that always argues the opposing side.

---

## Features

- Real-time debate chat interface
- AI always takes the opposing side using structured arguments
- Powered by LLaMA 3.3 70B via Groq API
- Clean, responsive dark UI
- Conversation history maintained throughout the debate session

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| AI Inference | Groq API (LLaMA 3.3 70B) |
| Frontend | HTML, CSS, Vanilla JavaScript |
| Config | python-dotenv |

---

## Project Structure
```
debateai/
├── app.py              # Flask routes and Groq API integration
├── config.py           # Environment variable loader
├── requirements.txt    # Python dependencies
├── .env                # Secret keys (not committed)
├── .env.example        # Template for environment variables
├── .gitignore          # Git ignore rules
├── templates/
│   ├── index.html      # Home page with topic and stance selector
│   └── debate.html     # Live debate chat interface
└── static/
    ├── style.css       # Application styling
    └── script.js       # Chat logic and API communication
```

---

## Getting Started

### Prerequisites

- Python 3.8 or higher
- A free Groq API key from [console.groq.com](https://console.groq.com)

### Installation

1. Clone the repository
```bash
git clone https://github.com/asitgiri1234/debateai.git
cd debateai
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Create your environment file
```bash
cp .env.example .env
```

4. Add your Groq API key to `.env`
```
GROQ_API_KEY=your_api_key_here
```

5. Run the application
```bash
python app.py
```

6. Open your browser at `http://127.0.0.1:5000`

---

## How It Works

1. User enters a debate topic and selects a stance on the home page
2. Flask renders the debate chat interface
3. User types an opening argument and submits
4. JavaScript sends the message history to the `/api/debate` endpoint
5. Flask constructs a system prompt instructing the AI to argue the opposing side
6. Groq returns a counter-argument which is displayed in the chat
7. The conversation continues until the user ends the session

---

## Environment Variables

| Variable | Description | Required |
|---|---|---|
| `GROQ_API_KEY` | Your Groq API key | Yes |

---

## Available Models

The model can be changed in `config.py`. Recommended options:

| Model | Best For |
|---|---|
| `llama-3.3-70b-versatile` | Best quality arguments (default) |
| `llama3-8b-8192` | Faster responses, lighter usage |
| `mixtral-8x7b-32768` | Long, detailed arguments |

---

## Security

- Never commit your `.env` file — it is excluded via `.gitignore`
- Use `.env.example` to share required variable names with collaborators
- Rotate your API key immediately at [console.groq.com](https://console.groq.com) if it is ever exposed



## Author

Developed by asitgiri1234