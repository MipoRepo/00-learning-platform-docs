# Toteutussuunnitelma – Moduuli 2.2 (REST-päätepisteet, tiedostonkäsittely & `pytest`)

## 1. Tavoite
Laajennetaan `backend/`-palvelin tukemaan yksittäisen kurssin ja oppitunnin hakua kielivalinnalla (`?lang=fi/en`), edistymisen tallennusta ja peruutusta paikalliseen `data/progress.json`-tiedostoon sekä automaattisia `pytest`-testejä.

## 2. Suunnitellut tiedostot ja muutokset
1. `backend/schemas.py`: Lisätään tarvittavat Pydantic-mallit oppitunnin sisällölle, lohkoille ja edistymistiedoille (suomenkielisin selittävin kommentein).
2. `backend/main.py`: Lisätään reitit kurssin hakuun, oppitunnin hakuun kieliparamentrilla (`lang`), `404 Not Found` -virheenkäsittelyyn sekä edistymisen hakuun, tallennukseen (`POST`) ja poistoon (`DELETE`).
3. `backend/tests/test_api.py`: Luodaan `pytest`-testitiedosto, jolla varmistetaan rajapintojen toiminta, `404`-tilakoodi olemattomalle oppitunnille sekä edistymisen tallennus ja poisto.

## 3. Hyväksymiskriteerit
1. Palvelin käynnistyy osoitteessa `http://localhost:8000` ja avaa Swagger UI -dokumentaation osoitteessa `http://localhost:8000/docs`.
2. Oppitunnin haku palauttaa sisällön halutulla kielellä (`?lang=fi` / `?lang=en`) tai `404 Not Found`, jos tunnusta ei löydy.
3. Edistyminen tallentuu pysyvästi `data/progress.json`-tiedostoon ja voidaan myös poistaa.
4. `pytest` ajaa testit läpi ilman virheitä.

---

# Toteutus

Siirrytään Moduulin 2.2 toteutukseen (backend/schemas.py, backend/main.py ja backend/tests/test_api.py). Rakennamme nämä niin, että ne tukevat kurssin ja oppitunnin hakua kielivalinnalla (?lang=fi/en), edistymisen tallennusta ja poistoa (progress.json) sekä automaattisia pytest-testejä.

## 1. Tietomallit: backend/schemas.py

Tämä tiedosto määrittelee Pydantic-mallit, joiden avulla FastAPI varmistaa datan rakenteen ja tyypit.

```python
# Tuodaan Pythonin tyypitystyökalut listojen, sanakirjojen ja valinnaisten kenttien määrittelyyn
from typing import Dict, List, Optional

# Tuodaan Pydanticista BaseModel-perusluokka tietomallien (skeemojen) luomista varten
from pydantic import BaseModel


# Määrittelee yhden sisältölohkon (otsikko, kappale, taulukko tai vinkkilaatikko) rakenteen
class ContentBlock(BaseModel):
    # Lohkon yksilöllinen tunniste, esimerkiksi "b1"
    id: str
    # Lohkon tyyppi, esimerkiksi "heading", "paragraph", "table" tai "callout"
    type: str
    # Varsinainen tekstisisältö; valinnainen, koska kaikissa lohkoissa ei ole pelkkää tekstiä
    text: Optional[str] = None
    # Otsikkotaso (esimerkiksi 2), käytetään tyypillisesti otsikkolohkoissa
    level: Optional[int] = None
    # Taulukon sarakeotsikot listana, käytetään taulukkolohkoissa
    headers: Optional[List[str]] = None
    # Taulukon rivit (lista listoista), käytetään taulukkolohkoissa
    rows: Optional[List[List[str]]] = None
    # Vinkkilaatikon tyyli, esimerkiksi "tip" tai "info"
    variant: Optional[str] = None
    # Vinkkilaatikon oma otsikko
    title: Optional[str] = None


# Määrittelee yhden oppituntitiedoston kokonaisrakenteen
class LessonDocument(BaseModel):
    # Oppitunnin yksilöllinen tunniste, esimerkiksi "01-01"
    lesson_id: str
    # Oppitunnin kieli, esimerkiksi "fi" tai "en"
    language: str
    # Oppitunnin otsikko
    title: str
    # Arvioitu kesto minuutteina
    estimated_minutes: int
    # Oppitunnin sisältölohkot listana
    blocks: List[ContentBlock]


# Määrittelee yhden kurssin opiskeluedistymisen rakenteen
class CourseProgress(BaseModel):
    # Kurssin tunniste, esimerkiksi "fast-english-b1-c2"
    course_id: str
    # Lista suoritettujen oppituntien tunnisteista, esimerkiksi ["01-01"]
    completed_lessons: List[str]
    # Viimeksi avattu oppitunti ("Jatka siitä mihin jäit" -toimintoa varten)
    last_accessed_lesson: Optional[str] = None
    # Suoritettujen oppituntien prosenttiosuus (0.0 - 100.0)
    completion_percentage: float = 0.0
```

### 1. Päivitetty backend/schemas.py kokonaisuudessaan, sisältäen aikaisemmat tehdyt osiot

**Mitä edelliselle `schemas.py`-tiedostolle tehdään?**

