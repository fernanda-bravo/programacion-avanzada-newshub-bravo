import pytest
from models import Noticia, BioBioChileSource
from services import HistorialChat

# Test 1: Validar que el modelo Pydantic de Noticia se crea correctamente
def test_creacion_noticia_modelo():
    noticia = Noticia(
        id="123", 
        titulo="Título de Prueba", 
        url="https://test.com", 
        contenido="Extracto", 
        fecha="Hoy"
    )
    assert noticia.titulo == "Título de Prueba"
    assert noticia.id == "123"
    assert "Título de Prueba" in str(noticia)

# Test 2: Validar que el HistorialChat guarda mensajes
def test_historial_chat_agrega_mensaje():
    historial = HistorialChat()
    historial.agregar_mensaje("user", "Hola, IA")
    mensajes = historial.obtener_mensajes()
    
    assert len(mensajes) == 1
    assert mensajes[0]["role"] == "user"
    assert mensajes[0]["content"] == "Hola, IA"

# Test 3: Validar que el HistorialChat se limpia correctamente
def test_historial_chat_limpia_mensajes():
    historial = HistorialChat()
    historial.agregar_mensaje("user", "Mensaje 1")
    historial.agregar_mensaje("assistant", "Respuesta 1")
    
    historial.limpiar_historial()
    assert len(historial.obtener_mensajes()) == 0

# Test 4: Validar la conexión asíncrona a Bío Bío (Noticias Generales)
# Usamos el decorador @pytest.mark.asyncio porque la función usa 'await'
@pytest.mark.asyncio
async def test_biobio_obtener_noticias():
    fuente = BioBioChileSource()
    noticias = await fuente.obtener_noticias(offset=0)
    
    # Debe devolver una lista
    assert isinstance(noticias, list)
    # Si la API respondió bien y hay noticias, verificamos su estructura
    if len(noticias) > 0:
        assert isinstance(noticias[0], Noticia)
        assert noticias[0].titulo != "Sin título"

# Test 5: Validar el buscador asíncrono de Bío Bío
@pytest.mark.asyncio
async def test_biobio_buscar_noticias():
    fuente = BioBioChileSource()
    # Buscamos un término muy común para asegurar resultados
    noticias = await fuente.buscar_noticias(q="chile", offset=0)
    
    assert isinstance(noticias, list)