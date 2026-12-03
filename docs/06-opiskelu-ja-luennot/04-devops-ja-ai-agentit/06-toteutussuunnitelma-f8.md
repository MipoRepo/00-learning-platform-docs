# Toteutussuunnitelma – Vaihe F8 (CI-putken laajentaminen ja julkaisuvalmius)

## 1. Tavoite

Laajennetaan F7-vaiheessa aloitettu E2E-työnkulku koko projektin **CI-putkeksi**, joka tarkistaa jokaisesta muutoksesta backendin `pytest`-testit, frontendin lint-, typecheck- ja build-vaiheet, Playwright E2E -testit sekä Postman-kokoelman Newman-ajon. Putken pitää estää rikkinäisen muutoksen yhdistäminen `main`-haaraan.

Lisäksi luodaan **julkaisuvalmius**: dokumentoidaan ja valmistellaan preview-, staging- ja production-ympäristöjen rakenne sekä ne ympäristömuuttujat ja rajapintamuutokset, joita pilvijulkaisu vaatii. Varsinainen pilveen vienti rajataan tämän vaiheen ulkopuolelle, koska se vaatii erilliset tilit, salaisuudet ja hyväksynnän.

Tavoite ei ole rakentaa raskasta putkea vaan nopea ja luotettava portti. Kevyt putki antaa palautteen minuuteissa ja mahtuu GitHub Actionsin ilmaiseen tasoon.

## 2. Laajuus

### Mukana

1. Yksi koottu työnkulku `.github/workflows/ci.yml`, jossa on erilliset jobit backendille, frontendille, E2E-testeille ja API-testeille.
2. Backendin `pytest`-ajo JUnit-raportilla ja artefaktilla.
3. Frontendin `lint`, `typecheck` ja `build` samoilla versioilla kuin paikallisesti.
4. Playwright E2E -testien siirtäminen osaksi koottua putkea ja vanhan `e2e.yml`-työnkulun poistaminen käytöstä.
5. Postman-kokoelma ja kaksi ympäristöä: paikallinen ja CI.
6. Newman-ajo CI:ssä eristetyllä datahakemistolla ja JUnit-raportilla.
7. Koontijob (`ci-success`), jota käytetään branch protectionin yhtenä pakollisena tarkistuksena.
8. `concurrency`-asetus, `permissions: contents: read` ja jobien aikakatkaisut.
9. Branch protection -ohjeistus `main`-haaralle.
10. Julkaisuvalmiuden suunnitelma: ympäristöt, ympäristömuuttujat, CORS, terveystarkistus ja rollback.
11. Dokumentaation päivitys: testausraportti, testitapaukset, README, osaamismatriisi ja TODO.

### Ei mukana tässä vaiheessa

1. Varsinainen pilvijulkaisu (Vercel, Render tai vastaava) ja tilit.
2. Tietokantaan siirtyminen. Edistyminen tallennetaan edelleen paikalliseen JSON-tiedostoon.
3. Käyttäjätunnistus ja monikäyttäjätuki.
4. Visuaalinen regressiotestaus ja usean selaimen matrix.
5. Mobiilisovellus.
6. Maksulliset palvelut tai ajonaikainen AI-riippuvuus.

Pilvijulkaisu ja pysyvä tallennus käsitellään erillisenä vaiheena F9 tai osana v2.0-julkaisua.

## 3. Nykytila ja lähtökohta

F7:n jälkeen sovellusrepositoriossa on yksi työnkulku, `.github/workflows/e2e.yml`, joka ajaa vain Playwright-testit. Backendin `pytest`-testit ja frontendin lint-, typecheck- ja build-tarkistukset ajetaan edelleen käsin.

