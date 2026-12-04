# 5. Testaus ja julkaisu (*Testing, QA & Deployment*)

Tämä osio määrittelee universaalin oppimisalustan (`00-learning-platform-app`) laadunvarmistusstrategian, testaustyökalujen oppimispolun sekä tavan, jolla koodia hallitaan ja julkaistaan vaiheittain.

---

## 1. Testausstrategia ja työkalujen oppimispolku

Ohjelmistotuotannossa testaus varmistaa, että sovellus täyttää vaatimukset ja että uudet muutokset eivät riko aiemmin toimivia ominaisuuksia (*Regression Testing*). Testausosaaminen kasvaa projektin mukana vaiheittain:

| Vaihe | Testaustaso ja työkalut | Tavoite ja käyttökohde |
| :--- | :--- | :--- |
| **Vaihe 1 (MVP)** | **Manuaalinen testaus + Python `pytest`** | Käyttöliittymän toiminnan läpikäynti selaimessa sekä automaattiset yksikkö- ja skeematestit (`pytest`), joilla varmistetaan että kurssi-JSON-tiedostot ja edistymislaskenta toimivat virheettä. |
| **Vaihe 2 (Jatkokehitys)** | **Postman, Playwright & Robot Framework** | **Postman:** REST API -rajapintojen manuaalinen ja automatisoitu testaus.<br>**Playwright:** Moderni selainautomaatio (E2E-testit, esim. kurssin avaus ja suorituksen kuittaus).<br>**Robot Framework:** Avainsanapohjainen (*Keyword-Driven*) testiautomaatio (erittäin laajasti käytössä suomalaisissa ICT-yrityksissä). |

---

## 2. Datan ja AI-generoidun sisällön laadunvarmistus (*Schema Validation*)

Koska kurssisisällöt tuotetaan tekoälyagenteilla (kuten Claude Code) lohkopohjaisena JSON-rakenteena, järjestelmään rakennetaan automaattinen **skeematarkistus** (*Pydantic + pytest*):
* Tarkistaa ennen kurssin lataamista, että `course.json` ja kaikki oppituntitiedostot sisältävät vaaditut kentät (`lesson_id`, `blocks`, kieliversiot).
* Varmistaa, että kaikkiin kuva- ja videolohkoihin viitatut mediatiedostot löytyvät oikeista poluista eikä rikkinäisiä linkkejä synny.

---

## 3. Versionhallinta ja julkaisupolku (*Git & Deployment Pipeline*)

Projekti noudattaa nykyaikaista DevOps-kehityspolkua heti alusta alkaen:

1. **Vaihe 1 – Paikallinen kehitys & GitHub (Heti alusta alkaen):**
   * Sekä dokumentaatiorepositorio (`00-learning-platform-docs`) että sovellusrepositorio (`00-learning-platform-app`) viedään **GitHubiin** heti projektin alussa.
   * Sovellus ajetaan paikallisesti kehittäjän työasemalla (`localhost`).
2. **Vaihe 2 – Automaattinen CI-testausputki (*Continuous Integration*):**
   * Rakennetaan **GitHub Actions** -automaatioputki (ja opiskellaan rinnalla **GitLab CI/CD** -periaatteet), joka ajaa `pytest`- ja `Playwright`-testit automaattisesti aina, kun koodia viedään repositorioon (`git push`).
3. **Vaihe 3 – Pilvi-SaaS & Mobiilijulkaisu *(Suuntaviiva, tarkennetaan myöhemmin)*:**
   * Kun sovellus ja tekninen osaaminen ovat valmiita, sovellus viedään maksuttomaan tai erittäin edulliseen pilviympäristöön (*Free Tier*, esim. Vercel + Supabase/Render) ja laajennetaan mobiilisovellukseksi.

---

## 4. Laadunvarmistuksen tulokset (F6)

F6-vaiheessa 1.12.2026 toteutettiin frontendin laadunvarmistus. Testit ajettiin Edge-selaimella CDP-ohjauksella tuotantoversiota vasten (`http://localhost:3000`, backend `http://localhost:8100`).

### 4.1 Toiminnalliset testit

| Tarkistus | Tulos |
| :--- | :--- |
| TC-01…TC-07 | 🟢 7/7 |
| Näyttöleveydet 375 / 768 / 1024 / 1440 px | 🟢 Ei vaakavieritystä, oikea navigaatiorakenne |
| Selainkonsoli | 🟢 Ei virheitä eikä varoituksia |

