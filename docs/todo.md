# Projektin tehtävälista ja edistymisen seuranta (`TODO`)

Tämä sivu toimii projektin yksityiskohtaisena tarkastuslistana (*Checklist*). Kuittaa valmiit osiot vaihtamalla `- [ ]` merkintä muotoon `- [x]` ja kirjaa omat huomiosi suoraan kunkin vaiheen muistiinpanokenttään.

---

## Vaihe 0: Dokumentaatioympäristö ja projektin aloitus

- [x] `valmisteluohje.md` – Hakemistorakenne, `mkdocs.yml` ja Python `venv` -ympäristön pystytys
- [x] `docs/index.md` – Projektin etusivu ja ylätason vaihetaulukko
- [x] `docs/todo.md` – Yksityiskohtainen tehtävälista ja muistiinpanopohja
- [x] `README.md` – Repositorion tekninen käynnistysohje
- [x] Git-repositorion alustus (`git init`) ja ensimmäinen commit

!!! note "Muistiinpanot – Vaihe 0"
    *Kirjaa tähän omat huomiot (esim. ympäristön asennukseen tai työtapaan liittyvät asiat):*
    
    - 

---

## Vaihe 1: Vaatimusmäärittely (*Requirements Engineering*)

- [x] `01-vaatimusmaarittely/index.md` – Vaatimusmäärittelyn yleiskatsaus ja MVP-rajaus (Versio 1.0 vs. 2.0)
- [x] `01-vaatimusmaarittely/toiminnalliset-vaatimukset.md` – Mitä sovelluksen täytyy tehdä (*Functional Requirements*)
- [x] `01-vaatimusmaarittely/ei-toiminnalliset-vaatimukset.md` – Laatu-, suorituskyky- ja ympäristövaatimukset (*Non-Functional Requirements*)
- [x] `01-vaatimusmaarittely/kayttajatarinat.md` – Käyttäjätarinat (*User Stories*) ja hyväksymiskriteerit

!!! note "Muistiinpanot – Vaihe 1"
    - 

---

## Vaihe 2: Projektisuunnitelma (*Project Management*)

- [x] `02-projektisuunnitelma/index.md` – Projektin tavoitteet, rajaus (*Scope*) ja työskentelymalli
- [x] `02-projektisuunnitelma/vaiheet-ja-aikataulu.md` – Iteratiivinen toteutussuunnitelma ja virstanpylväät (*Milestones*)
- [x] `02-projektisuunnitelma/riskienhallinta.md` – Projektin riskit ja ennaltaehkäisevät toimenpiteet

!!! note "Muistiinpanot – Vaihe 2"
    - 

---

## Vaihe 3: Arkkitehtuuri (*Software Architecture*)

- [x] `03-arkkitehtuuri/index.md` – Järjestelmäarkkitehtuurin yleiskuva ja komponenttijako
- [x] `03-arkkitehtuuri/teknologiavalinnat.md` – Ohjelmointikielet, kirjastot, työkalut ja perustelut (*Tech Stack*)
- [x] `03-arkkitehtuuri/tietomalli.md` – Opetusmoduulien vakioitu tietorakenne (JSON/Markdown-skeema) ja tilanhallinta

!!! note "Muistiinpanot – Vaihe 3"
    - luotiin välilehti opiskelu ja luennot (projektin opiskelukeskus)

---

## Vaihe 4: Käyttöliittymä ja UX (*UI/UX Design*)

- [x] `04-kayttoliittyma-ux/index.md` – Käyttäjäpolut (*User Flows*) ja saavutettavuusperiaatteet
- [x] `04-kayttoliittyma-ux/rautalankamallit.md` – Rautalankamallit (*Wireframes*) päänäkymistä

!!! note "Muistiinpanot – Vaihe 4"
    - kansio assets käyttöön, kuvalinkin muodon näkee käyttöliittymä-ux index.md:stä
    - ![Käyttöliittymäsuunnitelman esittely](assets/images/04-kayttoliittyma-ux/ui-mockup.png)

---

## Vaihe 5: Testaus ja julkaisu (*Testing, QA & Deployment*)

- [x] `05-testaus-ja-julkaisu/index.md` – Laadunvarmistusstrategia ja testaustasot
- [x] `05-testaus-ja-julkaisu/testitapaukset.md` – Konkreettiset testitapaukset (*Test Cases*) MVP-toiminnoille

!!! note "Muistiinpanot – Vaihe 5"
    - 