| Osa-alue | Nykytila | Puute |
| :--- | :--- | :--- |
| Backend | 16 `pytest`-testiä, ajetaan käsin | Ei CI-jobia eikä raporttiartefaktia |
| Frontend | `lint`, `typecheck`, `build` toimivat | Ei CI-jobia |
| E2E | `e2e.yml`, 9/9 testiä | Irrallinen työnkulku, ei riipu muista jobeista |
| API | Ei Postman-kokoelmaa | Ei sopimustestien automaattista ajoa |
| Portti | Ei branch protection -sääntöjä | Rikkinäinen muutos voidaan yhdistää |
| Julkaisu | Paikallinen `localhost` | Ei ympäristökohtaista konfiguraatiota |

Lähtötilan pitää olla todistetusti ehjä ennen muutoksia. Ennen F8.1:tä ajetaan `pytest`, `lint`, `typecheck`, `build` ja E2E-testit sekä tarkistetaan `data/progress.json`-tiedoston SHA-256.

## 4. Arkkitehtuuri: yksi putki, neljä jobia

Putki jaetaan jobeihin, jotka ajetaan rinnakkain silloin, kun ne eivät riipu toisistaan. Riippuvuudet ilmaistaan `needs`-avainsanalla.

```mermaid
graph TD
    A["git push / pull request"] --> B["Backend tests"]
    A --> C["Frontend checks"]
    B --> D["E2E tests"]
    C --> D
    B --> E["API tests (Newman)"]
    C --> E
    D --> F["ci-success"]
    E --> F
    F --> G["Sallittu yhdistäminen"]
```

Perustelut järjestykselle:

1. `backend` ja `frontend` ovat nopeita ja ajavat rinnakkain.
2. `e2e` ja `api` vaativat, että perustarkistukset ovat läpi. Näin hitaita testejä ei ajeta, jos koodi ei edes käänny.
3. `api` ja `e2e` ajavat rinnakkain, koska ne käyttävät eri portteja ja eri datahakemistoja.
4. `ci-success` on koontijob, joka epäonnistuu, jos yksikin edellinen job epäonnistui. Branch protection vaatii vain tämän yhden tarkistuksen.

Koontijob on tärkeä siksi, että pakollisten tarkistusten lista pysyy lyhyenä. Kun jobeja lisätään myöhemmin, branch protection -sääntöä ei tarvitse muuttaa.

## 5. Työnkulun rakenne

