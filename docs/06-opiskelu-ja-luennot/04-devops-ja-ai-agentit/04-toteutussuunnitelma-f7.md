# Toteutussuunnitelma – Vaihe F7 (Playwright E2E -testaus)

## 1. Tavoite

Automatisoidaan F6-vaiheessa manuaalisesti läpikäydyt käyttöliittymäpolut (TC-01…TC-07) Playwright-testeillä, eristetään testidata oikeasta `data/progress.json`-tiedostosta ja liitetään testiajo osaksi projektin komentoja ja CI-putkea.

Tavoitteena ei ole kattaa koko sovellusta E2E-testeillä vaan luoda luotettava **savutesti** (*smoke test*) seitsemälle kriittiselle käyttäjäpolulle sekä kahdelle virhepolulle. Yksityiskohtainen logiikka testataan edelleen `pytest`-testeillä.

## 2. Laajuus

### Mukana

1. Playwrightin asennus frontend-projektiin ja `playwright.config.ts`-tiedosto.
2. Testidatahakemiston eristäminen ympäristömuuttujalla.
3. TC-01…TC-07 -testit omiin `*.spec.ts`-tiedostoihin jaettuna.
4. Kaksi virhepolkutestiä: olematon kurssi ja olematon oppitunti.
5. Apufunktio edistymisen nollaamiseen API-kutsulla.
6. `npm run test:e2e`-, `test:e2e:ui`- ja `test:e2e:report`-komennot.
7. GitHub Actions -työnkulku E2E-testeille.
8. Dokumentaation päivitys: testitapaukset, testausraportti, README, osaamismatriisi ja TODO.

### Ei mukana tässä vaiheessa

1. Visuaalinen regressiotestaus (*visual regression*).
2. Firefox- ja WebKit-selainten rinnakkaiset projektit.
3. Mobiilinäkymän erilliset testit.
4. Suorituskykytestit (Lighthouse ajetaan edelleen erikseen).
5. Backendin omien testien siirtäminen Playwrightin alle.

Nämä voidaan toteuttaa myöhemmin vaiheessa F8 tai osana v2.0-julkaisua.

## 3. Arkkitehtuuri ja tiedostorakenne

Testit sijoitetaan frontend-projektin alle, koska Playwright asennetaan sinne ja se käyttää samaa Node-ympäristöä.

    frontend/
      playwright.config.ts          # Testiajon asetukset
      tests/
        library.spec.ts             # TC-01
        course.spec.ts              # TC-02, TC-03
        lesson.spec.ts              # TC-04, TC-05
        preferences.spec.ts         # TC-06, TC-07
        not-found.spec.ts           # Virhepolut
        support/
          progress.ts               # API-apufunktiot testidatan nollaamiseen
      playwright-report/            # HTML-raportti (ei versionhallintaan)
      test-results/                 # Trace- ja kuvakaappaustiedostot (ei versionhallintaan)

Testit jaetaan aiheen mukaan, ei testitapauksen numeron mukaan. Näin tiedosto pysyy luettavana myös silloin, kun testejä lisätään. Jokaisen testin otsikkoon kirjoitetaan testitapauksen tunniste, esimerkiksi `test("TC-05: suoritusmerkintä säilyy päivityksen jälkeen", ...)`.

### Testidatan eristäminen

Nykyinen backend lukee ja kirjoittaa aina tiedostoa `data/progress.json`. E2E-testit eivät saa muuttaa tätä tiedostoa, koska se on kehittäjän oikea paikallinen tila ja sen muuttuminen tekisi testeistä epäjohdonmukaisia.

Ratkaisu on pieni backend-muutos: datahakemisto luetaan ympäristömuuttujasta, jonka oletusarvo on nykyinen polku.

    # backend/main.py
    import os
    from pathlib import Path

    # Datahakemisto voidaan ohittaa ympäristömuuttujalla.
    # Oletusarvo säilyttää nykyisen käyttäytymisen.
    DATA_DIR = Path(
        os.environ.get(
            "LEARNING_PLATFORM_DATA_DIR",
            str(BASE_DIR / "data"),
        )
    )

