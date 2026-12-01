# 00-learning-platform-docs

Tämä repositorio sisältää universaalin oppimisalustan (`00-learning-platform-app`) ohjelmistotuotantodokumentaation, vaatimusmäärittelyn, arkkitehtuurikuvaukset sekä projektin tehtävälistan (*Docs-as-Code*).

## Paikallinen käynnistys

1. Aktivoi Python-virtuaaliympäristö:
   ```bash
   # Windows (Git Bash):
   source venv/Scripts/activate
   # Linux / macOS / WSL:
   source venv/bin/activate
   ```

2. Asenna riippuvuudet (jos ei vielä asennettu):
   ```bash
   pip install -r requirements.txt
   ```

3. Käynnistä paikallinen MkDocs-palvelin:
   ```bash
   mkdocs serve
   ```

4. Avaa selaimessa osoite `http://localhost:8000`.
