# Setup Guide (Anfänger)

1. Python 3.10+ installieren
2. Projektordner öffnen: `/home/runner/work/discord/discord`
3. Virtuelle Umgebung:
   - `python -m venv venv`
   - Linux/Mac: `source venv/bin/activate`
   - Windows: `venv\Scripts\activate`
4. Abhängigkeiten installieren: `pip install -r requirements.txt`
5. `.env` erstellen aus `.env.example` und Token eintragen:
   - `DISCORD_TOKEN=xxx`
6. Bot starten: `python main.py`

## Discord Bot Token

1. https://discord.com/developers/applications
2. Neue Application erstellen
3. Unter **Bot** einen Bot anlegen
4. Token kopieren und in `.env` eintragen
5. OAuth2 URL Generator nutzen (Scope `bot` + `applications.commands`)