Playwrightin `webServer` käynnistää backendin omalla datahakemistolla:

    env: {
        LEARNING_PLATFORM_DATA_DIR: "../.e2e-data",
    }

Hakemisto lisätään `.gitignore`-tiedostoon. Näin testiajo ei koske oikeaan `progress.json`-tiedostoon lainkaan.

Lisäksi jokainen edistymistä käsittelevä testi nollaa lähtötilan eksplisiittisesti. Se tehdään `tests/support/progress.ts`-tiedoston apufunktiolla, joka kutsuu backendin `DELETE`-reittiä. Funktio on idempotentti: 404-vastaus ei ole virhe, koska merkintää ei silloin ollut.

    // tests/support/progress.ts
    import { APIRequestContext } from "@playwright/test";

    // Backend pyörii E2E-ajossa portissa 8100.
    const API_URL = "http://localhost:8100";

    // Poistaa oppitunnin suoritusmerkinnän ennen testiä.
    // 404 on hyväksyttävä: silloin merkintää ei ollut valmiiksi.
    export async function resetLessonProgress(
        request: APIRequestContext,
        courseId: string,
        lessonId: string,
    ): Promise<void> {
        const response = await request.delete(
            `${API_URL}/api/progress/${courseId}/${lessonId}`,
        );

        if (response.status() !== 200 && response.status() !== 404) {
            throw new Error(
                `Edistymisen nollaus epäonnistui: ${response.status()}`,
            );
        }
    }

## 4. Playwright-konfiguraatio

Konfiguraatio käynnistää sekä backendin että frontendin. Frontend saa backendin osoitteen ympäristömuuttujasta, jotta testiajo ei ole riippuvainen `.env.local`-tiedostosta.

    import { defineConfig, devices } from "@playwright/test";

    export default defineConfig({
        testDir: "./tests",
        fullyParallel: false,
        forbidOnly: !!process.env.CI,
        retries: process.env.CI ? 2 : 0,
        workers: process.env.CI ? 1 : undefined,
        reporter: [["html", { open: "never" }], ["list"]],
        use: {
            baseURL: "http://localhost:3000",
            trace: "on-first-retry",
            screenshot: "only-on-failure",
            video: "retain-on-failure",
        },
        projects: [
            {
                name: "chromium",
                use: { ...devices["Desktop Chrome"] },
            },
        ],
        webServer: [
            {
                command:
                    "../venv/Scripts/python.exe -m uvicorn main:app --host localhost --port 8100",
                cwd: "../backend",
                url: "http://localhost:8100/api/health",
                reuseExistingServer: !process.env.CI,
                timeout: 60_000,
                env: {
                    LEARNING_PLATFORM_DATA_DIR: "../.e2e-data",
                },
            },
            {
                command: "npm run dev",
                url: "http://localhost:3000",
                reuseExistingServer: !process.env.CI,
                timeout: 120_000,
                env: {
                    NEXT_PUBLIC_API_BASE_URL: "http://localhost:8100",
                },
            },
        ],
    });

Perustelut tärkeimmille valinnoille:

1. `workers: 1` CI:ssä, koska testit jakavat saman backend-instanssin ja saman datahakemiston. Rinnakkaisuus voidaan ottaa käyttöön myöhemmin, kun jokainen työntekijä saa oman datahakemistonsa.
2. `retries: 2` vain CI:ssä. Paikallisesti epävakaa testi pitää nähdä heti, ei peittää uudelleenyrityksellä.
3. `trace: "on-first-retry"` antaa täyden debug-nauhoituksen ilman, että jokainen ajo tuottaa suuria tiedostoja.
4. `reuseExistingServer` säästää aikaa paikallisessa kehityksessä, mutta CI:ssä käynnistetään aina puhtaat palvelimet.

## 5. Testitapaukset ja niiden automatisointi

Alla on jokaisen testin tarkka tarkoitus, lähtötila ja odotettu lopputulos. Locatorit rakennetaan roolin ja saavutettavan nimen varaan, kuten luennot 4.3 ohjeistavat.

### TC-01 Kurssikirjaston lataus (`library.spec.ts`)

