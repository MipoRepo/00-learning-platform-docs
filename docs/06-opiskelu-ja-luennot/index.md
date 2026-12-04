# 6. Opiskelu ja luennot (*Learning Hub & Skill Matrix*)

Tämä osio kokoaa yhteen kaiken sovelluksen rakentamisessa, testaamisessa ja automaatiossa tarvittavan teorian ja opetusmateriaalin.

## Työskentelysääntö (*Study First, Code Second*)

Ennen kuin koodaamme yhtäkään ominaisuutta sovellusrepositorioon (`00-learning-platform-app`), käymme läpi siihen liittyvän luennon (`*-luento.md`), keskustelemme sen toimintalogiikasta ja kuittaamme oppimisen valmiiksi (`jatka`). Vasta tämän jälkeen laaditaan toteutussuunnitelma ja kirjoitetaan koodi.

---

## Osaamismatriisi (*Skill Matrix*)

Tilamerkinnät: 🟢 Hallussa / valmis, 🟡 Kesken, ⚪ Odottaa.

### 1. Perusteet ja työkalut

| Moduuli & Aihe | Luentotiedosto | Mihin sovelluksen osaan liittyy? | Vaihe | Tila |
| :--- | :--- | :--- | :--- | :--- |
| **1.1 Git, GitHub & Terminaali** | `01-perusteet-ja-tyokalut/01-git-ja-terminali-luento.md` | Repositorioiden hallinta, `.gitignore` ja koodin vienti GitHubiin heti alusta alkaen | MVP (v1.0) | 🟢 Hallussa |
| **1.2 JSON & REST API** | `01-perusteet-ja-tyokalut/02-json-ja-rest-api-luento.md` | Kurssipaketit (`course.json`), kieliversiot (`fi` / `en`) ja `progress.json` | MVP (v1.0) | 🟢 Hallussa |

### 2. Backend ja REST API

| Moduuli & Aihe | Luentotiedosto | Mihin sovelluksen osaan liittyy? | Vaihe | Tila |
| :--- | :--- | :--- | :--- | :--- |
| **2.1 Python-ympäristö, FastAPI & Pydantic** | `02-backend-ja-api/01-python-fastapi-ja-pydantic-luento.md` | Virtuaaliympäristö (`venv`), `schemas.py`, `main.py`, `GET /api/health` ja `GET /api/courses` | MVP (v1.0) | 🟢 Hallussa |
| **2.1b Toteutussuunnitelma (Backend v0.1.0)** | `02-backend-ja-api/02-toteutussuunnitelma-v01.md` | Backendin ensimmäisen version toteutusohjeet | MVP (v1.0) | 🟢 Hyväksytty |
| **2.2 REST-päätepisteet, tiedostonkäsittely & `pytest`** | `02-backend-ja-api/03-rest-paatepisteet-ja-pytest-luento.md` | Kurssin ja oppitunnin haku (`?lang=fi/en`), edistymisen `GET` / `POST` / `DELETE` ja automaattitestit | MVP (v1.0) | 🟢 Hallussa |
| **2.2b Toteutussuunnitelma (Moduuli 2.2)** | `02-backend-ja-api/03-toteutussuunnitelma-m22.md` | Moduulin 2.2 tiedostot, hyväksymiskriteerit ja koodiesimerkit | MVP (v1.0) | 🟢 Hyväksytty |

!!! note "Moduulien 2.3 ja 2.4 yhdistäminen"
    Aiemmassa suunnitelmassa olleet erilliset moduulit **2.3 Pydantic-tietomallit** ja **2.4 `pytest`-testaus** toteutuvat käytännössä Moduulien 2.1 ja 2.2 yhteydessä. Siksi niille ei enää ole omia rivejä osaamismatriisissa.

### 3. Frontend (Next.js, React & TypeScript)

