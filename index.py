import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # <-- Aquí está la importación que faltaba
from pydantic import BaseModel
from dotenv import load_dotenv
from models import BioBioChileSource
from exceptions import NewsAPIError, ChatServiceError
from services import ChatClient, HistorialChat

# 1. Cargamos las variables secretas de tu archivo .env
load_dotenv()

app = FastAPI(title="NewsHub & AI Chat")

# 2. Permisos CORS para que el HTML pueda hablar con el Backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

news_source = BioBioChileSource()
chat_client = ChatClient()
historial_global = HistorialChat()

class ChatRequest(BaseModel):
    mensaje: str
    modelo: str
    contexto: str = ""

@app.get("/api/noticias/nacional")
async def obtener_noticias_nacionales(offset: int = 0):
    try:
        return await news_source.obtener_noticias(offset=offset)
    except NewsAPIError as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/noticias/buscar")
async def buscar_noticias(q: str, offset: int = 0):
    try:
        return await news_source.buscar_noticias(q=q, offset=offset)
    except NewsAPIError as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat")
async def conversar_con_ia(request: ChatRequest):
    try:
        respuesta = await chat_client.enviar_mensaje(
            mensaje=request.mensaje,
            modelo=request.modelo,
            historial=historial_global,
            contexto=request.contexto
        )
        return {"respuesta": respuesta}
    except ChatServiceError as e:
        raise HTTPException(status_code=500, detail=str(e))
        
@app.post("/api/chat/limpiar")
async def limpiar_chat():
    historial_global.limpiar_historial()
    return {"status": "Historial limpio"}