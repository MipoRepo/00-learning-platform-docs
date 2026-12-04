# Testitapaukset (*Test Cases – MVP v1.0*)

Jokainen Versio 1.0 (MVP) -toiminto testataan alla olevien testitapausten mukaisesti ennen kuin versio merkitään valmiiksi.

---

## 1. Toiminnalliset testitapaukset (Selain & UI)

| Tunniste | Liittyy vaatimukseen | Testin nimi | Toimenpiteet (*Steps*) | Odotettu lopputulos (*Expected Result*) |
| :--- | :--- | :--- | :--- | :--- |
| **TC-01** | FR-01, FR-06 | **Kurssikirjaston lataus** | 1. Varmista, että `content-modules/`-hakemistossa on vähintään yksi standardoitu kurssikansio.<br>2. Avaa sovelluksen etusivu (`/`). | Kaikki `content-modules/`-hakemiston kurssit näkyvät kortteina päänäkymässä ilman koodimuutoksia. |
| **TC-02** | FR-02 | **Kurssin etusivun yhteenveto** | 1. Klikkaa kurssikorttia päänäkymässä. | Kurssin etusivu avautuu ja näyttää yhteenvedon, kaikki moduulit sekä suoritetut/suorittamattomat osiot. |
| **TC-03** | FR-01 | **Moduuli- ja sivupalkkinavigaatio** | 1. Valitse opinto-osamoduuli.<br>2. Vaihda pääaihetta ylävalikosta ja oppituntia vasemmasta sivupalkista. | Ylävalikko vaihtaa aktiivisen pääaiheen ja vasen sivupalkki päivittää moduulin alasivut. |
| **TC-04** | FR-03 | **Lohkopohjaisen sisällön esitys** | 1. Avaa oppitunti, joka sisältää otsikon, kappaleen, taulukon ja vinkkilaatikon. | Kaikki toteutetut lohkot renderöityvät oikeassa järjestyksessä. Kuvat ja videot on rajattu toistaiseksi MVP:n ulkopuolelle. |
| **TC-05** | FR-04, FR-05, NFR-02 | **Suorituksen kuittaus ja pysyvyys** | 1. Klikkaa *"Merkitse suoritetuksi"*.<br>2. Päivitä selain (`F5`). | Oppitunti merkitään suoritetuksi, moduulin ja kurssin edistymismittarit päivittyvät ja tila säilyy päivityksen jälkeen (`progress.json`). |
| **TC-06** | FR-08 | **Kielivalinta (`FI / EN`)** | 1. Vaihda käyttöliittymän kieli yläpalkista `FI` → `EN`.<br>2. Vaihda kurssin opetuskieli kurssin omasta kielivalitsimesta. | Käyttöliittymän tekstit vaihtuvat englanniksi. Kurssin opetuskieli vaihtuu erikseen, ja valinnat säilyvät selaimen päivityksessä. |
| **TC-07** | FR-09 | **Vaalea ja tumma tila** | 1. Klikkaa teemakytkintä yläpalkissa (`☀️ / 🌙`). | Ulkoasu vaihtuu vaaleasta tilasta tummaan tilaan ja valinta säilyy selaimen päivityksessä. |

### 1.1 Frontendin testien tulokset (F6)

Toiminnalliset testitapaukset TC-01…TC-07 käytiin läpi 1.12.2026 Edge-selaimella CDP-ohjauksella. Kaikki tapaukset ovat 🟢.

| Tunniste | Tulos | Huomio |
| :--- | :--- | :--- |
| TC-01 | 🟢 Läpi | Kurssikirjasto renderöi `content-modules/`-hakemiston kurssit. |
| TC-02 | 🟢 Läpi | Kurssin etusivu näyttää kuvauksen, moduulit ja edistymisen. |
| TC-03 | 🟢 Läpi | Moduulivälilehdet ja sivupalkki navigoivat oikeaan oppituntiin. |
| TC-04 | 🟢 Läpi | Otsikko-, kappale-, taulukko- ja vinkkilaatikkolohkot renderöityvät järjestyksessä. |
| TC-05 | 🟢 Läpi | Suoritusmerkintä päivittyi optimistisesti ja säilyi sivun päivityksen jälkeen. |
| TC-06 | 🟢 Läpi | Käyttöliittymän kieli ja kurssin opetuskieli vaihtuivat erikseen ja säilyivät. |
| TC-07 | 🟢 Läpi | Teema vaihtui ja säilyi sivun päivityksen jälkeen. |

