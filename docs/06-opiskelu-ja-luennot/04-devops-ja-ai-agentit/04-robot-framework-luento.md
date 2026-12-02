# Luento 4.4: Robot Framework & avainsanapohjainen testiautomaatio

* **Moduuli:** 4. DevOps, testiautomaatio ja AI
* **Liittyy sovelluksen osaan:** Sama käyttöliittymäketju kuin Playwright-testeissä (TC-01…TC-07), mutta testit kirjoitetaan avainsanoilla ja ajetaan Python-ympäristössä. Esimerkit käyttävät samoja reittejä, locatoreita ja testidataa kuin F7-vaiheen Playwright-testit.
* **Edellytys:** Luento 4.3 (E2E-testaus & Playwright), `pytest`-perusteet luvusta 2.2 sekä toimiva frontend ja backend.

---

## 1. Johdanto: Miksi samaan asiaan tarvitaan toinenkin työkalu?

Edellisessä luvussa automatisoimme sovelluksen tärkeimmät käyttäjäpolut Playwrightilla. Testit ovat TypeScriptiä, ne asennetaan Noden kautta ja ne ajetaan `npm run test:e2e` -komennolla. Ratkaisu on nykyaikainen ja sopii hyvin tähän projektiin, jossa frontend on jo Node-ympäristössä.

Miksi siis opetella vielä **Robot Framework**? Syitä on kolme.

Ensimmäinen syy on työelämä. Robot Framework on suomalainen avoimen lähdekoodin testiautomaatiotyökalu, jota käytetään erittäin laajasti suomalaisissa ICT-yrityksissä, erityisesti testaus- ja laatuorganisaatioissa. Monessa työpaikassa sama testisarja on kirjoitettu juuri Robot Frameworkilla, ja osaaminen on suoraan hyödyllistä.

Toinen syy on **avainsanapohjaisuus** (*Keyword-Driven Testing*). Robot Frameworkissa testi voidaan kirjoittaa lähes luonnollisella kielellä:

    Avaa kurssikirjasto
    Varmista että kurssi näkyy    Fast English

Testirivi ei ole funktiokutsu vaan avainsana ja sen argumentit. Tämä tekee testeistä luettavia myös niille, jotka eivät kirjoita ohjelmakoodia. Tuoteomistaja, testaaja ja kehittäjä voivat keskustella samasta testistä ilman, että jokaisen täytyy osata TypeScriptiä.

Kolmas syy on **monipuolisuus**. Sama työkalu voi testata selainta, REST-rajapintaa, tietokantaa ja jopa SSH-yhteyksiä. Playwright on erikoistunut selaimeen, kun taas Robot Framework on kehys, jonka päälle eri kirjastot tuovat kyvykkyyksiä. Tässä luvussa keskitymme selaintestaukseen, mutta samat periaatteet laajenevat muihin testitasoihin.

Tärkeä huomio: emme korvaa Playwright-testejä Robot Frameworkilla. Opimme toisen tavan tehdä sama asia ja ymmärrämme, milloin mikäkin työkalu kannattaa valita. Oikeassa projektissa valitaan yksi pääasiallinen työkalu, ei molempia samaan tarkoitukseen.

---

## 2. Mikä Robot Framework on?

Robot Framework on Pythonilla toteutettu testiautomaatiokehys. Se ei itsessään osaa klikata selainta eikä lähettää HTTP-pyyntöjä. Se lukee testitiedoston, tulkitsee avainsanat ja kutsuu niitä kirjastoista, jotka on otettu käyttöön.

Arkkitehtuuri on kerroksittainen:

```mermaid
graph TD
    A["Testitiedosto (.robot) – avainsanat ja data"] --> B["Robot Framework -ajaja"]
    B --> C["Kirjastot: Browser, Requests, Database"]
    C --> D["Testattava järjestelmä: selain, API, tietokanta"]
    B --> E["Raportit: output.xml, log.html, report.html"]
```

Testitiedosto on tekstiä, yleensä `.robot`-päätteinen. Se koostuu osioista, joilla on kiinteät nimet:

| Osio | Tehtävä |
| :--- | :--- |
| `*** Settings ***` | Kirjastot, resurssit, setup- ja teardown-avainsanat |
| `*** Variables ***` | Testeissä käytettävät muuttujat |
| `*** Test Cases ***` | Yksittäiset testitapaukset |
| `*** Keywords ***` | Itse määritellyt avainsanat eli uudelleenkäytettävät toiminnot |

