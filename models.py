import time
import httpx
import re
from pydantic import BaseModel
from typing import List
from exceptions import NewsAPIError

class Noticia(BaseModel):
    id: str
    titulo: str
    url: str
    contenido: str
    fecha: str

    def __str__(self) -> str:
        return f"{self.titulo} ({self.fecha})"

class NewsSource:
    async def obtener_noticias(self, offset: int = 0) -> List[Noticia]:
        raise NotImplementedError("Este método debe ser implementado.")
        
    async def buscar_noticias(self, q: str, offset: int = 0) -> List[Noticia]:
        raise NotImplementedError("Este método debe ser implementado.")

class BioBioChileSource(NewsSource):
    async def obtener_noticias(self, offset: int = 0) -> List[Noticia]:
        unix_time = int(time.time())
        # URL exacta sacada de las instrucciones de la tarea
        url = f"https://www.biobiochile.cl/lista/api/get-todo-sin-robin?offset={offset}&categorias-group-nacional&t={unix_time}"
        return await self._fetch(url)

    async def buscar_noticias(self, q: str, offset: int = 0) -> List[Noticia]:
        unix_time = int(time.time())
        # URL exacta sacada de las instrucciones de la tarea
        url = f"https://www.biobiochile.cl/lista/api/buscador?offset={offset}&search={q}&intervalo=&orden-ultimas&t={unix_time}"
        return await self._fetch(url)

    async def _fetch(self, url: str) -> List[Noticia]:
        noticias = []
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()
                
                # --- EL EXTRACTOR A PRUEBA DE BALAS ---
                items = []
                if isinstance(data, list):
                    items = data
                elif isinstance(data, dict):
                    # Escanea todo el JSON buscando automáticamente la caja que contenga las noticias
                    for valor in data.values():
                        # Si es una lista, y adentro tiene diccionarios, es nuestra lista de noticias
                        if isinstance(valor, list) and len(valor) > 0 and isinstance(valor[0], dict):
                            if len(valor) > len(items):
                                items = valor
                
                for item in items[:15]:
                    # Usamos las llaves EXACTAS que descubrimos en tu terminal
                    contenido_crudo = item.get('post_content') or item.get('resumen_de_ia') or item.get('extracto') or ''
                    contenido_limpio = re.sub(r'<[^>]+>', ' ', contenido_crudo).strip()

                    # Si Bío Bío no manda ID, usamos la URL como ID único para que tus Favoritos funcionen
                    id_seguro = str(item.get('ID') or item.get('id') or item.get('post_URL_https') or 'N/A')

                    noticias.append(Noticia(
                        id=id_seguro,
                        titulo=item.get('post_title') or item.get('titulo_html') or item.get('title') or 'Sin título',
                        url=item.get('post_URL_https') or item.get('url') or '',
                        contenido=contenido_limpio or 'Sin descripción', 
                        fecha=item.get('post_date') or item.get('raw_post_date') or ''
                    ))
        except Exception as e:
            raise NewsAPIError(f"Error al conectar con BioBio: {str(e)}")
            
        return noticias