Lisäksi tarkistettiin näyttöleveydet 375, 768, 1024 ja 1440 pikseliä, konsolin virheettömyys, kontrastisuhteet sekä Lighthouse-tarkastus. Lighthouse antoi kurssikirjastolle 97 / 100 / 100 / 100 ja oppituntisivulle 98 / 100 / 100 / 100 (suorituskyky / saavutettavuus / hyvät käytännöt / SEO). Tulokset ja korjatut havainnot on kirjattu tiedostoon `05-testaus-ja-julkaisu/index.md`.

---

## 2. Automaattiset yksikkö- ja skeematestit (`pytest`)

Taulukon tila viittaa backend-versioon 0.2.0. Testit sijaitsevat tiedostoissa `backend/tests/test_api.py`, `backend/tests/test_storage.py`, `backend/tests/test_migrate_progress.py` ja `backend/tests/test_postgres.py`.

| Tunniste | Liittyy vaatimukseen | Testin nimi | Kuvaus (`pytest`) | Tila |
| :--- | :--- | :--- | :--- | :--- |
| **TC-08** | FR-07 | **Kurssi- ja oppitunti-JSON-skeeman validointi** | `test_all_content_json_files_validate` lukee kaikki `course.json`-tiedostot, seuraa niiden viittaamat oppituntitiedostot ja validoi ne Pydantic-malleilla. Samalla varmistetaan, että tiedoston `lesson_id` ja `language` vastaavat manifestia. | 🟢 Toteutettu |
| **TC-09** | FR-05 | **Edistymisprosentin laskenta** | `test_calculate_completion_percentage` testaa tapaukset 0/10 = 0 %, 5/10 = 50 %, 10/10 = 100 % ja 0/0 = 0 % (nollalla jakamisen esto). | 🟢 Toteutettu |
| **TC-10** | FR-08 | **Kieliversion haku (`?lang=fi/en`)** | `test_get_lesson_with_language_query` varmistaa, että suomen- ja englanninkielinen oppitunti palautuvat oikealla kielellä. | 🟢 Toteutettu |
| **TC-11** | FR-01, FR-08 | **Virhetilanteet ja 404-vastaukset** | `test_get_nonexistent_lesson_returns_404`, `test_get_nonexistent_course_returns_404`, `test_get_lesson_with_unsupported_language_returns_404`, `test_get_progress_for_nonexistent_course_returns_404`, `test_progress_post_for_nonexistent_course_returns_404`, `test_progress_post_for_nonexistent_lesson_returns_404` ja `test_progress_delete_for_nonexistent_lesson_returns_404` varmistavat virhepolut. | 🟢 Toteutettu |
| **TC-12** | FR-04, FR-05 | **Edistymisen tallennus, idempotenssi ja poisto** | `test_get_progress_defaults_to_zero`, `test_progress_post_is_idempotent` ja `test_progress_delete` varmistavat alkutilan, tallennuksen, toistetun `POST`-pyynnön, erillisen `GET`-varmistuksen ja poiston. | 🟢 Toteutettu |
| **TC-13** | NFR-01 | **CORS-asetuksen lukeminen ympäristömuuttujasta** | `test_cors_default_origins_include_localhost`, `test_cors_origins_are_trimmed` ja `test_cors_middleware_allows_localhost_origin` varmistavat oletusarvot, pilkulla erotetun listan siistimisen ja väliohjelmiston palauttaman `access-control-allow-origin`-otsakkeen. | 🟢 Toteutettu |
| **TC-14** | FR-04, NFR-01 | **Tallennusrajapinta ja JSON-migraatio** | `test_storage.py` varmistaa SQLite-tuonnin olemassa olevasta JSONista, tuonnin idempotenssin, merkinnän ja poiston, tuntemattoman kurssin oletusarvot, JSON-varatien ja virheellisen tallennustavan. `test_sqlite_imports_existing_json_on_first_request` tarkistaa saman API-tason kautta. | 🟢 Toteutettu |
| **TC-15** | FR-04, NFR-01 | **Migraatiokomento, validointi ja varatien API-testi** | `test_migrate_progress.py` varmistaa onnistuneen migraation, idempotenssin, `--dry-run`-tilan, puuttuvan tiedoston ja rikkinäisen JSONin virhekoodin. `test_storage.py` kattaa Pydantic-validoinnin ja UTF-8 BOM:n. `test_json_storage_fallback_writes_progress_json` varmistaa, että `LEARNING_PLATFORM_STORAGE=json` kirjoittaa JSON-tiedostoon eikä luo tietokantaa. | 🟢 Toteutettu |
| **TC-16** | FR-04, NFR-01 | **PostgreSQL-integraatio ja ajurin normalisointi** | `test_postgres.py` varmistaa health-vastauksen, `psycopg`-ajurin valinnan, merkinnän ja poiston, tuntemattoman kurssin oletusarvot, JSON-migraation, migraation idempotenssin, asetusten kierrätyksen ja `is_empty`-tilan. `test_storage.py` testaa `postgres://`- ja `postgresql://`-osoitteiden normalisoinnin. Testit ohitetaan ilman `LEARNING_PLATFORM_TEST_DATABASE_URL`-muuttujaa ja ajetaan CI:ssä `postgres:16`-palvelucontainerilla. | 🟢 Toteutettu |
| **TC-17** | NFR-01, NFR-04 | **Docker-paketointi ja julkaisun savutesti** | `Dockerfile` rakentaa backendistä ajokelpoisen kuvan, joka ei aja juurikäyttäjänä ja käynnistyy `PORT`-ympäristömuuttujan porttiin. `scripts/smoke_test.py` tarkistaa health-, kurssilista- ja edistymisreitit standardikirjastolla ja palauttaa virhekoodin `1` virheestä. CI:n backend-job rakentaa kuvan, käynnistää kontin ja ajaa savutestin. | 🟢 Toteutettu |

