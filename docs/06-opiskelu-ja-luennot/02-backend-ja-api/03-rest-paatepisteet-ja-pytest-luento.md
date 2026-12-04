# Luento 2.2: REST-päätepisteet, tiedostonkäsittely & `pytest`

* **Moduuli:** 2. Backend ja REST API
* **Liittyy sovelluksen osaan:** Yksittäisen kurssin ja oppitunnin haku, kielivalinta (`?lang=fi/en`), edistymisen tallennus tiedostoon `data/progress.json` sekä automaattinen testaus tiedostossa `backend/tests/test_api.py`.
* **Edellytys:** Luento 2.1 (Python-ympäristö, FastAPI & Pydantic) ja sen jälkeen tehty backendin perusrunko.

---

## 1. Johdanto: Mitä backendiltä vielä puuttuu?

Luentojen 1.2 ja 2.1 jälkeen meillä on jo tärkeä perusta: kurssipaketit osataan lukea `content-modules/`-kansiosta, Pydantic tarkistaa niiden rakenteen ja FastAPI tarjoaa kaksi ensimmäistä reittiä:

1. `GET /api/health` kertoo, että palvelin on käynnissä.
2. `GET /api/courses` listaa kaikki löydetyt kurssit.

Tämä ei kuitenkaan vielä riitä oppimisalustaksi. Kun opiskelija avaa selaimessa tietyn kurssin ja siirtyy tiettyyn oppituntiin, backendin täytyy vastata kolmeen hyvin konkreettiseen kysymykseen:

1. **Mikä kurssi?** Käyttöliittymä tarvitsee yhden kurssin tiedot, ei aina koko kurssilistaa.
2. **Mikä oppitunti ja millä kielellä?** Sama oppitunti voi olla olemassa suomeksi ja englanniksi, ja käyttäjä on valinnut toisen niistä.
3. **Mitä opiskelija on jo suorittanut?** Edistymisen täytyy säilyä, vaikka selain suljettaisiin tai palvelin käynnistettäisiin uudelleen.

Tässä luennossa rakennamme näihin vastaavat REST-päätepisteet. Samalla opimme, miten tiedostoon kirjoitetaan turvallisesti, miten virhetilanteet hoidetaan selkeillä HTTP-tilakoodeilla ja miten koko kokonaisuus varmistetaan automaattisilla `pytest`-testeillä.

---

## 2. REST-ajattelu: resurssit, polut ja metodit

REST (*Representational State Transfer*) on tapa suunnitella rajapintoja niin, että jokainen osoite eli **päätepiste** (*endpoint*) edustaa jotain **resurssia**. Meidän sovelluksessamme tärkeimmät resurssit ovat:

1. **Kurssi** (`course`), esimerkiksi `fast-english-b1-c2`.
2. **Oppitunti** (`lesson`), esimerkiksi `01-01`.
3. **Edistyminen** (`progress`), eli tieto siitä, mitkä oppitunnit käyttäjä on suorittanut.

RESTissä itse osoite kertoo, *mitä* resurssia käsitellään, ja HTTP-metodi kertoo, *mitä sille tehdään*. Tämä on tärkeä ero moniin vanhempiin rajapintoihin verrattuna: emme kirjoita osoitteeseen verbejä kuten `/getCourse` tai `/deleteLesson`, vaan käytämme oikeita HTTP-metodeja.

| Metodi | Merkitys | Esimerkki meidän sovelluksessamme |
| :--- | :--- | :--- |
| `GET` | Lukee tai hakee tietoa | `GET /api/courses/fast-english-b1-c2` |
| `POST` | Luo uuden asian tai käynnistää toiminnon | `POST /api/progress/fast-english-b1-c2/01-01` |
| `PUT` | Korvaa olemassa olevan kokonaisuuden | Ei vielä käytössä MVP:ssä |
| `PATCH` | Päivittää osan olemassa olevasta | Ei vielä käytössä MVP:ssä |
| `DELETE` | Poistaa asian | `DELETE /api/progress/fast-english-b1-c2/01-01` |

### Idempotenssi (*Idempotency*) – miksi sama pyyntö voidaan tehdä kahdesti?

**Idempotenssi** tarkoittaa, että saman pyynnön lähettäminen useita kertoja johtaa samaan lopputilaan kuin sen lähettäminen kerran. Tämä on tärkeää erityisesti verkkoyhteyksien katkeillessa: jos selain ei saa vastausta ja käyttäjä painaa painiketta uudelleen, palvelimen täytyy kestää toistettu pyyntö.

`GET` ja `DELETE` ovat tyypillisesti idempotentteja. Myös meidän `POST /api/progress/...`-reittimme on toteutettu niin, että saman oppitunnin merkitseminen kahdesti ei lisää sitä listaan kahteen kertaan. `POST` ei kuitenkaan ole HTTP-standardin mukaan automaattisesti idempotentti, vaan meidän täytyy itse huolehtia siitä koodissa.

### Tilattomuus (*Statelessness*)

REST-pyyntöjen tulisi olla **tilattomia**: jokaisen pyynnön täytyy sisältää kaikki tieto, jonka palvelin tarvitsee sen käsittelemiseen. Palvelin ei siis oleta, että edellinen pyyntö oli juuri sama käyttäjä tai sama kurssi. Tämä tekee rajapinnasta helpommin skaalautuvan ja testattavan.

Käytännössä meidän täytyy siksi kertoa jokaisessa pyynnössä sekä `course_id` että `lesson_id`. Emme voi luottaa siihen, että palvelin muistaisi edellisen pyynnön tiedot.

---

## 3. Polkuparametrit ja kyselyparametrit (*Path vs. Query Parameters*)

Kun käyttöliittymä haluaa avata tietyn oppitunnin tietyllä kielellä, se lähettää FastAPI-palvelimelle pyynnön, joka sisältää sekä **polkuparametreja** että **kyselyparametreja**.

Kuvitellaan osoite:

`GET http://localhost:8000/api/courses/fast-english-b1-c2/lessons/01-01?lang=fi`

Tässä osoitteessa on kaksi eri mekanismia, joilla tietoa välitetään palvelimelle:

1. **Polkuparametrit (*Path Parameters*):** Osa itse URL-polkua, kuten `fast-english-b1-c2` ja `01-01`. Ne yksilöivät, *mikä* resurssi halutaan käsitellä. Jos kurssia tai oppituntia ei löydy, palvelimen on luontevaa palauttaa `404 Not Found`.
2. **Kyselyparametrit (*Query Parameters*):** Alkaa osoitteessa `?`-merkillä, kuten `?lang=fi` tai `?lang=en`. Kyselyparametri toimii tyypillisesti valintana, suodattimena tai lisäasetuksena. Se ei yksilöi resurssia, vaan kertoo, *missä muodossa* tai *millä kielellä* resurssi halutaan.

Alla oleva taulukko näyttää saman osoitteen osat selkeästi:

| Osoitteen osa | Arvo | Rooli |
| :--- | :--- | :--- |
| Perusosoite | `http://localhost:8000` | Palvelimen osoite ja portti |
| Polku | `/api/courses/fast-english-b1-c2/lessons/01-01` | Kertoo, mitä resurssia haetaan |
| Polkuparametri 1 | `fast-english-b1-c2` | Kurssin tunniste |
| Polkuparametri 2 | `01-01` | Oppitunnin tunniste |
| Kyselyparametri | `?lang=fi` | Valittu opetuskieli |

### Miksi kieli on kyselyparametri eikä polkuparametri?

Kieli ei ole itsenäinen resurssi vaan ominaisuus, joka kertoo *mikä versio* oppitunnista halutaan. Siksi se sopii hyvin kyselyparametriksi. Jos kieli olisi polkuparametri, osoite näyttäisi esimerkiksi tältä:

`GET /api/courses/fast-english-b1-c2/lessons/fi/01-01`

Tämä olisi mahdollista, mutta se tekisi polusta vaikeammin luettavan ja loisi turhaa hierarkiaa, jota meidän ei tarvitse ylläpitää. Kyselyparametri `?lang=fi` on selkeämpi ja helpompi laajentaa myöhemmin esimerkiksi parametriin `?lang=fi&version=2`.

### Miten FastAPI ottaa parametrit vastaan?

FastAPI päättelee parametrien tyypin funktion allekirjoituksesta. Polkuparametrit kirjoitetaan aaltosulkeisiin reittidekoraattoriin, ja funktion parametrien nimet vastaavat niitä. Kyselyparametriksi riittää tavallinen funktion parametri, jonka oletusarvo on `None` tai jokin muu arvo.

    # Tuodaan FastAPI:n työkalut: FastAPI-sovellus, virheenkäsittely ja Query-parametri
    from fastapi import FastAPI, HTTPException, Query

    # Tuodaan Optional, jotta lang-parametri voi olla myös antamatta
    from typing import Optional

    # Reitti, jossa on kaksi polkuparametria ja yksi valinnainen kyselyparametri
    @app.get("/api/courses/{course_id}/lessons/{lesson_id}")
    def get_lesson(
        course_id: str,
        lesson_id: str,
        lang: Optional[str] = Query(default=None, description="Opetuskieli, esim. 'fi' tai 'en'"),
    ):
        # Tässä kohdassa haettaisiin kurssi ja oppitunti; käsittelemme sen seuraavassa luvussa
        return {"course_id": course_id, "lesson_id": lesson_id, "lang": lang}

Kun käyttäjä kutsuu osoitetta `?lang=fi`, FastAPI asettaa `lang`-muuttujan arvoksi `"fi"`. Jos parametria ei anneta, arvoksi tulee `None`, ja voimme itse päättää, käytetäänkö kurssin oletuskieltä.

### Oletuskieli tulee kurssin tiedoista

Kova koodaus `lang = "fi"` olisi huono ratkaisu, koska tulevaisuudessa jokin kurssi voi olla oletuksena englanniksi. Siksi luemme oletuskielen kurssin `course.json`-tiedostosta:

    # Valitaan pyydetty kieli tai kurssin oma oletuskieli
    selected_lang = lang or course_data.get("default_language", "fi")

Tässä `lang or ...` tarkoittaa: jos `lang` on tyhjä (`None`), käytetään oikealla puolella olevaa arvoa. `course_data.get("default_language", "fi")` puolestaan palauttaa kurssin oletuskielen tai `"fi"`, jos kenttä puuttuu kokonaan.

### Pyynnön kulku kaaviona

```mermaid
flowchart LR
    "Frontend (Next.js)" -->|"GET /api/courses/fast-english-b1-c2/lessons/01-01?lang=fi"| "FastAPI Backend"
    "FastAPI Backend" -->|"Etsii kurssin course.json-tiedostosta"| "Kurssin tiedot"
    "FastAPI Backend" -->|"Etsii oppitunnin ja kieliversion"| "Oppitunnin JSON-tiedosto"
    "FastAPI Backend" -->|"200 OK + JSON"| "Frontend (Next.js)"
    "FastAPI Backend" -->|"404 Not Found, jos kurssia, oppituntia tai kieltä ei löydy"| "Frontend (Next.js)"
```

---

## 4. Tiedoston lukeminen ja JSON-datan tarkistaminen

### Miksi tiedostopolkuja ei kirjoiteta käsin?

