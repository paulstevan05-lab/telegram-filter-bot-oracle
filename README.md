# Telegram Filter Bot (Oracle Edition)

Bot que filtra logs de Telegram según dominios definidos en `dominios.txt`.  
Funciona con mensajes de texto y archivos `.txt` o `.log` de gran tamaño (procesados en streaming, sin cargar todo en memoria).  
El bot elimina duplicados y guarda los resultados en archivos por dominio dentro de la carpeta `resultados/`.

---

## 🚀 Requisitos

- Python 3.9+
- Cuenta de Telegram (API ID y Hash)
- Bot Token de Telegram

---

## 📂 Archivos

- `forward_txt.py` → Script principal del bot  
- `dominios.txt` → Lista de dominios a filtrar  
- `requirements.txt` → Dependencias necesarias  
- `resultados/` → Carpeta donde se guardan los archivos filtrados  

---

## 🔧 Instalación (Oracle Cloud / VPS / Linux)

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3 python3-pip git -y
git clone https://github.com/paulstevan05-lab/telegram-filter-bot-oracle.git
cd telegram-filter-bot-oracle
pip install -r requirements.txt
