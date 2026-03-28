# Newsletter Financiero Argentino

Newsletter semanal generado automáticamente con IA, con datos reales del mercado argentino.

## Stack
- Python 3.12
- Groq API (modelo llama-3.3-70b-versatile)
- yfinance (dólar oficial y Merval)
- requests (dólar blue, riesgo país, inflación)
- python-dotenv (manejo seguro de API keys)

## Fuentes de datos
| Dato | Fuente |
|---|---|
| Dólar oficial | yfinance (ARS=X) |
| Dólar blue | dolarapi.com |
| Merval | yfinance (^MERV) |
| Riesgo país | argentinadatos.com |
| Inflación mensual | argentinadatos.com |

## Setup

### 1. Instalar dependencias
```bash
pip install groq yfinance requests python-dotenv
```

### 2. Crear archivo `.env` en la carpeta del proyecto
```
GROQ_API_KEY=tu_key_acá
```
- Conseguís tu key en [console.groq.com](https://console.groq.com)
- El archivo debe llamarse exactamente `.env` (sin espacios ni otros caracteres)
- **Nunca subas este archivo a GitHub**

### 3. Correr el script
```bash
python test_groq.py
```

## Estructura del proyecto
```
newsletter/
├── test_groq.py   # Script principal
├── .env           # API keys (no compartir)
└── README.md      # Esta documentación
```

## Próximos pasos
- [ ] Envío automático por email (SMTP con Zoho: nicolas@criptualiza.com)
- [ ] Formato HTML
- [ ] Programar ejecución semanal automática
