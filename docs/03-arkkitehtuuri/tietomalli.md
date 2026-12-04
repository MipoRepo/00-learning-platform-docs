# Tietomalli ja sisältöskeema (*Data Model & Schema*)

Koska alustan tulee esittää tekstiä, taulukoita, koodia, kuvia ja videoita tarkasti oikeissa kohdissa sekä web- että mobiilisovelluksessa, kurssisisällöt tallennetaan **lohkopohjaisena JSON-rakenteena (*Block-Based Content Model*)**.

Tämä rakenne toimii samalla sopimuksena (*Schema*), jonka perusteella tekoälyagentit (kuten Claude Code) generoivat uusia kurssipaketteja ja niiden kieliversioita suoraan alustan käyttöön. Skeeman kanoninen toteutus on sovellusrepositorion tiedostossa `backend/schemas.py`.

Käytännön ohje uuden oppitunnin tekemiseen on tiedostossa [Sisällön luonti](sisallon-luonti.md).

---

## 1. Monikielisen kurssipaketin kansiorakenne (`00-learning-platform-app`)

```text
content-modules/
└── fast-english-b1-c2/                 <-- Kurssin tunniste (slug)
    ├── course.json                     <-- Kurssin metatiedot, kielet ja moduulien järjestys
    ├── assets/                         <-- Valinnainen: jaetut kuvat ja mediatiedostot
    │   └── svompt-diagram.png
    ├── fi/                             <-- Opetuskieli: Suomi
    │   └── 01-perusrakenteet/          <-- Moduulikansio
    │       └── 01-01-sanajarjestys.json
    └── en/                             <-- Opetuskieli: Englanti
        └── 01-basic-structures/
            └── 01-01-word-order.json
```

Kielikansiot (`fi/`, `en/`) sijaitsevat suoraan kurssikansion juuressa. Moduulikansioiden nimet voivat olla kielikohtaisia, koska `course.json` osoittaa jokaiseen tiedostoon erikseen `files`-kartalla. Polut ovat suhteellisia kurssikansioon nähden.

`assets/`-kansio on varattu yhteisille kuville ja videoille. Sitä ei vielä käytetä, koska kuvien ja videoiden lohkotyypit ovat myöhemmässä vaiheessa.

---

## 2. Kurssin metatiedot (`course.json`)

`course.json` on kurssin manifesti. Se kertoo kurssin tunnisteen, tuetut kielet, otsikot, kuvaukset, kokonaiskeston ja moduulien sekä oppituntien järjestyksen.

```json
{
  "course_id": "fast-english-b1-c2",
  "available_languages": ["fi", "en"],
  "default_language": "fi",
  "titles": {
    "fi": "Fast English (B1 → C2) – Tehokurssi",
    "en": "Fast English (B1 → C2) – Intensive Course"
  },
  "descriptions": {
    "fi": "Kattava ja tiivis englannin kielen teho-ohjelma keskitasolta (B1) natiivimaiselle C2-tasolle.",
    "en": "A comprehensive, high-impact English program designed to take you from intermediate (B1) to near-native (C2) fluency."
  },
  "estimated_hours": 36,
  "modules": [
    {
      "module_id": "01-perusrakenteet",
      "order": 1,
      "titles": {
        "fi": "1. Lauseen perusrakenteet ja sanajärjestys",
        "en": "1. Core Sentence Structures & Word Order"
      },
      "lessons": [
        {
          "lesson_id": "01-01",
          "order": 1,
          "titles": {
            "fi": "1.1 Sanajärjestys (SVOMPT)",
            "en": "1.1 Word Order (SVOMPT)"
          },
          "files": {
            "fi": "fi/01-perusrakenteet/01-01-sanajarjestys.json",
            "en": "en/01-basic-structures/01-01-word-order.json"
          },
          "estimated_minutes": 30
        }
      ]
    }
  ]
}
```

### 2.1 Kurssin kentät