---

## Vaihe 6: Varsinaisen sovelluksen kehitys (`00-learning-platform-app`)

- [x] Uuden repositorion (`00-learning-platform-app`) luonti ja alustus
- [x] Sisältömoduulien (`Fast English from B1 to C2`) muunnos vakioituun muotoon
- [x] Backend v0.1.0: `GET /api/health` ja `GET /api/courses` (Swagger UI testattu)
- [x] Backend v0.2.0: kurssin ja oppitunnin haku kielivalinnalla (`?lang=fi/en`), edistymisen `GET` / `POST` / `DELETE` sekä `progress.json`-tallennus
- [x] Automaattiset `pytest`-testit backendille (19 testiä läpäisty)
- [x] Moduulin 2.2 luennon viimeistely: kattava teoriaosuus ja kertauskysymysten mallivastaukset
- [x] `backend/requirements.txt`: testiajon vaatimat `httpx2`-, `httpcore2`- ja `truststore`-paketit lisätty
- [x] Testitapausten TC-08…TC-12 päivitys ja uudet `pytest`-testit (kieliversiot, 404-virheet, idempotenssi, prosenttilaskenta)
- [ ] Päätä ja toteuta: nollataanko `last_accessed_lesson` `DELETE`-pyynnössä (nyt se jää osoittamaan poistettuun oppituntiin)
- [x] Moduulin 3.1 luento (JavaScript & TypeScript): kattava teoria, koodiesimerkit ja 12 kertauskysymystä mallivastauksineen
- [x] Moduulin 3.2 luento (React-komponentit & tila): komponentit, propsit, `useState`, `useEffect` ja lohko-renderöijä
- [x] Moduulin 3.3 luento (Next.js & reititys): App Router, dynaamiset reitit, layoutit, palvelin- ja asiakaskomponentit sekä kielivalinta
- [x] Moduulin 3.4 luento (CSS & Tailwind CSS): CSS:n perusteet, Flexbox, Grid, Tailwind v4, Light/Dark Mode ja responsiivinen layout
- [x] Frontendin toteutussuunnitelma: reititys, komponenttijako, API-sopimus, i18n, teema ja vaiheet F0–F6
- [x] F0 – Projektin runko: Next.js 16, React 19, TypeScript `strict`, Tailwind CSS v4 ja npm-skriptit
- [x] F1 – Design system, layout, teema ja i18n-runko: semanttiset värit, `dark`-variantti, yläpalkki, mobiilivalikko, kielivalitsin, teemakytkin ja `useSyncExternalStore`-pohjaiset asetukset
- [x] F2 – Kurssikirjasto: palvelinkomponentin datahaku, `Suspense`, kurssikortit, kielimerkinnät, edistymismerkki, tyhjä tila, virhetila ja `error.tsx`
- [x] F3 - Kurssin etusivu ja edistyminen: palvelinpuolen kurssihaku, `CourseHeader`, `ModuleList`, `CourseProgressPanel`, `ContinueButton`, `?lang=`-ratkaisu ja 404-tila
- [x] F4 – Oppituntinäkymä ja lohkot: palvelinpuolen oppituntihaku, moduulivälilehdet, sivupalkki, lohko-renderöijä, optimistinen suoritusmerkintä ja edellinen/seuraava-navigaatio
- [x] F5 – Kielivalinta, teema ja viimeistely
- [x] F6 – Laadunvarmistus ja dokumentointi: TC-01…TC-07 (9/9 Edge/CDP-tarkistusta), Lighthouse (97–98 / 100 / 100 / 100), saavutettavuuskorjaukset, README:t ja commit `a3c44e6`
- [x] F7 – Playwright E2E -testaus: 9 testiä (TC-01…TC-07 + E2E-08…E2E-09), testidatan eristys, npm-komennot ja GitHub Actions -työnkulku
- [x] Testaus (paikallinen QA, Lighthouse ja vastuulliset näyttöleveydet)
- [ ] Julkaisu pilviympäristöön (v2.0): deploy GitHubista Azureen (Azure VM `cashsense_rg`, Docker-backend + frontend)
- [ ] Kuvien, videoiden ja erilaisten dokumenttien tuen varmistaminen ja käyttöönotto (skeema, assetit, renderöinti)
- [ ] Äänen ja puheen tunnistuksen selvitys ja demo: puheentunnistus oppitunneilla sekä videoiden ääniraidan litterointi (esim. YouTube)
- [ ] Teams- ja Zoom-litterointien tuonnin selvitys järjestelmään
- [ ] Tulevaisuuden ominaisuuksien käyttöliittymien visuaalinen demoaminen verkkosivulla (mockupit ilman toiminnallisuutta): kurssin luonti AI-professorilla, osallistujahallinta, hallintapaneeli, kirjautuminen, kurssitodistukset, media ja litterointien tuonti. Kurssin luonnin demo valmis materiaalirepon kansiossa `kurssinluontimalli/` (etusivu + hallintamalli oikean paneelin välilehtineen); app-sivujen toteutus ja muut kohteet kesken.
- [ ] Ympäristön teknologioiden kartoitus demokurssien pohjaksi (Python/FastAPI, Next.js/React, Docker, CI/CD, testaus, Azure)
- [ ] Teknologiademokurssien luonti MVP-versioon: muunna luentomateriaali kurssimuotoon hubin putken kautta (lähteet → luonnokset → tarkistus → hyväksyntä → JSON → vienti)

