# NASA APOD

Aplicación web en Django que permite elegir una fecha y consultar la **APOD (Astronomy Picture of the Day)** de la NASA, para mostrar una imagen astronómica del día con su título.

---

## Requisitos
- Python 3.10+
- pip

---

## Cómo levantar (Windows / PowerShell)

```powershell
# 1) Clonar y entrar
git clone <URL_DE_TU_REPO> nasa-apod
cd nasa-apod

# 2) Entorno virtual
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip

# 3) Dependencias
pip install -r requirements.txt

# 4) Variables de entorno
#   Copia .env.example a .env y edítalo:
#   - Si tienes tu clave: NASA_API_KEY=TU_CLAVE
#   - Si no, deja DEMO_KEY (pero tiene límites bajos)
copy .env.example .env

# 5) Migraciones base de Django
python manage.py migrate

# 6) Runserver
python manage.py runserver
```

Abre: http://127.0.0.1:8000/

---

## Uso de la página
1. Elige una fecha en calendario o  manualmente. 
2. Presiona Buscar.  
3. Se muestra la imagen del día junto al título y la fecha seleccionada.

---

## Validaciones implementadas
- Acepta dos formatos de entrada: `yyyy-mm-dd` (propio del calendario) o `dd-mm-aaaa`.
- Rango permitido: entre **16-06-1995** y **hoy**.
- Mensajes de error en caso de fecha inválida o fuera del rango permitido.

---

## Posibles errores
- **429 con DEMO_KEY** → espera un rato o usa tu **API Key** personal (recomendado).
- **Timeout** → revisa conexión; prueba otra fecha; o aumenta `TIMEOUT_S` en `services.py`.