Alkuperäisessä `schemas.py`-tiedostossa on jo hyvä pohja (`ContentBlock`, `LessonDetail`, `LessonReference`, `ModuleInfo`, `CourseManifest`, `UserPreferences`, `CourseProgress`, `ProgressData`). Moduulissa 2.2 sitä täydennetään ja yhdenmukaistetaan seuraavasti:

1. **Säilytetään ja tarkennetaan olemassa olevat mallit**

   `ContentBlock`, `LessonDetail`, `CourseManifest`, `UserPreferences`, `CourseProgress` ja `ProgressData` pidetään mukana, jotta kurssien ja oppituntien validointi toimii edelleen.

2. **Täydennetään edistymisen ja vastauksen mallit**

   Varmistetaan, että `CourseProgress` tai erillinen vastausmalli tukee edistymisen haku-, tallennus- (`POST`) ja poisto- (`DELETE`) toimintoja.

   Esimerkkejä tarvittavista kentistä:

   - `completed_lessons`
   - `last_accessed_lesson`
   - `preferred_course_language`
   - `completion_percentage`

3. **Lisätään aloittelijalle sopivat selittävät kommentit**

   Jokaisen koodilohkon ja kentän yhteydessä säilytetään ja täydennetään suomenkieliset selittävät kommentit. Säännön mukaisesti kommentteja ei lisätä `.json`-tiedostoihin, mutta tähän `.py`-tiedostoon niitä voidaan ja kannattaa lisätä.


```python
# Tuodaan Pythonin tyypitystyökalut listojen, sanakirjojen ja valinnaisten kenttien määrittelyyn
from typing import Dict, List, Optional

# Tuodaan Pydanticista BaseModel-perusluokka tietomallien (skeemojen) rakentamista varten
from pydantic import BaseModel


# --- 1. YKSITTÄISEN OPPITUNNIN SISÄLTÖLOHKOT ---

# Määrittelee yhden sisältölohkon (otsikko, kappale, taulukko, vinkkilaatikko jne.) rakenteen
class ContentBlock(BaseModel):
    # Lohkon yksilöllinen tunniste, esimerkiksi "b1"
    id: str
    # Lohkon tyyppi: "heading", "paragraph", "table" tai "callout"
    type: str
    # Varsinainen tekstisisältö (valinnainen, esimerkiksi taulukolla ei ole tätä)
    text: Optional[str] = None
    # Otsikkotaso (esimerkiksi 2 -> H2), käytetään "heading"-lohkoissa
    level: Optional[int] = None
    # Taulukon sarakeotsikot listana, käytetään "table"-lohkoissa
    headers: Optional[List[str]] = None
    # Taulukon rivit (lista listoista), käytetään "table"-lohkoissa
    rows: Optional[List[List[str]]] = None
    # Vinkkilaatikon tyyli (esimerkiksi "tip"), käytetään "callout"-lohkoissa
    variant: Optional[str] = None
    # Vinkkilaatikon oma otsikko
    title: Optional[str] = None


# Määrittelee yksittäisen kielikohtaisen oppituntitiedoston rakenteen
class LessonDetail(BaseModel):
    # Oppitunnin tunniste, esimerkiksi "01-01"
    lesson_id: str
    # Oppitunnin kielikoodi, esimerkiksi "fi" tai "en"
    language: str
    # Oppitunnin otsikko valitulla kielellä
    title: str
    # Arvioitu opiskeluaika minuutteina (kokonaisluku)
    estimated_minutes: int
    # Lista oppitunnin sisältölohkoista oikeassa järjestyksessä
    blocks: List[ContentBlock]


# --- 2. KURSSIN YLEISRAKENTEEN TIETOMALLIT (course.json) ---

# Määrittelee oppitunnin viitetiedot kurssin yleiskartassa (course.json)
class LessonReference(BaseModel):
    # Oppitunnin tunniste, esimerkiksi "01-01"
    lesson_id: str
    # Järjestysnumero moduulin sisällä
    order: int
    # Käännetyt otsikot sanakirjana, esimerkiksi {"fi": "...", "en": "..."}
    titles: Dict[str, str]
    # Polut kielikohtaisiin JSON-tiedostoihin, esimerkiksi {"fi": "..."}
    files: Dict[str, str]
    # Arvioitu kesto minuutteina
    estimated_minutes: int


# Määrittelee yhden kurssimoduulin rakenteen course.json-tiedostossa
class ModuleInfo(BaseModel):
    # Moduulin tunniste, esimerkiksi "01-perusrakenteet"
    module_id: str
    # Moduulin järjestysnumero kurssissa
    order: int
    # Moduulin nimet eri kielillä
    titles: Dict[str, str]
    # Lista moduuliin kuuluvista oppitunneista
    lessons: List[LessonReference]


# Määrittelee koko kurssin pääasetustiedoston (course.json) rakenteen
class CourseManifest(BaseModel):
    # Kurssin yksilöllinen tunniste, esimerkiksi "fast-english-b1-c2"
    course_id: str
    # Lista tuetuista kielistä, esimerkiksi ["fi", "en"]
    available_languages: List[str]
    # Kurssin oletuskieli, esimerkiksi "fi"
    default_language: str
    # Kurssin otsikot eri kielillä
    titles: Dict[str, str]
    # Kurssin kuvaukset eri kielillä
    descriptions: Dict[str, str]
    # Kurssin kokonaiskesto tunteina
    estimated_hours: int
    # Lista kurssin moduuleista
    modules: List[ModuleInfo]


# --- 3. KÄYTTÄJÄN ASETUKSET JA EDISTYMINEN (data/progress.json) ---

# Käyttäjän yleiset käyttöliittymäasetukset
class UserPreferences(BaseModel):
    # Käyttöliittymän kieli ("fi" tai "en")
    ui_language: str = "fi"
    # Ulkoasuteema ("light" tai "dark")
    theme: str = "light"


# Yhden kurssin tallennettu edistyminen ja kielivalinta
class CourseProgress(BaseModel):
    # Käyttäjän valitsema opiskelukieli tälle kurssille
    preferred_course_language: str = "fi"
    # Lista suoritettujen oppituntien tunnisteista, esimerkiksi ["01-01"]
    completed_lessons: List[str] = []
    # Viimeksi avattu tai päivitetty oppitunti
    last_accessed_lesson: Optional[str] = None
    # Kurssin suoritusprosentti (0.0 - 100.0)
    completion_percentage: float = 0.0


# Koko data/progress.json-tiedoston ylätason rakenne
class ProgressData(BaseModel):
    # Käyttäjän yleiset asetukset
    preferences: UserPreferences = UserPreferences()
    # Kurssikohtaiset edistymistiedot kurssin ID:llä avainnettuna
    courses: Dict[str, CourseProgress] = {}
```
### Päivitetty backend/main.py kokonaisuudessaan, sisältäen aikaisemmat tehdyt osiot

