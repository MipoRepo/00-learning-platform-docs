# Luento 2.1: Python-ympäristö, FastAPI & Pydantic 

* **Moduuli:** 2. Backend ja REST API
* **Liittyy sovelluksen osaan:** Palvelinpuolen sovellusmoottori (`backend/`), virtuaaliympäristö (`venv`), JSON-kurssipakettien rakenteen tarkistus (`schemas.py`) sekä HTTP-rajapinnat (`main.py`).

---

## 1. Johdanto: Mitä Backend eli taustajärjestelmä tekee?

Kun käyttäjä avaa oppimisalustamme selaimessa, selain (Frontend) on aluksi vain tyhjä kuori: siinä on painikkeet, valikot ja asettelu, mutta ei vielä yhtään kurssia eikä tietoa opiskelijan edistymisestä.

**Backend (taustajärjestelmä)** on palvelimella pyörivä Python-ohjelma, joka toimii sovelluksen "aivoina ja varastonhoitajana". Sen kolme päätehtävää ovat:

1. **Tiedon lukeminen:** Se hakee kovalevyltä kurssikansiot (`content-modules/`) ja oppituntien JSON-tiedostot.
2. **Tiedon tarkistaminen:** Se varmistaa ennen lähettämistä, ettei JSON-tiedostosta puutu tärkeitä kenttiä (kuten otsikkoa tai oppitunnin lohkoja).
3. **Edistymisen tallentaminen:** Kun opiskelija kuittaa oppitunnin tehdyksi tai vaihtaa tumman tilan päälle, Backend tallentaa muutoksen pysyvästi `data/progress.json`-tiedostoon.

---

## 2. Python-virtuaaliympäristö (`venv`) – Oma eristetty työkalupakki

### Miksi virtuaaliympäristöä tarvitaan?
Kun asennat tietokoneelle Pythonin, se on perusmuodossaan kuin tyhjä verstas. Rakentaaksemme web-palvelimen tarvitsemme ulkopuolisia lisäosia eli **kirjastoja** (kuten `fastapi` ja `uvicorn`).

Jos asentaisit kaikki kirjastot suoraan koko tietokoneen yhteiseen Pythoniin, eri projektit alkaisivat ennen pitkää riidellä keskenään: yksi projekti vaatisi kirjastosta versiota 1.0 ja toinen versiota 2.0.

**Virtuaaliympäristö (`venv`, *Virtual Environment*)** ratkaisee tämän luomalla projektin omaan kansioon (`backend/venv/`) täysin eristetyn Python-kopion ja oman työkalupakin. Kaikki tähän projektiin asennetut kirjastot pysyvät siististi vain tämän kansion sisällä, eikä niitä koskaan viedä GitHubiin (siksi lisäsimme `venv/`-rivin `.gitignore`-tiedostoon).

### Kolme tärkeintä komentoa terminaalissa

1. **Virtuaaliympäristön luominen** (tehdään vain kerran projektin alussa `backend/`-kansiossa):
**Esimerkki:** `python -m venv venv`

2. **Virtuaaliympäristön aktivointi** (tehdään aina, kun avaat uuden terminaalin koodausta varten):
**Esimerkki (Windows Git Bash):** `source venv/Scripts/activate`

3. **Kirjastojen asentaminen** (tehdään vasta, kun terminaalin rivin alussa lukee `(venv)`):
**Esimerkki:** `pip install fastapi uvicorn pydantic pytest`

---

## 3. Pythonin tietotyypit ja Pydantic – Automatisoidut tietomallit

### Pythonin perustietotyypit käytännössä
Ennen kuin rakennamme tietomalleja, meidän täytyy kertoa Pythonille, millaista tietoa kukin kenttä sisältää. Käytämme sovelluksessamme viittä päätyyppiä:

1. **Merkkijono (`str`):** Tavallista tekstiä lainausmerkeissä.
**Esimerkki:** `course_id: str` (esim. `"fast-english-b1-c2"`)

2. **Kokonaisluku (`int`):** Luku ilman desimaaleja, jolla voidaan laskea.
**Esimerkki:** `estimated_minutes: int` (esim. `30`)

3. **Lista (`List[...]`):** Järjestetty joukko saman tyyppisiä asioita hakasulkeissa.
**Esimerkki:** `available_languages: List[str]` (esim. `["fi", "en"]`)