Robot Framework ei vaadi ohjelmointikielen syntaksia. Sisennykset ja välilyönnit ovat merkityksellisiä, mutta aaltosulkeita, puolipisteitä tai tyyppimäärittelyjä ei tarvita. Tämä on sekä vahvuus että heikkous: testi on helppo lukea, mutta monimutkainen logiikka kannattaa silti kirjoittaa Python-kirjastoon.

---

## 3. Avainsanapohjainen ajattelu

Avainsana (*Keyword*) on nimetty toiminto. Sillä voi olla argumentteja, ja se voi palauttaa arvon. Avainsanoja on kolmea tasoa.

**Kirjaston avainsanat** tulevat valmiista kirjastosta. Esimerkiksi Browser-kirjasto tarjoaa avainsanan `Click`, joka klikkaa elementtiä.

**Resurssitiedoston avainsanat** ovat projektin omia yleiskäyttöisiä toimintoja, kuten `Avaa kurssikirjasto`. Ne kirjoitetaan `*** Keywords ***` -osioon ja niitä voi käyttää useassa testitiedostossa.

**Testitapauksen avainsanat** ovat yksittäisen testin askeleita. Ne kertovat lukijalle, mitä testi tekee, eivät miten se tehdään teknisesti.

Hyvä avainsana nimeää liiketoiminnan toiminnon, ei teknistä yksityiskohtaa. Vertaa kahta vaihtoehtoa:

| Huono avainsana | Hyvä avainsana |
| :--- | :--- |
| `Klikkaa div:n kolmatta linkkiä` | `Avaa kurssi` |
| `Odota 2000 ms` | `Odota että kurssi latautuu` |
| `Syötä input-kenttään arvo` | `Kirjaudu sisään` |

Kun avainsanat on nimetty käyttäjän kielellä, testi toimii dokumentaationa. Uusi kehittäjä voi lukea testin ja ymmärtää, mitä sovelluksen pitää tehdä, vaikka ei tuntisi selainautomaation tekniikkaa.

---

## 4. Asennus ja projektin rakenne

Robot Framework asennetaan Python-ympäristöön. Selaintestaukseen tarvitaan erillinen kirjasto. Tässä luvussa käytämme **Browser**-kirjastoa, koska se perustuu Playwrightiin ja tukee samoja nykyaikaisia locatoreita kuin edellisen luvun testit.

Asennus virtuaaliympäristöön:

    pip install robotframework robotframework-browser
    rfbrowser init

Ensimmäinen komento asentaa ajajan ja Browser-kirjaston. Toinen komento lataa kirjaston tarvitsemat selainajurit. `rfbrowser init` tarvitsee Node-ympäristön, koska Browser-kirjasto käyttää Playwrightia taustalla.

Testikansio kannattaa pitää erillään sovelluksen koodista. Tässä projektissa luonteva paikka on sovellusrepositorion juuressa:

    robot-tests/
      resources/
        common.resource        # Yhteiset avainsanat ja muuttujat
        course.resource        # Kurssiin liittyvät avainsanat
      tests/
        library.robot          # TC-01
        course.robot           # TC-02 ja TC-03
        lesson.robot           # TC-04 ja TC-05
        preferences.robot      # TC-06 ja TC-07
      results/                 # Raportit (ei versionhallintaan)

Nimeäminen noudattaa samaa logiikkaa kuin Playwright-testeissä: tiedosto kertoo aiheen, ei testitapauksen numeroa. Jokaisen testin nimi alkaa tunnisteella, esimerkiksi `TC-05 Suoritusmerkintä säilyy päivityksen jälkeen`.

---

## 5. Ensimmäinen testi

Alla on pienin mahdollinen selaintesti. Se avaa kurssikirjaston ja tarkistaa, että otsikko ja kurssikortti näkyvät.

    *** Settings ***
    Library    Browser

    Suite Setup       New Browser    chromium    headless=True
    Test Setup        New Page    ${BASE_URL}
    Test Teardown     Close Page

    *** Variables ***
    ${BASE_URL}    http://localhost:3000

    *** Test Cases ***
    TC-01 Kurssikirjasto näyttää kurssin
        Go To    ${BASE_URL}/
        ${heading}=    Get By Role    heading    name=Kurssikirjasto
        Wait For Elements State    ${heading}    visible
        ${card}=    Get By Role    link    name=Fast English
        Wait For Elements State    ${card}    visible