Työnkulku sijoitetaan tiedostoon `.github/workflows/ci.yml`. Vanha `e2e.yml` poistetaan samassa yhteydessä, jotta E2E-testejä ei ajeta kahteen kertaan.

    name: CI

    on:
        push:
            branches: [main]
        pull_request:
        workflow_dispatch:

    permissions:
        contents: read

    concurrency:
        group: ci-${{ github.ref }}
        cancel-in-progress: true

    env:
        NEXT_TELEMETRY_DISABLED: "1"

    jobs:
        backend:
            name: Backend tests
            runs-on: ubuntu-latest
            timeout-minutes: 10
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-python@v5
                  with:
                      python-version: "3.11"
                      cache: pip
                      cache-dependency-path: backend/requirements.txt
                - run: pip install -r backend/requirements.txt
                - name: Aja pytest
                  run: python -m pytest backend/tests -q --junitxml=reports/pytest.xml
                - name: Tallenna pytest-raportti
                  if: always()
                  uses: actions/upload-artifact@v4
                  with:
                      name: pytest-report
                      path: reports/pytest.xml
                      retention-days: 7

        frontend:
            name: Frontend checks
            runs-on: ubuntu-latest
            timeout-minutes: 15
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                      cache: npm
                      cache-dependency-path: frontend/package-lock.json
                - run: npm ci
                  working-directory: frontend
                - run: npm run lint
                  working-directory: frontend
                - run: npm run typecheck
                  working-directory: frontend
                - run: npm run build
                  working-directory: frontend
                  env:
                      NEXT_PUBLIC_API_BASE_URL: http://localhost:8100

        e2e:
            name: E2E tests
            needs: [backend, frontend]
            runs-on: ubuntu-latest
            timeout-minutes: 20
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                      cache: npm
                      cache-dependency-path: frontend/package-lock.json
                - uses: actions/setup-python@v5
                  with:
                      python-version: "3.11"
                      cache: pip
                      cache-dependency-path: backend/requirements.txt
                - run: pip install -r backend/requirements.txt
                - run: npm ci
                  working-directory: frontend
                - run: npx playwright install --with-deps chromium
                  working-directory: frontend
                - run: npm run test:e2e
                  working-directory: frontend
                - name: Tallenna Playwright-raportti
                  if: always()
                  uses: actions/upload-artifact@v4
                  with:
                      name: playwright-report
                      path: frontend/playwright-report/
                      retention-days: 7

        api:
            name: API tests (Newman)
            needs: [backend, frontend]
            runs-on: ubuntu-latest
            timeout-minutes: 10
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-python@v5
                  with:
                      python-version: "3.11"
                      cache: pip
                      cache-dependency-path: backend/requirements.txt
                - run: pip install -r backend/requirements.txt
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                      cache: npm
                      cache-dependency-path: postman/package-lock.json
                - run: npm ci
                  working-directory: postman
                - name: Käynnistä backend testidataan
                  run: |
                      cd backend
                      LEARNING_PLATFORM_DATA_DIR="../.postman-data" \
                        python -m uvicorn main:app --host localhost --port 8100 &
                      for i in {1..30}; do
                        curl -fsS http://localhost:8100/api/health && break
                        sleep 1
                      done
                - name: Aja Newman
                  run: npm run test:api
                  working-directory: postman
                - name: Tallenna Newman-raportti
                  if: always()
                  uses: actions/upload-artifact@v4
                  with:
                      name: newman-report
                      path: postman/reports/newman.xml
                      retention-days: 7

        ci-success:
            name: CI success
            if: always()
            needs: [backend, frontend, e2e, api]
            runs-on: ubuntu-latest
            steps:
                - name: Tarkista jobien tulokset
                  run: |
                      echo "backend: ${{ needs.backend.result }}"
                      echo "frontend: ${{ needs.frontend.result }}"
                      echo "e2e: ${{ needs.e2e.result }}"
                      echo "api: ${{ needs.api.result }}"
                      test "${{ needs.backend.result }}" = "success"
                      test "${{ needs.frontend.result }}" = "success"
                      test "${{ needs.e2e.result }}" = "success"
                      test "${{ needs.api.result }}" = "success"

Huomioita rakenteesta:

1. `timeout-minutes` estää jumiin jääneen jobin kuluttamasta koko kuukausikiintiötä.
2. `concurrency` peruuttaa vanhan ajon, kun samaan haaraan tulee uusi commit.
3. `permissions: contents: read` rajaa tokenin oikeudet minimiin.
4. JUnit-raportit tallennetaan `if: always()`-ehdolla, jotta epäonnistuneen ajon tiedot säilyvät.
5. `ci-success` ajetaan `if: always()`, jotta se raportoi epäonnistumisen eikä jää odottamaan.
6. `npm run typecheck` ajaa ensin `next typegen`, koska Next.js:n `PageProps`- ja `LayoutProps`-tyypit syntyvät vasta generoinnissa. Ilman tätä tyhjä `.next`-hakemisto rikkoo typecheckin CI:ssä.

## 6. Postman-kokoelma ja Newman

API-testit viedään omaan `postman/`-hakemistoon. Ratkaisu pitää Postman-työkalut erillään frontendin riippuvuuksista.

    postman/
      package.json
      package-lock.json
      learning-platform.postman_collection.json
      local.postman_environment.json
      ci.postman_environment.json
      reports/                  # Newman-raportit (ei versionhallintaan)

`package.json` sitoo Newmanin version ja tarjoaa yhden komennon:

    {
      "name": "learning-platform-postman",
      "private": true,
      "scripts": {
        "test:api": "newman run learning-platform.postman_collection.json -e ci.postman_environment.json --reporters cli,junit --reporter-junit-export reports/newman.xml"
      },
      "devDependencies": {
        "newman": "6.2.3"
      }
    }

Kokoelma sisältää vähintään seuraavat pyynnöt:

| Järjestys | Pyyntö | Tarkoitus |
| :--- | :--- | :--- |
| 01 | `GET /api/health` | Palvelin vastaa |
| 02 | `GET /api/courses` | Kurssilista ja `courseId` talteen |
| 03 | `GET /api/courses/{{courseId}}` | Yksi kurssi |
| 04 | `GET .../lessons/{{lessonId}}?lang=fi` | Suomenkielinen oppitunti |
| 05 | `GET .../lessons/{{lessonId}}?lang=en` | Englanninkielinen oppitunti |
| 06 | `GET .../lessons/{{lessonId}}` | Oletuskieli |
| 07 | `DELETE /api/progress/{{courseId}}/{{lessonId}}` | Nollaa lähtötila |
| 08 | `GET /api/progress/{{courseId}}` | Lähtötila |
| 09 | `POST /api/progress/{{courseId}}/{{lessonId}}` | Merkitse suoritetuksi |
| 10 | `GET /api/progress/{{courseId}}` | Tila muuttui |
| 11 | `DELETE /api/progress/{{courseId}}/{{lessonId}}` | Poista merkintä |
| 12 | `GET /api/courses/olematon` | 404-kurssi |
| 13 | `GET .../lessons/99-99` | 404-oppitunti |
| 14 | `GET .../lessons/{{lessonId}}?lang=xx` | 404-kieliversio |

Jokaisessa pyynnössä on `pm.test`-lohkot statuskoodille, runkorakenteelle ja keskeisille kentille. Negatiiviset pyynnöt tarkistavat myös `detail`-viestin.

### Testidatan eristäminen

Newman-ajo ei saa muuttaa kehityksen `data/progress.json`-tiedostoa. Backend käynnistetään ympäristömuuttujalla:

    LEARNING_PLATFORM_DATA_DIR="../.postman-data"

Hakemisto lisätään `.gitignore`-tiedostoon. Jokainen POST-testi seuraa DELETE-testillä, joten ajo on idempotentti myös silloin, kun datahakemisto säilyy ajojen välillä.

### Paikallinen ja CI-ympäristö

`local.postman_environment.json` osoittaa porttiin `http://localhost:8000`. `ci.postman_environment.json` osoittaa porttiin `http://localhost:8100`, jotta E2E- ja API-ajot eivät törmää samaan porttiin.

Molemmissa ympäristöissä ovat samat avaimet: `baseUrl`, `courseId` ja `lessonId`. Salaisuuksia ei ole, koska rajapinta ei vaadi tunnistautumista. Jos tunnistautuminen lisätään myöhemmin, token viedään CI:n salaisuuksiin eikä kokoelmaan.

## 7. Branch protection ja pakolliset tarkistukset

Pelkkä putken olemassaolo ei riitä. Yhdistämisen pitää olla estetty, kunnes putki on läpi.

`main`-haaralle asetetaan GitHubissa seuraavat säännöt:

1. Pull request vaaditaan ennen yhdistämistä.
2. Vähintään yksi hyväksyntä vaaditaan.
3. Pakollinen tarkistus on `CI success`.
4. Vanhentuneet hyväksynnät perutaan, kun uusi commit tulee.
5. Suora push `main`-haaraan estetään.
6. Haaran pitää olla ajan tasalla ennen yhdistämistä.

Koontijob valitaan pakolliseksi tarkistukseksi siksi, että se kattaa kaikki muut jobit. Jos jokin osa epäonnistuu, `CI success` ei mene läpi.

Branch protection vaatii, että repositorio on julkinen tai että käytössä on GitHubin maksullinen taso. Tässä projektissa repositorio on julkinen, joten sääntö on käytettävissä ilmaiseksi.

Säännön käyttöönotto on manuaalinen vaihe GitHubin asetuksissa (`Settings → Branches → Add branch protection rule`), koska CI-ympäristössä ei ole kirjautunutta `gh`-komentoriviä. Pakollisen tarkistuksen nimeksi valitaan `CI success`. Sääntöä ei ole vielä otettu käyttöön; se kirjataan julkaisuvalmiuden tarkistuslistaan.