4. **Sanakirja (`Dict[avain, arvo]`):** Avain–arvo-pareja, joilla toteutamme monikieliset käännökset.
**Esimerkki:** `titles: Dict[str, str]` (esim. `{"fi": "Sanajärjestys", "en": "Word Order"}`)

5. **Valinnainen kenttä (`Optional[...] = None`):** Kenttä, jota ei ole pakko täyttää jokaisessa lohkossa. Jos tietoa ei ole, sen arvoksi tulee tyhjä (`None`), eikä ohjelma kaadu.
**Esimerkki:** `headers: Optional[List[str]] = None` (käytetään vain taulukkolohkoissa, ei tavallisessa tekstikappaleessa)

### Mikä on Pydantic ja miten se toimii "ovivahtina"?
Muistat edellisestä luennosta, että JSON on pelkkää tekstiä. Entä jos kurssin tekijä kirjoittaa `01-01-sanajarjestys.json`-tiedostoon vahingossa oppitunnin kestoksi tekstin `"kolmekymmentä"` numeron `30` sijaan, tai unohtaa otsikon kokonaan?

**Pydantic** on Python-kirjasto, joka toimii sovelluksemme tiukkana **ovivahtina (*Data Validation*)**. Ajattele Python-luokkaa (`class`) kuin **tyhjää lomakepohjaa**: kun luokka perii Pydanticin `BaseModel`-ominaisuuden, lomakepohja saa kyvyn tarkistaa sille syötetyn JSON-datan automaattisesti.

- Jos kaikki kentät ovat oikean tyyppisiä, Pydantic muuntaa JSON-datan turvalliseksi Python-olioksi.
- Jos jokin pakollinen tieto puuttuu tai on väärää tyyppiä, Pydantic pysäyttää virheellisen datan heti ja palauttaa selkeän virheilmoituksen (`422 Unprocessable Entity`), ennen kuin käyttöliittymä ehtii kaatua.

### Esimerkki Pydantic-mallista Pythonissa

    # Tuodaan Optional valinnaisia kenttiä varten
    from typing import Optional
    # Tuodaan Pydanticista BaseModel-perusluokka tietomallien rakentamista varten
    from pydantic import BaseModel

    # Määritellään lomakepohja (skeema) yksittäiselle sisältölohkolle
    class ContentBlock(BaseModel):
        id: str                        # Pakollinen tunniste, esim. "b1"
        type: str                      # Pakollinen lohkon tyyppi, esim. "paragraph" tai "table"
        text: Optional[str] = None     # Valinnainen teksti (taulukkolohkolla tätä ei ole)
        level: Optional[int] = None    # Valinnainen otsikkotaso (käytetään vain otsikoissa)

---

## 4. Tiedostopolkujen käsittely (`Path`) ja JSON-tiedoston lukeminen