!!! note "Muistiinpanot – Vaihe 6"

    - Backendin nykytila: versio `0.2.0`, reitit `GET /api/courses/{course_id}`, `GET /api/courses/{course_id}/lessons/{lesson_id}?lang=fi|en`, `GET /api/progress/{course_id}` sekä `POST` / `DELETE /api/progress/{course_id}/{lesson_id}`.
    - Testit ajetaan komennolla `python -m pytest backend/tests -q` sovellusrepositorion juuressa. Testit käyttävät väliaikaista `tmp_path`-tiedostoa, joten ne eivät muuta oikeaa `data/progress.json`-tiedostoa.
    - Moduuli 2.2 on valmis: luento sisältää kertauskysymysten mallivastaukset ja `requirements.txt`-riippuvuudet on korjattu (`httpx2`, `httpcore2`, `truststore`). Muutos on pushattu committiin `b3ee797`.
    - Testitapaukset TC-08…TC-12 on päivitetty ja backendin testisarja kattaa nyt 16 testiä. Edistymisen `POST` ja `DELETE` validoivat nyt myös oppitunnin olemassaolon ja palauttavat `404`, jos oppituntia ei löydy kurssista.
    - Avoin kohta: `last_accessed_lesson` ei nollaudu `DELETE`-pyynnössä. Ratkaistaan, kun päätetään, tarkoittaako kenttä viimeksi katsottua vai viimeksi suoritettua oppituntia.
    - Moduulin 3.1 luento (JavaScript & TypeScript) on kirjoitettu: perusteet, asynkronisuus, `fetch`, TypeScript-tyypit ja backendin skeemoja vastaavat rajapintatyypit.
    - Moduulin 3.2 luento (React-komponentit & tila) on kirjoitettu: komponentit, propsit, `useState`, `useEffect`, custom hookit ja lohko-renderöijä.
    - Moduulin 3.3 luento (Next.js & reititys) on kirjoitettu: App Router, dynaamiset reitit, layoutit, palvelin- ja asiakaskomponentit sekä kielivalinnan suunnittelu.
    - Moduulin 3.4 luento (CSS & Tailwind CSS) on kirjoitettu: CSS:n perusteet, box model, Flexbox, Grid, Tailwind CSS v4, semanttiset värimuuttujat, Light/Dark Mode, FOUC:n esto ja responsiivinen kolmiportainen layout.
    - Moduulin 3.4 luento suosittelee MVP-versioon Tailwind v4:ää, luokkapohjaista `dark`-varianttia ja `localStorage`-muistiin tallennettua teemaa.
    - Frontendin toteutussuunnitelma on kirjoitettu tiedostoon `03-frontend-react-nextjs/05-toteutussuunnitelma-frontend.md`. Se määrittelee reitit, komponenttijaon, API-sopimuksen, i18n-ratkaisun, teeman ja vaiheet F0–F6.
    - F0 on valmis: `frontend/` sisältää Next.js 16.4.6 -projektin (React 19.3.0, TypeScript `strict`, Tailwind CSS 4.3.3 Turbopack-integraatiolla). `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi, ja kehityspalvelin vastaa osoitteessa `http://localhost:3000`.
    - Backendin terveystarkistus `GET /api/health` vastasi `{"status":"ok","content_dir_exists":true}`.
    - F1 on valmis: `app/globals.css` määrittelee semanttiset värimuuttujat ja luokkapohjaisen `dark`-variantin. Yläpalkki, mobiilivalikko, kielivalitsin, teemakytkin, siirtymälinkki sekä `Button`-, `ProgressBar`- ja `Callout`-komponentit on toteutettu. `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi.
    - F1:n aikana React 19:n lint-sääntö `react-hooks/set-state-in-effect` esti `setState`-kutsut efektin rungossa. Kielten ja teeman tallennettu arvo luetaan nyt `useSyncExternalStore`-hookilla (`lib/preferences.ts`), jolloin hydraatio pysyy turvallisena ilman efektin sisäistä tilan asetusta.
    - `AppHeader` on asiakaskomponentti, koska se käyttää kielikontekstia. Teemakuvakkeet vaihtuvat CSS:n `dark:`-variantilla, joten ensimmäinen renderöinti ei riipu Reactin teematilasta.
    - F2 on valmis: etusivu hakee kurssit palvelinkomponentissa `GET /api/courses`-reitistä ja käärii dynaamisen haun `Suspense`-rajaan. Kurssikortti näyttää otsikon, kuvauksen, kielet, arvioidun keston, edistymisen ja linkin kurssin etusivulle.
    - F2:n aikana Reactin lint-sääntö `react-hooks/error-boundaries` esti JSX:n rakentamisen `try/catch`-lohkossa. Datan haku ja virheen käsittely erotettiin niin, että JSX rakennetaan vasta lohkon jälkeen.
    - `CourseCard` ja `CourseLibraryIntro` ovat asiakaskomponentteja, koska ne valitsevat tekstin kielikontekstista. `CourseGrid` pysyy palvelinkomponenttina. `CourseProgressBadge` hakee edistymisen asiakaspuolella ja päivittyy ilman sivun uudelleenlatausta.
    - Next.js 16:n `app/error.tsx` käyttää `retry`-propia. Virhetila testattiin sekä backendin ollessa sammutettuna että erillisellä mock-palvelimella, joka palautti tyhjän kurssilistan.
    - F3 on valmis: kurssin etusivu hakee metatiedot palvelinkomponentissa `GET /api/courses/{course_id}`-reitistä ja käärii dynaamisen haun `Suspense`-rajaan. `CourseHeader` ja `ModuleList` näyttävät kurssin otsikon, kuvauksen, moduulit ja oppitunnit. `CourseProgressPanel` hakee edistymisen asiakaspuolella ja `ContinueButton` valitsee seuraavan oppitunnin.
    - F3:n aikana kurssin opetuskieli ratkaistiin `?lang=`-parametrista ja pudotettiin tuntemattoman arvon kohdalla `course.default_language`-kieleen. Käyttöliittymän kieli pysyy erillisenä React-kontekstin asiana.
    - F3:n 404-tila testattiin selaimen DOMista. `notFound()` pitää striimauksen alettua HTTP-tilana `200`, renderöi `Kurssia ei löytynyt` -näkymän ja lisää `noindex`-metatagin. Tämä on Next.js:n dokumentoitu käyttäytyminen, ei virhe.
    - `CourseHeader` ja `ModuleList` pysyvät palvelinkomponentteina. Käyttöliittymän pienet tekstit renderöidään `TranslatedText`-asiakaskomponentilla, jotta kielikontekstia voidaan käyttää ilman koko komponentin muuttamista asiakaskomponentiksi.
    - Avoin kohta: `last_accessed_lesson` päivittyy toistaiseksi vain `POST`-pyynnössä, ei oppituntia katsottaessa. Lisäksi kenttä ei nollaudu `DELETE`-pyynnössä. Molemmat ratkaistaan backendin yhteydessä.
    - F4 on valmis: oppituntinäkymä hakee oppitunnin palvelinkomponentissa `?lang=`-parametrilla, renderöi `ModuleTabs`-, `LessonSidebar`-, `LessonBlocks`- ja `LessonActions`-komponentit sekä tukee `heading`-, `paragraph`-, `table`- ja `callout`-lohkoja.
    - F4:n aikana `ContentBlock.type` laajennettiin merkkijonoksi backendin `str`-skeeman mukaisesti. Tuntemattomat lohkot ohitetaan tuotannossa ja näytetään kehityksessä huomautuksena.
    - `LessonSidebar` on palvelinkomponentti ja saa edistymisen palvelimelta, joten suoritusmerkit ovat oikein ensimmäisessä renderöinnissä. Mobiilissa sivupalkki avautuu `<details>`-elementistä.
    - `LessonActions` päivittää suoritusmerkinnän optimistisesti, palauttaa tilan virheessä ja kutsuu onnistumisen jälkeen `router.refresh()`-funktiota. Edellinen/seuraava-navigaatio ylittää moduulirajat ja huomioi kurssin rajat.
    - Jos oppitunnilta puuttuu valittu kieliversio, sivu yrittää kurssin oletuskieltä ja näyttää `Callout`-varoituksen. Tämä testattiin väliaikaisesti poistamalla englanninkielinen tiedosto ja palauttamalla se testin jälkeen.
    - F4:n 404-tila testattiin selaimen DOMista sekä kehitys- että tuotantoversiossa. Tuntematon oppitunti ja tuntematon kurssi oppitunti-URLissa renderöivät `Oppituntia ei löytynyt` -näkymän ja `noindex`-metatagin; HTTP-tila pysyy striimauksen alettua `200`.
    - Suoritusmerkinnän klikkaus testattiin headless-Edgellä CDP:n kautta: optimistinen päivitys, `router.refresh()` ja sivupalkin päivittyminen toimivat. `progress.json` palautettiin alkuperäiseen tilaan ja SHA-256 säilyi.
    - F4:n jälkeen `npm run lint`, `npm run typecheck`, `npm run build` ja backendin 16 `pytest`-testiä menevät läpi.
    - F5 on valmis: kurssin kielivalitsin vaihtaa `?lang=`-parametrin, tallentaa valinnan avaimella `course-language:<courseId>` ja palauttaa sen hydraation jälkeen, kun URL:ssa ei ole kieliparametria.
    - `CourseLanguageSelector` ja `CourseLanguageSync` sijaitsevat `components/courses/`-hakemistossa, koska sama valitsin näytetään kurssin etusivulla ja oppituntinäkymässä. Suunnitelman tiedostopuu päivitettiin vastaamaan toteutusta.
    - Käyttöliittymän kieli ja kurssin opetuskieli pysyvät erillisinä: yläpalkin kielivalitsin vaihtaa käyttöliittymän tekstit, kun taas kurssin kielivalitsin vaihtaa oppituntisisällön. Tuntematon tai kurssilta puuttuva `?lang=` ei ylikirjoita tallennettua valintaa.
    - Murupolku lisättiin kurssin etusivulle ja oppituntinäkymään. Viimeinen taso merkitään `aria-current="page"`-attribuutilla, ja moduuliosioilla on ankkurit `id="module-<moduleId>"` sekä `scroll-mt-24`, jotta linkki ei jää kiinteän yläpalkin alle.
    - Juureen lisättiin `app/loading.tsx` sekä `CourseGridSkeleton`- ja `CourseLibrarySkeleton`-komponentit. Kurssin ja oppitunnin `loading`-, `error`- ja `not-found`-tiedostot viimeisteltiin.
    - F5:n 12 Edge/CDP-tarkistusta menivät läpi: kielivalinta ja URL, `localStorage`, tallennetun kielen palautus, kielten erillisyys, tuntematon `?lang=`, murupolku ja ankkurit, teeman pysyvyys, kontrastit, näppäimistöfokus, 404-näkymät ja konsolin puhtaus. Kontrastisuhteet ovat vähintään 6,29:1 sekä vaaleassa että tummassa teemassa.
    - Backendin sammuttua kurssisivu näytti virhetilan ja uudelleenyrityspainikkeen. `progress.json` säilyi muuttumattomana. Backendin 16 `pytest`-testiä pysyivät vihreinä, koska F5 ei muuttanut backendia.
    - F6 on valmis: `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi. Edge/CDP-ajossa 9/9 tarkistusta meni läpi: TC-01…TC-07, näyttöleveydet 375 / 768 / 1024 / 1440 pikseliä ja konsolin puhtaus.
    - Lighthouse (13.6.0, Edge): kurssikirjasto 97 / 100 / 100 / 100 ja oppituntisivu 98 / 100 / 100 / 100 (suorituskyky / saavutettavuus / hyvät käytännöt / SEO).
    - Lighthouse-havainnot korjattiin: `frontend/app/icon.svg`-favicon, kielipainikkeiden saavutettava nimi vastaa näkyvää tekstiä (`FI` / `EN`), kurssikortin ylimääräinen `aria-label` poistettiin ja oppituntisisältöön lisättiin `lang`-attribuutti.
    - `data/progress.json` palautettiin testiajon jälkeen ja sen SHA-256 säilyi arvossa `C727E61B…`.
    - F6:n muutokset commitoitiin ja pushattiin `main`-haaraan (commit `a3c44e6`).
    - F7 on valmis: Playwright asennettiin frontendiin ja yhdeksän E2E-testiä kattavat polut TC-01…TC-07 sekä virhetilanteet E2E-08…E2E-09. Kaksi peräkkäistä ajoa tuottivat tuloksen 9/9, ja ajo kesti noin 10 sekuntia.
    - Testidata eristettiin lisäämällä backendin `DATA_DIR`-asetukseen `LEARNING_PLATFORM_DATA_DIR`-ympäristömuuttuja. Playwright käyttää `.e2e-data/`-hakemistoa, joten oikean `data/progress.json`-tiedoston SHA-256 säilyi arvossa `C727E61B…`.
    - Playwright käynnistää backendin porttiin 8100 ja frontendin porttiin 3000. `npm run test:e2e`, `test:e2e:ui` ja `test:e2e:report` lisättiin `package.json`-tiedostoon.
    - E2E-havainnot: murupolun ja moduulivälilehden samanniminen linkki rajattiin navigaation nimen perusteella; moduulin otsikko tarkennettiin muotoon `1. Lauseen perusrakenteet ja sanajärjestys`; teematesti ei oleta vaaleaa lähtötilaa.
    - CI-putki `.github/workflows/e2e.yml` ajaa E2E-testit pushissa ja pull requestissa sekä tallentaa HTML-raportin artefaktina.
    - F8 on valmis: CI-putki koottiin yhteen `.github/workflows/ci.yml`-työnkulkuun. Jobit ovat `Backend tests`, `Frontend checks`, `E2E tests`, `API tests (Newman)` ja `CI success`. Vanha `e2e.yml` poistettiin, joten E2E-testejä ei ajeta kahteen kertaan.
    - Postman-kokoelma sisältää 14 pyyntöä ja 52 testiä. Paikallinen ajo onnistui 14/14 kahdesti, ja CI:ssä Newman käyttää `.postman-data/`-hakemistoa sekä JUnit-raporttia.
    - `next typegen` lisättiin typecheck-skriptiin, koska Next.js:n `PageProps`- ja `LayoutProps`-tyypit syntyvät vasta generoinnissa. Ilman tätä tyhjä `.next`-hakemisto rikkoi CI:n.
    - Koontijobin toiminta varmistettiin tahallisella vialla: backend-testin epäonnistuminen sai `CI success` -jobin epäonnistumaan ja E2E- sekä API-jobit jäivät väliin. Testihaara poistettiin.
    - CORS-asetus luetaan nyt `LEARNING_PLATFORM_CORS_ORIGINS`-ympäristömuuttujasta. Oletusarvo säilyttää paikallisen kehityksen, ja kolme uutta `pytest`-testiä kattaa oletukset, listan siistimisen ja CORS-otsakkeen. Testisarja kattaa nyt 52 testiä.
    - Branch protection -sääntö on dokumentoitu, mutta sen käyttöönotto on manuaalinen vaihe GitHubin asetuksissa (`Settings → Branches`), koska `gh` ei ole kirjautunut.
    - Frontend on MVP-valmis. Jäljellä on jatkokehitystä: `last_accessed_lesson`-kentän elinkaari, kurssikielen tallennus backendiin, kuva- ja videolohkot sekä pilvijulkaisu ja pysyvä tallennus (F9).
    - F9-toteutussuunnitelma on laadittu: tallennusrajapinta, SQLite- ja PostgreSQL-toteutukset, JSON-migraatio, Docker- ja julkaisukonfiguraatio, savutesti sekä rollback-ohje. Julkaisuvaihtoehdot ovat Vercel + Render + Supabase (0 €), AWS ja Azure (100 $ krediitit).
    - F9.1 on valmis: `backend/storage.py` sisältää `ProgressRepository`-rajapinnan sekä SQLite-, PostgreSQL- ja JSON-toteutukset. Oletustallennus on SQLite, ja vanha `data/progress.json` tuodaan automaattisesti ensimmäisellä käytöllä. Commit `f59ea28`, CI-ajo `47047025616` 5/5 vihreä, `pytest` 27/27 ja E2E 9/9.
    - F9.2 on valmis: `backend/migrate_progress.py` validoi JSON-datan Pydantic-mallilla, tukee `--dry-run`-tilaa ja on idempotentti. Rikkinäinen JSON ei kirjoita tietokantaan mitään. JSON-varatie testataan API-tasolla. Commit `bc1efd4`, CI-ajo `47048781911` 5/5 vihreä, `pytest` 42/42, E2E 9/9 ja Newman 52/52.
    - F9.3 on valmis: `psycopg`-ajuri, `normalize_database_url`-apufunktio ja kahdeksan PostgreSQL-integraatiotestiä. CI:n backend-job käyttää `postgres:16`-palvelucontaineriä ja tallentaa erillisen `pytest-postgres-report`-artefaktin. Commit `d0074c2`, CI-ajo `47049917845` 5/5 vihreä, `pytest` 44/44 + 8 ohitettua ilman testitietokantaa (yhteensä 52 testiä), E2E 9/9 ja Newman 52/52.
    - F9.4 on valmis: `Dockerfile` paketoi backendin ja kurssisisällöt, `render.yaml` toimii toimittajariippumattomana julkaisupohjana, `.env.example` dokumentoi ympäristömuuttujat ja `scripts/smoke_test.py` tarkistaa health-, kurssilista- ja edistymisreitit. CI rakentaa Docker-kuvan, käynnistää kontin ja ajaa savutestin. Commit `5f463f7`, CI-ajo `47242860595` 5/5 vihreä, `pytest` 44/44 + 8 ohitettua, E2E 9/9 ja Newman 52/52.
    - F9.5 on valmis: `docs/05-testaus-ja-julkaisu/julkaisu.md` sisältää julkaisun esivalmistelut, ympäristömuuttujat, vaihtoehdot A/B/C, savutestin, versioinnin ja rollback-ohjeen. Versio `v1.0.0-rc.1` tagitettiin committiin `22d49a5`. `mkdocs build --strict` ja traceability (37 navigaatiopolkua, 20 luentoa) läpäisivät. Commit `b292f49`, CI-ajo `47244886601` 5/5 vihreä.
    - F9.6 valmisteltu: `docs/05-testaus-ja-julkaisu/pilvijulkaisun-manuaali.md` sisältää klikkauskohtaiset ohjeet Supabase → Render → Vercel -polkuun sekä AWS- ja Azure-varavaihtoehtoihin. Varsinainen julkaisu ja savutestin kirjaaminen odottavat käyttäjän pilvitilejä ja salaisuuksia.
    - Avoin kohta: F9.6 eli varsinainen pilvijulkaisu vaatii käyttäjän tilit ja salaisuudet valittuun pilveen (Vercel + Render + Supabase, AWS tai Azure). Azure VM on hankittu (`cashsense_rg`, Sweden Central); käyttöönotto ja deploy GitHubista ovat seuraava vaihe — katso [Azure-asennusohje](07-kaytto-ja-asennus/azure-asennus.md).