Rivi kerrallaan:

1. `Library Browser` ottaa Browser-kirjaston käyttöön.
2. `Suite Setup` käynnistää selaimen kerran koko testisarjalle.
3. `Test Setup` avaa jokaiselle testille uuden sivun. Tämä eristää testit toisistaan.
4. `Test Teardown` sulkee sivun testin jälkeen, vaikka testi epäonnistuisi.
5. `Get By Role` hakee elementin roolin ja saavutettavan nimen perusteella, aivan kuten Playwrightissa.
6. `Wait For Elements State` odottaa, että elementti on näkyvissä. Erillistä `Sleep`-kutsua ei tarvita.

Huomaa, että `Get By Role` palauttaa locatorin, joka tallennetaan muuttujaan `${heading}`. Tämän jälkeen sama locator voidaan antaa toiselle avainsanalle. Muuttujan nimi kirjoitetaan aaltosulkeisiin ja `$`-merkillä.

---

## 6. Avainsanat käytännössä

Robot Frameworkissa on kolme tapaa määritellä avainsanoja. Ymmärrämme ne parhaiten esimerkin kautta.

### Kirjaston avainsana

Valmis avainsana tulee kirjastosta. `Go To` navigoi osoitteeseen, `Click` klikkaa ja `Get Text` lukee tekstin.

    Click    ${button}
    ${text}=    Get Text    ${heading}

### Käyttäjän avainsana

Käyttäjän avainsana kirjoitetaan `*** Keywords ***` -osioon. Se voi sisältää useita askeleita ja argumentteja.

    *** Keywords ***
    Avaa kurssi
        [Arguments]    ${course_id}
        Go To    ${BASE_URL}/courses/${course_id}
        ${heading}=    Get By Role    heading    level=1
        Wait For Elements State    ${heading}    visible

Avainsanaa kutsutaan testissä yhdellä rivillä:

    Avaa kurssi    fast-english-b1-c2

Tämä on avainsanapohjaisuuden ydin: testi kuvaa toiminnon, ja avainsana toteuttaa yksityiskohdat. Kun kurssin avaamisen tapa muuttuu, muutos tehdään yhteen paikkaan.

### Setup- ja teardown-avainsanat

Setup ajetaan ennen testiä ja teardown sen jälkeen. Niillä varmistetaan, että lähtötila on aina sama ja että testi siivoaa jälkensä.

    *** Settings ***
    Test Setup       Nollaa edistyminen
    Test Teardown    Nollaa edistyminen

Tässä `Nollaa edistyminen` on oma avainsana, joka kutsuu backendin `DELETE`-reittiä. Seuraavassa luvussa näemme, miten se toteutetaan.

---

## 7. Muuttujat ja parametrit

Muuttujat tekevät testeistä siirrettäviä. Osoitetta, kurssin tunnistetta ja oppitunnin tunnistetta ei pidä kirjoittaa jokaiseen testiin käsin.

    *** Variables ***
    ${BASE_URL}       http://localhost:3000
    ${API_URL}        http://localhost:8100
    ${COURSE_ID}      fast-english-b1-c2
    ${LESSON_ID}      01-01

Muuttujia voi yhdistää merkkijonoihin:

    Go To    ${BASE_URL}/courses/${COURSE_ID}

Komentoriviltä muuttujan voi ylikirjoittaa:

    robot --variable BASE_URL:http://localhost:3001 tests/

Tämä on hyödyllistä CI-ympäristössä, jossa osoite voi poiketa paikallisesta. Sama testi toimii sekä kehittäjän koneella että putkessa ilman koodimuutosta.

Robot Frameworkissa on myös sisäänrakennettuja muuttujia, kuten `${TEST NAME}`, `${OUTPUT DIR}` ja `${TEMPDIR}`. Ne ovat hyödyllisiä raporttien ja tiedostopolkujen käsittelyssä.

---

## 8. Resurssitiedostot ja uudelleenkäyttö

Kun sama avainsana tarvitaan useassa testitiedostossa, se kannattaa siirtää **resurssitiedostoon** (*Resource File*). Resurssitiedosto on `.resource`-päätteinen tiedosto, jossa on `*** Settings ***`, `*** Variables ***` ja `*** Keywords ***` -osiot, mutta ei testitapauksia.