### Miksi käytämme `Path`-kirjastoa merkkijonojen sijaan?
Windows käyttää tiedostopoluissa kenoviivaa (`\`), kun taas Mac ja Linux käyttävät kauttaviivaa (`/`). Jos kirjoittaisit koodiin kiinteän Windows-polun `"F:\\00-learning-platform-app\\content-modules"`, ohjelma ei toimisi missään muussa tietokoneessa.

Pythonin moderni **`pathlib.Path`**-työkalu ratkaisee tämän automaattisesti:

1. `Path(__file__).resolve()` selvittää tarkan sijainnin, missä kyseinen Python-tiedosto (`main.py`) asuu kovalevyllä.
2. `.parent` nousee yhden kansion ylöspäin (kansiosta `backend/` projektin juurikansioon `00-learning-platform-app/`).
3. Kauttaviivalla `/` yhdistämme polut siististi käyttöjärjestelmästä riippumatta: `BASE_DIR / "content-modules"`.

### Miten JSON-tiedosto luetaan turvallisesti (`with open`)?
Kun Python lukee tiedoston levyltä, käytämme aina `with open(...)`-rakennetta ja määrittelemme merkistöksi `utf-8`, jotta suomen kielen ääkköset (`ä`, `ö`, `å`) säilyvät ehjinä:

    # Tuodaan Pythonin sisäänrakennettu json-kirjasto ja Path-työkalu
    import json
    from pathlib import Path

    # Selvitetään projektin juurikansio ja kurssitiedoston polku
    BASE_DIR = Path(__file__).resolve().parent.parent
    manifest_path = BASE_DIR / "content-modules" / "fast-english-b1-c2" / "course.json"

    # Avataan tiedosto lukutilassa ("r") UTF-8-merkistöllä; "with" sulkee tiedoston automaattisesti
    with open(manifest_path, "r", encoding="utf-8") as file:
        # Muutetaan JSON-teksti Pythonin sanakirjaksi (dictionary)
        raw_data = json.load(file)

---

## 5. FastAPI, Uvicorn ja CORS – Miten palvelin keskustelee selaimen kanssa?

### FastAPI ja Uvicorn työnjako
- **FastAPI** on web-kehys, jolla kirjoitamme API-reitit (esimerkiksi `@app.get("/api/courses")`). Lisäksi FastAPI luo automaattisesti osoitteeseen `http://localhost:8000/docs` interaktiivisen **Swagger UI** -testisivun, jossa voit testata rajapintoja suoraan selaimessa.
- **Uvicorn** on kevyt web-palvelinohjelma, joka käynnistää FastAPI-koodin, avaa paikallisen portin `8000` ja kuuntelee selaimen lähettämiä pyyntöjä.

### Mitä konepellin alla tapahtuu pyynnön aikana?

```mermaid
sequenceDiagram
    participant Browser as "Selain (Swagger UI / Next.js)"
    participant Uvicorn as "Uvicorn-palvelin (Portti 8000)"
    participant FastAPI as "FastAPI-reitti (@app.get)"
    participant Pydantic as "Pydantic-malli (CourseManifest)"

    Browser->>Uvicorn: "1. HTTP-pyyntö: GET /api/courses"
    Uvicorn->>FastAPI: "2. Ohjaa pyynnön oikealle Python-funktiolle"
    FastAPI->>Pydantic: "3. Lukee course.json-tiedoston ja tarkistaa rakenteen"
    Pydantic-->>FastAPI: "4. Palauttaa tarkistetun datan"
    FastAPI-->>Browser: "5. Lähettää JSON-vastauksen (200 OK)"
```

### CORS (*Cross-Origin Resource Sharing*) – Lupa selaimen ja palvelimen keskustelulle
Kehitysvaiheessa tietokoneellasi pyörii kaksi erillistä palvelinta eri porteissa:

- **Next.js Frontend** toimii osoitteessa `http://localhost:3000`
- **FastAPI Backend** toimii osoitteessa `http://localhost:8000`

Tietoturvasyistä selain estää oletuksena sivustoa (portti `3000`) hakemasta tietoa toisesta osoitteesta (portti `8000`). Siksi lisäämme FastAPI-palvelimeen **CORS-väliohjelmiston (*CORSMiddleware*)**, joka antaa selaimelle luvan sallia pyynnöt osoitteesta `localhost:3000`.

---

## 6. Kertauskysymykset (*Self-Check*)

Testaa ymmärrystäsi pohtimalla näitä neljä kysymystä ennen käytännön koodaukseen siirtymistä:

1. **Virtuaaliympäristö:** Miksi `venv`-kansio luodaan projektin sisälle ja miksi se pidetään pois GitHubista (`.gitignore`-tiedostossa)?
2. **Valinnaiset kentät:** Miksi `ContentBlock`-mallissa `headers`- ja `rows`-kentät merkitään muodossa `Optional[...] = None` eikä pakollisiksi?
3. **Tiedoston lukeminen:** Miksi `open()`-komennossa käytetään `with`-sanaa ja parametria `encoding="utf-8"`?
4. **CORS:** Miksi FastAPI-palvelimelle täytyy erikseen antaa lupa vastaanottaa pyyntöjä osoitteesta `http://localhost:3000`?

### Mallivastaukset

1. **Virtuaaliympäristö:** `venv` eristää tämän projektin Python-kirjastot muista tietokoneen projekteista, jotta kirjastoversiot eivät mene ristiin. Se pidetään pois GitHubista, koska se sisältää tuhansia käyttöjärjestelmäkohtaisia tiedostoja – GitHubiin viedään vain kevyt `requirements.txt`-listaus asennetuista paketeista.
