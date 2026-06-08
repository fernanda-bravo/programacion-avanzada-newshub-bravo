import os
import httpx
from exceptions import ChatServiceError

class HistorialChat:
    def __init__(self):
        self.mensajes = []

    def agregar_mensaje(self, rol: str, contenido: str) -> None:
        self.mensajes.append({"role": rol, "content": contenido})

    def limpiar_historial(self) -> None:
        self.mensajes.clear()
        
    def obtener_mensajes(self):
        return self.mensajes

class ChatClient:
    def __init__(self):
        # Leemos la clave secreta usando la librería que instalamos
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"

    async def enviar_mensaje(self, mensaje: str, modelo: str, historial: HistorialChat, contexto: str = "") -> str:
        prompt_usuario = mensaje
        
        # Si el usuario seleccionó noticias, inyectamos los títulos y contenido como contexto
        if contexto:
            prompt_usuario = f"Contexto de noticias seleccionadas:\n{contexto}\n\nPregunta del usuario: {mensaje}"
        
        historial.agregar_mensaje("user", prompt_usuario)
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": "http://localhost:8000",
            "X-Title": "NewsHub Tarea",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": modelo,
            "messages": historial.obtener_mensajes()
        }
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(self.api_url, headers=headers, json=payload, timeout=9.0)
                
                # Si OpenRouter se queja, capturamos su mensaje exacto
                if response.status_code != 200:
                    raise ChatServiceError(f"Error de OpenRouter {response.status_code}: {response.text}")
                    
                data = response.json()
                
                respuesta_ia = data["choices"][0]["message"]["content"]
                historial.agregar_mensaje("assistant", respuesta_ia)
                
                return respuesta_ia
        except Exception as e:
            raise ChatServiceError(str(e))