Yhteiset asetukset ja avainsanat:

    *** Settings ***
    Library    Browser
    Library    RequestsLibrary

    *** Variables ***
    ${BASE_URL}    http://localhost:3000
    ${API_URL}     http://localhost:8100

    *** Keywords ***
    Avaa kurssikirjasto
        Go To    ${BASE_URL}/
        ${heading}=    Get By Role    heading    name=Kurssikirjasto
        Wait For Elements State    ${heading}    visible

    Nollaa edistyminen
        [Arguments]    ${course_id}    ${lesson_id}
        ${response}=    DELETE On Session
        ...    api
        ...    /api/progress/${course_id}/${lesson_id}
        ...    expected_status=any
        Should Be True    ${response.status_code} in [200, 404]

Testitiedostossa luodaan istunto kerran ennen testejä:

    *** Settings ***
    Resource    ../resources/common.resource
    Suite Setup    Create Session    api    ${API_URL}

    *** Test Cases ***
    TC-01 Kurssikirjasto näyttää kurssin
        Avaa kurssikirjasto
        ${card}=    Get By Role    link    name=Fast English
        Wait For Elements State    ${card}    visible

Huomaa `...`-jatkorivi. Pitkä avainsanakutsu voidaan jakaa usealle riville, kun rivit alkavat kolmella pisteellä. Tämä parantaa luettavuutta erityisesti silloin, kun mukana on paljon argumentteja.

---

## 9. Selainautomaatio Browser-kirjastolla

Browser-kirjasto tuo Robot Frameworkiin Playwrightin ominaisuudet. Tärkeimmät avainsanat ovat:

| Avainsana | Tehtävä |
| :--- | :--- |
| `New Browser` | Käynnistää selaimen (chromium, firefox, webkit) |
| `New Page` | Avaa uuden sivun ja siirtyy osoitteeseen |
| `Go To` | Navigoi osoitteeseen |
| `Get By Role` | Hakee elementin roolin ja nimen perusteella |
| `Get By Text` | Hakee elementin tekstin perusteella |
| `Get By Label` | Hakee lomakekentän labelin perusteella |
| `Click` | Klikkaa elementtiä |
| `Fill Text` | Kirjoittaa tekstiä kenttään |
| `Get Text` | Lukee elementin tekstin |
| `Wait For Elements State` | Odottaa elementin tilaa (visible, hidden, enabled) |
| `Reload` | Päivittää sivun |
| `Take Screenshot` | Tallentaa kuvakaappauksen |

Browser-kirjasto tukee myös Playwrightin selektorimerkintää. Esimerkiksi:

    Wait For Elements State    role=heading[name="Kurssikirjasto"]    visible

Molemmat tavat ovat sallittuja. `Get By Role` on luettavampi, mutta selektorimerkintä on kätevä silloin, kun locator annetaan suoraan avainsanalle ilman välimuuttujaa.

Tärkeä ero Playwrightiin verrattuna on se, että Robot Frameworkissa testit ovat dataa, eivät koodia. Siksi monimutkainen logiikka — silmukat, ehtolauseet ja laskenta — kannattaa kirjoittaa Python-kirjastoon tai käyttää Robot Frameworkin omia ohjausrakenteita harkiten. Testin pitäisi pysyä luettavana.

---

## 10. Projektin testitapaukset Robot Frameworkilla

Seuraavassa on sama sisältö kuin F7-vaiheen Playwright-testeissä, mutta avainsanamuodossa. Tarkoitus ei ole kopioida kaikkea tuotantoon vaan näyttää, miten testitapaus muuttuu toisella työkalulla.

### TC-01 Kurssikirjaston lataus

    *** Test Cases ***
    TC-01 Kurssikirjasto näyttää kurssin
        Avaa kurssikirjasto
        ${card}=    Get By Role    link    name=Fast English
        Wait For Elements State    ${card}    visible

### TC-02 Kurssin etusivun yhteenveto

    TC-02 Kurssin etusivu näyttää moduulit
        Avaa kurssikirjasto
        ${card}=    Get By Role    link    name=Fast English
        Click    ${card}
        ${modules}=    Get By Role    heading    name=Moduulit
        Wait For Elements State    ${modules}    visible
        ${module}=    Get By Role    heading    name=1. Lauseen perusrakenteet ja sanajärjestys
        Wait For Elements State    ${module}    visible

