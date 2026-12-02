# Luento 4.3: E2E-testaus & Playwright

* **Moduuli:** 4. DevOps, testiautomaatio ja AI
* **Liittyy sovelluksen osaan:** Koko käyttöliittymän toiminnallinen testaus: kurssikirjasto, kurssin etusivu, oppitunti, suoritusmerkintä, kielivalinta ja teema. Testit kohdistuvat samoihin polkuihin, jotka käytiin läpi manuaalisesti F6-vaiheessa (TC-01…TC-07).
* **Edellytys:** Luennot 3.1–3.4 (JavaScript, React, Next.js, CSS) sekä toteutettu frontend ja backend. Lisäksi on hyvä tuntea `pytest`-testauksen periaate luvusta 2.2.

---

## 1. Johdanto: Miksi yksikkötestit eivät riitä?

Olemme tähän mennessä testanneet sovellusta kahdella tavalla. Backendin `pytest`-testit (16 kappaletta) varmistavat, että JSON-tiedostot ovat kelvollisia, prosenttilaskenta toimii ja virhepolut palauttavat oikeat HTTP-tilakoodit. F6-vaiheessa kävimme lisäksi käsin läpi seitsemän toiminnallista testitapausta selaimessa.

Molemmissa on kuitenkin aukko. `pytest` ei tiedä, mitä selaimessa tapahtuu: se ei näe, renderöityykö taulukkolohko oikein, vaihtaako teemakytkin ulkoasua tai säilyykö suoritusmerkintä sivun päivityksen jälkeen. Manuaalinen testaus taas on hidasta, inhimillisesti virhealtista eikä suojaa regressioilta: kun seuraavassa vaiheessa muutamme komponenttia, kukaan ei automaattisesti huomaa, että jokin aiemmin toiminut polku hajosi.

**E2E-testaus** (*End-to-End testing*) sulkee tämän aukon. Siinä testi ohjaa oikeaa selainta, oikeaa frontendia ja oikeaa backendia samalla tavalla kuin ihminen käyttäisi sovellusta. Testi klikkaa, kirjoittaa, odottaa ja tarkistaa lopputuloksen. Jos jokin kerros pettää — komponentti, API tai tiedosto — testi epäonnistuu.

Tässä luennossa otamme käyttöön **Playwrightin**, joka on Microsoftin avoimen lähdekoodin selainautomaatiotyökalu. Se on tällä hetkellä yksi suosituimmista vaihtoehdoista, koska se tukee Chromiumia, Firefoxia ja WebKitia samalla API:lla, osaa odottaa elementtejä automaattisesti ja sisältää erinomaiset debug-työkalut.

---

## 2. Testipyramidi: mistä testauksen eri tasot muodostuvat?

Testausta on helpointa hahmottaa pyramidina. Mitä alemmas mennään, sitä nopeampia ja halvempia testit ovat, mutta sitä vähemmän ne tietävät järjestelmän kokonaisuudesta.

```mermaid
graph TD
    A["E2E-testit (Playwright) – hidas, kallis, koko järjestelmä"] --> B["Integraatiotestit – API + tiedostot"]
    B --> C["Yksikkötestit (pytest) – nopea, halpa, yksittäinen funktio"]
```

Pyramidin huippu on pieni ja terävä: E2E-testejä on vähän, mutta ne ovat arvokkaita, koska ne testaavat juuri niitä polkuja, joita käyttäjä oikeasti kulkee. Pohja on leveä: yksikkötestejä on paljon, ja ne antavat nopean palautteen heti koodia kirjoittaessa.

Käytännön sääntö on, että **jokaisella testitasolla pitää olla oma tehtävänsä**. Emme testaa Playwrightilla sitä, että prosenttilaskenta toimii 0/10 = 0 %. Se on jo `pytest`-testin asia. Playwrightilla testaamme sitä, että käyttäjä näkee oikean prosentin sivulla ja että merkintä säilyy.

| Taso | Työkalu | Mitä testataan | Nopeus |
| :--- | :--- | :--- | :--- |
| Yksikkö | `pytest` | Funktiot, skeemat, prosenttilaskenta | Sekunteja |
| Integraatio | `pytest` + `TestClient` | HTTP-reitit, JSON-tiedostot, virhekoodit | Sekunteja |
| E2E | Playwright | Selain, UI, API ja tallennus yhdessä | Kymmeniä sekunteja |

---

## 3. Miten Playwright toimii?

