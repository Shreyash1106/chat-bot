Gemini AI Assistant (s1.png)

A conversational AI chatbot built with FastAPI backend and a modern HTML/CSS/JS frontend, powered by Google Gemini 2.5 Flash.

🖥️ Demo

![Gemini AI Assistant Demo](s1.png)

Chat with Google Gemini 2.5 Flash through a clean and responsive web interface with conversation memory, markdown rendering, and multilingual support.

---

## 🚀 Tech Stack

| Layer     | Technology                   |
|-----------|------------------------------|
| Backend   | FastAPI (Python)             |
| AI Model  | Google Gemini 2.5 Flash      |
| Frontend  | HTML, CSS, JavaScript        |
| Server    | Uvicorn (ASGI)               |

---

## 📁 Project Structure

```
Assistent/
├── main.py        # FastAPI backend + Gemini API integration
├── index.html     # Frontend chat UI
├── .env           # API key (do not commit to git)
├── .venv/         # Virtual environment
└── README.md      # Project documentation
```

---

## ⚙️ Setup & Installation

### 1. Create Virtual Environment
```bash
python -m venv .venv
```

### 2. Activate Virtual Environment
```bash
# Windows
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
.venv\Scripts\pip.exe install fastapi uvicorn google-genai python-multipart python-dotenv
```

### 4. Set API Key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```
Get your API key from [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

---

## ▶️ Run the Project

```bash
.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Then open your browser and go to:
```
http://127.0.0.1:8000
```

---

## 🔌 API Endpoints

| Method | Endpoint  | Description                    |
|--------|-----------|--------------------------------|
| GET    | `/`       | Serves the chat UI             |
| POST   | `/chat`   | Sends message to Gemini        |
| GET    | `/health` | Backend + model status check   |
| POST   | `/clear`  | Clears conversation history    |

### POST `/chat` — Request
```
Content-Type: multipart/form-data
message: "Your question here"
```

### POST `/chat` — Response
```json
{
  "reply": "AI response text",
  "history_length": 4
}
```

---

## ✨ Features

- **Multilingual** — Marathi, Hindi, English कोणत्याही भाषेत विचारा
- **Conversation memory** — मागील messages लक्षात ठेवतो
- **Markdown rendering** — bold, code blocks, lists render होतात
- **Real-time status** — backend connection live check
- **Clear chat** — conversation history reset
- **Input validation** — max 2000 characters
- **Retry logic** — rate limit errors वर auto retry
- **Token limit** — max 2048 output tokens per response

---

## 🔑 Configuration

API key `.env` file मधून येतो:
```
GEMINI_API_KEY=your_api_key_here
```

> ⚠️ `.env` file कधीही git मध्ये commit करू नका.

---

## 📦 Dependencies

- `fastapi` — Web framework
- `uvicorn` — ASGI server
- `google-genai` — Google Gemini AI SDK
- `python-multipart` — Form data parsing
- `python-dotenv` — Environment variable loading

