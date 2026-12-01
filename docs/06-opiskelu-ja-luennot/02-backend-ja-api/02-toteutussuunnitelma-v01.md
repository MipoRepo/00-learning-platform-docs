# Toteutussuunnitelma 2.1: Backendin perusrunko (`v0.1.0`)

* **Moduuli:** 2. Backend ja REST API
* **Tavoite:** Perustaa Python-virtuaaliympäristö (`venv`), määritellä Pydantic-tietomallit (`schemas.py`) ja rakentaa ensimmäinen toimiva FastAPI-palvelin (`main.py`), joka lukee ja validoi kurssipaketin levyltä.
* **Kohderepositorio:** `00-learning-platform-app/backend/`

---

## 1. Arkkitehtuuri ja tiedostojen vastuunjako (*Separation of Concerns*)

Sen sijaan, että kaikki ohjelmakoodi kirjoitettaisiin yhteen tiedostoon, taustapalvelin jaetaan heti alussa selkeisiin vastuualueisiin:

- **`requirements.txt`:** Kirjallinen luettelo projektin Python-riippuvuuksista (`fastapi`, `uvicorn`, `pydantic`, `pytest`). Varmistaa, että ympäristö on helppo toistaa missä tahansa.
- **`schemas.py` (Tietomallit / "Ovivahti"):** Sisältää Pydantic-luokat, jotka määrittelevät `course.json`-, oppitunti- ja `progress.json`-tiedostojen tarkan rakenteen ja tietotyypit.
- **`main.py` (Palvelin ja rajapinnat):** Sisältää FastAPI-sovelluksen alustuksen, CORS-tietoturva-asetukset selainta varten sekä ensimmäiset `GET`-päätepisteet.

### Tiedonkulku ensimmäisessä versiossa (`v0.1.0`)

```mermaid
sequenceDiagram
    participant Browser as "Selain / Swagger UI (/docs)"
    participant API as "FastAPI (main.py)"
    participant Schema as "Pydantic (schemas.py)"
    participant Disk as "Levymuisti (course.json)"

    Browser->>API: "GET /api/courses"
    API->>Disk: "Lukee content-modules/fast-english-b1-c2/course.json"
    Disk-->>API: "Raaka JSON-teksti"
    API->>Schema: "Validoi rakenteen (CourseManifest)"
    Schema-->>API: "Tarkistettu Python-objekti"
    API-->>Browser: "200 OK + Validoidut kurssitiedot (JSON)"
```

---

## 2. Ensimmäisen version (`v0.1.0`) rajaus ja ominaisuudet

Iteratiivisen kehityksen periaatteen mukaisesti pidämme ensimmäisen toteutusaskeleen pienenä, selkeänä ja helposti testattavana:

1. **Virtuaaliympäristön pystytys:** Luodaan eristetty `backend/venv/`-ympäristö ja asennetaan neljä peruskirjastoa (`fastapi`, `uvicorn`, `pydantic`, `pytest`).
2. **Terveystarkistusreitti (`GET /api/health`):** Varmistaa, että palvelin on käynnissä ja löytää projektin juuresta `content-modules/`-kansion.
3. **Kurssien lukureitti (`GET /api/courses`):** Käy läpi `content-modules/`-kansion alihakemistot, lukee `course.json`-tiedostot UTF-8-merkistöllä ja tarkistaa niiden rakenteen `CourseManifest`-mallilla.
4. **Rajaukset seuraavaan vaiheeseen (Moduuli 2.2):** Yksittäisen oppitunnin haku kielivalinnalla (`?lang=fi/en`), käyttäjän edistymisen tallennus (`POST`/`DELETE`) sekä automatisoidut `pytest`-yksikkötestit toteutetaan vasta, kun tämä perusrunko on todettu toimivaksi.

---

## 3. Laadunvarmistus ja testausstrategia

Ennen siirtymistä Moduuliin 2.2 varmistamme toteutuksen toimivuuden kolmella tarkistuksella:

- **Koodin luettavuus:** Jokainen Python-tiedosto kirjoitetaan aloittelijaystävällisesti suomenkielisillä selittävillä kommenteilla (`# ...`) varustettuna.
- **Interaktiivinen rajapintatestaus (`/docs`):** Käynnistetään palvelin paikallisesti (`uvicorn main:app --reload`) ja testataan `GET /api/courses` -kutsu selaimen Swagger UI -näkymässä. Hyväksymiskriteerinä on tilakoodi `200 OK` ja validi `fast-english-b1-c2`-kurssidata.
- **Versionhallinta:** Varmistetaan, että `venv/`-kansio pysyy `.gitignore`-suodatuksen ansiosta pois GitHubista ja vain lähdekoodi (`requirements.txt`, `schemas.py`, `main.py`) viedään repositorioon.

---

# Vaihe 1: Perusta Python-virtuaaliympäristö (venv) ja asenna kirjastot

Avaa terminaali (Git Bash) 00-learning-platform-app-repositorion juurikansiossa ja aja seuraavat komennot yksi kerrallaan:

```bash
# 1. Siirry backend-kansioon
cd backend

# 2. Luo eristetty Python-virtuaaliympäristö kansioon "venv"
python -m venv venv

# 3. Aktivoi virtuaaliympäristö (Windows Git Bash)
source venv/Scripts/activate
```

Varmista, että komentorivin alkuun ilmestyi merkintä (venv). Asenna sen jälkeen neljä peruskirjastoa ja tallenna niiden versiolista requirements.txt-tiedostoon:

```bash
# 4. Asenna FastAPI (web-kehys), Uvicorn (palvelin), Pydantic (tietomallit) ja Pytest (testaus)
pip install fastapi uvicorn pydantic pytest

# 5. Tallenna asennettujen pakettien lista tiedostoon
pip freeze > requirements.txt
```

# Vaihe 2: Luo Pydantic-tietomallit (backend/schemas.py)

Luo backend/-kansioon tiedosto schemas.py ja kopioi siihen alla oleva koodi. Tämä tiedosto määrittelee sovelluksen tietorakenteet ja toimii "ovivahtina" JSON-tiedostoille.