| Kenttä | Tyyppi | Pakollinen | Kuvaus |
| :--- | :--- | :--- | :--- |
| `course_id` | merkkijono | Kyllä | Kurssin yksilöllinen tunniste, joka toimii myös kansiopolkuna |
| `available_languages` | lista merkkijonoja | Kyllä | Kurssin tuetut kielet, esimerkiksi `["fi", "en"]` |
| `default_language` | merkkijono | Kyllä | Oletuskieli, jonka pitää löytyä `available_languages`-listasta |
| `titles` | sanakirja | Kyllä | Kurssin otsikko jokaisella tuetulla kielellä |
| `descriptions` | sanakirja | Kyllä | Kurssin kuvaus jokaisella tuetulla kielellä |
| `estimated_hours` | kokonaisluku | Kyllä | Kurssin arvioitu kokonaiskesto tunteina |
| `modules` | lista | Kyllä | Kurssin moduulit järjestyksessä |

### 2.2 Moduulin kentät

| Kenttä | Tyyppi | Pakollinen | Kuvaus |
| :--- | :--- | :--- | :--- |
| `module_id` | merkkijono | Kyllä | Moduulin yksilöllinen tunniste kurssin sisällä |
| `order` | kokonaisluku | Kyllä | Moduulin järjestysnumero |
| `titles` | sanakirja | Kyllä | Moduulin otsikko jokaisella tuetulla kielellä |
| `lessons` | lista | Kyllä | Moduulin oppitunnit järjestyksessä |

### 2.3 Oppituntiviitteen kentät

| Kenttä | Tyyppi | Pakollinen | Kuvaus |
| :--- | :--- | :--- | :--- |
| `lesson_id` | merkkijono | Kyllä | Oppitunnin tunniste, esimerkiksi `01-01` |
| `order` | kokonaisluku | Kyllä | Oppitunnin järjestysnumero moduulin sisällä |
| `titles` | sanakirja | Kyllä | Oppitunnin otsikko jokaisella tuetulla kielellä |
| `files` | sanakirja | Kyllä | Kielikoodi → oppituntitiedoston polku kurssikansioon nähden |
| `estimated_minutes` | kokonaisluku | Kyllä | Oppitunnin arvioitu kesto minuutteina |

`files`-kartan avaimet ovat kielikoodeja. Jokaisen avaimen pitää löytyä `available_languages`-listasta, ja jokaisen polun pitää osoittaa olemassa olevaan tiedostoon. Tämän tarkistaa pytest-testi `test_all_content_json_files_validate`.

---

## 3. Oppitunnin lohkopohjainen tietomalli

Jokainen oppitunti on oma kielikohtainen JSON-tiedostonsa. Se koostuu järjestetystä taulukosta (`blocks`), jossa jokaisella lohkolla on yksilöllinen `id` ja tyyppi (`type`). Lohkojen avulla sisältö renderöidään täsmälleen oikeassa järjestyksessä, ja kieliversiot pysyvät synkronissa samojen lohko-ID:iden ansiosta.

```json
{
  "lesson_id": "01-01",
  "language": "fi",
  "title": "1.1 Sanajärjestys (SVOMPT)",
  "estimated_minutes": 30,
  "blocks": [
    {
      "id": "b1",
      "type": "heading",
      "text": "Englannin perussanajärjestys",
      "level": 2
    },
    {
      "id": "b2",
      "type": "paragraph",
      "text": "Englannissa peruslauseen sanajärjestys on yleensä subjekti + verbi + objekti."
    },
    {
      "id": "b3",
      "type": "table",
      "headers": ["Kirjain", "Osa", "Kysymys", "Esimerkki"],
      "rows": [
        ["S", "Subject", "Who / what?", "She"],
        ["V", "Verb", "Does what?", "studied"],
        ["O", "Object", "What / whom?", "English grammar"]
      ]
    },
    {
      "id": "b4",
      "type": "callout",
      "text": "Älä koskaan laita ajanmäärettä verbin ja objektin väliin.",
      "variant": "tip",
      "title": "Muistisääntö"
    }
  ]
}
```

### 3.1 Oppitunnin kentät