Mitä edelliselle `main.py`-tiedostolle tehdään?

Alkuperäisessä `main.py`-tiedostossa on jo `/api/health`- ja `/api/courses`-päätepisteet sekä CORS-asetukset. Moduulissa 2.2 sitä laajennetaan seuraavasti:

1. **Säilytetään olemassa olevat päätepisteet**

   - `GET /api/health` jatkaa toimintaansa ennallaan.
   - `GET /api/courses` jatkaa toimintaansa ennallaan.

2. **Lisätään yksittäisen kurssin haku**

   - `GET /api/courses/{course_id}` palauttaa yhden kurssin tiedot.
   - Jos kurssia ei löydy, palautetaan `404 Not Found`.

3. **Lisätään oppitunnin haku kieliparametrilla**

   - `GET /api/courses/{course_id}/lessons/{lesson_id}?lang=fi`
   - Oletuskielenä käytetään kurssin oletuskieltä tai `"fi"`.
   - Reitti hakee ja palauttaa oppitunnin JSON-sisällön valitulla kielellä.
   - Jos kurssia, oppituntia tai kieliversiota ei löydy, palautetaan `404 Not Found`.

4. **Lisätään edistymisen luku, tallennus ja poisto (`data/progress.json`)**

   Seuraavat REST-päätepisteet käsittelevät käyttäjän opintojen etenemistä:

   - `GET /api/progress/{course_id}`
     - Lukee tallennetun edistymistiedon.

   - `POST /api/progress/{course_id}/{lesson_id}`
     - Merkitsee oppitunnin suoritetuksi.
     - Palauttaa `404`, jos kurssia tai oppituntia ei löydy.
     - Kirjoittaa muutoksen tiedostoon `data/progress.json`.

   - `DELETE /api/progress/{course_id}/{lesson_id}`
     - Poistaa suoritusmerkinnän.
     - Palauttaa `404`, jos kurssia tai oppituntia ei löydy.
     - Kirjoittaa päivitetyn tilan takaisin tiedostoon `data/progress.json`.

5. **Siistitään osoitteet ja kommentit**

   - Käytetään kehitysympäristössä `localhost`-osoitteita portteineen:
     - `http://localhost:3000`
     - `http://localhost:8000`