```python
# Tuodaan Pythonin tyypitystyökalut listojen, sanakirjojen ja valinnaisten kenttien määrittelyyn
from typing import Dict, List, Optional
# Tuodaan Pydanticista BaseModel-perusluokka tietomallien (skeemojen) rakentamista varten
from pydantic import BaseModel


# --- 1. YKSITTÄISEN OPPITUNNIN SISÄLTÖLOHKOT ---

class ContentBlock(BaseModel):
    """Määrittelee yhden sisältölohkon (otsikko, kappale, taulukko, vinkkilaatikko jne.) rakenteen."""
    id: str                                # Lohkon yksilöllinen tunniste, esim. "b1"
    type: str                              # Lohkon tyyppi: "heading", "paragraph", "table" tai "callout"
    text: Optional[str] = None             # Varsinainen tekstisisältö (valinnainen, esim. taulukolla ei ole tätä)
    level: Optional[int] = None            # Otsikkotaso (esim. 2 -> H2), käytetään vain "heading"-lohkoissa
    headers: Optional[List[str]] = None    # Taulukon sarakeotsikot listana, käytetään "table"-lohkoissa
    rows: Optional[List[List[str]]] = None # Taulukon rivit (lista listoista), käytetään "table"-lohkoissa
    variant: Optional[str] = None          # Vinkkilaatikon tyyli (esim. "tip"), käytetään "callout"-lohkoissa
    title: Optional[str] = None            # Vinkkilaatikon oma otsikko


class LessonDetail(BaseModel):
    """Määrittelee yksittäisen kielikohtaisen oppituntitiedoston (esim. 01-01-sanajarjestys.json) rakenteen."""
    lesson_id: str                         # Oppitunnin tunniste, esim. "01-01"
    language: str                          # Oppitunnin kielikoodi, esim. "fi" tai "en"
    title: str                             # Oppitunnin otsikko valitulla kielellä
    estimated_minutes: int                 # Arvioitu opiskeluaika minuutteina (kokonaisluku)
    blocks: List[ContentBlock]             # Lista oppitunnin sisältölohkoista oikeassa järjestyksessä


# --- 2. KURSSIN YLEISRAKENTEEN TIETOMALLIT (course.json) ---

class LessonReference(BaseModel):
    """Määrittelee oppitunnin viitetiedot kurssin yleiskartassa (course.json)."""
    lesson_id: str                         # Oppitunnin tunniste, esim. "01-01"
    order: int                             # Järjestysnumero moduulin sisällä
    titles: Dict[str, str]                 # Käännetyt otsikot sanakirjana, esim. {"fi": "...", "en": "..."}
    files: Dict[str, str]                  # Polut kielikohtaisiin JSON-tiedostoihin, esim. {"fi": "fi/..."}
    estimated_minutes: int                 # Arvioitu kesto minuutteina


class ModuleInfo(BaseModel):
    """Määrittelee yhden kurssimoduulin rakenteen course.json-tiedostossa."""
    module_id: str                         # Moduulin tunniste, esim. "01-perusrakenteet"
    order: int                             # Moduulin järjestysnumero kurssissa
    titles: Dict[str, str]                 # Moduulin nimet eri kielillä
    lessons: List[LessonReference]         # Lista moduuliin kuuluvista oppitunneista


class CourseManifest(BaseModel):
    """Määrittelee koko kurssin pääasetustiedoston (course.json) rakenteen."""
    course_id: str                         # Kurssin yksilöllinen tunniste, esim. "fast-english-b1-c2"
    available_languages: List[str]         # Lista tuetuista kielistä, esim. ["fi", "en"]
    default_language: str                  # Kurssin oletuskieli, esim. "fi"
    titles: Dict[str, str]                 # Kurssin otsikot eri kielillä
    descriptions: Dict[str, str]           # Kurssin kuvaukset eri kielillä
    estimated_hours: int                   # Kurssin kokonaiskesto tunteina
    modules: List[ModuleInfo]              # Lista kurssin moduuleista


# --- 3. KÄYTTÄJÄN ASETUKSET JA EDISTYMINEN (data/progress.json) ---

class UserPreferences(BaseModel):
    """Käyttäjän yleiset käyttöliittymäasetukset."""
    ui_language: str = "fi"                # Käyttöliittymän kieli ("fi" tai "en")
    theme: str = "light"                   # Ulkoasuteema ("light" tai "dark")


class CourseProgress(BaseModel):
    """Yhden kurssin tallennettu edistyminen ja kielivalinta."""
    preferred_course_language: str = "fi"  # Käyttäjän valitsema opiskelukieli tälle kurssille
    completed_lessons: List[str] = []      # Lista suoritettujen oppituntien tunnisteista, esim. ["01-01"]


class ProgressData(BaseModel):
    """Koko data/progress.json-tiedoston ylätason rakenne."""
    preferences: UserPreferences           # Käyttäjän yleiset asetukset
    courses: Dict[str, CourseProgress]     # Kurssikohtaiset edistymistiedot kurssin ID:llä avainnettuna
```

# Vaihe 3: Luo ensimmäinen FastAPI-palvelin (backend/main.py)

Luo backend/-kansioon tiedosto main.py ja kopioi siihen alla oleva koodi. Tämä käynnistää sovellusmoottorin, kytkee CORS-asetukset ja avaa kaksi ensimmäistä rajapintareittiä (/api/health ja /api/courses).

