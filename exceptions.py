class NewsAPIError(Exception):
    """Excepción lanzada cuando falla la conexión con la API de noticias."""
    pass

class ChatServiceError(Exception):
    """Excepción lanzada cuando falla el servicio de IA (OpenRouter)."""
    pass