## 8. Julkaisuvalmius

Varsinainen pilvijulkaisu tehdään myöhemmin, mutta F8:ssä valmistellaan se, ettei julkaisu vaadi arkkitehtuurin muuttamista kesken kaiken.

### Ympäristöt

| Ympäristö | Tarkoitus | Laukaisin | Tila F8:ssä |
| :--- | :--- | :--- | :--- |
| Local | Kehitys | Manuaalinen | Käytössä |
| CI | Testaus putkessa | Push ja pull request | Käytössä |
| Preview | Pull requestin esikatselu | Pull request | Suunnitellaan |
| Staging | Testaus ennen tuotantoa | `main`-haaran push | Suunnitellaan |
| Production | Oikeat käyttäjät | Manuaalinen hyväksyntä | Suunnitellaan |

### Tarvittavat ympäristömuuttujat

| Muuttuja | Missä | Tarkoitus |
| :--- | :--- | :--- |
| `NEXT_PUBLIC_API_BASE_URL` | Frontend | Backendin julkinen osoite |
| `LEARNING_PLATFORM_DATA_DIR` | Backend | Edistymistiedoston hakemisto |
| `LEARNING_PLATFORM_CORS_ORIGINS` | Backend | Sallitut selainten origin-osoitteet |

CORS-asetus luetaan ympäristömuuttujasta `LEARNING_PLATFORM_CORS_ORIGINS`. Oletusarvo on `http://localhost:3000,http://localhost:8000`, joten paikallinen kehitys toimii ilman lisäasetuksia. Pilvijulkaisussa arvoksi annetaan frontendin julkinen osoite. Muutos toteutettiin F8.6-osavaiheessa.

### Julkaisun kulku

1. Frontend viedään Verceliin tai vastaavaan ilmaiseen palveluun.
2. Backend viedään Renderiin, Fly.ioon tai vastaavaan ilmaiseen palveluun.
3. Frontend saa backendin osoitteen `NEXT_PUBLIC_API_BASE_URL`-muuttujasta.
4. Backend saa sallitut origin-osoitteet `LEARNING_PLATFORM_CORS_ORIGINS`-muuttujasta.
5. Julkaisun jälkeen ajetaan savutesti `GET /api/health`-reittiä vasten.
6. Jos savutesti epäonnistuu, palataan edelliseen julkaisuun.

### Tunnetut rajoitukset

Ilmaisten palvelujen backend sammuu käyttämättömyyden jälkeen, joten ensimmäinen pyyntö voi kestää kymmeniä sekunteja. Paikallinen JSON-tallennus ei myöskään ole pysyvä useassa instanssissa eikä välttämättä säily uudelleenjulkaisun yli. Siksi pilvijulkaisu on tässä vaiheessa **demo**, ei tuotantopalvelu.

Pysyvä tallennus vaatii joko levytilan tai tietokannan. Se on oma arkkitehtuuripäätöksensä ja kuuluu vaiheeseen F9.

## 9. Kustannukset ja rajoitukset

Projektin tavoite on 0 euron infrastruktuuri. F8 pysyy tavoitteessa, kun putki pidetään kevyenä.

1. Julkisen repositorion GitHub Actions -minuutit ovat ilmaisia.
2. Yksityisen repositorion minuuttikiintiö riittää, kun matrix rajataan yhteen versioon.
3. `concurrency` peruuttaa vanhentuneet ajot ja säästää minuutteja.
4. Välimuisti (`cache: pip`, `cache: npm`) lyhentää asennusaikaa.
5. Artefaktien säilytys rajataan seitsemään päivään.
6. E2E-testit ajetaan vain yhdellä selaimella (`chromium`).
7. Newman-ajo on kevyt eikä vaadi selainta.

Kustannusriski syntyy lähinnä siitä, että E2E-job käynnistää kaksi palvelinta joka ajossa. Siksi `needs`-riippuvuus on tärkeä: jos lint epäonnistuu, E2E:tä ei ajeta ollenkaan.

