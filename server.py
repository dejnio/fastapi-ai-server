import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI

# Inicjalizacja
app = FastAPI(title="Moje AI w Chmurze")


# Model Danych
class Zapytanie(BaseModel):
    tekst: str


# ENDPOINTY
@app.get("/")
def home():
    return {"status": "online", "message": "Serwer działa w chmurze!"}


@app.post("/chat")
def chat(dane: Zapytanie):
    # WAŻNE: W chmurze klucze API pobiera się ze zmiennych środowiskowych,
    # a nie wpisuje na sztywno w kodzie (bezpieczeństwo!).
    api_key = os.environ.get("GOOGLE_API_KEY")

    if not api_key:
        raise HTTPException(status_code=500, detail="Brak klucza API na serwerze!")

    try:
        model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
        response = model.invoke(dane.tekst)
        return {"odpowiedz": response.content}
    except Exception as e:
        return {"blad": str(e)}