---

## 3. Automaattiset E2E-testit (Playwright)

F7-vaiheessa TC-01…TC-07 automatisoitiin Playwrightilla ja niiden rinnalle lisättiin kaksi virhepolkutestiä. Testit sijaitsevat sovellusrepositorion `frontend/tests/`-hakemistossa ja ajetaan komennolla `npm run test:e2e`.

Testiajo käynnistää backendin porttiin 8100 ja frontendin porttiin 3000. Backend käyttää erillistä `.e2e-data/`-hakemistoa, joten testit eivät muuta oikeaa `data/progress.json`-tiedostoa.

| Tunniste | Tiedosto | Testin nimi | Tulos |
| :--- | :--- | :--- | :--- |
| **TC-01** | `tests/library.spec.ts` | Kurssikirjaston lataus | 🟢 Läpi |
| **TC-02** | `tests/course.spec.ts` | Kurssin etusivun yhteenveto | 🟢 Läpi |
| **TC-03** | `tests/course.spec.ts` | Moduuli- ja sivupalkkinavigaatio | 🟢 Läpi |
| **TC-04** | `tests/lesson.spec.ts` | Lohkopohjaisen sisällön esitys | 🟢 Läpi |
| **TC-05** | `tests/lesson.spec.ts` | Suorituksen kuittaus ja pysyvyys | 🟢 Läpi |
| **TC-06** | `tests/preferences.spec.ts` | Kielivalinta (`FI / EN`) | 🟢 Läpi |
| **TC-07** | `tests/preferences.spec.ts` | Vaalea ja tumma tila | 🟢 Läpi |
| **E2E-08** | `tests/not-found.spec.ts` | Olematon kurssi näyttää 404-sivun | 🟢 Läpi |
| **E2E-09** | `tests/not-found.spec.ts` | Olematon oppitunti näyttää 404-sivun | 🟢 Läpi |

Testisarja ajettiin 2.12.2026 kahteen kertaan peräkkäin Chromium-selaimella. Molemmilla kerroilla tulos oli 9/9 läpi ja ajo kesti noin 10 sekuntia. Oikean `data/progress.json`-tiedoston SHA-256-tiiviste säilyi arvossa `C727E61B…`.

---

## 4. API-testit (Postman & Newman)

F8-vaiheessa rajapinnalle rakennettiin Postman-kokoelma, joka ajetaan Newmanilla sekä paikallisesti että CI:ssä. Kokoelma sijaitsee sovellusrepositorion `postman/`-hakemistossa. Jokainen pyyntö sisältää vähintään yhden testin, ja yhteensä testejä on 52.