```python
# Tuodaan Pythonin sisäänrakennettu json-kirjasto JSON-tiedostojen lukemiseen
import json
# Tuodaan Path-työkalu, jolla tiedostopolut toimivat siististi kaikissa käyttöjärjestelmissä
from pathlib import Path
# Tuodaan List-tyyppi palautusarvojen määrittelyyn
from typing import List

# Tuodaan FastAPI-pääluokka ja HTTPException virheilmoitusten lähettämiseen
from fastapi import FastAPI, HTTPException
# Tuodaan CORS-väliohjelmisto, jotta selain (localhost:3000) saa ottaa yhteyttä palvelimeen
from fastapi.middleware.cors import CORSMiddleware

# Tuodaan omat Pydantic-tietomallimme tiedostosta schemas.py
from schemas import CourseManifest

# Luodaan FastAPI-sovellus ja annetaan sille nimi ja kuvaus /docs-sivua varten
app = FastAPI(
    title="Learning Platform API",
    description="Modulaarisen oppimisalustan REST API -rajapinta",
    version="0.1.0",
)

# Sallitaan HTTP-pyynnöt Next.js-kehityspalvelimelta (portti 3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],  # Sallitaan kaikki HTTP-metodit (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Sallitaan kaikki HTTP-otsikkotiedot
)

# Määritellään projektin juurikansio suhteessa tähän main.py-tiedostoon (backend/ -> juuri)
BASE_DIR = Path(__file__).resolve().parent.parent
# Määritellään polku kurssipakettien kansioon
CONTENT_DIR = BASE_DIR / "content-modules"


@app.get("/api/health")
def health_check():
    """Tarkistaa, että taustapalvelin on käynnissä ja löytää kurssikansion."""
    return {
        "status": "ok",
        "message": "FastAPI-taustapalvelin toimii!",
        "content_dir_exists": CONTENT_DIR.exists(),
    }


@app.get("/api/courses", response_model=List[CourseManifest])
def get_all_courses():
    """Lukee kaikki content-modules/-kansiosta löytyvät kurssit ja tarkistaa ne Pydanticilla."""
    # Jos kurssikansiota ei löydy levyltä, palautetaan selkeä 404-virhe
    if not CONTENT_DIR.exists():
        raise HTTPException(status_code=404, detail="Kurssikansiota (content-modules) ei löytynyt.")

    courses: List[CourseManifest] = []

    # Käydään läpi kaikki alikansiot content-modules/-kansiossa aakkosjärjestyksessä
    for course_folder in sorted(CONTENT_DIR.iterdir()):
        # Tarkistetaan, että kohde on kansio ja sen sisältä löytyy course.json-tiedosto
        manifest_path = course_folder / "course.json"
        if course_folder.is_dir() and manifest_path.exists():
            # Avataan course.json UTF-8-merkistöllä, jotta ääkköset (ä, ö) toimivat oikein
            with open(manifest_path, "r", encoding="utf-8") as file:
                raw_data = json.load(file)
                # Pydantic tarkistaa JSON-datan rakenteen ja muuntaa sen CourseManifest-objektiksi
                validated_course = CourseManifest(**raw_data)
                courses.append(validated_course)

    return courses

```


# Vaihe 4: Käynnistä palvelin, testaa selaimessa ja vie GitHubiin

Varmista, että olet terminaalissa backend/-kansiossa ja (venv) on aktiivisena. Käynnistä palvelin:

```bash
uvicorn main:app --reload
```

Avaa selaimesi ja tarkista nämä kaksi osoitetta:

1. http://localhost:8000/api/courses – Näet selaimessa omasta course.json-tiedostostasi luetun ja Pydanticin tarkistaman kurssidatan.
2. http://localhost:8000/docs – Avaa GET /api/courses → Try it out → Execute ja varmista, että vastauskoodi on 200.

Pysäytä lopuksi palvelin terminaalissa painamalla Ctrl + C, palaa projektin juureen ja vie uudet tiedostot GitHubiin:

```bash
cd ..
git status
git add .
git commit -m "feat: initialize FastAPI backend with Pydantic schemas (v0.1.0)"
git push
```