Testi avaa `/`, odottaa otsikkoa `Kurssikirjasto` ja varmistaa, että kurssikortti `Fast English` näkyy linkkinä. Testi ei tarkista kortin ulkoasua vaan sen, että data tuli backendistä ja renderöityi.

### TC-02 Kurssin etusivun yhteenveto (`course.spec.ts`)

Testi klikkaa kurssikorttia ja varmistaa, että osoite on `/courses/fast-english-b1-c2`, otsikko `Moduulit` näkyy ja moduulin otsikko `1. Lauseen perusrakenteet ja sanajärjestys` on listassa.

### TC-03 Moduuli- ja sivupalkkinavigaatio (`course.spec.ts`)

Testi avaa kurssin etusivun, klikkaa oppituntilinkkiä ja varmistaa, että osoite vaihtuu oppituntiin `/lessons/01-01`. Tämän jälkeen varmistetaan, että navigaation `Moduulit` sisällä oleva moduulivälilehti on merkitty aktiiviseksi (`aria-current="page"`) ja että sivupalkin oppituntilinkki `Sanajärjestys` on näkyvissä.

### TC-04 Lohkopohjaisen sisällön esitys (`lesson.spec.ts`)

Testi avaa englanninkielisen oppitunnin `?lang=en`, jossa on otsikko-, kappale-, taulukko- ja vinkkilaatikkolohko. Testi varmistaa, että sisältöalueella `#main-content` on `h1`-otsikko, taulukko ja teksti `Key Rule`. Näin varmistetaan, että lohkot renderöityvät oikeassa järjestyksessä ja oikealla kielellä.

### TC-05 Suorituksen kuittaus ja pysyvyys (`lesson.spec.ts`)

Testi nollaa edistymisen, avaa oppitunnin, klikkaa `Merkitse suoritetuksi`, odottaa painikkeen vaihtumista tekstiksi `Poista suoritusmerkintä`, päivittää sivun ja varmistaa, että tila säilyi. Lopuksi tila nollataan uudelleen, jotta testi ei jätä jälkeä.

### TC-06 Kielivalinta (`preferences.spec.ts`)

Testi vaihtaa käyttöliittymän kielen painikkeella `EN` ja varmistaa, että otsikko vaihtuu muotoon `Course Library`. Testi tarkistaa myös, että valinta säilyy sivun päivityksen jälkeen `localStorage`-muistin ansiosta.

### TC-07 Vaalea ja tumma tila (`preferences.spec.ts`)

Testi lukee `html`-elementin nykyisen tilan, klikkaa teemakytkintä ja varmistaa, että tila vaihtui vastakkaiseksi. Tämän jälkeen sivu päivitetään ja tila tarkistetaan uudelleen. Testi ei oleta vaaleaa lähtötilaa, koska käyttöjärjestelmä voi pyytää tummaa teemaa.

### Virhepolut (`not-found.spec.ts`)

Testi 1: avaa olematon kurssi `/courses/olematon-kurssi` ja varmistaa, että sivu näyttää tekstin `Kurssia ei löytynyt` ja linkin takaisin kurssikirjastoon.

Testi 2: avaa olematon oppitunti `/courses/fast-english-b1-c2/lessons/99-99` ja varmistaa, että sivu näyttää tekstin `Oppituntia ei löytynyt`.

Molemmat testit varmistavat, että Next.js:n `not-found.tsx`-tiedostot ja backendin 404-vastaukset keskustelevat oikein.

### Yhteenveto

| Tunniste | Tiedosto | Testin ydin | Tila |
| :--- | :--- | :--- | :--- |
| TC-01 | `library.spec.ts` | Kurssikirjasto renderöi kurssin | Suunniteltu |
| TC-02 | `course.spec.ts` | Kurssin etusivu ja moduulit | Suunniteltu |
| TC-03 | `course.spec.ts` | Moduulivälilehti ja sivupalkki | Suunniteltu |
| TC-04 | `lesson.spec.ts` | Sisältölohkot ja kieliversio | Suunniteltu |
| TC-05 | `lesson.spec.ts` | Suoritusmerkintä ja pysyvyys | Suunniteltu |
| TC-06 | `preferences.spec.ts` | Käyttöliittymän kieli ja pysyvyys | Suunniteltu |
| TC-07 | `preferences.spec.ts` | Teema ja pysyvyys | Suunniteltu |
| E2E-08 | `not-found.spec.ts` | Olematon kurssi | Suunniteltu |
| E2E-09 | `not-found.spec.ts` | Olematon oppitunti | Suunniteltu |

