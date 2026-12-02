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

Sovellusrepositorioon lisättiin `.github/workflows/e2e.yml`, joka asentaa Python- ja Node-riippuvuudet, Playwright-selaimen ja ajaa testit jokaisesta `main`-haaran pushista ja pull requestista. HTML-raportti ladataan artefaktina myös epäonnistuneesta ajosta.

---

## 6. Dokumentaation osat

* **[Testitapaukset (Test Cases)](testitapaukset.md):** Yksilöidyt testitapaukset (`TC-01`…`TC-12` ja `E2E-08`…`E2E-09`), joilla jokainen Versio 1.0 (MVP) -vaatimus hyväksytään.