| Moduuli & Aihe | Luentotiedosto | Mihin sovelluksen osaan liittyy? | Vaihe | Tila |
| :--- | :--- | :--- | :--- | :--- |
| **3.1 JavaScript & TypeScript** | `03-frontend-react-nextjs/01-javascript-ja-typescript-luento.md` | Sovelluslogiikka ja tyyppiturvallisuus | MVP (v1.0) | 🟢 Hallussa |
| **3.2 React-komponentit & tila** | `03-frontend-react-nextjs/02-react-komponentit-ja-tila-luento.md` | Lohkorenderöijät (teksti, taulukko, kuva, video) | MVP (v1.0) | 🟢 Hallussa |
| **3.3 Next.js & reititys** | `03-frontend-react-nextjs/03-nextjs-reititys-luento.md` | Kolmiportainen sivurakenne ja kielivalinta (`i18n`) | MVP (v1.0) | 🟢 Hallussa |
| **3.4 CSS & Tailwind CSS** | `03-frontend-react-nextjs/04-css-ja-tailwind-luento.md` | Käyttöliittymän ulkoasu ja Light/Dark Mode | MVP (v1.0) | 🟢 Hallussa |
| **3.5 Toteutussuunnitelma (Frontend)** | `03-frontend-react-nextjs/05-toteutussuunnitelma-frontend.md` | Reititys, komponenttijako, API-sopimus, i18n, teema ja vaiheet F0–F6 | MVP (v1.0) | 🟢 Hyväksytty |

### 4. DevOps, testiautomaatio ja AI

| Moduuli & Aihe | Luentotiedosto | Mihin sovelluksen osaan liittyy? | Vaihe | Tila |
| :--- | :--- | :--- | :--- | :--- |
| **4.1 AI-skeemat & agentit** | `04-devops-ja-ai-agentit/01-ai-skeemat-ja-agentit-luento.md` | Kurssien ja käännösten generointi tekoälyagenteilla | MVP (v1.0) | 🟡 Kesken |
| **4.2 API-testaus: Postman** | `04-devops-ja-ai-agentit/02-postman-api-testaus-luento.md` | FastAPI-rajapintojen systemaattinen testaus | v2.0 | 🟡 Kesken |
| **4.3 E2E-testaus: Playwright** | `04-devops-ja-ai-agentit/03-playwright-e2e-testaus-luento.md` | Selainautomaatio ja käyttöliittymäpolkujen testaus | v2.0 | 🟢 Hallussa |
| **4.4 Robot Framework** | `04-devops-ja-ai-agentit/04-robot-framework-luento.md` | Avainsanapohjainen testiautomaatio | v2.0 | 🟡 Kesken |
| **4.5 GitHub Actions & GitLab CI/CD** | `04-devops-ja-ai-agentit/05-cicd-putket-luento.md` | Automaattiset testaus- ja tarkastusputket | v2.0 | 🟡 Kesken |

---

## Seuraava tarkastuspiste

Moduuli 2.2 on kokonaisuudessaan valmis: backend v0.2.0 on viety GitHubiin, testisarja kattaa 52 testiä ja luento sisältää kattavan teoriaosuuden sekä kertauskysymysten mallivastaukset. Moduulin 3 neljä frontend-luentoa, toteutussuunnitelma sekä vaiheet F0–F6 on tehty. Frontend on MVP-valmis ja laadunvarmistus on dokumentoitu. Moduuli 4.3 (Playwright) sisältää luennon, hyväksytyn toteutussuunnitelman ja toteutetut E2E-testit (9/9). Moduuli 4.1 (AI-skeemat & agentit), 4.2 (API-testaus: Postman), 4.4 (Robot Framework) ja 4.5 (CI/CD) ovat luentojen osalta valmiit ja odottavat kertausta. F8 on toteutettu: CI-putki kattaa backendin, frontendin, E2E- ja API-testit sekä koontijobin, ja julkaisuvalmius on dokumentoitu. F9.1–F9.5 on toteutettu: tallennusrajapinta, SQLite-oletus, PostgreSQL-toteutus, validoitu JSON-migraatio, JSON-varatie, PostgreSQL-integraatiotestit CI:ssä, Docker-paketointi ja savutesti sekä julkaisuohje, ympäristömuuttujat ja rollback-ohje. F9.6:n klikkauskohtainen julkaisumanuaali on valmis, ja varsinainen pilvijulkaisu odottaa käyttäjän tilejä. Julkaisuvaihtoehdot ovat Vercel + Render + Supabase, AWS ja Azure.