```python
# Tuodaan Pythonin sisäänrakennettu json-kirjasto JSON-tiedostojen lukemiseen ja kirjoittamiseen
import json

# Tuodaan Path-työkalu, jolla tiedostopolut toimivat siististi kaikissa käyttöjärjestelmissä
from pathlib import Path

# Tuodaan tyypitystyökalut listojen, sanakirjojen ja valinnaisten arvojen määrittelyyn
from typing import Dict, List, Optional

# Tuodaan FastAPI-pääluokka, HTTPException ja Query-kyselyparametri
from fastapi import FastAPI, HTTPException, Query

# Tuodaan CORS-väliohjelmisto, jotta selain (http://localhost:3000) saa ottaa yhteyttä palvelimeen
from fastapi.middleware.cors import CORSMiddleware

# Tuodaan omat Pydantic-tietomallit tiedostosta schemas.py
from schemas import CourseManifest, CourseProgress, LessonDetail

# Luodaan FastAPI-sovellus ja annetaan sille nimi, kuvaus ja versio /docs-sivua varten
app = FastAPI(
    title="Learning Platform API",
    description="Modulaarisen oppimisalustan REST API -rajapinta",
    version="0.2.0",
)

# Sallitaan HTTP-pyynnöt paikallisista kehitysympäristöistä (http://localhost:3000 ja http://localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Määritellään projektin juurikansio suhteessa tähän main.py-tiedostoon (backend/ -> juuri)
BASE_DIR = Path(__file__).resolve().parent.parent

# Määritellään polut kurssipakettien kansioon ja tallennetun edistymisen tiedostoon
CONTENT_DIR = BASE_DIR / "content-modules"
DATA_DIR = BASE_DIR / "data"
PROGRESS_FILE = DATA_DIR / "progress.json"


# Apufunktio, joka lukee JSON-tiedoston levyltä ja palauttaa 404-virheen, jos sitä ei löydy
def read_json_file(file_path: Path, not_found_message: str) -> dict:
    # Tarkistetaan, että tiedosto on olemassa ennen lukemista
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=not_found_message)
    # Avataan tiedosto UTF-8-merkistöllä, jotta ääkköset (ä, ö) toimivat oikein
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# Apufunktio, joka lukee progress.json-tiedoston tai palauttaa oletusrakenteen
def read_progress_data() -> dict:
    # Luodaan data/-kansio tarvittaessa
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    # Jos progress.json-tiedostoa ei ole vielä luotu, palautetaan tyhjä pohjarakenne
    if not PROGRESS_FILE.exists():
        return {
            "preferences": {"ui_language": "fi", "theme": "light"},
            "courses": {},
        }
    # Luetaan olemassa oleva progress.json-tiedosto levyltä
    with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    # Varmistetaan, että "courses"-avain löytyy sanakirjasta
    data.setdefault("courses", {})
    return data


# Apufunktio, joka tallentaa päivitetyn edistymisrakenteen pysyvästi progress.json-tiedostoon
def write_progress_data(progress_data: dict) -> None:
    # Varmistetaan, että data/-kansio on olemassa
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    # Kirjoitetaan JSON sisennettynä (indent=2) UTF-8-muodossa
    with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
        json.dump(progress_data, file, ensure_ascii=False, indent=2)


# Apufunktio, joka laskee kurssin kaikkien oppituntien yhteismäärän
def count_course_lessons(course_data: dict) -> int:
    total = 0
    # Käydään läpi kaikki kurssin moduulit ja lasketaan niiden oppitunnit
    for module in course_data.get("modules", []):
        total += len(module.get("lessons", []))
    return total


# Apufunktio, joka laskee suoritusprosentin turvallisesti ilman nollalla jakoa
def calculate_completion_percentage(completed_count: int, total_count: int) -> float:
    # Jos oppitunteja on 0, palautetaan suoraan 0.0
    if total_count <= 0:
        return 0.0
    # Lasketaan prosenttiosuus yhden desimaalin tarkkuudella
    return round((completed_count / total_count) * 100, 1)


# Tarkistaa, että taustapalvelin on käynnissä ja löytää kurssikansion
@app.get("/api/health")
def health_check():
    return {
        "status": "ok",
        "message": "FastAPI-taustapalvelin toimii!",
        "content_dir_exists": CONTENT_DIR.exists(),
    }


# Lukee kaikki content-modules/-kansiosta löytyvät kurssit ja tarkistaa ne Pydanticilla
@app.get("/api/courses", response_model=List[CourseManifest])
def get_all_courses():
    # Jos kurssikansiota ei löydy levyltä, palautetaan selkeä 404-virhe
    if not CONTENT_DIR.exists():
        raise HTTPException(
            status_code=404,
            detail="Kurssikansiota (content-modules) ei löytynyt.",
        )

    courses: List[CourseManifest] = []

    # Käydään läpi kaikki alikansiot content-modules/-kansiossa aakkosjärjestyksessä
    for course_folder in sorted(CONTENT_DIR.iterdir()):
        manifest_path = course_folder / "course.json"
        if course_folder.is_dir() and manifest_path.exists():
            raw_data = read_json_file(
                manifest_path,
                f"Kurssin '{course_folder.name}' course.json-tiedostoa ei löytynyt.",
            )
            # Pydantic tarkistaa JSON-datan rakenteen ja muuntaa sen CourseManifest-objektiksi
            validated_course = CourseManifest(**raw_data)
            courses.append(validated_course)

    return courses


# Hakee yksittäisen kurssin tiedot tunnisteen perusteella
@app.get("/api/courses/{course_id}", response_model=CourseManifest)
def get_course(course_id: str):
    manifest_path = CONTENT_DIR / course_id / "course.json"
    raw_data = read_json_file(
        manifest_path,
        f"Kurssia '{course_id}' ei löytynyt.",
    )
    return CourseManifest(**raw_data)


# Hakee yksittäisen oppitunnin sisällön kielivalinnalla (?lang=fi/en)
@app.get("/api/courses/{course_id}/lessons/{lesson_id}", response_model=LessonDetail)
def get_lesson(
    course_id: str,
    lesson_id: str,
    lang: Optional[str] = Query(default=None, description="Opetuskieli, esim. 'fi' tai 'en'"),
):
    # Haetaan ensin kurssin perustiedot course.json-tiedostosta
    manifest_path = CONTENT_DIR / course_id / "course.json"
    course_data = read_json_file(
        manifest_path,
        f"Kurssia '{course_id}' ei löytynyt.",
    )

    # Valitaan pyydetty kieli tai kurssin oletuskieli
    selected_lang = lang or course_data.get("default_language", "fi")

    # Etsitään oppitunti kurssin moduuleista
    found_lesson = None
    for module in course_data.get("modules", []):
        for lesson in module.get("lessons", []):
            if lesson.get("lesson_id") == lesson_id:
                found_lesson = lesson
                break
        if found_lesson:
            break

    # Jos oppituntia ei löydy kurssista, palautetaan 404 Not Found
    if not found_lesson:
        raise HTTPException(
            status_code=404,
            detail=f"Oppituntia '{lesson_id}' ei löytynyt kurssista '{course_id}'.",
        )

    # Haetaan oppitunnin kielikohtainen tiedostopolku
    lesson_files: Dict[str, str] = found_lesson.get("files", {})
    relative_file = lesson_files.get(selected_lang)

    # Jos pyydetylle kielelle ei ole tiedostoa, palautetaan 404 Not Found
    if not relative_file:
        raise HTTPException(
            status_code=404,
            detail=f"Oppitunnille '{lesson_id}' ei ole sisältöä kielellä '{selected_lang}'.",
        )

    # Luetaan oppitunnin JSON-tiedosto ja validoidaan se LessonDetail-mallilla
    lesson_path = CONTENT_DIR / course_id / relative_file
    lesson_data = read_json_file(
        lesson_path,
        f"Oppituntitiedostoa '{relative_file}' ei löytynyt.",
    )
    return LessonDetail(**lesson_data)


# Hakee opiskelijan edistymisen tietylle kurssille
@app.get("/api/progress/{course_id}", response_model=CourseProgress)
def get_course_progress(course_id: str):
    manifest_path = CONTENT_DIR / course_id / "course.json"
    course_data = read_json_file(
        manifest_path,
        f"Kurssia '{course_id}' ei löytynyt.",
    )
    total_lessons = count_course_lessons(course_data)

    progress_store = read_progress_data()
    course_entry = progress_store["courses"].get(
        course_id,
        {
            "preferred_course_language": course_data.get("default_language", "fi"),
            "completed_lessons": [],
            "last_accessed_lesson": None,
        },
    )
    completed = course_entry.get("completed_lessons", [])

    return CourseProgress(
        preferred_course_language=course_entry.get(
            "preferred_course_language", course_data.get("default_language", "fi")
        ),
        completed_lessons=completed,
        last_accessed_lesson=course_entry.get("last_accessed_lesson"),
        completion_percentage=calculate_completion_percentage(len(completed), total_lessons),
    )


# Merkitsee oppitunnin suoritetuksi ja tallentaa muutoksen progress.json-tiedostoon
@app.post("/api/progress/{course_id}/{lesson_id}", response_model=CourseProgress)
def mark_lesson_completed(course_id: str, lesson_id: str):
    manifest_path = CONTENT_DIR / course_id / "course.json"
    course_data = read_json_file(
        manifest_path,
        f"Kurssia '{course_id}' ei löytynyt.",
    )
    total_lessons = count_course_lessons(course_data)

    progress_store = read_progress_data()
    course_entry = progress_store["courses"].setdefault(
        course_id,
        {
            "preferred_course_language": course_data.get("default_language", "fi"),
            "completed_lessons": [],
            "last_accessed_lesson": None,
        },
    )

    # Lisätään oppitunti suoritettujen listaan, jos se ei ole siellä vielä
    if lesson_id not in course_entry["completed_lessons"]:
        course_entry["completed_lessons"].append(lesson_id)

    # Päivitetään viimeksi käsitelty oppitunti
    course_entry["last_accessed_lesson"] = lesson_id

    # Tallennetaan päivitetty tila pysyvästi levylle
    write_progress_data(progress_store)

    completed = course_entry["completed_lessons"]
    return CourseProgress(
        preferred_course_language=course_entry.get(
            "preferred_course_language", course_data.get("default_language", "fi")
        ),
        completed_lessons=completed,
        last_accessed_lesson=course_entry.get("last_accessed_lesson"),
        completion_percentage=calculate_completion_percentage(len(completed), total_lessons),
    )


# Poistaa oppitunnin suoritusmerkinnän ja tallentaa päivitetyn tilan progress.json-tiedostoon
@app.delete("/api/progress/{course_id}/{lesson_id}", response_model=CourseProgress)
def unmark_lesson_completed(course_id: str, lesson_id: str):
    manifest_path = CONTENT_DIR / course_id / "course.json"
    course_data = read_json_file(
        manifest_path,
        f"Kurssia '{course_id}' ei löytynyt.",
    )
    total_lessons = count_course_lessons(course_data)

    progress_store = read_progress_data()
    course_entry = progress_store["courses"].setdefault(
        course_id,
        {
            "preferred_course_language": course_data.get("default_language", "fi"),
            "completed_lessons": [],
            "last_accessed_lesson": None,
        },
    )

    # Poistetaan oppitunti suoritettujen listasta, jos se löytyy sieltä
    if lesson_id in course_entry["completed_lessons"]:
        course_entry["completed_lessons"].remove(lesson_id)

    # Tallennetaan päivitetty tila pysyvästi levylle
    write_progress_data(progress_store)

    completed = course_entry["completed_lessons"]
    return CourseProgress(
        preferred_course_language=course_entry.get(
            "preferred_course_language", course_data.get("default_language", "fi")
        ),
        completed_lessons=completed,
        last_accessed_lesson=course_entry.get("last_accessed_lesson"),
        completion_percentage=calculate_completion_percentage(len(completed), total_lessons),
    )
```