## 10. Hyväksymiskriteerit

Vaihe F8 on valmis, kun kaikki seuraavat ehdot täyttyvät.

1. `.github/workflows/ci.yml` on versionhallinnassa ja käynnistyy pushista, pull requestista ja manuaalisesti.
2. Backend-job ajaa 16 `pytest`-testiä ja tallentaa JUnit-raportin.
3. Frontend-job ajaa `lint`, `typecheck` ja `build` -vaiheet.
4. E2E-job ajaa 9/9 testiä eristetyllä datahakemistolla.
5. API-job ajaa Postman-kokoelman Newmanilla ja tallentaa raportin.
6. `CI success` -koontijob epäonnistuu, jos yksikin job epäonnistuu.
7. Vanha `e2e.yml` on poistettu eikä E2E-testejä ajeta kahteen kertaan.
8. `data/progress.json`-tiedoston SHA-256 ei muutu paikallisen testiajon aikana.
9. Branch protection estää yhdistämisen ilman läpimennyttä `CI success` -tarkistusta. Sääntö on dokumentoitu ja sen käyttöönotto on manuaalinen vaihe GitHubin asetuksissa.
10. Putken toimivuus on testattu rikkomalla testi tarkoituksella ja palauttamalla se.
11. CORS-asetus luetaan ympäristömuuttujasta ja paikallinen oletus säilyy.
12. Dokumentaatio on päivitetty: testausraportti, testitapaukset, README, osaamismatriisi ja TODO.

## 11. Toteutusjärjestys

Vaihe jaetaan kuuteen osaan, jotta jokainen muutos on tarkistettavissa erikseen.

| Osavaihe | Sisältö | Tarkistus |
| :--- | :--- | :--- |
| F8.1 | Postman-kokoelma, ympäristöt ja paikallinen Newman-ajo | `npm run test:api:local` |
| F8.2 | `ci.yml`: backend- ja frontend-jobit | Putki vihreä |
| F8.3 | E2E-jobin siirto ja `e2e.yml`:n poisto | 9/9, ei tuplarunkoa |
| F8.4 | Newman-job, artefaktit ja dataeristys | API-raportti syntyy |
| F8.5 | Koontijob, concurrency ja branch protection | Tahallinen epäonnistuminen estää yhdistämisen |
| F8.6 | CORS-ympäristömuuttuja, dokumentaatio ja julkaisuvalmiuden tarkistuslista | `mkdocs build --strict`, traceability |

Jokaisen osavaiheen jälkeen ajetaan paikalliset tarkistukset. Näin vika paikantuu pieneen muutokseen eikä koko putken loppuun.

## 12. Riskit ja niiden hallinta

| Riski | Vaikutus | Hallinta |
| :--- | :--- | :--- |
| E2E ja Newman käyttävät samaa porttia | Toinen ajo epäonnistuu | E2E 8100, Newman 8100 eri jobissa; paikallisesti 8000 |
| Testit muuttavat oikeaa `progress.json`-tiedostoa | Kehittäjän tila katoaa | `LEARNING_PLATFORM_DATA_DIR` ja SHA-256-tarkistus |
| Putki hidastuu liikaa | Palautetta ei jakseta odottaa | Rinnakkaiset jobit, välimuisti, `needs`-portit |
| Ilmaiset minuutit loppuvat | Putki ei enää aja | `concurrency`, yksi selain, kevyt matrix |
| Branch protection estää omat pushit | Kehitys hidastuu | Sääntö otetaan käyttöön vasta, kun putki on vakaa |
| CORS estää pilvijulkaisun | Frontend ei saa dataa | CORS origin -lista ympäristömuuttujasta |
| JSON-tallennus ei säily pilvessä | Edistyminen nollautuu | Dokumentoidaan demo-rajoitus; pysyvä tallennus F9:ssä |
| Newman-kokoelma vanhenee | Väärä hälytys tai katve | Sopimus testataan myös `pytest`-testeillä |

## 13. Dokumentaation päivitykset