---

## Väliselvitys 5.12.2026

Tämä kirjaus kokoaa projektin tilanteen yhteen paikkaan. Se on tilannekuva eikä uusi tehtävälista. Päivitä kirjausta, kun F9.6, docs-julkaisu tai jokin avoin kohta etenee.

### Kokonaiskuva

| Alue | Tila | Huomio |
| :--- | :--- | :--- |
| Vaatimusmäärittely, arkkitehtuuri ja UX | 🟢 Valmis | Docs-sivusto kattaa vaiheet 0–7 |
| Backend (FastAPI, SQLite/PostgreSQL, JSON-varatie) | 🟢 Valmis | 52 testiä dokumentoitu |
| Frontend (Next.js, React, Tailwind) | 🟢 Valmis | F0–F7, Lighthouse 97–98 / 100 / 100 / 100 |
| CI-putki (pytest, lint, typecheck, build, E2E, Newman) | 🟢 Valmis | `CI success` -koontijobi |
| Dokumentaatio ja opetusmateriaali | 🟢 Valmis | 20 luentoa, 42 nav-polkua, build `--strict` OK |
| Käyttö- ja asennusohje sekä kurssin luontipromptit | 🟢 Valmis | Osio 7, commit `06b0748` |
| F9.1–F9.5 (tallennus, migraatio, PostgreSQL, Docker, julkaisuohje) | 🟢 Valmis | Tag `v1.0.0-rc.1` |
| F9.6 pilvijulkaisu | 🟡 Valmisteltu | Azure VM hankittu (`cashsense_rg`); deploy GitHubista seuraavaksi |
| Docs-repon GitHub-julkaisu | 🟢 Valmis | GitHub + Pages käytössä |