### TC-03 Moduuli- ja sivupalkkinavigaatio

    TC-03 Moduulivälilehti avaa oppitunnin
        Go To    ${BASE_URL}/courses/${COURSE_ID}
        ${lesson}=    Get By Role    link    name=Sanajärjestys
        Click    ${lesson}
        ${tab}=    Get Element
        ...    nav[aria-label="Moduulit"] >> role=link[name="1. Lauseen perusrakenteet ja sanajärjestys"]
        Wait For Elements State    ${tab}    visible
        ${current}=    Get Attribute    ${tab}    aria-current
        Should Be Equal    ${current}    page

Huomaa `>>`-merkintä. Se ketjuttaa kahta selektoria: ensin etsitään navigaatio nimeltä `Moduulit`, sitten sen sisältä linkki. Tämä on hyödyllistä silloin, kun sama nimi esiintyy useassa paikassa — täsmälleen sama ongelma, joka korjattiin Playwright-testissä.

### TC-04 Lohkopohjaisen sisällön esitys

    TC-04 Oppitunnin lohkot renderöityvät
        Go To    ${BASE_URL}/courses/${COURSE_ID}/lessons/${LESSON_ID}?lang=en
        ${heading}=    Get By Role    heading    level=1
        Wait For Elements State    ${heading}    visible
        ${table}=    Get By Role    table
        Wait For Elements State    ${table}    visible
        ${callout}=    Get By Text    Key Rule
        Wait For Elements State    ${callout}    visible

### TC-05 Suorituksen kuittaus ja pysyvyys

    TC-05 Suoritusmerkintä säilyy päivityksen jälkeen
        Nollaa edistyminen    ${COURSE_ID}    ${LESSON_ID}
        Go To    ${BASE_URL}/courses/${COURSE_ID}/lessons/${LESSON_ID}
        ${mark}=    Get By Role    button    name=Merkitse suoritetuksi
        Click    ${mark}
        ${unmark}=    Get By Role    button    name=Poista suoritusmerkintä
        Wait For Elements State    ${unmark}    visible
        Reload
        ${unmark_after}=    Get By Role    button    name=Poista suoritusmerkintä
        Wait For Elements State    ${unmark_after}    visible

Testin lopuksi edistyminen nollataan uudelleen. Tämä voidaan tehdä `Test Teardown` -asetuksella, jolloin jokainen testi siivoaa jälkensä riippumatta siitä, onnistuiko se.

### TC-06 Kielivalinta

    TC-06 Käyttöliittymän kieli vaihtuu
        Avaa kurssikirjasto
        ${english}=    Get By Role    button    name=EN
        Click    ${english}
        ${heading}=    Get By Role    heading    name=Course Library
        Wait For Elements State    ${heading}    visible
        Reload
        ${heading_after}=    Get By Role    heading    name=Course Library
        Wait For Elements State    ${heading_after}    visible

### TC-07 Vaalea ja tumma tila

    TC-07 Teema vaihtuu ja säilyy
        Avaa kurssikirjasto
        ${before}=    Get Attribute    html    class
        ${toggle}=    Get By Role    button    name=Vaihda vaalea tai tumma teema
        Click    ${toggle}
        ${after}=    Get Attribute    html    class
        Should Not Be Equal    ${before}    ${after}
        Reload
        ${after_reload}=    Get Attribute    html    class
        Should Be Equal    ${after}    ${after_reload}

Teematesti ei oleta vaaleaa lähtötilaa. Se vertaa luokkaa ennen klikkausta ja sen jälkeen, aivan kuten Playwright-versiossa. Tämä tekee testistä riippumattoman käyttöjärjestelmän teema-asetuksista.

### Virhepolut

    E2E-08 Olematon kurssi näyttää 404-sivun
        Go To    ${BASE_URL}/courses/olematon-kurssi
        ${heading}=    Get By Role    heading    name=Kurssia ei löytynyt
        Wait For Elements State    ${heading}    visible

    E2E-09 Olematon oppitunti näyttää 404-sivun
        Go To    ${BASE_URL}/courses/${COURSE_ID}/lessons/99-99
        ${heading}=    Get By Role    heading    name=Oppituntia ei löytynyt
        Wait For Elements State    ${heading}    visible

---

## 11. Raportit ja debuggaaminen

Robot Framework tuottaa jokaisesta ajosta kolme tiedostoa:

| Tiedosto | Sisältö |
| :--- | :--- |
| `output.xml` | Koneellisesti luettava raakadata jokaisesta avainsanakutsusta |
| `log.html` | Yksityiskohtainen loki, jossa näkyy jokainen askel ja sen tulos |
| `report.html` | Tiivis yhteenveto: montako testiä meni läpi, montako epäonnistui ja miksi |

Raportit syntyvät `--outputdir`-asetuksella annettuun kansioon:

    robot --outputdir results tests/

Kun testi epäonnistuu, avaa `report.html` ja siirry siitä `log.html`-näkymään. Loki näyttää jokaisen avainsanan, argumentit, keston ja virheilmoituksen. Se on Robot Frameworkin tärkein debug-työkalu.

Hyödyllisiä komentoja:

    robot --include smoke tests/
    robot --exclude slow tests/
    robot --loglevel DEBUG --outputdir results tests/
    robot --variable BROWSER:firefox tests/

Tags-merkinnöillä voidaan valita ajettavat testit. Esimerkiksi savutestit merkitään `[Tags] smoke` ja hitaat testit `[Tags] slow`. CI:ssä ajetaan yleensä ensin savutestit ja vasta niiden jälkeen koko sarja.

Browser-kirjasto tallentaa epäonnistuneesta testistä kuvakaappauksen ja trace-tiedoston, jos asetukset on määritelty. Ne löytyvät `output.xml`-tiedoston viittaamista poluista.

---

## 12. CI-putki

Robot Framework sopii CI-putkeen samalla tavalla kuin `pytest`. Työnkulku asentaa riippuvuudet, käynnistää palvelimet, ajaa testit ja tallentaa raportit.

Alla on yksinkertaistettu GitHub Actions -esimerkki. Palvelinten käynnistys on tässä esitetty komentorivillä, koska Robot Framework ei käynnistä niitä automaattisesti kuten Playwrightin `webServer`.

    name: Robot Framework tests

    on:
        push:
            branches: [main]
        pull_request:

    jobs:
        robot:
            runs-on: ubuntu-latest
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-python@v5
                  with:
                      python-version: "3.11"
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                - run: pip install -r backend/requirements.txt
                - run: pip install robotframework robotframework-browser
                - run: rfbrowser init chromium
                - run: npm ci
                  working-directory: frontend
                - name: Käynnistä palvelimet
                  run: |
                      cd backend
                      python -m uvicorn main:app --host localhost --port 8100 &
                      cd ../frontend
                      NEXT_PUBLIC_API_BASE_URL=http://localhost:8100 npm run dev &
                      sleep 10
                - run: robot --outputdir results robot-tests/tests
                - uses: actions/upload-artifact@v4
                  if: always()
                  with:
                      name: robot-results
                      path: robot-tests/results/

Huomioita:

1. `sleep 10` on yksinkertainen tapa odottaa palvelinten käynnistymistä. Tuotantokelpoisempi ratkaisu on odottaa `GET /api/health` -reitin vastausta silmukassa.
2. Taustaprosessit (`&`) pitää pysäyttää työn lopussa, muuten CI-ajo voi jäädä roikkumaan.
3. Raportit tallennetaan aina, myös epäonnistuneesta ajosta.
4. Salaisuudet ja ympäristömuuttujat kuuluvat GitHubin salaisuuksiin, ei työnkulkuun.

---

## 13. Playwright vai Robot Framework?

Molemmat työkalut osaavat selainautomaation. Valinta riippuu projektista, tiimistä ja siitä, mitä halutaan optimoida.

| Näkökulma | Playwright | Robot Framework |
| :--- | :--- | :--- |
| Kieli | TypeScript / JavaScript | Avainsanat + Python |
| Oppimiskynnys | Kohtalainen, jos JS on tuttu | Matala testaajalle, korkeampi ohjelmoijalle |
| Selaintuki | Chromium, Firefox, WebKit | Browser-kirjaston kautta samat |
| Locatorit | Erinomaiset, auto-waiting | Browser-kirjasto tukee samoja |
| API-testaus | `request`-konteksti | RequestsLibrary |
| Raportit | HTML-raportti, trace viewer | `log.html`, `report.html`, `output.xml` |
| CI-integraatio | Erinomainen | Erinomainen |
| Työelämän käyttö Suomessa | Kasvava | Erittäin laaja |
| Parhaimmillaan | Frontend-painotteinen tuotetiimi | Testausorganisaatio, monitasoinen automaatio |