| Kenttä | Tyyppi | Pakollinen | Kuvaus |
| :--- | :--- | :--- | :--- |
| `lesson_id` | merkkijono | Kyllä | Oppitunnin tunniste, jonka pitää vastata manifestin viitettä |
| `language` | merkkijono | Kyllä | Tiedoston kielikoodi, jonka pitää vastata `files`-kartan avainta |
| `title` | merkkijono | Kyllä | Oppitunnin otsikko tällä kielellä |
| `estimated_minutes` | kokonaisluku | Kyllä | Oppitunnin arvioitu kesto minuutteina |
| `blocks` | lista | Kyllä | Oppitunnin sisältölohkot oikeassa järjestyksessä |

### 3.2 Lohkojen yhteiset kentät

| Kenttä | Tyyppi | Pakollinen | Kuvaus |
| :--- | :--- | :--- | :--- |
| `id` | merkkijono | Kyllä | Lohkon yksilöllinen tunniste oppitunnin sisällä, esimerkiksi `b1` |
| `type` | merkkijono | Kyllä | Lohkon tyyppi, joka määrää muut kentät |
| `text` | merkkijono | Ei | Tekstisisältö otsikolle, kappaleelle ja vinkkilaatikolle |
| `level` | kokonaisluku | Ei | Otsikkotaso, esimerkiksi `2` tarkoittaa H2-otsikkoa |
| `headers` | lista merkkijonoja | Ei | Taulukon sarakeotsikot |
| `rows` | lista listoja | Ei | Taulukon rivit, joissa jokainen rivi on lista soluja |
| `variant` | merkkijono | Ei | Vinkkilaatikon tyyli, esimerkiksi `tip` |
| `title` | merkkijono | Ei | Vinkkilaatikon oma otsikko |

### 3.3 Tuetut lohkotyypit

| Tyyppi | Käytettävät kentät | Kuvaus |
| :--- | :--- | :--- |
| `heading` | `text`, `level` | Väliotsikko |
| `paragraph` | `text` | Leipäteksti |
| `table` | `headers`, `rows` | Taulukko, jossa on vähintään otsikot ja yksi rivi |
| `callout` | `text`, `variant`, `title` | Korostettu vinkki tai varoitus |

`image` ja `video` on suunniteltu tietomalliin, mutta niitä **ei vielä tueta** nykyisessä Pydantic-skeemassa eikä frontendissä. Ennen niiden käyttöä `ContentBlock`-malliin pitää lisätä kentät (`src`, `alt`, `caption`, `provider`, `video_id`) ja frontendiin oma renderöijä. Siihen asti sisältöön ei saa kirjoittaa kuva- tai videolohkoja.

### 3.4 Validoinnin säännöt

Pydantic validoi tunnetut kentät ja niiden tyypit. Tuntemattomat kentät jätetään huomiotta, joten ne eivät yksinään kaada validointia, mutta ne eivät myöskään päädy renderöitäviksi.

Pytest-testi tarkistaa lisäksi seuraavat asiat.

| Sääntö | Tarkistaja |
| :--- | :--- |
| Jokainen `course.json` on olemassa | `test_all_content_json_files_validate` |
| Jokainen `files`-polku osoittaa olemassa olevaan tiedostoon | `test_all_content_json_files_validate` |
| Oppitunnin `lesson_id` vastaa manifestin `lesson_id`-arvoa | `test_all_content_json_files_validate` |
| Oppitunnin `language` vastaa `files`-kartan kielikoodia | `test_all_content_json_files_validate` |
| Kenttien tyypit ja pakollisuus | Pydantic `CourseManifest`, `LessonDetail`, `ContentBlock` |

Seuraavat asiat ovat konventioita, joita skeema ei valvo. Ne kannattaa silti pitää kunnossa.

