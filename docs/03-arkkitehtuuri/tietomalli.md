# Tietomalli ja sisältöskeema (*Data Model & Schema*)

Koska alustan tulee esittää tekstiä, taulukoita, koodia, kuvia ja videoita tarkasti oikeissa kohdissa sekä web- että mobiilisovelluksessa, kurssisisällöt tallennetaan **lohkopohjaisena JSON-rakenteena (*Block-Based Content Model*)**.

Tämä rakenne toimii samalla sopimuksena (*Schema*), jonka perusteella tekoälyagentit (kuten Claude Code) generoivat uusia kurssipaketteja ja niiden kieliversioita suoraan alustan käyttöön.

---

## 1. Monikielisen kurssipaketin kansiorakenne (`00-learning-platform-app`)

```text
content-modules/
└── fast-english-b1-c2/                 <-- Kurssin tunniste (slug)
    ├── course.json                     <-- Kurssin metatiedot, kielet ja moduulien järjestys
    ├── assets/                         <-- Jaetut kuvat ja mediatiedostot (kaikille kielille)
    │   ├── svompt-diagram.png
    │   └── pronunciation-mouth.png
    └── lessons/                        <-- Kielikohtaiset oppituntikansiot
        ├── fi/                         <-- Opetuskieli: Suomi
        │   ├── 01-01-sanajarjestys.json
        │   └── 01-02-aikamuodot.json
        └── en/                         <-- Opetuskieli: Englanti
            ├── 01-01-sanajarjestys.json
            └── 01-02-aikamuodot.json
```

---

## 2. Kurssin metatiedot (`course.json`)

```json
{
  "course_id": "fast-english-b1-c2",
  "default_language": "fi",
  "available_languages": ["fi", "en"],
  "translations": {
    "fi": {
      "title": "Fast English from B1 to C2",
      "description": "ICT-, DevOps- ja B2B SaaS -ammattilaisen englannin opiskelupolku."
    },
    "en": {
      "title": "Fast English from B1 to C2",
      "description": "English learning path for ICT, DevOps, and B2B SaaS professionals."
    }
  },
  "version": "1.0.0",
  "modules": [
    {
      "module_id": "mod-01",
      "order": 1,
      "title": {
        "fi": "Vaihe 1: Kivijalka ja perusteet",
        "en": "Phase 1: Foundation and Basics"
      },
      "lessons": [
        {
          "lesson_id": "01-01",
          "title": {
            "fi": "1.1 Sanajärjestys (SVOMPT)",
            "en": "1.1 Word Order (SVOMPT)"
          },
          "file_name": "01-01-sanajarjestys.json",
          "estimated_minutes": 45
        }
      ]
    }
  ]
}
```

---

## 3. Oppitunnin lohkopohjainen tietomalli (`lessons/fi/01-01-sanajarjestys.json`)

Jokainen oppitunti koostuu järjestetystä taulukosta (`blocks`), jossa jokaisella lohkolla on selkeä tyyppi (`type`). Näin kuvat ja videot kohdentuvat täsmälleen oikeaan kohtaan sisältöä, ja kieliversiot pysyvät synkronissa samojen lohko-ID:iden ansiosta:

```json
{
  "lesson_id": "01-01",
  "module_id": "mod-01",
  "language": "fi",
  "title": "1.1 Sanajärjestys (SVOMPT)",
  "blocks": [
    {
      "id": "b1",
      "type": "heading",
      "level": 2,
      "content": "Perussääntö: Tekijä + Tekeminen + Kohde"
    },
    {
      "id": "b2",
      "type": "paragraph",
      "content": "Englannissa sanajärjestys on huomattavasti tiukempi kuin suomessa."
    },
    {
      "id": "b3",
      "type": "image",
      "src": "/assets/fast-english-b1-c2/svompt-diagram.png",
      "alt": "SVOMPT-sanajärjestyskaavio",
      "caption": "Kuva 1: Lauseenjäsenten vakiojärjestys englannissa."
    },
    {
      "id": "b4",
      "type": "table",
      "headers": ["Suomi", "Englanti", "Huomio"],
      "rows": [
        ["Tarkistan sähköpostit aamulla.", "I check my emails in the morning.", "Ajanmääre lopussa."]
      ]
    },
    {
      "id": "b5",
      "type": "video",
      "provider": "youtube",
      "video_id": "esimerkkiID123",
      "title": "Ääntämisharjoitus: Lausepaino"
    },
    {
      "id": "b6",
      "type": "callout",
      "variant": "tip",
      "title": "Muistisääntö",
      "content": "Älä koskaan laita ajanmäärettä verbin ja objektin väliin."
    }
  ]
}
```

---

## 4. Käyttäjän edistymisen tallennusmalli (F9)

F9:ssä edistyminen siirrettiin JSON-tiedostosta tietokantaan. Paikallinen oletus on SQLite (`data/progress.db`) ja pilvijulkaisussa käytetään PostgreSQL:ää. JSON-tiedosto säilyy varatienä ja varmuuskopiona.

### 4.1 Tietokantaskeema

Tietokannassa on kolme taulua. Prosenttiosuutta ei tallenneta, koska se voidaan laskea suoritettujen oppituntien ja kurssin kokonaismäärän perusteella.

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

`preferences`-taulussa on täsmälleen yksi rivi (`id = 1`). `completed_lessons`-taulun yhdistetty pääavain estää saman oppitunnin merkitsemisen kahdesti. `completed_at` tallentaa UTC-ajan ISO 8601 -muodossa.

Skeema luodaan SQLAlchemy Core -rajapinnalla. SQLite ja PostgreSQL käyttävät samoja tauluja ja kyselyitä, joten tallennustavan vaihtaminen ei vaadi muutoksia reitteihin. PostgreSQL-yhteys käyttää `psycopg`-ajuria, ja CI ajaa integraatiotestit `postgres:16`-palvelucontainerilla.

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
