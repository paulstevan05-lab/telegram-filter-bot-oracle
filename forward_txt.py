import os
import re
from telethon import TelegramClient, events

# Configura tus credenciales
api_id = int(os.getenv("API_ID", 123456))  # pon tus valores reales
api_hash = os.getenv("API_HASH", "your_api_hash")
bot_token = os.getenv("BOT_TOKEN", "your_bot_token")

# Cargar lista de dominios
with open("dominios.txt", "r", encoding="utf-8") as f:
    DOMINIOS = [d.strip().lower() for d in f if d.strip()]

# Regex inteligentes
REGEX_EMAIL = re.compile(r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}):(\S+)')
REGEX_RUT = re.compile(r'(\d{1,2}\.?\d{3}\.?\d{3}-[\dkK]):(\S+)')
REGEX_USERPASS = re.compile(r'([a-zA-Z0-9._-]+):(\S+)')
REGEX_PHONE = re.compile(r'(\+?\d{7,15}):(\S+)')

# Carpeta para guardar resultados
os.makedirs("resultados", exist_ok=True)

client = TelegramClient("bot_session", api_id, api_hash).start(bot_token=bot_token)

def normalizar_rut(rut: str) -> str:
    """Limpia puntos en RUT y lo devuelve en formato estándar."""
    return rut.replace(".", "").upper()

def extraer_credenciales(linea: str):
    """Intenta extraer credenciales de una línea usando los regex."""
    for regex in [REGEX_EMAIL, REGEX_RUT, REGEX_PHONE, REGEX_USERPASS]:
        match = regex.search(linea)
        if match:
            user, password = match.group(1), match.group(2)
            if "-" in user and user.replace(".", "").replace("-", "").isdigit():  # es RUT
                user = normalizar_rut(user)
            return f"{user}:{password}"
    return None

def guardar_credencial(dominio: str, credencial: str):
    """Guarda credenciales en un archivo sin duplicados."""
    path = os.path.join("resultados", f"{dominio}.txt")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            existentes = set(line.strip() for line in f)
    else:
        existentes = set()
    if credencial not in existentes:
        with open(path, "a", encoding="utf-8") as f:
            f.write(credencial + "\n")

async def procesar_linea(linea: str):
    for dominio in DOMINIOS:
        if dominio in linea.lower():
            cred = extraer_credenciales(linea)
            if cred:
                guardar_credencial(dominio, cred)

async def procesar_archivo(path: str):
    """Procesa un archivo grande en streaming."""
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for linea in f:
            await procesar_linea(linea)

@client.on(events.NewMessage)
async def handler(event):
    if event.file:  # 📂 Si envían un archivo adjunto
        filename = event.file.name
        if filename and (filename.endswith(".txt") or filename.endswith(".log")):
            path = await event.download_media()  # descarga archivo
            await procesar_archivo(path)
            os.remove(path)  # limpiar después
    else:  # 📝 Mensaje de texto normal
        lineas = event.raw_text.splitlines()
        for linea in lineas:
            await procesar_linea(linea)

print("🚀 Bot filtrador en marcha...")
client.run_until_disconnected()