| Konventio | Miksi |
| :--- | :--- |
| Lohkojen `id`-tunnisteet ovat samat kieliversioissa | Käännösten vertailu ja myöhempi kuvien lisääminen pysyvät hallinnassa |
| Jokaisessa oppitunnissa on vähintään yksi lohko | Tyhjä oppitunti näyttää käyttäjälle rikkinäiseltä |
| Otsikkotaso alkaa tasosta 2 | Sivun H1 tulee oppitunnin otsikosta |
| Taulukossa on otsikot ja vähintään yksi rivi | Taulukko renderöityy mielekkäästi |
| Tiedostonimi alkaa `lesson_id`-tunnisteella | Tiedostot pysyvät järjestyksessä ja löydettävinä |

---

## 4. Käyttäjän edistymisen tallennusmalli (F9)

F9:ssä edistyminen siirrettiin JSON-tiedostosta tietokantaan. Paikallinen oletus on SQLite (`data/progress.db`) ja pilvijulkaisussa käytetään PostgreSQL:ää. JSON-tiedosto säilyy varatienä ja varmuuskopiona.

### 4.1 Tietokantaskeema

Tietokannassa on neljä taulua. Prosenttiosuutta ei tallenneta, koska se voidaan laskea suoritettujen oppituntien ja kurssin kokonaismäärän perusteella.

    preferences
        id INTEGER PRIMARY KEY
        ui_language TEXT NOT NULL
        theme TEXT NOT NULL

    courses
        course_id TEXT PRIMARY KEY
        preferred_course_language TEXT NOT NULL
        last_accessed_lesson TEXT NULL

    completed_lessons
        course_id TEXT NOT NULL
        lesson_id TEXT NOT NULL
        completed_at TEXT NOT NULL
        PRIMARY KEY (course_id, lesson_id)
        FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE

    storage_meta
        key TEXT PRIMARY KEY
        value TEXT NOT NULL

`preferences`-taulussa on täsmälleen yksi rivi (`id = 1`). `completed_lessons`-taulun yhdistetty pääavain estää saman oppitunnin merkitsemisen kahdesti. `completed_at` tallentaa UTC-ajan ISO 8601 -muodossa. `storage_meta` säilyttää järjestelmän omat merkinnät, kuten `json_import_completed`.

Skeema luodaan SQLAlchemy Core -rajapinnalla. SQLite ja PostgreSQL käyttävät samoja tauluja ja kyselyitä, joten tallennustavan vaihtaminen ei vaadi muutoksia reitteihin. PostgreSQL-yhteys käyttää `psycopg`-ajuria, ja CI ajaa integraatiotestit `postgres:16`-palvelucontainerilla.

Tunnettu rajoite: `last_accessed_lesson` päivittyy toistaiseksi vain, kun oppitunti merkitään suoritetuksi. Se ei nollaudu suorituksen poistossa eikä päivity pelkästään oppituntia katsottaessa. Nämä kohdat on kirjattu tehtävälistaan.

### 4.2 JSON-varatie ja migraatio

JSON-varatien rakenne säilyy yhteensopivana vanhan tiedoston kanssa:

```json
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
```

Ensimmäisellä tietokantakäytöllä vanha `data/progress.json` validoidaan Pydantic-mallilla ja tuodaan automaattisesti, jos tietokanta on tyhjä. `storage_meta`-tauluun kirjataan merkintä `json_import_completed`, joten tuonti tapahtuu vain kerran.

Migraatio voidaan ajaa myös käsin ennen julkaisua:

```powershell
.\venv\Scripts\python.exe backend\migrate_progress.py --dry-run
.\venv\Scripts\python.exe backend\migrate_progress.py
```

Ensimmäinen komento validoi tiedoston ilman kirjoittamista. Jälkimmäinen siirtää datan tietokantaan ja tulostaa yhteenvedon. Jos validointi epäonnistuu, komento palauttaa virhekoodin `1` eikä kirjoita tietokantaan mitään.

Tallennustapa valitaan ympäristömuuttujalla `LEARNING_PLATFORM_STORAGE`. Arvo `json` palauttaa vanhan tiedostotallennuksen ilman koodimuutosta. Tämä on tarkoitettu väliaikaiseksi varatieksi, ei rinnakkaiseksi tallennukseksi.