### 4.2 Lighthouse

| Sivu | Suorituskyky | Saavutettavuus | Hyvät käytännöt | SEO |
| :--- | :--- | :--- | :--- | :--- |
| Kurssikirjasto (`/`) | 97 | 100 | 100 | 100 |
| Oppitunti (`?lang=en`) | 98 | 100 | 100 | 100 |

### 4.3 Korjatut havainnot

Lighthouse nosti esiin puuttuvan faviconin ja saavutettavan nimen epäsuhdan (*label-content-name-mismatch*). Korjaukset:

1. `frontend/app/icon.svg` lisättiin faviconiksi.
2. Kielipainikkeiden saavutettava nimi vastaa nyt näkyvää tekstiä (`FI` / `EN`); ryhmän otsikko `Kieli` antaa kontekstin.
3. Kurssikortin ylimääräinen `aria-label` poistettiin, jotta näkyvä teksti muodostaa saavutettavan nimen.
4. Oppitunnin sisältö sai `lang`-attribuutin, joten ruudunlukija ääntää vieraan kielen oikein.

Korjausten jälkeen molemmat sivut saivat saavutettavuudesta ja hyvistä käytännöistä täydet 100 pistettä.

---

## 5. E2E-testauksen tulokset (F7)

F7-vaiheessa 2.12.2026 F6:n manuaaliset testitapaukset automatisoitiin Playwrightilla. Testit ajettiin Chromium-selaimella Playwrightin käynnistämää kehitysversiota vasten (`http://localhost:3000`, backend `http://localhost:8100`).

### 5.1 Testitulokset

| Tarkistus | Tulos |
| :--- | :--- |
| TC-01…TC-07 + E2E-08…E2E-09 | 🟢 9/9 |
| Kaksi peräkkäistä ajoa | 🟢 9/9 molemmilla kerroilla |
| Ajon kesto | Noin 10 sekuntia |
| Backendin `pytest`-testit | 🟢 16/16 |
| `npm run lint` / `typecheck` / `build` | 🟢 Kaikki läpi |

### 5.2 Testidatan eristäminen

Backendin datahakemisto luetaan nyt `LEARNING_PLATFORM_DATA_DIR`-ympäristömuuttujasta. Playwright asettaa sen arvoon `.e2e-data/`, joten testit eivät koske oikeaan `data/progress.json`-tiedostoon. Tiedoston SHA-256 säilyi testiajojen jälkeen arvossa `C727E61B…`.

### 5.3 Havainnot ja korjaukset

1. Moduulivälilehden ja murupolun linkeillä oli sama saavutettava nimi. Testi rajattiin `navigation`-roolin ja nimen `Moduulit` alle, jolloin strict mode -törmäys poistui.
2. Moduulin oikea otsikko on `1. Lauseen perusrakenteet ja sanajärjestys`, ei lyhyt `Perusrakenteet`. Testit käyttävät nyt säännöllistä lauseketta, joka kestää otsikon tarkennukset.
3. Teematesti ei oleta vaaleaa lähtötilaa, koska käyttöjärjestelmä voi pyytää tummaa teemaa. Testi vertaa tilaa ennen ja jälkeen klikkauksen.

### 5.4 CI-putki

Sovellusrepositorioon lisättiin GitHub Actions -putki, joka asentaa Python- ja Node-riippuvuudet, Playwright-selaimen ja ajaa testit jokaisesta `main`-haaran pushista ja pull requestista. HTML-raportti ladataan artefaktina myös epäonnistuneesta ajosta. F8-vaiheessa erillinen `e2e.yml` yhdistettiin koottuun `ci.yml`-työnkulkuun.

---

## 6. CI-putken tulokset (F8)

F8-vaiheessa 2.12.2026 kaikki tarkistukset koottiin yhteen työnkulkuun `.github/workflows/ci.yml`. Putki jakautuu viiteen jobiin, joista neljä tekee varsinaisen työn ja viides kokoaa tuloksen.

### 6.1 Putken rakenne