Yhteensä yhdeksän testiä.

## 6. Komennot ja raportit

`frontend/package.json`-tiedostoon lisätään kolme komentoa:

    "test:e2e": "playwright test",
    "test:e2e:ui": "playwright test --ui",
    "test:e2e:report": "playwright show-report"

Normaali ajo:

    npm run test:e2e

Interaktiivinen debug-ajo:

    npm run test:e2e:ui

HTML-raportin avaaminen:

    npm run test:e2e:report

Raportit ja trace-tiedostot jäävät versionhallinnan ulkopuolelle. `.gitignore`-tiedostoon lisätään:

    .e2e-data/
    playwright-report/
    test-results/

## 7. CI-putki

Sovellusrepositorioon lisätään `.github/workflows/e2e.yml`. Työnkulku ajetaan jokaisesta `main`-haaran pushista ja jokaisesta pull requestista.

    name: E2E tests

    on:
        push:
            branches: [main]
        pull_request:

    jobs:
        e2e:
            runs-on: ubuntu-latest
            timeout-minutes: 20
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                - uses: actions/setup-python@v5
                  with:
                      python-version: "3.11"
                - name: Asenna Python-riippuvuudet
                  run: pip install -r backend/requirements.txt
                - name: Asenna frontend-riippuvuudet
                  run: npm ci
                  working-directory: frontend
                - name: Asenna Playwright-selain
                  run: npx playwright install --with-deps chromium
                  working-directory: frontend
                - name: Aja E2E-testit
                  run: npm run test:e2e
                  working-directory: frontend
                - uses: actions/upload-artifact@v4
                  if: always()
                  with:
                      name: playwright-report
                      path: frontend/playwright-report/
                      retention-days: 7

Huomioita:

1. `webServer`-komento käyttää Windows-polkaa `../venv/Scripts/python.exe`. CI:ssä käytetään Linuxia, joten konfiguraatioon tarvitaan alusta valinta: Windowsilla `venv/Scripts/python.exe`, muilla `venv/bin/python`. Tämä tehdään pienellä apufunktiolla konfiguraatiotiedostossa.
2. Backendin riippuvuudet asennetaan järjestelmän Pythoniin, ei virtuaaliympäristöön, jotta CI-komento pysyy yksinkertaisena.
3. Raportti ladataan aina, myös epäonnistuneesta ajosta.

## 8. Hyväksymiskriteerit

Vaihe F7 on valmis, kun kaikki seuraavat ehdot täyttyvät.

1. `npm run test:e2e` ajaa yhdeksän testiä ja kaikki menevät läpi.
2. Testit menevät läpi myös toisella peräkkäisellä ajolla ilman käsin tehtyjä siivouksia.
3. Oikean `data/progress.json`-tiedoston SHA-256-tiiviste ei muutu testiajon aikana.
4. Testiajo ei vaadi, että kehittäjä käynnistää palvelimet käsin.
5. `npm run lint`, `npm run typecheck` ja `npm run build` menevät edelleen läpi.
6. HTML-raportti syntyy ja trace-tiedosto tallentuu epäonnistuneesta testistä.
7. CI-työnkulku on versionhallinnassa ja sen rakenne on tarkistettu.
8. Dokumentaatio on päivitetty: testitapaukset, testausraportti, README ja osaamismatriisi.

## 9. Toteutusjärjestys

Vaihe jaetaan viiteen pienempään osaan, jotta jokainen muutos on tarkistettavissa erikseen.