Windows käyttää poluissa kenoviivaa (`\`), kun taas Linux ja macOS käyttävät kauttaviivaa (`/`). Jos kirjoittaisimme koodiin kiinteän polun `"F:\\00-learning-platform-app\\content-modules"`, sovellus toimisi vain yhdellä tietokoneella ja yhdessä kansiossa.

Pythonin `pathlib.Path` ratkaisee ongelman. Se rakentaa polut käyttöjärjestelmän sääntöjen mukaan ja sallii polun osien yhdistämisen `/`-operaattorilla.

    # Tuodaan Path-työkalu tiedostopolkujen käsittelyyn
    from pathlib import Path

    # Selvitetään backend/main.py-tiedoston sijainti ja noustaan projektin juureen
    BASE_DIR = Path(__file__).resolve().parent.parent

    # Määritellään kurssipakettien ja edistymistiedoston polut
    CONTENT_DIR = BASE_DIR / "content-modules"
    DATA_DIR = BASE_DIR / "data"
    PROGRESS_FILE = DATA_DIR / "progress.json"

Tässä `Path(__file__)` tarkoittaa tämänhetkisen Python-tiedoston polkua. `.resolve()` muuttaa sen absoluuttiseksi poluksi, ja `.parent.parent` nousee kaksi kansiota ylöspäin: `backend/`-kansiosta projektin juureen.

### Yhteinen apufunktio JSON-tiedoston lukemiseen

Kurssin ja oppitunnin lukeminen toistuu useassa reitissä. Siksi kirjoitimme yhden apufunktion, joka hoitaa sekä tiedoston olemassaolon tarkistamisen että JSONin purkamisen.

    # Tuodaan json-kirjasto JSON-tekstin muuttamiseen Pythonin sanakirjaksi
    import json

    # Tuodaan HTTPException, jolla voimme palauttaa selkeän 404-virheen
    from fastapi import HTTPException

    def read_json_file(file_path: Path, not_found_message: str) -> dict:
        # Jos tiedostoa ei ole olemassa, palvelin vastaa 404 Not Found
        if not file_path.exists():
            raise HTTPException(status_code=404, detail=not_found_message)

        # Avataan tiedosto UTF-8-merkistöllä, jotta ääkköset säilyvät oikein
        with open(file_path, "r", encoding="utf-8") as file:
            # json.load muuttaa JSON-tekstin Pythonin sanakirjaksi
            return json.load(file)

Funktio palauttaa aina Pythonin sanakirjan (`dict`). Se ei siis vielä tarkista, onko datan rakenne oikeanlainen. Seuraava kerros hoitaa sen.

### Pydantic tarkistaa rakenteen

Pelkkä JSONin lukeminen ei riitä. Tiedostossa voi olla kirjoitusvirhe, puuttuva kenttä tai väärä tietotyyppi. Pydantic toimii tässä **ovivahtina**: se vertaa sanakirjaa ennalta määriteltyyn malliin.

    # Tuodaan kurssin ja oppitunnin tietomallit schemas.py-tiedostosta
    from schemas import CourseManifest, LessonDetail

    # Tarkistetaan kurssin rakenne ja muunnetaan se CourseManifest-olioksi
    validated_course = CourseManifest(**raw_data)

    # Tarkistetaan oppitunnin rakenne ja muunnetaan se LessonDetail-olioksi
    lesson = LessonDetail(**lesson_data)

Jos tieto on kunnossa, lopputulos on tavallinen Python-olio, jota FastAPI osaa sarjoittaa JSON-vastaukseksi. Jos tieto on viallista, Pydantic nostaa validointivirheen. FastAPI muuttaa sen automaattisesti `422 Unprocessable Entity` -vastaukseksi silloin, kun virhe tulee pyynnön mukana tulleesta datasta. Tiedostosta luetun datan osalta virhe voi kuitenkin näkyä palvelimen virheenä, joten tuotantosovelluksessa myös tiedostodatan virheet olisi hyvä käsitellä erikseen.

### 404 vai 422?

Näiden kahden ero on tärkeä:

1. `404 Not Found` tarkoittaa, että pyydettyä **resurssia ei ole olemassa**. Esimerkiksi kurssia `olematon-kurssi` tai oppituntia `99-99` ei löydy.
2. `422 Unprocessable Entity` tarkoittaa, että resurssi voi olla olemassa, mutta pyynnön **muoto on väärä**. Esimerkiksi `estimated_minutes`-kenttään on syötetty tekstiä numeron sijaan.

Meidän `read_json_file`-funktiomme nostaa 404-virheen, kun tiedostoa ei löydy. Pydantic puolestaan huolehtii rakennevirheistä.

---

## 5. Edistymisen tallentaminen tiedostoon `progress.json`

### Miksi tieto tallennetaan levylle?

Kuvitellaan, että opiskelija merkitsee oppitunnin suoritetuksi. Jos tieto jäisi vain Pythonin muuttujaan muistiin, se katoaisi heti, kun palvelin käynnistetään uudelleen tai selain päivitetään. Käyttäjä menettäisi edistymisensä, mikä olisi erittäin huono käyttökokemus.

Siksi tallennamme edistymisen tiedostoon `data/progress.json`. Tiedosto on yksinkertainen, ihmisen luettava ja helppo varmuuskopioida. Se riittää hyvin MVP-vaiheeseen. Myöhemmin, kun käyttäjiä on useita, siirrymme tietokantaan, kuten SQLiteen tai PostgreSQL:ään.

### `progress.json`-tiedoston rakenne

Tiedosto näyttää suunnilleen tältä:

    {
      "preferences": {
        "ui_language": "fi",
        "theme": "light"
      },
      "courses": {
        "fast-english-b1-c2": {
          "preferred_course_language": "fi",
          "completed_lessons": ["01-01"],
          "last_accessed_lesson": "01-01"
        }
      }
    }

JSON ei salli kommentteja, joten kenttien merkitys selitetään tässä tekstissä:

1. `preferences` sisältää käyttöliittymän yleiset asetukset, kuten kielen ja teeman.
2. `courses` on sanakirja, jonka avaimena on kurssin tunniste.
3. `preferred_course_language` kertoo, millä kielellä käyttäjä haluaa opiskella kyseistä kurssia.
4. `completed_lessons` on lista suoritettujen oppituntien tunnisteista.
5. `last_accessed_lesson` kertoo viimeksi avatun oppitunnin, jota voidaan käyttää "Jatka siitä mihin jäit" -toiminnossa.

### Kolmivaiheinen kirjoitusprosessi

Tiedoston muokkaaminen Pythonilla etenee aina kolmessa vaiheessa:

1. **Lue** olemassa oleva tiedosto ja muunna se Python-sanakirjaksi (`json.load`).
2. **Muuta** haluttua kohtaa sanakirjassa, esimerkiksi lisää tai poista oppitunnin tunniste.
3. **Kirjoita** päivitetty sanakirja takaisin tiedostoon (`json.dump`).

Tämä kannattaa tehdä apufunktioiden kautta, jotta sama logiikka ei toistu jokaisessa reitissä.

    # Luetaan edistymistiedosto tai palautetaan tyhjä pohjarakenne, jos tiedostoa ei vielä ole
    def read_progress_data() -> dict:
        # Varmistetaan, että data-kansio on olemassa
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        # Jos tiedostoa ei ole, palautetaan turvallinen oletusrakenne
        if not PROGRESS_FILE.exists():
            return {
                "preferences": {"ui_language": "fi", "theme": "light"},
                "courses": {},
            }

        # Luetaan olemassa oleva tiedosto UTF-8-merkistöllä
        with open(PROGRESS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Varmistetaan, että courses-avain on olemassa, vaikka tiedosto olisi puutteellinen
        data.setdefault("courses", {})
        return data

    # Tallennetaan päivitetty edistymisrakenne pysyvästi levylle
    def write_progress_data(progress_data: dict) -> None:
        # Varmistetaan, että data-kansio on olemassa myös kirjoitusvaiheessa
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        # Kirjoitetaan JSON ihmiselle luettavassa muodossa (indent=2)
        with open(PROGRESS_FILE, "w", encoding="utf-8") as file:
            json.dump(progress_data, file, ensure_ascii=False, indent=2)

Tässä `ensure_ascii=False` säilyttää ääkköset oikeina merkkeinä sen sijaan, että ne muutettaisiin `\u00e4`-muotoon. `indent=2` tekee tiedostosta helposti luettavan.

### Oppitunnin merkitseminen suoritetuksi (`POST`)

Kun käyttäjä painaa "Merkitse suoritetuksi" -painiketta, selain lähettää `POST`-pyynnön. Palvelin lukee nykyisen tilan, lisää oppitunnin listaan vain jos se ei ole siellä jo, päivittää viimeksi käsitellyn oppitunnin ja kirjoittaa tiedoston uudelleen.

    # Merkitsee oppitunnin suoritetuksi ja tallentaa muutoksen progress.json-tiedostoon
    @app.post("/api/progress/{course_id}/{lesson_id}")
    def mark_lesson_completed(course_id: str, lesson_id: str):
        # Haetaan kurssin perustiedot, jotta tiedämme oppituntien kokonaismäärän
        manifest_path = CONTENT_DIR / course_id / "course.json"
        course_data = read_json_file(manifest_path, f"Kurssia '{course_id}' ei löytynyt.")

        # Varmistetaan, että oppitunti on olemassa kurssissa ennen tallennusta
        if find_lesson_reference(course_data, lesson_id) is None:
            raise HTTPException(
                status_code=404,
                detail=f"Oppituntia '{lesson_id}' ei löytynyt kurssista '{course_id}'.",
            )

        total_lessons = count_course_lessons(course_data)

        # Luetaan edistymistiedosto ja haetaan tai luodaan kurssin oma tietue
        progress_store = read_progress_data()
        course_entry = progress_store["courses"].setdefault(
            course_id,
            {
                "preferred_course_language": course_data.get("default_language", "fi"),
                "completed_lessons": [],
                "last_accessed_lesson": None,
            },
        )

        # Lisätään oppitunti vain, jos se ei ole jo listassa (idempotenssi)
        if lesson_id not in course_entry["completed_lessons"]:
            course_entry["completed_lessons"].append(lesson_id)

        # Päivitetään viimeksi käsitelty oppitunti
        course_entry["last_accessed_lesson"] = lesson_id

        # Tallennetaan päivitetty tila levylle
        write_progress_data(progress_store)

        # Palautetaan käyttöliittymälle päivitetty edistyminen
        completed = course_entry["completed_lessons"]
        return {
            "preferred_course_language": course_entry.get(
                "preferred_course_language", course_data.get("default_language", "fi")
            ),
            "completed_lessons": completed,
            "last_accessed_lesson": course_entry.get("last_accessed_lesson"),
            "completion_percentage": calculate_completion_percentage(
                len(completed), total_lessons
            ),
        }

`setdefault` on kätevä sanakirjan metodi: se palauttaa olemassa olevan arvon, jos avain löytyy, ja muuten luo uuden oletusarvon. Näin vältämme pitkän `if course_id in ...` -tarkistuksen.

Edellisessä esimerkissä vastaus on havainnollisuuden vuoksi kirjoitettu tavallisena sanakirjana. Varsinaisessa `main.py`-tiedostossa vastaus paketoidaan `CourseProgress`-Pydantic-malliin ja reitille annetaan `response_model=CourseProgress`. Silloin FastAPI tarkistaa myös lähtevän vastauksen rakenteen ennen sen lähettämistä selaimelle.

### Miksi oppitunnin olemassaolo tarkistetaan myös `POST`- ja `DELETE`-pyynnöissä?

Pelkkä kurssin olemassaolon tarkistaminen ei riitä. Ilman oppituntitarkistusta asiakas voisi merkitä suoritetuksi mielivaltaisen tunnisteen, esimerkiksi `99-99`, vaikka sellaista oppituntia ei olisi kurssissa lainkaan. Seurauksena `progress.json`-tiedostoon kertyisi roskaa ja suoritusprosentti näyttäisi virheelliseltä.

Sama resurssi on käyttäydyttävä johdonmukaisesti kaikissa päätepisteissä: jos `GET /lessons/99-99` palauttaa `404`, myös `POST`- ja `DELETE`-pyyntöjen on palautettava `404`. Tarkistus tehdään yhteisellä apufunktiolla, joka etsii oppituntiviitteen `course.json`-manifestista:

    # Apufunktio, joka etsii oppituntiviitteen kurssin moduuleista
    def find_lesson_reference(course_data: dict, lesson_id: str) -> Optional[dict]:
        for module in course_data.get("modules", []):
            for lesson in module.get("lessons", []):
                if lesson.get("lesson_id") == lesson_id:
                    return lesson
        return None

Näin sama tarkistuslogiikka on yhdessä paikassa, ja `GET`-, `POST`- ja `DELETE`-reitit käyttävät sitä johdonmukaisesti.

### Suoritusmerkinnän poistaminen (`DELETE`)

Peruuttaminen on lähes sama prosessi, mutta listasta poistetaan oppitunti sen sijaan, että se lisättäisiin. Tässä on tärkeää, että `remove`-kutsua ei tehdä sokeasti, koska se nostaisi virheen, jos oppitunti ei ole listassa.

    # Poistaa oppitunnin suoritusmerkinnän ja tallentaa päivitetyn tilan
    @app.delete("/api/progress/{course_id}/{lesson_id}")
    def unmark_lesson_completed(course_id: str, lesson_id: str):
        # Haetaan kurssin tiedot ja oppituntien kokonaismäärä
        manifest_path = CONTENT_DIR / course_id / "course.json"
        course_data = read_json_file(manifest_path, f"Kurssia '{course_id}' ei löytynyt.")

        # Varmistetaan, että oppitunti on olemassa kurssissa ennen poistoa
        if find_lesson_reference(course_data, lesson_id) is None:
            raise HTTPException(
                status_code=404,
                detail=f"Oppituntia '{lesson_id}' ei löytynyt kurssista '{course_id}'.",
            )

        total_lessons = count_course_lessons(course_data)

        # Luetaan edistymistiedosto ja haetaan kurssin tietue
        progress_store = read_progress_data()
        course_entry = progress_store["courses"].setdefault(
            course_id,
            {
                "preferred_course_language": course_data.get("default_language", "fi"),
                "completed_lessons": [],
                "last_accessed_lesson": None,
            },
        )

        # Poistetaan oppitunti vain, jos se löytyy listasta
        if lesson_id in course_entry["completed_lessons"]:
            course_entry["completed_lessons"].remove(lesson_id)

        # Tallennetaan päivitetty tila levylle
        write_progress_data(progress_store)

        # Palautetaan päivitetty edistyminen
        completed = course_entry["completed_lessons"]
        return {
            "preferred_course_language": course_entry.get(
                "preferred_course_language", course_data.get("default_language", "fi")
            ),
            "completed_lessons": completed,
            "last_accessed_lesson": course_entry.get("last_accessed_lesson"),
            "completion_percentage": calculate_completion_percentage(
                len(completed), total_lessons
            ),
        }

### Tiedostopohjaisen tallennuksen rajat

Tiedostopohjainen ratkaisu on MVP:ssä riittävä, mutta siinä on tunnettuja rajoituksia:

1. **Samanaikaiset pyynnöt:** Jos kaksi käyttäjää kirjoittaa tiedostoa samaan aikaan, toisen muutos voi ylikirjoittaa toisen. Tämä ei ole vielä ongelma yhden käyttäjän paikallisessa sovelluksessa.
2. **Ei transaktioita:** Jos kirjoitus katkeaa kesken, tiedosto voi jäädä vialliseen tilaan. Tuotannossa tarvitaan tietokanta ja transaktiot.
3. **Ei käyttäjäkohtaista erottelua:** Kaikki edistyminen on samassa tiedostossa. Monen käyttäjän tilanteessa tarvitaan käyttäjätunnukset ja tietokanta.

Nämä ovat tiedossa olevia rajoituksia, eivät virheitä. Ne on hyvä tiedostaa jo nyt, jotta osaamme suunnitella seuraavan version oikein.

---

## 6. Suoritusprosentin laskeminen

Käyttöliittymä tarvitsee prosenttiluvun, jotta se voi näyttää edistymispalkin. Prosentti lasketaan jakamalla suoritettujen oppituntien määrä kaikkien oppituntien määrällä ja kertomalla sadalla.

    # Laskee kurssin kaikkien oppituntien yhteismäärän
    def count_course_lessons(course_data: dict) -> int:
        total = 0
        # Käydään läpi jokainen moduuli ja lasketaan sen oppitunnit
        for module in course_data.get("modules", []):
            total += len(module.get("lessons", []))
        return total

    # Laskee suoritusprosentin turvallisesti ilman nollalla jakoa
    def calculate_completion_percentage(completed_count: int, total_count: int) -> float:
        # Jos oppitunteja ei ole, palautetaan 0.0 eikä yritetä jakaa nollalla
        if total_count <= 0:
            return 0.0

        # Pyöristetään yhden desimaalin tarkkuudelle, esimerkiksi 33.3
        return round((completed_count / total_count) * 100, 1)

Esimerkkejä:

1. Jos kurssilla on 10 oppituntia ja 5 on suoritettu, prosentti on `50.0`.
2. Jos kurssilla on 10 oppituntia ja 0 on suoritettu, prosentti on `0.0`.
3. Jos kurssilla on 0 oppituntia, prosentti on `0.0` eikä ohjelma kaadu.

### Miksi prosenttia ei tallenneta tiedostoon?

Prosentti on **johdettu arvo** (*derived value*). Se voidaan aina laskea uudelleen suoritettujen oppituntien listasta ja oppituntien kokonaismäärästä. Jos tallentaisimme sen erikseen, syntyisi riski, että lista ja prosentti ovat keskenään ristiriidassa. Yksi totuuden lähde (*Single Source of Truth*) on turvallisempi.

---

## 7. Virhetilanteet ja HTTP-tilakoodit

Hyvä rajapinta kertoo selkeästi, onnistuiko pyyntö vai menikö jokin pieleen. Pelkkä tyhjä vastaus tai tekstimuotoinen virheilmoitus ei riitä, koska käyttöliittymä tarvitsee koneluettavan tilakoodin.

| Tilakoodi | Merkitys | Milloin meillä? |
| :--- | :--- | :--- |
| `200 OK` | Pyyntö onnistui | Kurssi, oppitunti tai edistyminen löytyi ja palautettiin |
| `201 Created` | Uusi resurssi luotiin | Emme käytä vielä, koska edistyminen on yksi tiedosto |
| `400 Bad Request` | Pyyntö on muodollisesti väärä | Emme käytä vielä; FastAPI hoitaa usein tämän 422:lla |
| `404 Not Found` | Resurssia ei löydy | Kurssia, oppituntia tai kieliversiota ei ole |
| `422 Unprocessable Entity` | Data ei vastaa skeemaa | Pydantic hylkää virheellisen datan |
| `500 Internal Server Error` | Palvelimella tapahtui odottamaton virhe | Esimerkiksi käsittelemätön poikkeus |

FastAPI:ssa virhe nostetaan `HTTPException`-luokalla:

    # Tuodaan HTTPException virhetilanteiden palauttamiseen
    from fastapi import HTTPException

    # Jos oppituntia ei löydy, palautetaan 404 ja selkeä suomenkielinen viesti
    if not found_lesson:
        raise HTTPException(
            status_code=404,
            detail=f"Oppituntia '{lesson_id}' ei löytynyt kurssista '{course_id}'.",
        )

Tässä `detail`-kenttä näkyy sekä Swagger UI:ssa että JSON-vastauksessa. Selkeä viesti auttaa sekä kehittäjää että käyttöliittymää.

### Miksi virheellinen kieli palauttaa 404:n?

Jos oppitunti on olemassa suomeksi mutta ei englanniksi, pyydettyä **kieliversiota** ei ole olemassa. Siksi `404 Not Found` on perusteltu. Toinen vaihtoehto olisi palauttaa oletuskieli, mutta se olisi käyttäjän kannalta harhaanjohtavaa: hän pyysi englantia ja saisi suomea ilman selvää ilmoitusta.

---

## 8. Automaattinen testaus `pytest`-kirjastolla

### Miksi testaamme?

Kun sovellus kasvaa, jokaisen reitin testaaminen käsin selaimessa käy hitaaksi ja virhealttiiksi. Automaattiset testit antavat kolme tärkeää hyötyä:

1. **Nopeus:** Kaikki testit ajetaan yhdellä komennolla sekunneissa.
2. **Regressiosuoja:** Jos muokkaat myöhemmin `main.py`- tai `schemas.py`-tiedostoa, testit kertovat heti, jos jokin aiemmin toiminut ominaisuus rikkoutui.
3. **Dokumentaatio:** Testit näyttävät konkreettisesti, miten rajapintaa on tarkoitus käyttää.

### `TestClient` – palvelin ilman erillistä käynnistystä

FastAPI tarjoaa `TestClient`-luokan, jolla voit lähettää `GET`-, `POST`- ja `DELETE`-pyyntöjä suoraan Python-testifunktiosta. Erillistä `uvicorn`-palvelinta ei tarvitse käynnistää.

    # Tuodaan TestClient, joka jäljittelee selaimen tekemiä HTTP-pyyntöjä
    from fastapi.testclient import TestClient

    # Tuodaan testattava sovellus
    from main import app

    # Luodaan testiasiakas kerran koko testitiedostoa varten
    client = TestClient(app)

### Testin rakenne: järjestä, toimi, varmista

Hyvä testi noudattaa yleensä kolmea vaihetta, jotka tunnetaan nimellä **AAA** (*Arrange, Act, Assert*):

1. **Arrange:** Valmistellaan testidata ja tarvittavat muuttujat.
2. **Act:** Suoritetaan testattava toiminto, esimerkiksi HTTP-pyyntö.
3. **Assert:** Varmistetaan, että lopputulos on odotetunlainen.

Alla on esimerkki terveystarkistuksen testistä:

    # Testaa, että /api/health palauttaa 200 OK ja oikean tilan
    def test_health_endpoint():
        # Act: lähetetään GET-pyyntö terveystarkistukseen
        response = client.get("/api/health")

        # Assert: tarkistetaan tilakoodi ja vastauksen sisältö
        assert response.status_code == 200
        assert response.json()["status"] == "ok"

### Projektin testisarja

Backendin testisarja koostuu neljästä tiedostosta ja kattaa tällä hetkellä 52 testiä. `test_api.py` sisältää 21 rajapintatestiä, `test_storage.py` 17 tallennus- ja validointitestiä, `test_migrate_progress.py` 6 migraatiokomennon testiä ja `test_postgres.py` 8 PostgreSQL-integraatiotestiä.

Testit on jaettu aihealueisiin:

1. Terveystarkistus, kurssilista ja CORS-asetus.
2. Yksittäisen kurssin ja oppitunnin haku kielivalinnalla.
3. Sisältötiedostojen Pydantic-validointi.
4. Virhetilanteet: olematon kurssi, olematon oppitunti, tuntematon kieli sekä olemattomalle kurssille tai oppitunnille merkitty edistyminen.
5. Edistymisen alkutila, tallennus, idempotenssi ja poisto.
6. Prosenttilaskennan rajatapaukset.
7. SQLite- ja JSON-tallennus, automaattinen JSON-tuonti ja varatie.
8. JSON-datan validointi, UTF-8 BOM ja migraatiokomennon virhekoodit.

Esimerkki kielivalinnan testistä:

    # Testaa yksittäisen oppitunnin hakua suomeksi ja englanniksi
    def test_get_lesson_with_language_query():
        # Haetaan oppitunti suomeksi
        response_fi = client.get("/api/courses/fast-english-b1-c2/lessons/01-01?lang=fi")
        assert response_fi.status_code == 200
        assert response_fi.json()["language"] == "fi"

        # Haetaan sama oppitunti englanniksi
        response_en = client.get("/api/courses/fast-english-b1-c2/lessons/01-01?lang=en")
        assert response_en.status_code == 200
        assert response_en.json()["language"] == "en"

Tässä testataan samalla kaksi asiaa: että reitti löytää oikean tiedoston ja että kieliparametri todella vaikuttaa vastaukseen. Pelkkä `200 OK` ei riittäisi, koska väärän kielinen vastaus olisi silti 200.

### Testien ajaminen

Testit ajetaan projektin juuresta komennolla:

    python -m pytest backend/tests -q

`-q` tarkoittaa *quiet*-tilaa, joka näyttää vain yhteenvedon. Jos haluat nähdä jokaisen testin nimen, jätä `-q` pois.

### Testien eristäminen (`tmp_path`)

Testit eivät saa muuttaa oikeaa `data/progress.json`-tiedostoa, koska muuten testiajo sotkisi kehitysympäristön tilan. Tämä ratkaistiin pytestin `tmp_path`-fixturella ja `monkeypatch`-työkalulla: jokainen edistymistä käsittelevä testi saa oman väliaikaisen tiedostonsa.

    # Fixture, joka antaa testille oman väliaikaisen progress.json-tiedoston
    @pytest.fixture
    def isolated_progress(tmp_path, monkeypatch):
        # Luodaan väliaikainen polku testin omaan hakemistoon
        progress_file = tmp_path / "progress.json"

        # Korvataan main-moduulin globaalit polut vain tämän testin ajaksi
        monkeypatch.setattr(main, "DATA_DIR", tmp_path)
        monkeypatch.setattr(main, "PROGRESS_FILE", progress_file)

        return progress_file

Näin testit ovat toisistaan riippumattomia ja ne voidaan ajaa missä tahansa järjestyksessä. Sama periaate toimii myös CI-putkessa, jossa testit ajetaan puhtaassa ympäristössä.

### Testisarjan nykytila ja seuraavat laajennukset

Tässä vaiheessa toteutetut testit kattavat:

1. `GET /api/progress/{course_id}` palauttaa oikean alkutilan.
2. Prosenttilaskenta toimii tapauksissa 0 %, 50 % ja 100 % sekä 0/0.
3. Olemattoman kurssin, oppitunnin ja kieliversion 404-vastaukset.
4. Olemattomalle kurssille tai oppitunnille merkitty edistyminen palauttaa 404:n eikä tallenna mitään.
5. Olemattoman oppitunnin poisto palauttaa 404:n.
6. Sama `POST` kahdesti ei lisää oppituntia listaan kahteen kertaan.
7. `DELETE` palauttaa prosentin nollaan.

Seuraavaksi testejä kannattaa laajentaa frontendin suuntaan: selaimen ja backendin välinen CORS, oikean HTTP-pyynnön otsakkeet sekä käyttöliittymän toiminnalliset polut. Ne toteutetaan myöhemmin Playwrightilla ja manuaalisilla testitapauksilla.

---

## 9. CORS – Miten selain saa luvan puhua backendille?

Selaimissa on tietoturvasääntö nimeltä **Same-Origin Policy**. Se estää oletuksena sitä, että yhdestä osoitteesta ladattu sivu tekisi pyyntöjä toiseen osoitteeseen. Meidän tapauksessamme frontend pyörii osoitteessa `http://localhost:3000` ja backend osoitteessa `http://localhost:8000`. Koska portti on eri, selain pitää niitä eri alkuperinä (*origin*).

**CORS** (*Cross-Origin Resource Sharing*) on mekanismi, jolla backend voi antaa selaimelle luvan tehdä pyyntöjä toisesta alkuperästä. FastAPI:ssa tämä tehdään `CORSMiddleware`-väliohjelmistolla.

    # Tuodaan CORS-väliohjelmisto
    from fastapi.middleware.cors import CORSMiddleware

    # Sallitaan pyynnöt paikallisesta frontendista ja backendista
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000", "http://localhost:8000"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

Tässä `allow_origins` on lista sallituista alkuperistä. `allow_methods=["*"]` sallii kaikki HTTP-metodit ja `allow_headers=["*"]` kaikki otsakkeet. Tuotannossa lista kannattaa rajata tarkasti oikeisiin domaineihin, jotta turvallisuus ei vaarannu.

Ennen varsinaista pyyntöä selain voi lähettää **preflight**-pyynnön (`OPTIONS`), jolla se kysyy palvelimelta, onko pyyntö sallittu. `CORSMiddleware` vastaa tähän automaattisesti.

---

## 10. Koko pyynnön kulku käytännössä

Alla oleva sekvenssikaavio näyttää, mitä tapahtuu, kun käyttäjä avaa oppitunnin ja merkitsee sen suoritetuksi.

```mermaid
sequenceDiagram
    participant FE as "Selain (Next.js)"
    participant API as "FastAPI Backend"
    participant FS as "JSON-tiedostot"

    FE->>API: "GET /api/courses/fast-english-b1-c2/lessons/01-01?lang=fi"
    API->>FS: "Lue course.json ja oppitunnin JSON"
    FS-->>API: "Raakadata"
    API-->>FE: "200 OK + validoitu LessonDetail"

    FE->>API: "POST /api/progress/fast-english-b1-c2/01-01"
    API->>FS: "Lue progress.json"
    API->>FS: "Kirjoita päivitetty progress.json"
    API-->>FE: "200 OK + päivitetty edistyminen"
```

Kaaviosta näkee hyvin, että jokainen pyyntö on itsenäinen. Palvelin ei muista edellistä pyyntöä, vaan lukee tarvittavat tiedot aina uudelleen tiedostosta.

---

## 11. Yhteenveto

Tässä luennossa opimme seuraavat asiat:

1. REST-rajapinnassa osoite kertoo resurssin ja HTTP-metodi kertoo toiminnon.
2. Polkuparametrit yksilöivät resurssin, kun taas kyselyparametrit valitsevat esimerkiksi kielen.
3. JSON-tiedostot luetaan `Path`-työkalulla ja UTF-8-merkistöllä, ja Pydantic tarkistaa niiden rakenteen.
4. Edistyminen tallennetaan tiedostoon kolmivaiheisella mallilla: lue, muuta, kirjoita.
5. Prosentti lasketaan aina suoritettujen oppituntien listasta, jotta tieto pysyy yhtenäisenä.
6. Virhetilanteet hoidetaan selkeillä HTTP-tilakoodeilla ja `HTTPException`-luokalla.
7. `pytest` ja `TestClient` mahdollistavat nopeat ja toistettavat automaattitestit.
8. CORS antaa selaimelle luvan keskustella eri portissa pyörivän backendin kanssa.

---

## 12. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Mikä ero on osoitteen `GET /api/courses/fast-english-b1-c2/lessons/01-01?lang=fi` osilla `01-01` ja `?lang=fi`?

**Mallivastaus:** `01-01` on polkuparametri, joka yksilöi haettavan oppitunnin. Ilman sitä palvelin ei tietäisi, mitä oppituntia pyyntö koskee. `?lang=fi` on kyselyparametri, joka kertoo, missä muodossa tai millä kielellä oppitunti halutaan. Kieli ei siis yksilöi resurssia vaan valitsee sen esitysmuodon. Siksi oppitunti voi olla olemassa sekä suomeksi että englanniksi samalla `lesson_id`-tunnisteella.

### Kysymys 2: Miksi suorituksen merkitsemiseen käytetään `POST`-metodia ja merkinnän poistamiseen `DELETE`-metodia?

**Mallivastaus:** `POST` sopii toimintoon, joka luo uuden merkinnän tai käynnistää muutoksen palvelimella. Meidän tapauksessamme se lisää oppitunnin suoritettujen listaan. `DELETE` puolestaan poistaa olemassa olevan merkinnän. Metodien valinta tekee rajapinnasta ymmärrettävän: pelkästä osoitteesta näkee jo, ollaanko lisäämässä vai poistamassa. Samalla HTTP-välimuistit ja työkalut osaavat käsitellä pyyntöjä oikein.

### Kysymys 3: Mitä tapahtuu, jos käyttäjä pyytää oppituntia, jota ei ole olemassa?

**Mallivastaus:** Palvelin etsii oppituntia kurssin `course.json`-tiedoston moduuleista. Jos `lesson_id` ei löydy, koodi nostaa `HTTPException`-virheen tilakoodilla `404 Not Found` ja selkeällä viestillä. Käyttöliittymä voi näyttää käyttäjälle esimerkiksi tekstin "Oppituntia ei löytynyt" ja tarjota paluupainiketta kurssin etusivulle. 404 on oikea valinta siksi, että pyydettyä resurssia ei yksinkertaisesti ole olemassa.

### Kysymys 4: Miksi `progress.json` tallennetaan levylle eikä pidetä vain Python-muuttujassa?

**Mallivastaus:** Python-muuttujat elävät vain niin kauan kuin palvelinprosessi on käynnissä. Jos palvelin sammutetaan, käynnistetään uudelleen tai kaatuu, muistissa oleva tieto katoaa. Levylle tallennettu tiedosto säilyttää tiedon näiden tilanteiden yli. Lisäksi tiedosto on helppo varmuuskopioida ja tarkistaa käsin kehityksen aikana. Tuotantoversiossa tiedosto korvataan tietokannalla, mutta periaate on sama: tieto täytyy tallentaa pysyvään paikkaan.

### Kysymys 5: Miksi sama `POST`-pyyntö voidaan lähettää kahdesti ilman, että oppitunti näkyy listassa kahteen kertaan?

**Mallivastaus:** Koska `mark_lesson_completed`-funktiossa on tarkistus `if lesson_id not in course_entry["completed_lessons"]`. Vasta sen jälkeen oppitunti lisätään listaan. Tämä tekee toiminnosta idempotentin: ensimmäinen pyyntö lisää merkinnän ja toinen pyyntö ei tee mitään muutosta. Idempotenssi on tärkeää esimerkiksi silloin, kun verkkoyhteys katkeaa ja käyttäjä painaa painiketta uudelleen.

### Kysymys 6: Miten suoritusprosentti lasketaan, ja miksi sitä ei tallenneta tiedostoon?

**Mallivastaus:** Prosentti lasketaan jakamalla suoritettujen oppituntien määrä kaikkien oppituntien määrällä ja kertomalla tulos sadalla. Tulos pyöristetään yhden desimaalin tarkkuudelle. Ennen jakoa tarkistetaan, ettei oppituntien kokonaismäärä ole nolla, jotta vältetään nollalla jakaminen. Prosenttia ei tallenneta, koska se on johdettu arvo: se voidaan aina laskea uudelleen listasta. Jos tallentaisimme sekä listan että prosentin, ne voisivat mennä epätahtiin, ja sovelluksessa olisi kaksi ristiriitaista totuutta.

### Kysymys 7: Mitä eroa on tilakoodeilla `404` ja `422`?

**Mallivastaus:** `404 Not Found` tarkoittaa, että pyydettyä resurssia ei ole olemassa, esimerkiksi kurssia tai oppituntia ei löydy. `422 Unprocessable Entity` tarkoittaa, että pyyntö on muodollisesti ymmärrettävä mutta sen sisältämä data ei vastaa odotettua rakennetta tai tyyppiä. Esimerkiksi jos oppitunnin kestoksi annetaan teksti `"kolmekymmentä"` numeron `30` sijaan, Pydantic hylkää datan ja FastAPI palauttaa 422:n.

### Kysymys 8: Mitä `TestClient` tekee, ja miksi se on hyödyllinen?

**Mallivastaus:** `TestClient` on FastAPI:n tarjoama työkalu, joka lähettää HTTP-pyyntöjä suoraan sovellukselle ilman erillistä `uvicorn`-palvelinta. Se mahdollistaa nopeat automaattitestit, joissa voidaan tarkistaa tilakoodi ja vastauksen JSON-sisältö. Koska palvelinta ei tarvitse käynnistää käsin, testit voidaan ajaa helposti myös CI-putkessa. `TestClient` ei kuitenkaan korvaa täysin oikeaa selainta: se ei testaa esimerkiksi CORS-käyttäytymistä samalla tavalla kuin oikea selain.

### Kysymys 9: Miksi CORS-asetukset tarvitaan, jos sekä frontend että backend pyörivät omalla koneella?

**Mallivastaus:** Selain ei katso vain koneen osoitetta vaan koko alkuperää, johon kuuluvat protokolla, verkkotunnus ja portti. `http://localhost:3000` ja `http://localhost:8000` ovat eri alkuperä, koska portti on eri. Same-Origin Policy estäisi siksi frontendin pyynnöt backendiin ilman CORS-lupaa. `CORSMiddleware` kertoo selaimelle, että kyseiset alkuperät ovat sallittuja. Ilman tätä selain estäisi pyynnön, vaikka backend muuten toimisi oikein.

### Kysymys 10: Mitä rajoituksia tiedostopohjaisella edistymisen tallennuksella on?

**Mallivastaus:** Tiedostopohjainen tallennus ei tue kunnolla samanaikaisia kirjoituksia, joten kahden käyttäjän yhtäaikaiset muutokset voivat ylikirjoittaa toisensa. Siinä ei ole transaktioita, joten keskeytynyt kirjoitus voi jättää tiedoston vialliseen tilaan. Lisäksi kaikki käyttäjät jakavat saman tiedoston, eikä käyttäjäkohtaista erottelua ole. Nämä eivät ole MVP:ssä kriittisiä, koska sovellusta käytetään paikallisesti yhdellä käyttäjällä, mutta ne on tiedostettava ennen monen käyttäjän versiota. Ratkaisu on siirtyminen tietokantaan, esimerkiksi SQLiteen tai PostgreSQL:ään.

### Kysymys 11: Miksi oppitunnin hakeminen väärällä kielellä palauttaa 404:n eikä oletuskieltä?

**Mallivastaus:** Koska käyttäjä pyysi nimenomaan tiettyä kieliversiota. Jos palvelin palauttaisi hiljaisesti toisen kielen, käyttöliittymä näyttäisi vääränkielistä sisältöä ilman, että käyttäjä ymmärtäisi miksi. 404 kertoo selkeästi, että pyydettyä kieliversiota ei ole olemassa. Käyttöliittymä voi tämän perusteella näyttää viestin ja tarjota käytettävissä olevat kielet. Tämä on rehellisempi ja helpommin debugattava ratkaisu.

### Kysymys 12: Mitä testejä seuraavaksi kannattaa lisätä?

**Mallivastaus:** Seuraavaksi kannattaa testata `GET /api/progress/{course_id}` -reitti, prosenttilaskennan rajatapaukset (0 %, 50 % ja 100 %), olemattoman kurssin 404-vastaus, väärän kieliparametrin käsittely sekä se, että sama `POST` kahdesti ei lisää oppituntia kahteen kertaan. Lisäksi testit kannattaa eristää niin, etteivät ne muuta oikeaa `data/progress.json`-tiedostoa. Nämä testit kasvattavat regressiosuojaa ja tekevät seuraavasta refaktoroinnista turvallisempaa.

---

## 13. Seuraava askel

Backendin lukemisen ja kirjoittamisen perusta on nyt kasassa. Seuraavaksi siirrymme kohti käyttöliittymää: miten Next.js hakee kurssin ja oppitunnin tiedot backendistä, miten React renderöi lohkot ja miten käyttäjä voi merkitä oppitunnin suoritetuksi. Sitä ennen on hyvä pitää pieni tarkastuspiste ja varmistaa, että tämän luennon käsitteet ovat hallussa.
