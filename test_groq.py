from groq import Groq
from dotenv import load_dotenv
import yfinance as yf
import requests
import os

# Cargar variables de entorno
load_dotenv()

# ── 1. DÓLAR OFICIAL ──────────────────────────────────────
mep = yf.Ticker("ARS=X")
precio_oficial = mep.history(period="1d")["Close"].iloc[-1]

# ── 2. DÓLAR BLUE ─────────────────────────────────────────
respuesta = requests.get("https://dolarapi.com/v1/dolares/blue")
blue = respuesta.json()
blue_compra = blue["compra"]
blue_venta = blue["venta"]

# ── 3. MERVAL ─────────────────────────────────────────────
merval = yf.Ticker("^MERV")
precio_merval = merval.history(period="1d")["Close"].iloc[-1]

# ── 4. RIESGO PAÍS ────────────────────────────────────────
respuesta_rp = requests.get("https://api.argentinadatos.com/v1/finanzas/indices/riesgo-pais/ultimo")
riesgo_pais = respuesta_rp.json()["valor"]

# ── 5. INFLACIÓN MENSUAL ──────────────────────────────────
respuesta_ipc = requests.get("https://api.argentinadatos.com/v1/finanzas/indices/inflacion")
inflacion = respuesta_ipc.json()[-1]["valor"]

# ── 6. ARMAR PROMPT ───────────────────────────────────────
datos = f"""
- Dólar oficial: {precio_oficial:.2f} ARS
- Dólar blue compra/venta: {blue_compra} / {blue_venta} ARS
- Merval: {precio_merval:,.0f} puntos
- Riesgo país: {riesgo_pais} puntos básicos
- Inflación mensual (último dato): {inflacion}%
"""

prompt = f"""
Sos un analista financiero argentino. Con estos datos de hoy, escribí un análisis para un newsletter financiero semanal.
Debe tener 3 párrafos cortos: uno sobre el dólar, uno sobre el mercado bursátil, y uno sobre el contexto macro general.
Tono profesional pero accesible.

{datos}
"""

# ── 7. GROQ ───────────────────────────────────────────────
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[{"role": "user", "content": prompt}]
)

print(response.choices[0].message.content)