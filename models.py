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
                # 1. Hacemos la petición a la API
                response = await client.get(url)
                response.raise_for_status()
                
                # 2. AQUÍ ESTÁ LA VARIABLE 'data' QUE FALTABA
                data = response.json()
                
                # 3. Extraemos la lista
                items = data if isinstance(data, list) else data.get('noticias', [])
                
                # 4. Limitamos a 15 noticias y limpiamos el HTML
                for item in items[:15]:
                    contenido_crudo = item.get('post_content', '')
                    contenido_limpio = re.sub(r'<[^>]+>', ' ', contenido_crudo).strip()
                    
                    if not contenido_limpio:
                        contenido_limpio = item.get('post_excerpt', '')

                    noticias.append(Noticia(
                        id=str(item.get('ID', 'N/A')),
                        titulo=item.get('post_title', 'Sin título'),
                        url=item.get('post_URL_https', ''),
                        contenido=contenido_limpio, 
                        fecha=item.get('post_date', '')
                    ))
        except Exception as e:
            raise NewsAPIError(f"Error al conectar con BioBio: {str(e)}")
            
        return noticias