Playwright käynnistää selaimen niin sanotussa **headless**-tilassa eli ilman näkyvää ikkunaa. Se avaa sivun, suorittaa testikoodin mukaiset toiminnot ja tarkistaa väitteet. Testi voi myös ajaa selaimen näkyvästi, mikä on hyödyllistä debugatessa.

Playwright puhuu selaimen kanssa **CDP-protokollan** (*Chrome DevTools Protocol*) tai vastaavan kanavan kautta. Tämä on sama mekanismi, jota käytimme F6-vaiheessa Edge-selaimen ohjaamiseen. Ero on siinä, että nyt toiminnot on kirjoitettu tiedostoon ja ne voidaan toistaa milloin tahansa uudelleen.

Kaaviossa näkyy, miten testi kulkee järjestelmän läpi:

```mermaid
sequenceDiagram
    participant T as "Playwright-testi"
    participant B as "Selain (Chromium)"
    participant F as "Next.js frontend"
    participant A as "FastAPI backend"
    participant D as "JSON-tiedostot"

    T->>B: "page.goto('/')"
    B->>F: "HTTP-pyyntö"
    F->>A: "GET /api/courses"
    A->>D: "Lue course.json"
    D-->>A: "Kurssidata"
    A-->>F: "200 OK + JSON"
    F-->>B: "Renderöity sivu"
    T->>B: "expect(page.getByRole(...)).toBeVisible()"
    B-->>T: "Elementti löytyi"
```

Tärkeä yksityiskohta: Playwright ei lue Reactin sisäistä tilaa eikä kutsu komponentin funktioita. Se katsoo selaimen lopullista **DOM-rakennetta** (*Document Object Model*) ja käyttäjän näkemää sivua. Siksi E2E-testi on uskollinen sille, mitä käyttäjä kokee.

---

## 4. Asennus ja projektin rakenne

Playwright asennetaan frontend-projektiin kehitysriippuvuutena. Sovellusrepositorion juuresta komennot ovat:

    npm init playwright@latest

Asennus kysyy muutaman kysymyksen. Valitsemme TypeScriptin, testikansion nimeksi `tests` ja GitHub Actions -työnkulun vain, jos haluamme sen heti. Tämän jälkeen asennetaan vielä selaimet:

    npx playwright install

Pelkkä `npx playwright install` riittää Chromiumiin, mutta jos haluamme testata kaikilla selaimilla, komento on `npx playwright install --with-deps`. Windowsilla `--with-deps` ei ole tarpeen, koska järjestelmäkirjastoja ei tarvitse asentaa erikseen.

Asennus luo projektin juureen seuraavat tiedostot:

| Polku | Tehtävä |
| :--- | :--- |
| `playwright.config.ts` | Testiajon asetukset: selaimet, osoite, aikakatkaisut, raportit |
| `tests/` | Testitiedostot, esimerkiksi `tests/library.spec.ts` |
| `tests-examples/` | Playwrightin mukana tulevat esimerkit, jotka voi poistaa |
| `.github/workflows/playwright.yml` | Valmis CI-työnkulku, jos se valittiin asennuksessa |

Testit kirjoitetaan `.spec.ts`-päätteisillä tiedostoilla. Nimitys tulee sanasta *specification*: tiedosto määrittelee, miten järjestelmän pitää käyttäytyä.

---

## 5. Konfiguraatio: yksi tiedosto, kaikki ajotavat

`playwright.config.ts` on testiajon keskus. Se kertoo, missä selaimessa testit ajetaan, mistä osoitteesta sovellus löytyy ja mitä raportteja tuotetaan. Meidän projektissamme oleelliset kohdat ovat seuraavat:

    import { defineConfig, devices } from "@playwright/test";

    // Testit ajetaan paikallista Next.js-sovellusta vasten.
    // baseURL mahdollistaa lyhyet polut, kuten page.goto("/").
    export default defineConfig({
        testDir: "./tests",
        fullyParallel: true,
        forbidOnly: !!process.env.CI,
        retries: process.env.CI ? 2 : 0,
        reporter: [["html", { open: "never" }], ["list"]],
        use: {
            baseURL: "http://localhost:3000",
            trace: "on-first-retry",
            screenshot: "only-on-failure",
        },
        projects: [
            { name: "chromium", use: { ...devices["Desktop Chrome"] } },
        ],
        webServer: {
            command: "npm run dev",
            url: "http://localhost:3000",
            reuseExistingServer: !process.env.CI,
            timeout: 120_000,
        },
    });

Muutama kohta ansaitsee selityksen.