Tähän projektiin Playwright on luonteva valinta, koska frontend on jo TypeScriptiä ja testit asuvat samassa npm-ympäristössä. Robot Framework on erinomainen vaihtoehto silloin, kun testaajat eivät kirjoita ohjelmakoodia tai kun samalla kehyksellä halutaan testata selainta, API:a ja tietokantaa.

Tärkeintä ei ole työkalun nimi vaan testien laatu: selkeät nimet, vakaa testidata, hyvät locatorit ja nopea palaute. Työkalu on vaihdettavissa, testausajattelu ei.

---

## 14. Yhteenveto

Tässä luennossa opimme seuraavat asiat:

1. Robot Framework on Python-pohjainen testiautomaatiokehys, joka perustuu avainsanoihin.
2. Avainsana on nimetty toiminto, joka voi tulla kirjastosta tai olla itse määritelty.
3. Testitiedosto koostuu `Settings`-, `Variables`-, `Test Cases`- ja `Keywords`-osioista.
4. Browser-kirjasto tuo Playwrightin selainautomaation Robot Frameworkiin.
5. Resurssitiedostot mahdollistavat avainsanojen ja muuttujien uudelleenkäytön.
6. Muuttujat ja komentorivin `--variable`-asetukset tekevät testeistä siirrettäviä.
7. `log.html` ja `report.html` ovat tärkeimmät debug- ja raportointityökalut.
8. CI-putki voi ajaa Robot Framework -testit samalla tavalla kuin muutkin testit.
9. Playwright ja Robot Framework eivät sulje toisiaan pois; valinta tehdään projektin tarpeiden mukaan.

---

## 15. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Mitä avainsanapohjainen testaus tarkoittaa?

**Mallivastaus:** Siinä testi kirjoitetaan nimettyinä toimintoina eikä teknisinä funktiokutsuina. Esimerkiksi `Avaa kurssi` on avainsana, jonka sisällä voi olla useita selainkomentoja. Testi kuvaa, mitä tehdään, ja avainsana toteuttaa, miten se tehdään. Tämä tekee testeistä luettavia myös henkilöille, jotka eivät osaa ohjelmoida.

### Kysymys 2: Mitä eroa on kirjaston avainsanalla ja käyttäjän avainsanalla?

**Mallivastaus:** Kirjaston avainsana tulee valmiista kirjastosta, esimerkiksi Browser-kirjaston `Click`. Käyttäjän avainsana määritellään itse `*** Keywords ***` -osiossa, ja se voi koota useita kirjaston avainsanoja yhdeksi liiketoimintatason toiminnoksi. Käyttäjän avainsana parantaa luettavuutta ja vähentää toistoa.

### Kysymys 3: Mitä `Suite Setup` ja `Test Setup` tekevät?

**Mallivastaus:** `Suite Setup` ajetaan kerran ennen koko testisarjaa, esimerkiksi selaimen käynnistämiseen. `Test Setup` ajetaan ennen jokaista testiä, esimerkiksi uuden sivun avaamiseen tai lähtötilan nollaamiseen. Vastaavasti `Suite Teardown` ja `Test Teardown` ajetaan lopuksi. Näin varmistetaan, että jokainen testi alkaa tunnetusta tilasta.

### Kysymys 4: Miksi testidata pitää nollata myös Robot Frameworkissa?

**Mallivastaus:** Koska testit muuttavat sovelluksen tilaa. Jos edistymismerkintä jää edellisestä ajosta, seuraava testi voi alkaa eri tilasta ja antaa väärän tuloksen. Nollaus voidaan tehdä `Test Setup`- tai `Test Teardown`-avainsanalla, joka kutsuu backendin `DELETE`-reittiä. Sama periaate oli käytössä Playwright-testeissä.

### Kysymys 5: Miten Robot Frameworkissa odotetaan elementin ilmestymistä?

**Mallivastaus:** Käytetään `Wait For Elements State` -avainsanaa, joka odottaa annettua tilaa, esimerkiksi `visible`. Se odottaa automaattisesti, kunnes ehto täyttyy tai aikakatkaisu umpeutuu. Erillistä `Sleep`-kutsua ei pidä käyttää, koska se hidastaa testiä ja tekee siitä epävarman.