### Repojen tila

| Repo | Haara | Uusin commit | Remote | Huomio |
| :--- | :--- | :--- | :--- | :--- |
| Docs | `main` | `06b0748` (34 committia ennen tätä kirjausta) | Ei remotea | `mkdocs.yml` muokattu työpuussa |
| App | `main` | `b292f49` | `origin/main` synkassa | Tag `v1.0.0-rc.1` osoittaa committiin `22d49a5` |

Docs-repon kaikki committit ovat vain paikallisella levyllä. Jos kone hajoaa, dokumentaatio katoaa. Tämä on tällä hetkellä suurin yksittäinen riski.

### Avoimet työt: vaatii käyttäjän toimenpiteitä

| # | Tehtävä | Estää | Tarvitaan |
| :--- | :--- | :--- | :--- |
| 1 | F9.6: Supabase → Render → Vercel -julkaisu | Lopullinen `v1.0.0` | Tilit, salaisuudet ja julkiset URLit |
| 2 | Julkaisun savutesti ja tulosten kirjaus | Release-hyväksyntä | Julkaistu backend-URL |
| 3 | Docs-repon vieminen GitHubiin | Docs-sivuston julkaisu ja varmuuskopio | Repon URL |
| 4 | Branch protection (`CI success`) | Yhdistämisen pakkovalvonta | GitHub UI tai `gh auth login` |
| 5 | Docs-sivuston julkaisu (esim. GitHub Pages) | Julkinen dokumentaatiosivu | Remote ja Pages-asetus |