**`baseURL`** tekee testeistä lyhyitä ja siirrettäviä. Kun testissä kirjoitetaan `page.goto("/")`, Playwright täydentää osoitteen muotoon `http://localhost:3000/`. Jos sovellus joskus siirtyy toiseen osoitteeseen, muutos tehdään yhteen paikkaan.

**`webServer`** käynnistää frontendin automaattisesti ennen testejä ja sammuttaa sen jälkeen. Tämä on tärkeää, koska muuten testit vaatisivat, että kehittäjä muistaa käynnistää kaksi palvelinta käsin. `reuseExistingServer` sallii sen, että paikallisesti voimme pitää `npm run dev` -prosessin jo käynnissä.

**`trace: "on-first-retry"`** tallentaa trace-tiedoston vain, jos testi epäonnistuu ja se yritetään uudelleen. Tämä pitää normaalit ajot kevyinä mutta antaa täydellisen debug-nauhoituksen ongelmatilanteessa.

**`retries`** on paikallisesti nolla, koska haluamme nähdä epävakaat testit heti. CI-ympäristössä kaksi uudelleenyritystä on kohtuullinen kompromissi verkkoviiveiden varalta — mutta jos testi tarvitsee uudelleenyrityksen usein, se on merkki viasta, ei ominaisuudesta.

Playwright ei käynnistä backendia automaattisesti. Backend pitää olla käynnissä osoitteessa `http://localhost:8100`, tai `webServer`-lohkoon voi lisätä toisen palvelimen. Tässä projektissa pidetään backend erillään, koska sen käynnistys vaatii Python-virtuaaliympäristön.

---

## 6. Ensimmäinen testi: locator on testin silmät

Testin ydin on **locator** eli määrite, jolla elementti löydetään sivulta. Playwrightissa locator ei ole heti haettu elementti vaan resepti: "etsi tämä elementti, kun sitä tarvitaan". Tämä ratkaisee yhden selainautomaation klassisista ongelmista — sen, että elementtiä ei vielä ole olemassa sillä hetkellä, kun testi sitä kysyy.

Alla on yksinkertainen testi, joka avaa kurssikirjaston ja tarkistaa, että sivun otsikko ja kurssikortti näkyvät.

    import { test, expect } from "@playwright/test";

    // Jokainen testi alkaa puhtaalta sivulta.
    test("kurssikirjasto avautuu ja näyttää kurssin", async ({ page }) => {
        // Lyhyt polku täydentyy baseURL-asetuksesta.
        await page.goto("/");

        // Otsikko löytyy roolin ja nimen perusteella.
        await expect(
            page.getByRole("heading", { name: "Kurssikirjasto" }),
        ).toBeVisible();

        // Kurssikortti on linkki, jonka nimessä on kurssin otsikko.
        await expect(
            page.getByRole("link", { name: /Fast English/i }),
        ).toBeVisible();
    });

Testissä ei ole yhtään `sleep`-kutsua eikä käsin kirjoitettua odotusta. `expect(...).toBeVisible()` on **web-first assertion**: se odottaa automaattisesti, kunnes ehto täyttyy tai aikakatkaisu (oletuksena 5 sekuntia) umpeutuu. Tämä on Playwrightin tärkein suunnitteluperiaate.

---

## 7. Locator-strategiat: miten elementti kannattaa nimetä?

Locatorin valinta ratkaisee, kuinka kestävä testi on. Huono locator hajoaa heti, kun ulkoasua muutetaan. Hyvä locator kestää refaktoroinnin, koska se nojaa siihen, mitä käyttäjä näkee ja miten ruudunlukija elementin ymmärtää.

Playwright suosittelee seuraavaa tärkeysjärjestystä.

**Rooli ja saavutettava nimi** on paras vaihtoehto. `getByRole("button", { name: "Merkitse suoritetuksi" })` löytää painikkeen samalla tavalla kuin ruudunlukija. Jos tämä locator ei löydä elementtiä, se on usein merkki saavutettavuuspuutteesta — esimerkiksi painikkeelta puuttuu teksti tai `aria-label`.

**Label eli lomakekentän nimi** sopii syöttökentille: `getByLabel("Sähköposti")`.

**Teksti** sopii staattiselle sisällölle: `getByText("Ei kursseja vielä")`. Tekstiä kannattaa käyttää harkiten, koska käännökset ja muotoilut muuttuvat helposti.

**Testitunniste** `getByTestId("course-card")` on viimeinen keino. Se on vakaa, mutta se ei kerro mitään saavutettavuudesta eikä käyttäjän kokemuksesta. Sitä käytetään silloin, kun elementillä ei ole luontevaa roolia tai nimeä.