### Kysymys 6: Mitä `log.html` ja `report.html` sisältävät?

**Mallivastaus:** `report.html` on tiivis yhteenveto testiajosta: montako testiä meni läpi, montako epäonnistui ja mikä oli kokonaiskesto. `log.html` on yksityiskohtainen loki, joka näyttää jokaisen avainsanakutsun, argumentit, keston ja virheilmoituksen. Debuggauksessa aloitetaan yleensä reportista ja siirrytään sieltä logiin.

### Kysymys 7: Miksi resurssitiedosto kannattaa ottaa käyttöön?

**Mallivastaus:** Koska se poistaa toistoa. Kun yhteinen avainsana, kuten `Avaa kurssikirjasto`, on yhdessä paikassa, sen muuttaminen ei vaadi jokaisen testitiedoston muokkaamista. Resurssitiedosto toimii myös dokumentaationa projektin testikielestä: siitä näkee, mitä avainsanoja tiimi käyttää.

### Kysymys 8: Mitä eroa on `Get By Role`- ja `Get By Text` -avainsanoilla?

**Mallivastaus:** `Get By Role` hakee elementin saavutettavuusroolin ja nimen perusteella, esimerkiksi painikkeen nimeltä `Seuraava`. Se on vakaa ja kertoo samalla elementin semanttisen merkityksen. `Get By Text` hakee elementin näkyvän tekstin perusteella, mikä on kätevää staattiselle sisällölle mutta hauraampaa, koska teksti voi muuttua käännöksen tai muotoilun myötä.

### Kysymys 9: Miksi Robot Framework sopii erityisen hyvin testausorganisaatioon?

**Mallivastaus:** Koska testit ovat avainsanoja ja dataa, eivät ohjelmakoodia. Testaaja voi kirjoittaa ja ylläpitää testejä ilman syvällistä JavaScript- tai Python-osaamista. Samalla kehys tukee monia testitasoja ja tuottaa valmiit raportit. Suomessa Robot Framework on laajasti käytössä, joten osaamiselle on suoraa kysyntää.

### Kysymys 10: Miksi tässä projektissa päädyttiin Playwrightiin eikä Robot Frameworkiin?

**Mallivastaus:** Koska frontend on TypeScriptiä ja testit haluttiin samaan Node-ympäristöön kuin sovellus. Playwrightin `webServer` käynnistää palvelimet automaattisesti, trace viewer antaa tarkan debug-näkymän ja testit ovat versiohallinnassa samassa repossa frontendin kanssa. Robot Framework on edelleen hyvä vaihtoehto, mutta tässä projektissa Playwright oli yksinkertaisin valinta.

### Kysymys 11: Mitä riskejä avainsanapohjaiseen testaukseen liittyy?

**Mallivastaus:** Jos avainsanoja tehdään liikaa ja liian pienistä asioista, testikielestä tulee vaikealukuinen ja ylläpidettävä. Toinen riski on piilottaa monimutkainen logiikka avainsanojen sisään, jolloin vian paikantaminen vaikeutuu. Siksi avainsanojen pitää kuvata liiketoiminnan toimintoja, ei yksittäisiä klikkauksia, ja monimutkainen logiikka kannattaa pitää Python-kirjastossa.

### Kysymys 12: Mitä seuraavaksi kannattaa opiskella testiautomaatiosta?

**Mallivastaus:** Seuraavaksi kannattaa syventää API-testautta (Postman ja RequestsLibrary), CI/CD-putkien rakentamista sekä testidatan hallintaa. Lisäksi kannattaa opiskella visuaalista regressiotestausta ja suorituskykytestausta, koska ne täydentävät toiminnallista E2E-testautta. Tärkeintä on ymmärtää, että testaus on jatkuva prosessi, ei yksittäinen työkalu.

---

## 16. Seuraava askel

Olemme nyt käyneet läpi kaksi erilaista tapaa automatisoida selaintestaus: Playwrightin koodipohjaisen mallin ja Robot Frameworkin avainsanapohjaisen mallin. Molemmat perustuvat samoihin periaatteisiin: vakaisiin locatoreihin, eristettyyn testidataan ja automaattiseen odottamiseen.

Seuraavaksi siirrymme kohti julkaisua ja CI/CD-putken viimeistelyä. Sitä ennen on hyvä pitää pieni tarkastuspiste ja varmistaa, että tämän luennon käsitteet ovat hallussa.