`gh` ei ole kirjautunut, joten CI-ajojen nykytilaa ei voi tarkistaa tästä ympäristöstä.

### Avoimet työt: paikalliset siivoukset

| # | Kohde | Kuvaus |
| :--- | :--- | :--- |
| 6 | `mkdocs.yml` | Paikalliset muutokset `Wireframes` ja `6. Toteutus` commitoimatta |
| 7 | `content-modules/.../fi/01-perusrakenteet/f.txt` | Tyhjä 0 tavun jääntetiedosto app-repossa |
| 8 | App-haara `test/ci-trigger-f94` | Paikallinen testihaara, ei pushattu; voi poistaa |

### Avoimet työt: tekniset kohdat

| # | Kohde | Nykytila |
| :--- | :--- | :--- |
| 10 | `last_accessed_lesson` -kentän elinkaari | Ei nollaudu `DELETE`-pyynnössä ja päivittyy vain `POST`-pyynnössä |
| 11 | Kuva- ja videolohkot | Mallinnettu skeemaan, mutta ei tuettu renderöinnissä |
| 12 | Kurssikielen tallennus backendiin | Valinta tallentuu vain selaimen `localStorage`-muistiin |
| 13 | Sisältö | 1 kurssi, 1 moduuli ja 1 oppitunti; suomenkielinen versio on 2 lohkon stub, englanti on täydempi |
| 14 | Paikallinen Docker, `vercel`, `render` ja `flyctl` | Puuttuvat; Docker-validointi tapahtuu vain CI:ssä |
| 15 | Julkinen demo | Ei vielä olemassa, koska F9.6 on kesken |

### Tarkistusten tila

| Tarkistus | Tulos |
| :--- | :--- |
| `mkdocs build --strict` | ✅ OK |
| Traceability | ✅ 42 nav-polkua, 20 luentoa, 0 puuttuvaa |
| Docs `git diff --check` | ✅ OK |
| Docs työpuu | Vain `mkdocs.yml` muokattu |
| App työpuu | ✅ Puhdas, `main` = `origin/main` |
| `data/progress.json` SHA-256 | Säilytettävä arvossa `C727E61B…` |

### Suositeltu järjestys

1. Committoi `mkdocs.yml`-muutokset, jotta työpuu on ehjä.
2. Luo docs-repolle GitHub-remote ja pushaa kaikki committit.
3. Suorita F9.6: Supabase, Render ja Vercel sekä savutesti.
4. Kirjaa savutestin tulos ja luo lopullinen `v1.0.0`-tagi.
5. Siivoa pienet kohteet: `f.txt` ja testihaara.
6. Päätä `last_accessed_lesson` -logiikka ja toteuta kuva- ja videolohkot seuraavassa iteraatiossa.