CSS-valitsimet ja XPath kannattaa jättää pois. `page.locator("div > div:nth-child(3) > button")` on tekninen osoite, joka hajoaa heti, kun DOM-rakenne muuttuu.

Vertailu konkretisoi asian:

| Locator | Kestävyys | Miksi |
| :--- | :--- | :--- |
| `getByRole("button", { name: "Seuraava" })` | Erinomainen | Nojaa käyttäjän näkemään nimeen ja rooliin |
| `getByLabel("Kurssin opetuskieli")` | Erinomainen | Nojaa lomakkeen saavutettavaan nimeen |
| `getByTestId("next-lesson")` | Hyvä | Vakaa, mutta ei kerro mitään käyttäjälle |
| `locator(".next-btn")` | Heikko | Hajoaa, jos luokkanimi vaihtuu |
| `locator("div:nth-child(3) > a")` | Erittäin heikko | Hajoaa lähes mistä tahansa muutoksesta |

Meidän sovelluksessamme käyttöliittymätekstit tulevat `lib/i18n.ts`-tiedostosta. Siksi testit kannattaa kirjoittaa suomeksi, koska oletuskieli on suomi. Jos testi vaihtaa kielen englanniksi, myös locatorin nimi vaihtuu — se on hyvä muistaa TC-06-testissä.

---

## 8. Odotukset, aikakatkaisut ja testidatan eristäminen

E2E-testin vaikein osa ei ole klikkaaminen vaan **odottaminen**. Verkkopyyntö voi kestää, React voi renderöidä uudelleen ja animaatio voi viivästyttää näkyvyyttä. Playwright hoitaa tämän kahdella mekanismilla.

Ensimmäinen on **auto-waiting**: toiminnot kuten `click()` odottavat, että elementti on näkyvissä, vakaa ja vastaanottaa klikkauksen. Toinen on **web-first assertion**: `expect`-kutsut odottavat ehdon täyttymistä. Siksi testissä ei koskaan tarvita `await page.waitForTimeout(2000)` -kutsua. Se on huono käytäntö, koska se hidastaa testiä ja tekee siitä epävarman molempiin suuntiin: joskus 2 sekuntia on liian vähän, joskus turhaan liikaa.

Toinen tärkeä asia on **testidatan eristäminen**. Suoritusmerkintä tallentuu backendin `data/progress.json`-tiedostoon. Jos testi merkitsee oppitunnin suoritetuksi ja jättää sen siihen, seuraava ajo alkaa eri tilasta ja testi voi olla epäjohdonmukainen. Ratkaisuja on kolme.

Ensimmäinen on siivota tila testin lopussa: klikata merkintä pois tai kutsua `DELETE`-rajapintaa. Toinen on antaa testille oma backend-instanssi, joka käyttää väliaikaista datahakemistoa — sama idea kuin `pytest`-testien `tmp_path`. Kolmas on käyttää Playwrightin `request`-kontekstia suoraan API-kutsuihin tilan nollaamiseen ennen testiä.

Alla on esimerkki, jossa tila nollataan API-kutsulla ennen testiä. Tämä on nopea ja luotettava tapa.

    import { test, expect } from "@playwright/test";

    // Nollataan edistyminen ennen testiä, jotta lähtötila on aina sama.
    test.beforeEach(async ({ request }) => {
        await request.delete(
            "http://localhost:8100/api/progress/fast-english-b1-c2/01-01",
        );
    });

    test("suoritusmerkintä säilyy sivun päivityksen jälkeen", async ({
        page,
    }) => {
        await page.goto("/courses/fast-english-b1-c2/lessons/01-01");

        // Painike löytyy saavutettavan nimen perusteella.
        await page
            .getByRole("button", { name: "Merkitse suoritetuksi" })
            .click();

        // Odotetaan, että painike vaihtuu merkinnän poistamiseen.
        await expect(
            page.getByRole("button", { name: "Poista suoritusmerkintä" }),
        ).toBeVisible();

        // Päivitetään sivu ja varmistetaan, että tila tuli backendistä.
        await page.reload();

        await expect(
            page.getByRole("button", { name: "Poista suoritusmerkintä" }),
        ).toBeVisible();
    });

Testi on hyvä esimerkki siitä, miksi E2E-testaus on arvokasta: se tarkistaa samanaikaisesti komponentin tilan, optimistisen päivityksen, backendin tallennuksen ja sivun uudelleenlatauksen. Yksikään yksikkötesti ei kata tätä ketjua.

