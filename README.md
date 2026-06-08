# NewsHub & AI Chat 📰🤖

Esta aplicación es un agregador de noticias asíncrono que consume la API de Bío Bío Chile y cuenta con un asistente de Inteligencia Artificial integrado (vía OpenRouter) capaz de leer y responder preguntas sobre el contexto de las noticias seleccionadas.

**🔗 URL de la aplicación en vivo (Vercel):** [https://programacion-avanzada-newshub-bravo.vercel.app/](https://programacion-avanzada-newshub-bravo.vercel.app/)

## Tecnologías Utilizadas
* **Backend:** Python, FastAPI, Uvicorn, Httpx (Peticiones asíncronas), Pydantic.
* **Frontend:** HTML5, Vanilla JavaScript, Tailwind CSS (vía CDN).
* **IA:** OpenRouter API (Modelos gratuitos como Llama 3, Gemma, Phi-3, etc.).
* **Testing:** Pytest, Pytest-asyncio.

## Extensiones Implementadas (Puntos Extra)
1. **Sistema de Favoritos (Frontend):** Se implementó persistencia de datos en el navegador utilizando `localStorage`. Los usuarios pueden guardar noticias y alternar entre la vista general y sus favoritos sin perder la información al recargar la página.
2. **Pruebas Unitarias (Backend):** Se incluyó el archivo `test_backend.py` con 5 tests unitarios asíncronos que validan el modelo de datos, la gestión del historial del chat y la conexión con los endpoints de Bío Bío.

## Instrucciones de Instalación y Ejecución Local

Si deseas correr este proyecto en tu propia máquina, sigue estos pasos:

1. **Clonar el repositorio y entrar a la carpeta:**
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd <NOMBRE_DE_LA_CARPETA>