| Job | Sisältö | Raportti |
| :--- | :--- | :--- |
| `Backend tests` | `pytest` 52 testiä (44 + 8 PostgreSQL), Docker-build ja savutesti | `pytest-report`, `pytest-postgres-report` |
| `Frontend checks` | `lint`, `typecheck`, `build` | – |
| `E2E tests` | Playwright 9 testiä, Chromium | `playwright-report` |
| `API tests (Newman)` | Postman-kokoelma, 14 pyyntöä | `newman-report` |
| `CI success` | Koontijob, `if: always()` | – |

`E2E tests` ja `API tests (Newman)` käynnistyvät vasta, kun backend- ja frontend-jobit ovat valmiit. Jos perustarkistus epäonnistuu, raskaat testit jäävät väliin ja CI-minuutteja säästyy. `CI success` on ainoa tarkistus, joka tarvitsee merkitä pakolliseksi branch protection -säännössä.

### 6.2 Ajojen tulokset

| Commit | Ajo | Tulos |
| :--- | :--- | :--- |
| `71e0869` | `46896317712` | ✅ Backend + frontend |
| `6345346` | `46903579708` | ✅ Backend + frontend + E2E |
| `bcc6627` | `46906377298` | ✅ Kaikki neljä jobia |
| `c875166` | `46906996943` | ✅ Kaikki viisi jobia |
| `5e6086b` | `47044624597` | ✅ Kaikki viisi jobia, 19 pytest-testiä |
| `f59ea28` | `47047025616` | ✅ Kaikki viisi jobia, 27 pytest-testiä, F9.1 |
| `bc1efd4` | `47048781911` | ✅ Kaikki viisi jobia, 42 pytest-testiä, F9.2 |
| `d0074c2` | `47049917845` | ✅ Kaikki viisi jobia, 52 pytest-testiä ja PostgreSQL-vaihe, F9.3 |
| `22d49a5` | `47242860595` | ✅ Kaikki viisi jobia, Docker-build ja savutesti, F9.4 |
| `b292f49` | `47244886601` | ✅ Kaikki viisi jobia, julkaisu- ja rollback-ohje, F9.5 |
| `ef47745` | `46908340667` | ❌ Tahallinen vika: `CI success` esti |

Viimeisessä ajossa `ef47745` backend-testi rikottiin tarkoituksella. Frontend oli vihreä, E2E- ja API-jobit jäivät väliin ja `CI success` epäonnistui. Näin varmistettiin, ettei portti ole pelkkä nimi vaan oikeasti estää rikkinäisen muutoksen. Testihaara poistettiin ajon jälkeen.

### 6.3 API-testit

Postman-kokoelma sisältää 14 pyyntöä ja 52 testiä. Kokoelma kattaa health-tarkistuksen, kurssien ja oppituntien haun, kieliversiot, edistymisen tallennuksen, idempotenssin, poiston ja 404-virhepolut. Jokainen `POST`-testi seuraa `DELETE`-testillä, joten ajo voidaan toistaa ilman siivousta.

| Ajo | Tulos |
| :--- | :--- |
| Paikallinen ajo 1 | ✅ 14/14 |
| Paikallinen ajo 2 | ✅ 14/14 |
| CI-ajo | ✅ 14/14, JUnit-raportti syntyi |

### 6.4 Testidatan eristäminen

Backend lukee datahakemiston `LEARNING_PLATFORM_DATA_DIR`-ympäristömuuttujasta. E2E-testit käyttävät `.e2e-data/`-hakemistoa ja Newman-ajo `.postman-data/`-hakemistoa. Oikean `data/progress.json`-tiedoston SHA-256 säilyi koko F8-vaiheen ajan arvossa `C727E61B…`.

### 6.5 Julkaisuvalmius

CORS-asetus luetaan nyt ympäristömuuttujasta `LEARNING_PLATFORM_CORS_ORIGINS`. Oletusarvo säilyttää paikallisen kehityksen (`http://localhost:3000` ja `http://localhost:8000`), ja pilvijulkaisussa arvoksi annetaan frontendin julkinen osoite. Muutos ei vaadi koodin muokkaamista julkaisun yhteydessä.

Julkaisun tarkistuslista:

1. Frontend julkaistaan ilmaiseen palveluun ja sille asetetaan `NEXT_PUBLIC_API_BASE_URL`.
2. Backend julkaistaan ilmaiseen palveluun ja sille asetetaan `LEARNING_PLATFORM_CORS_ORIGINS` sekä tarvittaessa `LEARNING_PLATFORM_DATA_DIR`.
3. Julkaisun jälkeen ajetaan savutesti `GET /api/health`-reittiä vasten.
4. Jos savutesti epäonnistuu, palataan edelliseen julkaisuun.
5. `main`-haaran branch protection -sääntö otetaan käyttöön ja pakolliseksi tarkistukseksi valitaan `CI success`.

Branch protection -sääntöä ei voitu asettaa komentoriviltä, koska `gh` ei ollut kirjautunut. Se jää manuaaliseksi vaiheeksi GitHubin asetuksissa.

F9.5 kirjoitti julkaisun yksityiskohtaiset vaiheet, ympäristömuuttujat, versiointikäytännön ja rollback-ohjeen tiedostoon [Julkaisuohje ja rollback](julkaisu.md). Klikkauskohtaiset toimenpiteet ovat [Pilvijulkaisun manuaalissa](pilvijulkaisun-manuaali.md).

### 6.6 Tunnetut rajoitukset

Ilmaisten palvelujen backend sammuu käyttämättömyyden jälkeen, joten ensimmäinen pyyntö voi kestää kymmeniä sekunteja. Paikallinen JSON-tallennus ei ole pysyvä useassa instanssissa eikä välttämättä säily uudelleenjulkaisun yli. Pilvijulkaisu on siksi demo, ei tuotantopalvelu. F9.1 lisäsi SQLite- ja PostgreSQL-tallennuksen, F9.2 validoidun JSON-migraation, F9.3 PostgreSQL-integraatiotestit CI:hen ja F9.4 Docker-paketoinnin sekä savutestin. Pilvitietokannan käyttöönotto ja varsinainen julkaisu kuuluvat vaiheisiin F9.5–F9.6.

### 6.7 Tallennuskerroksen, migraation ja PostgreSQL:n testit (F9.1–F9.3)

F9.1 erotti tallennuksen rajapintalogiikasta. `backend/storage.py` sisältää `ProgressRepository`-rajapinnan ja kolme toteutusta: SQLite, PostgreSQL ja JSON. `main.py` avaa tallennuksen vasta ensimmäisellä pyynnöllä, joten testit voivat vaihtaa datahakemiston turvallisesti.

Automaattinen JSON-tuonti varmistaa, ettei käyttäjän aiempi edistyminen katoa tallennustavan vaihdossa. Tuonti tapahtuu vain, jos tietokanta on tyhjä ja `storage_meta`-taulussa ei ole merkintää `json_import_completed`.

F9.2 lisäsi `backend/migrate_progress.py`-komentotyökalun. Se validoi JSON-datan Pydantic-mallilla ennen tietokantayhteyden avaamista, tukee `--dry-run`-tilaa ja on idempotentti. Rikkinäinen JSON palauttaa virhekoodin `1` eikä kirjoita tietokantaan mitään. UTF-8 BOM hyväksytään, koska Windows-työkalut voivat lisätä sen tiedoston alkuun.

JSON-varatie testataan myös API-tasolla: `LEARNING_PLATFORM_STORAGE=json` ohjaa edistymisen `data/progress.json`-tiedostoon, ei luo SQLite-tietokantaa ja raportoi health-vastauksessa tallennustavan `json`.

F9.3 lisäsi `psycopg`-ajurin ja `normalize_database_url`-apufunktion, joka muuntaa pilvipalvelun `postgresql://`-osoitteen muotoon `postgresql+psycopg://`. `backend/tests/test_postgres.py` sisältää kahdeksan integraatiotestiä, jotka ohitetaan ilman `LEARNING_PLATFORM_TEST_DATABASE_URL`-muuttujaa. CI:n backend-job käynnistää `postgres:16`-palvelucontainerin ja ajaa testit oikeaa PostgreSQL:ää vasten.

| Tarkistus | Tulos |
| :--- | :--- |
| `pytest` | ✅ 52 testiä: 21 API, 17 tallennus, 6 migraatio, 8 PostgreSQL |
| Paikallinen ajo ilman testitietokantaa | ✅ 44/44, 8 ohitettua |
| E2E | ✅ 9/9 |
| Newman | ✅ 52/52 assertiota |
| `lint`, `typecheck`, `build` | ✅ Läpi |
| `data/progress.json` SHA-256 | ✅ `C727E61B…4517A4`, ei muutosta |
| `data/progress.db` versionhallinnassa | ✅ Ei ole |