---

## 9. Testitapaukset TC-01…TC-07 Playwrightina

F6-vaiheen manuaaliset testitapaukset voidaan nyt kirjoittaa uudelleen koodiksi. Alla on jokaisesta ydinpolusta lyhyt esimerkki. Tarkoitus ei ole kopioida kaikkea sellaisenaan vaan näyttää, miten testitapaus muuttuu automaatioksi.

**TC-01 Kurssikirjaston lataus.** Testi avaa etusivun ja varmistaa, että kurssikortti renderöityy.

    test("TC-01: kurssikirjasto näyttää kurssin", async ({ page }) => {
        await page.goto("/");
        await expect(
            page.getByRole("heading", { name: "Kurssikirjasto" }),
        ).toBeVisible();
        await expect(page.getByRole("link", { name: /Fast English/i }))
            .toBeVisible();
    });

**TC-02 Kurssin etusivun yhteenveto.** Testi klikkaa kurssikorttia ja tarkistaa, että kurssin sivu ja moduulit avautuvat.

    test("TC-02: kurssin etusivu näyttää moduulit", async ({ page }) => {
        await page.goto("/");
        await page.getByRole("link", { name: /Fast English/i }).click();
        await expect(page).toHaveURL(/\/courses\/fast-english-b1-c2$/);
        await expect(
            page.getByRole("heading", { name: "Moduulit" }),
        ).toBeVisible();
    });

**TC-03 Moduuli- ja sivupalkkinavigaatio.** Testi valitsee moduulin ja siirtyy sivupalkin kautta oppitunnille.

    test("TC-03: moduulivälilehti avaa oppitunnin", async ({ page }) => {
        await page.goto("/courses/fast-english-b1-c2");

        // Moduulivälilehti on linkki, ei ARIA-välilehti.
        await page
            .getByRole("link", { name: /Perusrakenteet/i })
            .click();
        await expect(page).toHaveURL(/\/lessons\/01-01/);

        // Sivupalkin oppituntilinkki on näkyvissä samalla sivulla.
        await expect(
            page.getByRole("link", { name: /Sanajärjestys/i }).first(),
        ).toBeVisible();
    });

**TC-04 Lohkopohjaisen sisällön esitys.** Testi tarkistaa, että otsikko, kappale, taulukko ja vinkkilaatikko renderöityvät järjestyksessä.

    test("TC-04: oppitunnin lohkot renderöityvät", async ({ page }) => {
        // Englanninkielisessä oppitunnissa on taulukko ja vinkkilaatikko.
        await page.goto(
            "/courses/fast-english-b1-c2/lessons/01-01?lang=en",
        );

        // Sisältöalue on div#main-content, ei <main>-elementti.
        const content = page.locator("#main-content");

        await expect(
            content.getByRole("heading", { level: 1 }),
        ).toBeVisible();
        await expect(content.getByRole("table")).toBeVisible();
        await expect(content.getByText("Key Rule")).toBeVisible();
    });

**TC-05 Suorituksen kuittaus ja pysyvyys.** Tämä on edellisen luvun esimerkki: klikkaus, tilan vaihtuminen, sivun päivitys ja tilan säilyminen.

**TC-06 Kielivalinta.** Testi vaihtaa käyttöliittymän kielen ja tarkistaa, että tekstit vaihtuvat. Huomaa, että locatorin nimi vaihtuu kielen mukana.

    test("TC-06: käyttöliittymän kieli vaihtuu", async ({ page }) => {
        await page.goto("/");
        await page.getByRole("button", { name: "EN", exact: true }).click();
        await expect(
            page.getByRole("heading", { name: "Course Library" }),
        ).toBeVisible();
    });

**TC-07 Vaalea ja tumma tila.** Testi klikkaa teemakytkintä ja varmistaa, että `html`-elementin luokka tai väri muuttuu.

    test("TC-07: teema vaihtuu ja säilyy", async ({ page }) => {
        await page.goto("/");

        const html = page.locator("html");
        const toggle = page.getByRole("button", {
            name: "Vaihda vaalea tai tumma teema",
        });

        // Lähtötila voi olla tumma, jos käyttöjärjestelmä pyytää sitä.
        // Siksi tarkistetaan nykytila eikä oleteta vaaleaa teemaa.
        const wasDark = await html.evaluate((element) =>
            element.classList.contains("dark"),
        );

        await toggle.click();

        // Odotetaan, että luokka on vaihtunut vastakkaiseksi.
        await expect
            .poll(() =>
                html.evaluate((element) =>
                    element.classList.contains("dark"),
                ),
            )
            .toBe(!wasDark);

        // Päivityksen jälkeen valinnan pitää säilyä.
        await page.reload();
        await expect
            .poll(() =>
                html.evaluate((element) =>
                    element.classList.contains("dark"),
                ),
            )
            .toBe(!wasDark);
    });

