from fastapi import FastAPI, Form, Response, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os, time

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY not set in .env")

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = "You are a helpful, friendly, and concise AI assistant. Always reply in the same language the user writes in. If the user writes in Marathi, reply in Marathi. If in Hindi, reply in Hindi. If in English, reply in English. Format your responses using markdown where appropriate (bold, code blocks, bullet points)."

app = FastAPI(title="Gemini AI Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

conversation_history: list[types.Content] = []


@app.get("/")
def serve_index():
    try:
        with open(os.path.join(os.path.dirname(__file__), "index.html"), "r", encoding="utf-8") as f:
            return Response(content=f.read(), media_type="text/html")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/health")
def health():
    return {"status": "ok", "model": "gemini-2.5-flash", "history_length": len(conversation_history)}


@app.post("/chat")
async def chat(message: str = Form(...)):
    message = message.strip()
    if not message:
        raise HTTPException(status_code=400, detail="Message cannot be empty")
    if len(message) > 2000:
        raise HTTPException(status_code=400, detail="Message too long (max 2000 characters)")

    conversation_history.append(types.Content(role="user", parts=[types.Part(text=message)]))

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=conversation_history,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    max_output_tokens=2048
                )
            )
            reply = response.text
            conversation_history.append(types.Content(role="model", parts=[types.Part(text=reply)]))
            return {"reply": reply, "history_length": len(conversation_history)}
        except Exception as e:
            error_str = str(e)
            print(f"Attempt {attempt+1} error: {error_str}")
            if "429" in error_str and attempt < 2:
                time.sleep(5 * (attempt + 1))
                continue
            conversation_history.pop()
            raise HTTPException(status_code=502, detail=error_str)


@app.post("/clear")
def clear_history():
    conversation_history.clear()
    return {"message": "Conversation history cleared"}