| Seuraava askel | Tiedosto | Tila |
| :--- | :--- | :--- |
| Testitapausten täydentäminen (TC-08…TC-16) ja uudet `pytest`-testit | `05-testaus-ja-julkaisu/testitapaukset.md`, `backend/tests/` | 🟢 Valmis (52 testiä) |
| Moduulin 3.1 luento (JavaScript & TypeScript) | `03-frontend-react-nextjs/01-javascript-ja-typescript-luento.md` | 🟢 Valmis |
| Moduulin 3.2 luento (React-komponentit & tila) | `03-frontend-react-nextjs/02-react-komponentit-ja-tila-luento.md` | 🟢 Valmis |
| Moduulin 3.3 luento (Next.js & reititys) | `03-frontend-react-nextjs/03-nextjs-reititys-luento.md` | 🟢 Valmis |
| Moduulin 3.4 luento (CSS & Tailwind CSS) | `03-frontend-react-nextjs/04-css-ja-tailwind-luento.md` | 🟢 Valmis |
| Moduulin 4.1 luento (AI-skeemat & agentit) | `04-devops-ja-ai-agentit/01-ai-skeemat-ja-agentit-luento.md` | 🟡 Luento valmis, kertaus odottaa |
| Moduulin 4.2 luento (API-testaus: Postman) | `04-devops-ja-ai-agentit/02-postman-api-testaus-luento.md` | 🟡 Luento valmis, kertaus odottaa |
| Moduulin 4.3 luento (E2E-testaus: Playwright) | `04-devops-ja-ai-agentit/03-playwright-e2e-testaus-luento.md` | 🟢 Valmis |
| F7-toteutussuunnitelma (Playwright E2E) | `04-devops-ja-ai-agentit/04-toteutussuunnitelma-f7.md` | 🟢 Hyväksytty |
| F7 – Playwright E2E -testit ja CI | `frontend/tests/`, `frontend/playwright.config.ts`, `.github/workflows/ci.yml` | 🟢 Valmis (9/9) |
| Moduulin 4.4 luento (Robot Framework) | `04-devops-ja-ai-agentit/04-robot-framework-luento.md` | 🟡 Luento valmis, kertaus odottaa |
| Moduulin 4.5 luento (GitHub Actions & GitLab CI/CD) | `04-devops-ja-ai-agentit/05-cicd-putket-luento.md` | 🟡 Luento valmis, kertaus odottaa |
| F8-toteutussuunnitelma (CI-putki & julkaisuvalmius) | `04-devops-ja-ai-agentit/06-toteutussuunnitelma-f8.md` | 🟢 Toteutus valmis (F8.1–F8.6) |
| F9-toteutussuunnitelma (julkaisu & pysyvä tallennus) | `04-devops-ja-ai-agentit/07-toteutussuunnitelma-f9.md` | 🟢 F9.1–F9.5 valmiit, F9.6 manuaali valmis |
| Frontendin toteutussuunnitelma (ennen koodausta) | `03-frontend-react-nextjs/05-toteutussuunnitelma-frontend.md` | 🟢 Hyväksytty |
| F0 – Projektin runko ja työkalut | `frontend/` | 🟢 Valmis |
| F1 – Design system, layout, teema ja i18n-runko | `frontend/app/`, `frontend/components/`, `frontend/contexts/` | 🟢 Valmis |
| F2 – Kurssikirjasto | `frontend/app/`, `frontend/components/courses/` | 🟢 Valmis |
| F3 – Kurssin etusivu ja edistyminen | `frontend/app/courses/[courseId]/`, `frontend/components/courses/` | 🟢 Valmis |
| F4 – Oppituntinäkymä ja lohkot | `frontend/app/courses/[courseId]/lessons/`, `frontend/components/lessons/` | 🟢 Valmis |
| F5 – Kielivalinta, teema ja viimeistely | `frontend/app/`, `frontend/components/`, `frontend/contexts/` | 🟢 Valmis |
| F6 – Laadunvarmistus ja dokumentointi | `frontend/`, `README.md` | 🟢 Valmis |
