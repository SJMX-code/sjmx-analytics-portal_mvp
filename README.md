# Portal Analytics MVP (Django)

Mini plataforma interna con:
- Formulario de captura de proceso
- API REST para guardar/consultar capturas
- Grafica de control (Highcharts Stock)

## 1) Requisitos

- Python 3.10+ instalado
- PowerShell (Windows)
- Conexion a internet (para cargar Highcharts desde CDN)

## 2) Instalacion

Desde la carpeta `portal_analytics`:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install django djangorestframework
```

## 3) Migraciones (crear BD)

```powershell
python manage.py migrate
```

## 4) Ejecutar en local

```powershell
python manage.py runserver 127.0.0.1:8000
```

Abrir:
- `http://127.0.0.1:8000/`

## 5) Compartir en red local

1. En `config/settings.py`, agregar la IP de la maquina en `ALLOWED_HOSTS`.
2. Ejecutar:

```powershell
python manage.py runserver 0.0.0.0:8000
```

3. Compartir URL:
- `http://TU_IP_LOCAL:8000/`

## 6) Endpoints API

- `GET /api/captures/?limit=300`
- `POST /api/captures/`
- `GET /api/control-series/`

Ejemplo `POST /api/captures/`:

```json
{
  "captured_at": "2026-02-20T13:30:00",
  "pasta": "CLASICA",
  "ph": 3.21,
  "gasto": 10,
  "carga": 200,
  "pulsaciones": 12,
  "observaciones": "demo",
  "pelabilidad": "Buena",
  "textura": "Firme"
}
```

## 7) Notas

- La base SQLite esta en `db.sqlite3`.
- Si quieres compartir datos, incluye `db.sqlite3`.
- No compartir carpetas de entorno virtual (`env`, `.venv`) ni `__pycache__`.