Nämä seitsemän testiä muodostavat **savutestin** (*smoke test*): nopean tarkistuksen siitä, että sovelluksen tärkeimmät polut toimivat. Ne eivät korvaa manuaalista tutkimista eivätkä visuaalista tarkistusta, mutta ne estävät vakavimmat regressiot joka kerta, kun koodia muutetaan.

---

## 10. Debuggaus: trace viewer, UI mode ja codegen

E2E-testin epäonnistuminen voi johtua monesta asiasta: väärä locator, hidas verkkoyhteys, puuttuva backend tai todellinen bugi. Playwright antaa kolme työkalua, jotka tekevät selvittämisestä huomattavasti helpompaa kuin konsolilokien tuijottaminen.

**Trace viewer** on tärkein. Kun testi epäonnistuu, Playwright tallentaa trace-tiedoston, joka sisältää kuvakaappaukset jokaisesta vaiheesta, DOM-tilanteen, verkkopyynnöt ja konsolilokit. Tiedoston voi avata komennolla:

    npx playwright show-trace test-results/.../trace.zip

Näkymässä voi kelata testiä eteenpäin vaihe vaiheelta ja katsoa, miltä sivu näytti juuri ennen epäonnistumista. Tämä on usein nopein tapa löytää syy.

**UI mode** on interaktiivinen testiajoympäristö. Se näyttää testit listana, ajaa ne ja päivittää tuloksen reaaliajassa. Sitä voi käyttää myös niin, että testi pysähtyy jokaiseen vaiheeseen ja näyttää locatorin sivulla.

    npx playwright test --ui

**Codegen** nauhoittaa käyttäjän toiminnot ja generoi niistä testikoodia. Se on hyvä tapa oppia locatorien kirjoittamista, mutta tuotettu koodi kannattaa siistiä käsin: nauhoitus tuottaa usein liian tarkkoja valitsimia.

    npx playwright codegen http://localhost:3000

Näiden lisäksi yksittäisen testin voi ajaa näkyvässä selaimessa:

    npx playwright test tests/library.spec.ts --headed

---

## 11. CI-putki: testit osaksi jokaista muutosta

Paikallinen testiajo on hyödyllinen, mutta E2E-testien todellinen arvo syntyy vasta, kun ne ajetaan automaattisesti jokaisesta muutoksesta. Silloin regressio havaitaan ennen kuin se päätyy käyttäjälle.

Tyypillinen GitHub Actions -työnkulku tekee seuraavat askeleet:

1. Tarkistaa repositorion ja asentaa Noden.
2. Asentaa frontendin riippuvuudet komennolla `npm ci`.
3. Asentaa Playwrightin selaimet.
4. Käynnistää backendin ja frontendin.
5. Ajaa testit komennolla `npx playwright test`.
6. Tallentaa HTML-raportin ja trace-tiedostot artefaktina.

Alla on yksinkertaistettu esimerkki. Huomaa, että salaisuudet ja ympäristömuuttujat kannattaa pitää GitHubin salaisuuksissa, ei tiedostossa.

    name: Playwright tests

    on:
        push:
            branches: [main]
        pull_request:

    jobs:
        test:
            runs-on: ubuntu-latest
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                - run: npm ci
                  working-directory: frontend
                - run: npx playwright install --with-deps
                  working-directory: frontend
                - run: npx playwright test
                  working-directory: frontend
                - uses: actions/upload-artifact@v4
                  if: always()
                  with:
                      name: playwright-report
                      path: frontend/playwright-report/

Kohdat `if: always()` ja artefaktin lataus ovat tärkeitä. Ilman niitä epäonnistuneen ajon raportti katoaa, eikä vikaa voi tutkia jälkikäteen.

CI:ssä kannattaa myös harkita **rinnakkaisuutta**. Playwright jakaa testit automaattisesti usealle työntekijälle (*worker*), mutta jaettu backend ja jaettu `progress.json` voivat aiheuttaa törmäyksiä. Siksi testidata pitää eristää joko testikohtaisesti tai ajaa E2E-testit yhdellä työntekijällä.

---

## 12. Yhteenveto

Tässä luennossa opimme seuraavat asiat:

1. E2E-testaus testaa koko järjestelmän ketjun selaimesta backendin tallennukseen asti.
2. Testipyramidissa yksikkötestit ovat nopeita ja lukuisia, E2E-testit hitaita mutta arvokkaita.
3. Playwright ohjaa oikeaa selainta ja tarkistaa käyttäjän näkemää DOM-rakennetta.
4. `playwright.config.ts` keskittää selaimet, osoitteen, aikakatkaisut ja raportit.
5. Locator kannattaa valita roolin ja saavutettavan nimen perusteella, ei CSS-polun.
6. Auto-waiting ja web-first assertion poistavat tarpeen käsin kirjoitetuille odotuksille.
7. Testidata pitää eristää, jotta testit eivät vuoda toisiinsa tai oikeaan `progress.json`-tiedostoon.
8. Trace viewer, UI mode ja codegen nopeuttavat debuggausta merkittävästi.
9. CI-putki ajaa testit jokaisesta muutoksesta ja tallentaa raportit artefakteina.

---

## 13. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Miksi `pytest`-testit eivät riitä, vaikka niitä on 16 ja ne kattavat kaikki API-reitit?

**Mallivastaus:** Koska `pytest` testaa backendia suoraan `TestClient`-työkalulla eikä käytä selainta. Se ei näe, renderöityykö React-komponentti oikein, toimiiko kielivalinta, vaihtuuko teema tai säilyykö suoritusmerkintä sivun päivityksen jälkeen. Nämä ovat juuri niitä polkuja, joilla käyttäjä kohtaa virheet. E2E-testi yhdistää frontendin, backendin ja tiedostot yhdeksi testattavaksi kokonaisuudeksi.

### Kysymys 2: Mitä eroa on yksikkötestillä, integraatiotestillä ja E2E-testillä?

**Mallivastaus:** Yksikkötesti testaa yhtä funktiota tai komponenttia eristyksissä ja on nopea. Integraatiotesti testaa usean osan yhteistyötä, esimerkiksi HTTP-reittiä ja JSON-tiedoston lukemista. E2E-testi testaa koko järjestelmän käyttäjän näkökulmasta: selain, frontend, API ja tallennus. Mitä ylemmäs pyramidissa mennään, sitä hitaampia ja kalliimpia testit ovat, mutta sitä lähempänä ne ovat todellista käyttökokemusta.

### Kysymys 3: Miksi locator kannattaa rakentaa roolin ja saavutettavan nimen varaan?

**Mallivastaus:** Koska silloin testi nojaa siihen, mitä käyttäjä näkee ja miten ruudunlukija elementin tulkitsee. Tällainen locator kestää ulkoasun muutoksia, luokkanimien vaihtoja ja DOM-rakenteen uudelleenjärjestelyjä. Samalla se paljastaa saavutettavuuspuutteet: jos painikkeella ei ole nimeä, locator ei löydä sitä, ja sama ongelma vaivaa ruudunlukijan käyttäjää.

### Kysymys 4: Miksi testissä ei pidä käyttää `waitForTimeout`-kutsua?

**Mallivastaus:** Koska kiinteä odotus on sekä liian lyhyt että liian pitkä. Hitaassa ympäristössä se ei riitä ja testi epäonnistuu satunnaisesti. Nopeassa ympäristössä se hidastaa turhaan. Playwrightin auto-waiting ja web-first assertion odottavat juuri sen ajan, joka tarvitaan, ja lopettavat heti, kun ehto täyttyy. Tämä tekee testeistä sekä nopeampia että luotettavampia.

### Kysymys 5: Mitä `webServer`-asetus tekee `playwright.config.ts`-tiedostossa?

**Mallivastaus:** Se käynnistää sovelluksen ennen testiajoa ja sammuttaa sen jälkeen. Asetuksessa annetaan käynnistyskomento ja osoite, josta sovellus löytyy. Näin testit eivät vaadi, että kehittäjä muistaa käynnistää palvelimen käsin. `reuseExistingServer` sallii paikallisesti jo käynnissä olevan palvelimen uudelleenkäytön, mikä nopeuttaa kehitystä.

### Kysymys 6: Miksi `progress.json`-tiedosto pitää eristää E2E-testeissä?

**Mallivastaus:** Koska testit muuttavat oikeaa tilaa. Jos TC-05 merkitsee oppitunnin suoritetuksi eikä siivoa jälkeään, seuraava ajo alkaa eri tilasta ja testi voi epäonnistua tai antaa väärän tuloksen. Lisäksi rinnakkain ajettavat testit voivat ylikirjoittaa toistensa muutokset. Ratkaisu on nollata tila ennen testiä API-kutsulla, käyttää väliaikaista datahakemistoa tai ajaa E2E-testit yhdellä työntekijällä.