---

## 3. Automaattitestit: backend/tests/test_api.py

Tämä tiedosto testaa TestClient-luokan avulla terveystarkistuksen, oppitunnin haun eri kielillä (?lang=fi ja ?lang=en), 404-tilakoodin olemattomalle oppitunnille sekä edistymisen tallennuksen (POST) ja poiston (DELETE).

```python
# Tuodaan json-moduuli JSON-tiedostojen lukemiseen ja kirjoittamiseen
import json

# Tuodaan Path-luokka käyttöjärjestelmästä riippumattomaan polkujen käsittelyyn
from pathlib import Path

# Tuodaan typing-tyypit listojen ja sanakirjojen kuvaamiseen
from typing import Dict, List, Optional

# Tuodaan FastAPI-sovellusluokka, HTTPException-virheluokka ja Query-kyselyparametri
from fastapi import FastAPI, HTTPException, Query

# Tuodaan CORSMiddleware, jotta selaimen frontend (esimerkiksi localhost:3000) voi kutsua rajapintaa
from fastapi.middleware.cors import CORSMiddleware

# Tuodaan omat Pydantic-tietomallit schemas.py-tiedostosta
from schemas import CourseProgress, LessonDocument

# Luodaan FastAPI-sovellusinstanssi ja annetaan sille nimi sekä versio
app = FastAPI(title="Learning Platform API", version="0.2.0")

# Sallitaan pyynnöt paikallisista kehitysympäristöistä (frontend ja Swagger UI)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Määritetään projektin juurikansio backend/-kansiosta katsottuna (00-learning-platform-app/)
BASE_DIR = Path(__file__).resolve().parent.parent

# Määritetään kansiot kurssimateriaaleille ja tallennetulle edistymiselle
CONTENT_DIR = BASE_DIR / "content-modules"
DATA_DIR = BASE_DIR / "data"
PROGRESS_FILE = DATA_DIR / "progress.json"


# Apufunktio, joka lukee JSON-tiedoston levyltä ja palauttaa sen Python-rakenteena
def load_json_file(file_path: Path) -> dict:
    # Tarkistetaan, että tiedosto on olemassa ennen lukemista
    if not file_path.exists():
        raise HTTPException(status_code=404, detail=f"Tiedostoa ei löytynyt: {file_path.name}")
    # Avataan tiedosto UTF-8-merkistöllä ja jäsennetään JSON-sisältö
    with file_path.open("r", encoding="utf-8") as f:
        return json.load(f)


# Apufunktio, joka lukee progress.json-tiedoston tai luo tyhjän pohjan, jos tiedostoa ei vielä ole
def load_progress_store() -> Dict[str, dict]:
    # Varmistetaan, että data/-kansio on olemassa
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    # Jos progress.json puuttuu, palautetaan tyhjä sanakirja
    if not PROGRESS_FILE.exists():
        return {}
    # Luetaan olemassa oleva edistymistiedosto levyltä
    with PROGRESS_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


# Apufunktio, joka tallentaa päivitetyn edistymissanakirjan pysyvästi progress.json-tiedostoon
def save_progress_store(store: Dict[str, dict]) -> None:
    # Varmistetaan, että data/-kansio on olemassa
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    # Kirjoitetaan JSON sisennettynä (indent=2) UTF-8-muodossa
    with PROGRESS_FILE.open("w", encoding="utf-8") as f:
        json.dump(store, f, ensure_ascii=False, indent=2)


# Apufunktio, joka laskee kurssin oppituntien kokonaismäärän course.json-tiedostosta
def count_total_lessons(course_data: dict) -> int:
    total = 0
    # Käydään läpi kaikki kurssin moduulit ja lasketaan niiden oppitunnit yhteen
    for module in course_data.get("modules", []):
        total += len(module.get("lessons", []))
    return total


# Apufunktio, joka laskee edistymisprosentin turvallisesti ilman nollalla jakoa
def calculate_percentage(completed_count: int, total_count: int) -> float:
    # Jos kurssissa ei ole oppitunteja, vältetään nollalla jako palauttamalla 0.0
    if total_count <= 0:
        return 0.0
    # Lasketaan prosenttiosuus yhden desimaalin tarkkuudella
    return round((completed_count / total_count) * 100, 1)


# Terveystarkistusreitti, jolla varmistetaan palvelimen käynnissäolo
@app.get("/api/health")
def health_check() -> dict:
    return {"status": "ok", "service": "learning-platform-api"}


# Palauttaa kurssin metatiedot ja rakenteen course.json-tiedostosta
@app.get("/api/courses/{course_id}")
def get_course(course_id: str) -> dict:
    course_path = CONTENT_DIR / course_id / "course.json"
    return load_json_file(course_path)


# Hakee yksittäisen oppitunnin sisällön polkuparametreilla ja kyselyparametrilla (?lang=fi/en)
@app.get("/api/courses/{course_id}/lessons/{lesson_id}", response_model=LessonDocument)
def get_lesson(
    course_id: str,
    lesson_id: str,
    lang: Optional[str] = Query(default=None, description="Opetuskieli, esim. 'fi' tai 'en'"),
) -> LessonDocument:
    # Haetaan ensin kurssin perustiedot
    course_path = CONTENT_DIR / course_id / "course.json"
    course_data = load_json_file(course_path)

    # Valitaan pyydetty kieli tai kurssin oletuskieli
    selected_lang = lang or course_data.get("default_language", "fi")

    # Etsitään pyydetty oppitunti kurssin moduuleista
    target_lesson = None
    for module in course_data.get("modules", []):
        for lesson in module.get("lessons", []):
            if lesson.get("lesson_id") == lesson_id:
                target_lesson = lesson
                break
        if target_lesson:
            break

    # Jos oppituntia ei löydy kurssista, palautetaan selkeä 404 Not Found -virhe
    if not target_lesson:
        raise HTTPException(
            status_code=404,
            detail=f"Oppituntia '{lesson_id}' ei löytynyt kurssista '{course_id}'",
        )

    # Haetaan oppitunnin kielikohtainen tiedostopolku
    lesson_files: Dict[str, str] = target_lesson.get("files", {})
    relative_lesson_path = lesson_files.get(selected_lang)

    # Jos valitulle kielelle ei ole tiedostoa, palautetaan 404 Not Found
    if not relative_lesson_path:
        raise HTTPException(
            status_code=404,
            detail=f"Oppitunnille '{lesson_id}' ei ole sisältöä kielellä '{selected_lang}'",
        )

    # Luetaan oppitunnin JSON-tiedosto ja validoidaan se LessonDocument-mallilla
    lesson_full_path = CONTENT_DIR / course_id / relative_lesson_path
    lesson_data = load_json_file(lesson_full_path)
    return LessonDocument(**lesson_data)


# Hakee opiskelijan edistymisen tietylle kurssille
@app.get("/api/progress/{course_id}", response_model=CourseProgress)
def get_progress(course_id: str) -> CourseProgress:
    course_path = CONTENT_DIR / course_id / "course.json"
    course_data = load_json_file(course_path)
    total_lessons = count_total_lessons(course_data)

    store = load_progress_store()
    course_record = store.get(course_id, {"completed_lessons": [], "last_accessed_lesson": None})
    completed = course_record.get("completed_lessons", [])

    return CourseProgress(
        course_id=course_id,
        completed_lessons=completed,
        last_accessed_lesson=course_record.get("last_accessed_lesson"),
        completion_percentage=calculate_percentage(len(completed), total_lessons),
    )


# Merkitsee oppitunnin suoritetuksi ja tallentaa muutoksen progress.json-tiedostoon
@app.post("/api/progress/{course_id}/{lesson_id}", response_model=CourseProgress)
def mark_lesson_completed(course_id: str, lesson_id: str) -> CourseProgress:
    course_path = CONTENT_DIR / course_id / "course.json"
    course_data = load_json_file(course_path)
    total_lessons = count_total_lessons(course_data)

    store = load_progress_store()
    course_record = store.setdefault(
        course_id, {"completed_lessons": [], "last_accessed_lesson": None}
    )

    # Lisätään oppitunti suoritettujen listaan, jos se ei ole siellä jo
    if lesson_id not in course_record["completed_lessons"]:
        course_record["completed_lessons"].append(lesson_id)

    # Päivitetään viimeksi käsitelty oppitunti
    course_record["last_accessed_lesson"] = lesson_id

    # Tallennetaan päivitetty tila pysyvästi levylle
    save_progress_store(store)

    completed = course_record["completed_lessons"]
    return CourseProgress(
        course_id=course_id,
        completed_lessons=completed,
        last_accessed_lesson=course_record["last_accessed_lesson"],
        completion_percentage=calculate_percentage(len(completed), total_lessons),
    )


# Poistaa oppitunnin suoritusmerkinnän ja tallentaa päivitetyn tilan progress.json-tiedostoon
@app.delete("/api/progress/{course_id}/{lesson_id}", response_model=CourseProgress)
def unmark_lesson_completed(course_id: str, lesson_id: str) -> CourseProgress:
    course_path = CONTENT_DIR / course_id / "course.json"
    course_data = load_json_file(course_path)
    total_lessons = count_total_lessons(course_data)

    store = load_progress_store()
    course_record = store.setdefault(
        course_id, {"completed_lessons": [], "last_accessed_lesson": None}
    )

    # Poistetaan oppitunti suoritettujen listasta, jos se löytyy sieltä
    if lesson_id in course_record["completed_lessons"]:
        course_record["completed_lessons"].remove(lesson_id)

    # Tallennetaan päivitetty tila pysyvästi levylle
    save_progress_store(store)

    completed = course_record["completed_lessons"]
    return CourseProgress(
        course_id=course_id,
        completed_lessons=completed,
        last_accessed_lesson=course_record.get("last_accessed_lesson"),
        completion_percentage=calculate_percentage(len(completed), total_lessons),
    )
```