| Tunniste | Pyyntö | Metodi ja polku | Tarkistus |
| :--- | :--- | :--- | :--- |
| **API-01** | Health | `GET /api/health` | Palauttaa 200 ja tilan `ok` |
| **API-02** | List courses | `GET /api/courses` | Palauttaa vähintään yhden kurssin |
| **API-03** | Get course | `GET /api/courses/{{courseId}}` | Kurssin tunniste ja moduulit täsmäävät |
| **API-04** | Lesson fi | `GET /api/courses/{{courseId}}/lessons/{{lessonId}}?lang=fi` | Suomenkielinen sisältö |
| **API-05** | Lesson en | `GET /api/courses/{{courseId}}/lessons/{{lessonId}}?lang=en` | Englanninkielinen sisältö |
| **API-06** | Lesson default language | `GET /api/courses/{{courseId}}/lessons/{{lessonId}}` | Oletuskieli ilman `lang`-parametria |
| **API-07** | Reset progress | `DELETE /api/progress/{{courseId}}/{{lessonId}}` | Lähtötila ennen testiä |
| **API-08** | Get progress | `GET /api/progress/{{courseId}}` | Alkuarvo 0 % |
| **API-09** | Mark lesson completed | `POST /api/progress/{{courseId}}/{{lessonId}}` | Merkintä syntyy ja prosentti päivittyy |
| **API-10** | Get progress after POST | `GET /api/progress/{{courseId}}` | Merkintä säilyy erillisessä pyynnössä |
| **API-11** | Unmark lesson completed | `DELETE /api/progress/{{courseId}}/{{lessonId}}` | Merkintä poistuu ja prosentti palautuu |
| **API-12** | Missing course returns 404 | `GET /api/courses/olematon-kurssi` | 404-virhe |
| **API-13** | Missing lesson returns 404 | `GET /api/courses/{{courseId}}/lessons/99-99` | 404-virhe |
| **API-14** | Unknown language returns 404 | `GET /api/courses/{{courseId}}/lessons/{{lessonId}}?lang=xx` | 404-virhe |

Kokoelma ajettiin 2.12.2026 kaksi kertaa peräkkäin paikallista ympäristöä vasten. Molemmilla kerroilla tulos oli 14/14 pyyntöä ja 52/52 testiä. CI:ssä ajo käyttää erillistä `ci.postman_environment.json`-ympäristöä ja `.postman-data/`-hakemistoa.

---

## 5. Testien ajaminen

Backendin testit ajetaan sovellusrepositorion juuresta komennolla:

    python -m pytest backend/tests -q

Odotettu tulos tällä hetkellä:

    44 passed, 8 skipped

Kahdeksan PostgreSQL-testiä ohitetaan, jos `LEARNING_PLATFORM_TEST_DATABASE_URL` ei ole asetettu. CI:ssä ne ajetaan `postgres:16`-palvelucontainerilla, jolloin koko sarja on 52 testiä.

Testit käyttävät `pytest`-kirjaston `tmp_path`-fixturea, joten ne eivät muuta oikeaa `data/progress.json`-tiedostoa. Jokainen edistymistä käsittelevä testi saa oman väliaikaisen tiedostonsa.

E2E-testit ajetaan `frontend`-kansiosta komennolla `npm run test:e2e`. API-testit ajetaan `postman`-kansiosta komennolla `npm run test:api:local`, kun backend vastaa portissa 8000.

---

## 6. Seuraavat testit

Frontend on otettu käyttöön ja toiminnalliset testitapaukset TC-01…TC-07 testattiin ensin manuaalisesti F6-vaiheessa. F7-vaiheessa ne automatisoitiin Playwrightilla; tulokset ovat kohdassa 3. F8-vaiheessa rajapinnan testit siirrettiin Postman-kokoelmaan ja CI-putkeen. F9.4 lisäsi Docker-paketoinnin ja julkaisun savutestin (TC-17), jotka ajetaan CI:ssä osana backend-jobia.

Seuraavaksi E2E-testejä kannattaa laajentaa backendin virhetilanteisiin (backend ei vastaa), mobiilinäkymään sekä visuaaliseen regressiotestaukseen. Backendin osalta seuraava laajennus on käyttäjän valitseman kielen tallentaminen pysyvästi tietokantaan.