### Kysymys 7: Mitä trace viewer näyttää, ja miksi se on hyödyllinen?

**Mallivastaus:** Se näyttää nauhoituksen testin kulusta: kuvakaappaukset jokaisesta vaiheesta, DOM-tilanteen, verkkopyynnöt ja konsolilokit. Testiä voi kelata eteenpäin ja katsoa, miltä sivu näytti juuri ennen epäonnistumista. Tämä on hyödyllistä siksi, että pelkkä virheilmoitus kertoo harvoin syyn: ongelma voi olla väärä locator, hidas lataus tai todellinen bugi. Trace näyttää todisteet.

### Kysymys 8: Miksi CI:ssä kannattaa tallentaa raportti myös epäonnistuneesta ajosta?

**Mallivastaus:** Koska epäonnistuneen ajon tiedot ovat juuri niitä, joita tarvitaan vian selvittämiseen. Jos raportti tallennetaan vain onnistuneesta ajosta, epäonnistumisen jälkeen ei ole mitään, mitä tutkia. Asetus `if: always()` varmistaa, että artefakti ladataan myös silloin, kun testit epäonnistuvat. Ilman sitä CI:n arvo jää puolitiehen.

### Kysymys 9: Miksi E2E-testejä ei kannata kirjoittaa yhtä monta kuin yksikkötestejä?

**Mallivastaus:** Koska ne ovat hitaita, kalliita ja alttiimpia ympäristön satunnaisvaihtelulle. Jos kaikki testit olisivat E2E-testejä, palaute hidastuisi ja epävakaat testit alkaisivat heikentää luottamusta testaukseen. Siksi E2E-testit keskitetään tärkeimpiin käyttäjäpolkuihin ja yksityiskohtainen logiikka testataan yksikkö- ja integraatiotasoilla.

### Kysymys 10: Mitä eroa on `page.goto("/")`- ja `page.goto("http://localhost:3000/")`-kutsuilla?

**Mallivastaus:** Toiminnallisesti ne tekevät saman asian, jos `baseURL` on asetettu oikein. Lyhyt muoto on kuitenkin parempi, koska osoite on määritelty yhteen paikkaan konfiguraatiossa. Jos sovellus siirtyy toiseen osoitteeseen tai testejä ajetaan eri ympäristössä, muutos tehdään kerran eikä jokaiseen testitiedostoon.

### Kysymys 11: Miten testaisit kielivalinnan niin, että testi ei hajoa, vaikka tekstit muuttuvat?

**Mallivastaus:** Käyttäisin ensisijaisesti roolia ja vakaata saavutettavaa nimeä, esimerkiksi `getByRole("button", { name: "EN", exact: true })`, koska kielikytkimen teksti on kielen tunnus eikä käännettävä lause. Tarkistaisin lopputuloksen esimerkiksi sivun otsikosta tai `html`-elementin `lang`-attribuutista. Jos tekstit ovat käännettäviä, käyttäisin `data-testid`-tunnistetta tai tarkistaisin rakenteen enkä yksittäistä lausetta.

### Kysymys 12: Mitä seuraavaksi kannattaa tehdä Playwright-testien suhteen?

**Mallivastaus:** Seuraavaksi kannattaa viedä TC-01…TC-07 Playwright-muotoon, eristää testidata ja ajaa testit CI-putkessa. Tämän jälkeen on järkevää laajentaa testejä virhepolkuihin: mitä tapahtuu, jos backend ei vastaa, jos kurssia ei löydy tai jos kieliversio puuttuu. Lisäksi kannattaa harkita visuaalista regressiotestausta ja mobiilinäkymän testausta eri näyttöleveyksillä.

---

## 14. Seuraava askel

E2E-testauksen perusta on nyt hallussa: tiedämme, mitä Playwright tekee, miten locatorit valitaan, miten testidata eristetään ja miten testit viedään CI-putkeen.

Seuraavaksi siirrymme takaisin projektityöhön ja laadimme vaiheen F7 toteutussuunnitelman. Siinä määritellään, mitkä testitapaukset automatisoidaan ensin, miten testit ajetaan paikallisesti ja missä muodossa tulokset dokumentoidaan. Ennen sitä on hyvä pitää pieni tarkastuspiste ja varmistaa, että tämän luennon käsitteet ovat hallussa.