---

## Palvelimen käynnistäminen, selain- ja pytest-testaus

# 1. Tarkista kansio ja virtuaaliympäristö (`venv`)

Ennen komentoja varmista, missä kansiossa terminaali on ja onko virtuaaliympäristö päällä.

1. Avaa terminaali (esimerkiksi VS Codessa).

2. Siirry `backend/`-kansioon (esimerkiksi `00-learning-platform-app/backend`):

```bash
cd backend
```

3. Tarkista, näkyykö rivin alussa `(venv)`. Jos ei näy, aktivoi virtuaaliympäristö:

```bash
source venv/Scripts/activate
```

4. Jos käytät Windowsin PowerShelliä ja `source` ei toimi, aktivoi ympäristö näin:

```powershell
.\venv\Scripts\Activate.ps1
```

# 2. Tarkista portit ja käynnistä FastAPI-palvelin (`uvicorn`)

Uvicorn käynnistää FastAPI-sovelluksesi ja kuuntelee oletuksena porttia `8000` (`http://localhost:8000`). Jos dokumentaation MkDocs-palvelin on käynnissä samassa portissa `8000`, ne menevät päällekkäin. Käynnistä tarvittaessa MkDocs omaan porttiinsa (`http://localhost:8001`) komennolla `mkdocs serve -a localhost:8001`.