Testit kattavat SQLite-tuonnin, tuonnin idempotenssin, merkinnän ja poiston, tuntemattoman kurssin oletusarvot, JSON-varatien, virheellisen tallennustavan, rikkinäisen JSONin, väärän rakenteen, BOM-merkinnän, migraatiokomennon virhekoodit ja PostgreSQL:n vastaavat operaatiot.

### 6.8 Docker-paketointi ja savutesti (F9.4)

F9.4 paketoi backendin ajokelpoiseksi Docker-kuvaksi ja lisäsi julkaisun jälkeisen savutestin. `Dockerfile` käyttää `python:3.11-slim`-pohjakuvaa, asentaa riippuvuudet `backend/requirements.txt`-tiedostosta ja kopioi `backend/`- sekä `content-modules/`-hakemistot. Kontti ei aja juurikäyttäjänä, kuuntelee ympäristömuuttujan `PORT` osoittamaa porttia ja käyttää terveystarkistuksessaan `/api/health`-reittiä.

`render.yaml` sisältää Renderin blueprintin, joka käyttää samaa Dockerfileä. Tietokantayhteys ja CORS-osoite kysytään palvelua luotaessa (`sync: false`), joten salaisuudet eivät päädy repositorioon. `.env.example` dokumentoi kaikki backendin ympäristömuuttujat ja `.dockerignore` pitää build-kontekstin pienenä. Sama kuva toimii myös AWS:ssä ja Azuressa.

`scripts/smoke_test.py` tarkistaa health-, kurssilista- ja edistymisreitit pelkällä Pythonin standardikirjastolla. Se ei kirjoita dataa, joten sen voi ajaa myös julkaistua ympäristöä vasten. `--wait`-valitsimella voidaan odottaa ilmaisten pilvipalvelujen hidasta käynnistymistä. Skripti palauttaa virhekoodin `1`, jos jokin tarkistus epäonnistuu.

CI:n backend-job rakentaa Docker-kuvan, käynnistää kontin ja ajaa savutestin oikeaa konttia vasten. Näin paketointi ja julkaisukonfiguraatio testataan jokaisessa pushissa, vaikka paikallisella työasemalla ei olisi Dockeria.

| Tarkistus | Tulos |
| :--- | :--- |
| `pytest` | ✅ 44/44, 8 ohitettua ilman testitietokantaa |
| E2E | ✅ 9/9 |
| Newman | ✅ 52/52 assertiota |
| `lint`, `typecheck`, `build` | ✅ Läpi |
| Savutesti paikallista backendia vasten | ✅ Health, kurssilista ja edistyminen OK |
| Savutestin virhepolku | ✅ Virhekoodi `1`, kun backend ei vastaa |
| `actionlint` | ✅ `.github/workflows/ci.yml` hyväksyttiin |
| `data/progress.json` SHA-256 | ✅ `C727E61B…4517A4`, ei muutosta |
| Docker-build ja kontin savutesti | ✅ CI-ajossa `47242860595`, commit `22d49a5`, 5/5 jobia |

Paikallisella työasemalla ei ollut Dockeria, joten Docker-build ja kontin savutesti validoitiin CI:ssä. GitHub Actions -palvelussa oli samaan aikaan hetkellinen häiriö, minkä vuoksi ensimmäiset ajot peruuntuivat; lopullinen vihreä ajo tehtiin häiriön väistyttyä.

---

## 7. Dokumentaation osat

* **[Testitapaukset (Test Cases)](testitapaukset.md):** Yksilöidyt testitapaukset (`TC-01`…`TC-17` ja `E2E-08`…`E2E-09`), joilla jokainen Versio 1.0 (MVP) -vaatimus hyväksytään.
* **[Julkaisuohje ja rollback](julkaisu.md):** Julkaisun vaiheet vaihtoehdoille A (Vercel + Render + Supabase), B (AWS) ja C (Azure), ympäristömuuttujat, versiointi, savutesti ja rollback-ohje.
* **[Pilvijulkaisun manuaali](pilvijulkaisun-manuaali.md):** Klikkauskohtaiset ohjeet Supabasen, Renderin, Vercelin, AWS:n ja Azuren käyttöön sekä julkaisun kirjaamiseen.