| Osavaihe | Sisältö | Tarkistus |
| :--- | :--- | :--- |
| F7.1 | Playwright-asennus, konfiguraatio ja datahakemiston eristys | `npx playwright test --list` |
| F7.2 | TC-01…TC-04 | `npm run test:e2e` |
| F7.3 | TC-05…TC-07 ja virhepolut | `npm run test:e2e` |
| F7.4 | Komennot, `.gitignore`, CI-työnkulku | `npm run test:e2e` kahdesti |
| F7.5 | Dokumentaatio ja loppuraportti | `mkdocs build --strict`, traceability |

Jokaisen osavaiheen jälkeen ajetaan testit ja tarkistetaan, ettei mikään aiempi testi hajonnut. Näin vika paikantuu pieneen muutokseen eikä koko vaiheen loppuun.

## 10. Riskit ja niiden hallinta

| Riski | Vaikutus | Hallinta |
| :--- | :--- | :--- |
| Next.js:n ensimmäinen käännös kestää yli aikakatkaisun | Testi epäonnistuu turhaan | `webServer.timeout` 120 s ja `reuseExistingServer` paikallisesti |
| Testi muuttaa oikeaa `progress.json`-tiedostoa | Kehittäjän tila katoaa | Erillinen `LEARNING_PLATFORM_DATA_DIR` ja tiivisteen tarkistus |
| Locator hajoaa käännöksen mukana | Testi ei löydä elementtiä | Rooli ja vakaa nimi; kielikytkimessä `exact: true` |
| Portti 8100 on varattu | Palvelin ei käynnisty | Ennen ajoa tarkistetaan portti; CI:ssä puhdas ympäristö |
| Rinnakkaiset testit törmäävät samaan dataan | Satunnaiset epäonnistumiset | `workers: 1` E2E-ajossa |
| CI ja Windows eroavat poluissa | CI ei käynnisty | Alustakohtainen Python-polku konfiguraatiossa |

## 11. Dokumentaation päivitykset

1. `05-testaus-ja-julkaisu/testitapaukset.md`: uusi alaosio "Automaattiset E2E-testit (Playwright)" ja taulukko TC-01…TC-07 + E2E-08…E2E-09.
2. `05-testaus-ja-julkaisu/index.md`: F7-tulokset, testiajon kesto ja havainnot.
3. `06-opiskelu-ja-luennot/index.md`: osaamismatriisin rivi 4.3 → 🟢 ja tarkastuspisteen päivitys.
4. `docs/todo.md`: F7 valmiiksi ja seuraava vaihe näkyviin.
5. Sovellusrepositorion `README.md`: E2E-testien ajaminen ja vaadittavat palvelimet.
6. `mkdocs.yml`: tämän suunnitelman lisääminen naviin.

## 12. Toteutuksen tila

Suunnitelma toteutettiin 2.12.2026. Kaikki hyväksymiskriteerit täyttyvät.

| Osavaihe | Tila | Tulos |
| :--- | :--- | :--- |
| F7.1 Asennus, konfiguraatio ja datan eristys | 🟢 Valmis | `@playwright/test` asennettu, Chromium asennettu |
| F7.2 TC-01…TC-04 | 🟢 Valmis | Testit läpi |
| F7.3 TC-05…TC-07 ja virhepolut | 🟢 Valmis | Testit läpi |
| F7.4 Komennot, `.gitignore` ja CI | 🟢 Valmis | 9/9 kahdesti, noin 10 s |
| F7.5 Dokumentaatio | 🟢 Valmis | Testitapaukset, raportti, README, TODO |

Toteutuksen aikana korjattiin kaksi oletusta: murupolun ja moduulivälilehden samanniminen linkki rajattiin navigaation nimen perusteella, ja moduulin otsikko tarkennettiin vastaamaan `course.json`-tiedostoa. Lisäksi teematesti muutettiin vertaamaan tilaa ennen ja jälkeen klikkauksen, jotta käyttöjärjestelmän tumma teema ei riko testiä.

## 13. Seuraava askel

Kun tämä suunnitelma on hyväksytty, aloitetaan osavaiheesta F7.1: Playwrightin asennus, konfiguraatio ja testidatan eristys. Ennen koodausta varmistetaan, että backendin nykyiset 16 `pytest`-testiä menevät läpi, jotta lähtötila on todistetusti ehjä.