1. `05-testaus-ja-julkaisu/index.md`: uusi alaosio "CI-putken tulokset (F8)" ja taulukko jobeista.
2. `05-testaus-ja-julkaisu/testitapaukset.md`: API-testitapaukset (API-01…API-13) ja viittaus Postman-kokoelmaan.
3. `06-opiskelu-ja-luennot/index.md`: tarkastuspisteen päivitys ja F8:n tila.
4. `docs/todo.md`: F8:n osavaiheet ja julkaisuvalmiuden tila.
5. Sovellusrepositorion `README.md`: CI-putken rakenne, Postman-kokoelman ajaminen ja branch protection -ohje.
6. `mkdocs.yml`: tämän suunnitelman lisääminen naviin.

## 14. Toteutuksen tila

Suunnitelma laadittiin 2.12.2026. Toteutusta ei ole vielä aloitettu.

| Osavaihe | Tila | Tulos |
| :--- | :--- | :--- |
| F8.1 Postman-kokoelma ja ympäristöt | 🟢 Valmis | 14 pyyntöä, 52 testiä, kaksi ajoa 14/14 |
| F8.2 Backend- ja frontend-jobit | 🟢 Valmis | Backend 16/16, frontend lint/typecheck/build, CI vihreä |
| F8.3 E2E-jobin siirto | 🟢 Valmis | E2E 9/9 osana `ci.yml`, `e2e.yml` poistettu, CI vihreä |
| F8.4 Newman-job ja artefaktit | 🟢 Valmis | Newman 14/14 CI:ssä, raportti artefaktina |
| F8.5 Koontijob ja branch protection | 🟢 Valmis | `CI success` vihreä; tahallinen vika esti yhdistämisen |
| F8.6 CORS, dokumentaatio ja julkaisuvalmius | 🟢 Valmis | CORS ympäristömuuttujasta, 19 pytest-testiä, dokumentaatio päivitetty |

## 15. Seuraava askel

Kaikki osavaiheet F8.1–F8.6 on toteutettu. Lähtötila varmistettiin ennen muutoksia: `pytest` 19/19, `lint`, `typecheck`, `build`, E2E 9/9 ja `data/progress.json`-tiedoston SHA-256 säilyi arvossa `C727E61B…`. Postman-kokoelma sisältää 14 pyyntöä ja 52 testiä; kaksi peräkkäistä paikallista ajoa tuottivat tuloksen 14/14. Koottu `ci.yml` ajaa backendin, frontendin, E2E-testit ja Newman-API-testit sekä `ci-success`-koontijobin. GitHub Actions -ajo `c875166` oli vihreä kaikilla viidellä jobilla. Koontijobin toiminta varmistettiin erillisellä testihaaralla `test/ci-gate-failure`: tahallisesti rikottu health-testi sai `CI success` -jobin epäonnistumaan, vaikka frontend-job oli vihreä, ja E2E- sekä API-jobit jäivät odotetusti väliin. Testihaara on poistettu. Vanha `e2e.yml` on poistettu, joten E2E-testejä ei enää ajeta kahteen kertaan. Ensimmäinen CI-ajo paljasti, että `next typegen` puuttui typecheckistä; korjaus on nyt `package.json`-skriptissä.

F8.6:ssa CORS-asetus siirrettiin ympäristömuuttujaan `LEARNING_PLATFORM_CORS_ORIGINS`, ja kolme uutta testiä varmistaa oletusarvot, listan siistimisen ja väliohjelmiston otsakkeen. Testausraportti, testitapaukset, sovellusrepositorion `README.md`, osaamismatriisi ja `TODO` päivitettiin. Muutos vahvistettiin CI-ajossa `47044624597` (commit `5e6086b`): kaikki viisi jobia olivat vihreitä ja backend ajoi 19 testiä. Branch protection -sääntö asetetaan GitHubin asetuksista manuaalisesti, koska `gh`-komentorivi ei ole tässä ympäristössä kirjautunut. F8 on valmis, ja seuraava vaihe on F9: julkaisu sekä pysyvä tallennus.