1. Varmista, että olet `backend/`-kansiossa ja `(venv)` on aktiivinen.

2. Käynnistä FastAPI-palvelin komennolla:

```bash
uvicorn main:app --reload
```

3. Odota, kunnes lokiin ilmestyy `Application startup complete.`

Palvelin jää nyt käynnissä kuuntelemaan pyyntöjä (kursori jää odottamaan, eikä se ole jumissa). Pidä tämä terminaali auki selaintestauksen ajan.

# 3. Testaa rajapinta selaimessa (`localhost`)

Kun Uvicorn on käynnissä, avaa verkkoselain ja testaa reitit käyttämällä `localhost`-osoitetta ja porttia `8000`.

1. Avaa interaktiivinen Swagger UI -dokumentaatio osoitteessa:

```text
http://localhost:8000/docs
```

2. Avaa listasta `GET /api/courses`, klikkaa **Try it out** ja sitten **Execute**.

3. Varmista, että vastauskoodi on `200` ja näet kurssisi tiedot.

4. Testaa myös oppitunnin haku kielivalinnalla:

```text
http://localhost:8000/api/courses/fast-english-b1-c2/lessons/01-01?lang=fi
```

tai

```text
http://localhost:8000/api/courses/fast-english-b1-c2/lessons/01-01?lang=en
```

