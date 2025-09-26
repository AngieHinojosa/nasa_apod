import os
from datetime import date
import requests
from dotenv import load_dotenv

load_dotenv()

NASA_API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")
APOD_ENDPOINT = "https://api.nasa.gov/planetary/apod"
TIMEOUT_S = 10

def obtener_apod(fecha):
    #consulta la API APOD para una fecha específica. 
    #va a retornar un dict con ok=True y los datos, o un ok=False con error. 

    params = {
        "api_key": NASA_API_KEY,
        "date": fecha.isoformat(),
    }

    try:
        resp = requests.get(APOD_ENDPOINT, params=params, timeout=TIMEOUT_S)

        if resp.status_code == 429:
            return {"ok": False, "error": "Límite de la API superado. Por favor intenta más tarde"}
        
        resp.raise_for_status()
        data = resp.json()

        media = data.get("media_type")
        resultado = {
            "ok": True,
            "titulo": data.get("title", ""),
            "fecha_iso": data.get("date", fecha.isoformat()),
            "media_type": media,
        }

        if media == "image":
            #si hay hdurl se usa, si no se usa la url normal
            resultado["imagen_url"] = data.get("hdurl") or data.get("url")
        else:
            return {"ok": False, "error": "No hay contenido disponible para esa fecha."}

        return resultado
    
    except requests.Timeout:
        return {"ok": False, "error": "Tiempo de espera agotado."}
    except requests.RequestException:
        return {"ok": False, "error": "Error al consultar la API de NASA."}
    except Exception:
        return {"ok": False, "error": "Error inesperado."}