5. Kun olet valmis selaintestien kanssa, palaa palvelinterminaaliin ja pysäytä Uvicorn painamalla:

```text
Ctrl + C
```

# 4. Aja automaattitestit (`pytest`)

Seuraavaksi ajetaan olemassa oleva `tests/test_api.py`-tiedosto `pytest`-työkalulla.

1. Varmista terminaalissa, että olet `backend/`-kansiossa ja `(venv)` on aktiivinen (jos Uvicorn oli samassa ikkunassa, sen pitäisi nyt olla pysäytettynä `Ctrl + C`:llä).

2. Aja testit komennolla:

```bash
pytest
```

3. Tarkista terminaalista, että testit menevät läpi ilman virheitä.


# API-testauksen perusteet (FastAPI + pytest)

## 1. Miksi API-testejä kirjoitetaan?

* Manuaalinen testaaminen (`curl`, selain) on hidasta ja altista inhimillisille virheille koodin tai kansiorakenteen muuttuessa.
* Automaattiset testit (`pytest`) ajavat tarkistukset nopeasti ja toistettavasti, jotta muutokset eivät riko olemassa olevaa toimintaa huomaamatta.
* `TestClient` simuloi HTTP-pyyntöjä (`GET`, `POST`, `DELETE`) suoraan FastAPI-sovellusta vasten ilman, että erillistä palvelinprosessia (`uvicorn`) tarvitsee käynnistää testien ajaksi.

## 2. Mitä `test_api.py`-tiedoston eri osat tekevät?

* **`sys.path` ja `Path(__file__).resolve().parent.parent`**: Varmistaa, että `backend/`-kansio löytyy Pythonin hakupolusta (`main.py` on tuotavissa), riippumatta siitä, mistä hakemistosta `pytest` käynnistetään.
* **`test_health_endpoint()`**: Varmistaa perusterveydentilan (`/api/health` -> `200 OK`), jotta perusreititys ja sovelluksen käynnistys on todennettu.
* **`test_get_lesson_with_language_query()`**: Testaa saman oppitunnin (`01-01`) hakua kieliparametreilla (`?lang=fi` ja `?lang=en`) ja varmistaa, että molemmat palauttavat oikean `language`-arvon sekä toimivat yhteen tiedostopolkujen ja JSON-sisällön kanssa.
* **`test_get_nonexistent_lesson_returns_404()`**: Varmistaa virhe- ja reunatapauksen käsittelyn (`404 Not Found`), kun haetaan olematonta oppituntia.
* **`test_progress_post_and_delete()`**: Testaa tilaa muuttavia pyyntöjä (`POST` lisää suorituksen, `DELETE` poistaa sen) ja palauttaa tilan lopuksi, jotta testi ei jätä ylimääräistä testidataa.

## 3. Miksi `httpx` tarvitaan, miten se asennetaan ja mitä varoitukset tarkoittavat?

* `TestClient` tarvitsee taustalle `httpx`-kirjaston voidakseen lähettää testipyyntöjä. Jos `httpx` puuttuu virtuaaliympäristöstä (`venv`), `pytest` pysähtyy keräysvaiheessa (`ERROR collecting`).

**Asennusohje (virtuaaliympäristön ollessa aktiivinen):**
1. Siirry `backend/`-kansioon ja varmista, että `(venv)` on käytössä.
2. Asenna `httpx` komennolla:

```bash
pip install httpx
```

3. Varmista asennus ajamalla testit:
pytest -v

* 'StarletteDeprecationWarning': Kyseessä on varoitus tulevasta muutoksesta, ei virhe. Nykyinen koodi toimii sillä normaalisti, ja varoituksen voi jättää tässä vaiheessa huomiotta.