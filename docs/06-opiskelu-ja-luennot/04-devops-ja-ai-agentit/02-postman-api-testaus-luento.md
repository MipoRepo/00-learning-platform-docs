# Luento 4.2: API-testaus Postmanilla

* **Moduuli:** 4. DevOps, testiautomaatio ja AI
* **Liittyy sovelluksen osaan:** FastAPI-taustapalvelin (`backend/main.py`), sen reitit `/api/courses`, `/api/courses/{course_id}/lessons/{lesson_id}` ja `/api/progress/{course_id}/{lesson_id}` sekä `pytest`-testisarja.
* **Edellytys:** Luennot 1.2 (JSON & REST API), 2.1 (FastAPI & Pydantic) ja 2.2 (skeemojen validointi). Lisäksi on hyvä tuntea luento 4.5 (CI/CD), koska viemme Postman-kokoelman osaksi putkea.

---

## 1. Johdanto: Miksi API pitää testata erikseen?

Käyttöliittymätesti katsoo sovellusta käyttäjän silmin: klikkaa nappia, odota vastausta, tarkista näkyykö oikea teksti. Se on arvokasta, mutta se on hidasta ja epäsuoraa. Jos painike ei toimi, syy voi olla tyylissä, JavaScriptissä, verkkoyhteydessä tai taustapalvelussa.

**API-testi** menee suoraan asiaan. Se lähettää HTTP-pyynnön taustapalvelulle ja tarkistaa vastauksen: statuskoodin, otsikot ja JSON-rungon. Näin saadaan nopea ja täsmällinen tieto siitä, toimiiko sopimus juuri niin kuin on sovittu.

Tässä projektissa tämä on erityisen tärkeää siksi, että frontend ja backend ovat erillisiä sovelluksia. Ne kommunikoivat vain HTTP-rajapinnan kautta. Jos rajapinta muuttuu vahingossa, frontend hajoaa vaikka sen oma koodi olisi kunnossa. API-testi on sopimuksen vartija.

**Postman** on työkalu, jolla API-pyyntöjä voi rakentaa, tallentaa, jakaa ja ajaa automaattisesti. Se ei ole vain "selain curlille", vaan kokonainen testausympäristö: kokoelmat, ympäristömuuttujat, testiskriptit ja komentoriviltä ajettava **Newman**.

Tässä luennossa rakennamme Postman-kokoelman tämän projektin API:lle. Opimme tekemään positiiviset ja negatiiviset testit, ketjuttamaan pyyntöjä ja viemään kokoelman osaksi CI-putkea. Samalla opimme, milloin Postman on oikea työkalu ja milloin `pytest` on parempi.

---

## 2. Mikä on API-testi?

API-testi koostuu pyynnöstä ja odotetusta vastauksesta. Pyynnössä on aina sama rakenne.

| Osa | Merkitys | Esimerkki |
| :--- | :--- | :--- |
| Metodi | Mitä halutaan tehdä | `GET`, `POST`, `DELETE` |
| URL | Mihin osoitteeseen pyyntö menee | `http://localhost:8000/api/courses` |
| Otsikot | Lisätietoja pyynnöstä | `Accept: application/json` |
| Runko | Lähetettävä data | JSON POST-pyynnössä |
| Kyselyparametrit | Suodattimet URL:ssa | `?lang=en` |

Vastauksessa tarkistetaan kolme asiaa.

**Statuskoodi** kertoo, onnistuiko pyyntö. `2xx` tarkoittaa onnistumista, `4xx` asiakkaan virhettä ja `5xx` palvelimen virhettä.

**Runko** sisältää varsinaisen datan. Tässä projektissa se on aina JSONia.

**Otsikot** kertovat muun muassa sisältötyypin. `Content-Type: application/json` kertoo, että runko on JSONia.

```mermaid
sequenceDiagram
    participant C as "Testaaja"
    participant P as "Postman"
    participant B as "FastAPI"
    participant D as "JSON-tiedostot"

    C->>P: "Valitse pyyntö ja paina Send"
    P->>B: "HTTP-pyyntö (metodi + URL + otsikot)"
    B->>D: "Lue course.json tai progress.json"
    D-->>B: "Raakadata"
    B->>B: "Validoi Pydantic-mallilla"
    B-->>P: "HTTP-vastaus (status + JSON)"
    P->>P: "Aja testiskriptit"
    P-->>C: "Tulos: PASS tai FAIL"
```

Tärkeä ajatus: testi ei tarkista vain sitä, että pyyntö onnistuu. Se tarkistaa, että vastaus on **juuri oikean muotoinen**. Pelkkä `200 OK` ei riitä, jos kenttä `completion_percentage` puuttuu tai `completed_lessons` on merkkijono listan sijaan.

---

## 3. Postmanin perusteet

Postmanin käyttöön liittyy neljä käsitettä, jotka kannattaa oppia heti alussa.

**Workspace** on työtila, johon kokoelmat ja ympäristöt kuuluvat. Tässä projektissa riittää yksi workspace, esimerkiksi `Learning Platform`.

**Collection** on kokoelma pyyntöjä. Se on kuin kansio, jonka voi jakaa, versioida ja ajaa kokonaisuutena. Tälle projektille teemme kokoelman `Learning Platform API`.

**Request** on yksittäinen pyyntö kokoelman sisällä. Sillä on metodi, URL, otsikot, runko ja testiskriptit.

**Environment** on nimetyt muuttujat, jotka vaihtuvat ympäristön mukaan. Esimerkiksi `baseUrl` on paikallisesti `http://localhost:8000` ja CI:ssä `http://localhost:8100`.

Postmanissa on myös **Collection Variables**, jotka kuuluvat kokoelmaan, ja **Global Variables**, jotka ovat käytettävissä kaikkialla. Hyvä käytäntö on käyttää ympäristömuuttujia ympäristökohtaisiin arvoihin ja kokoelmamuuttujia jaettuihin vakioihin.

| Muuttujatyyppi | Käyttötarkoitus | Esimerkki |
| :--- | :--- | :--- |
| Environment | Ympäristön osoite ja salaisuudet | `baseUrl` |
| Collection | Kokoelmalle yhteiset vakiot | `courseId` |
| Global | Harvoin tarvittavat yhteiset arvot | `userAgent` |
| Local | Yhden ajon aikaiset arvot | `lessonId` |

Muuttujiin viitataan kaksoisaaltosulkeilla: `{{baseUrl}}/api/health`. Postman korvaa viittauksen ennen pyynnön lähettämistä.

---

## 4. Projektin API-sopimus

Ennen kuin kirjoitamme yhtään testiä, katsomme, mitä rajapinta lupaa. Sopimus löytyy koodista ja Swagger-dokumentaatiosta osoitteesta `http://localhost:8000/docs`.

| Metodi | Polku | Tarkoitus | Onnistuminen |
| :--- | :--- | :--- | :--- |
| GET | `/api/health` | Palvelimen tila | 200 |
| GET | `/api/courses` | Kaikki kurssit | 200 |
| GET | `/api/courses/{course_id}` | Yksi kurssi | 200 |
| GET | `/api/courses/{course_id}/lessons/{lesson_id}` | Yhden oppitunnin sisältö | 200 |
| GET | `/api/progress/{course_id}` | Kurssin edistyminen | 200 |
| POST | `/api/progress/{course_id}/{lesson_id}` | Merkitse oppitunti suoritetuksi | 200 |
| DELETE | `/api/progress/{course_id}/{lesson_id}` | Poista suoritusmerkintä | 200 |

Kaikki vastaukset ovat JSONia. Virhetilanteissa FastAPI palauttaa `detail`-kentän:

    {
      "detail": "Kurssia 'olematon-kurssi' ei löytynyt."
    }

Tämä on tärkeä yksityiskohta testauksessa. Virheellä on sekä statuskoodi että ihmisluettava viesti. Testi voi tarkistaa molemmat.

---

## 5. Ensimmäinen pyyntö: health

Aloitetaan yksinkertaisimmasta reitistä. Luo kokoelmaan uusi pyyntö ja aseta:

* Metodi: `GET`
* URL: `{{baseUrl}}/api/health`
* Testiskripti: alla oleva koodi

Postmanin **Tests**-välilehdelle kirjoitetaan JavaScriptiä, joka ajetaan vastauksen saavuttua. Koodi ei ole selaimen JavaScriptiä vaan Postmanin oma `pm`-rajapinta.

    pm.test("Health palauttaa 200 OK", function () {
        pm.response.to.have.status(200);
    });

    pm.test("Vastaus on JSONia", function () {
        pm.response.to.be.json;
    });

    pm.test("Status-kenttä on ok", function () {
        const body = pm.response.json();
        pm.expect(body.status).to.eql("ok");
    });

    pm.test("Vastausaika on alle 500 ms", function () {
        pm.expect(pm.response.responseTime).to.be.below(500);
    });

Ensimmäinen testi tarkistaa statuskoodin. Toinen varmistaa, että runko on JSONia. Kolmas lukee kentän ja vertaa arvoa. Neljäs on **suorituskykytestin** alku: se ei vielä kerro paljon, mutta antaa hälytyksen, jos palvelin hidastuu selvästi.

Kun painat **Send**, Postman näyttää vihreät tai punaiset tulokset **Test Results** -välilehdellä. Yksi pyyntö voi sisältää monta testiä, ja ne kaikki raportoidaan erikseen.

---

## 6. Polkuparametrit ja kyselyparametrit

Seuraava pyyntö hakee yhden kurssin. Polkuparametri `course_id` on osa URLia:

    GET {{baseUrl}}/api/courses/{{courseId}}

Testiskripti voi tarkistaa, että vastaus vastaa pyydettyä tunnistetta:

    const body = pm.response.json();

    pm.test("Kurssi löytyi", function () {
        pm.response.to.have.status(200);
    });

    pm.test("Course id vastaa pyyntöä", function () {
        pm.expect(body.course_id).to.eql(pm.collectionVariables.get("courseId"));
    });

    pm.test("Kurssilla on vähintään yksi moduuli", function () {
        pm.expect(body.modules).to.be.an("array").that.is.not.empty;
    });

    pm.test("Kurssilla on molemmat kielet", function () {
        pm.expect(body.available_languages).to.include.members(["fi", "en"]);
    });

Oppituntipyyntö tarvitsee kaksi polkuparametria ja yhden kyselyparametrin:

    GET {{baseUrl}}/api/courses/{{courseId}}/lessons/{{lessonId}}?lang=en

Kyselyparametri `lang` valitsee kieliversion. Jos sitä ei anneta, backend käyttää kurssin oletuskieltä. Tämä on hyvä testata erikseen, koska oletusarvo on helppo rikkoa huomaamatta.

    const body = pm.response.json();

    pm.test("Oppitunti löytyi", function () {
        pm.response.to.have.status(200);
    });

    pm.test("Kieli on englanti", function () {
        pm.expect(body.language).to.eql("en");
    });

    pm.test("Lohkot ovat lista", function () {
        pm.expect(body.blocks).to.be.an("array").that.is.not.empty;
    });

    pm.test("Jokaisella lohkolla on id ja type", function () {
        body.blocks.forEach(function (block) {
            pm.expect(block).to.have.property("id");
            pm.expect(block).to.have.property("type");
        });
    });

Viimeinen testi on esimerkki **skeematason tarkistuksesta**. Se ei tarkista vain yhtä kenttää vaan käy läpi listan ja varmistaa, että jokainen alkio noudattaa rakennetta. Näin Postmanissa voidaan jäljitellä osa siitä, mitä Pydantic tekee palvelimella.

---

## 7. POST ja DELETE: tilan muuttaminen

GET-pyynnöt eivät muuta mitään. POST ja DELETE muuttavat `progress.json`-tiedostoa, joten ne pitää testata erityisen huolellisesti.

POST merkitsee oppitunnin suoritetuksi:

    POST {{baseUrl}}/api/progress/{{courseId}}/{{lessonId}}

Pyynnössä ei tarvita runkoa, koska tarvittavat tiedot ovat URLissa. Vastaus on päivitetty edistymisobjekti:

    {
      "preferred_course_language": "fi",
      "completed_lessons": ["01-01"],
      "last_accessed_lesson": "01-01",
      "completion_percentage": 100.0
    }

Testiskripti voi tarkistaa sekä tilan muutoksen että prosenttilaskennan:

    const body = pm.response.json();
    const lessonId = pm.collectionVariables.get("lessonId");

    pm.test("Merkintä onnistui", function () {
        pm.response.to.have.status(200);
    });

    pm.test("Oppitunti on suoritettujen listassa", function () {
        pm.expect(body.completed_lessons).to.include(lessonId);
    });

    pm.test("Viimeksi käsitelty on sama oppitunti", function () {
        pm.expect(body.last_accessed_lesson).to.eql(lessonId);
    });

    pm.test("Prosentti on 0 ja 100 välillä", function () {
        pm.expect(body.completion_percentage).to.be.within(0, 100);
    });

DELETE poistaa merkinnän:

    DELETE {{baseUrl}}/api/progress/{{courseId}}/{{lessonId}}

    const body = pm.response.json();
    const lessonId = pm.collectionVariables.get("lessonId");

    pm.test("Poisto onnistui", function () {
        pm.response.to.have.status(200);
    });

    pm.test("Oppitunti ei ole enää listassa", function () {
        pm.expect(body.completed_lessons).to.not.include(lessonId);
    });

Tässä on tärkeä testauksen periaate: **POST ja DELETE pitää ajaa pareittain**. Jos testi merkitsee oppitunnin suoritetuksi eikä poista merkintää, seuraava ajo alkaa eri tilasta. Postman-kokoelmassa tämä ratkaistaan järjestyksellä: POST ensin, tarkistus, DELETE lopuksi.

Toinen tapa on käyttää erillistä datahakemistoa. Backend tukee `LEARNING_PLATFORM_DATA_DIR`-ympäristömuuttujaa, joten Postman-ajo voidaan suunnata hakemistoon, joka ei ole oikea `data/`-kansio:

    $env:LEARNING_PLATFORM_DATA_DIR = ".postman-data"
    .\venv\Scripts\python.exe -m uvicorn main:app --reload --host localhost --port 8000

Näin testiajo ei muuta kehityksen oikeaa edistymistiedostoa. Sama periaate on käytössä Playwright-testeissä, jotka käyttävät `.e2e-data/`-hakemistoa.

---

## 8. Testiskriptien rakenne

Postmanin testiskripti on JavaScriptiä, joka ajetaan jokaisen vastauksen jälkeen. Se koostuu yleensä kolmesta osasta.

**Valmistelu.** Luetaan vastauksen runko ja tarvittavat muuttujat.

    const body = pm.response.json();
    const expectedId = pm.collectionVariables.get("courseId");

**Tarkistukset.** Kirjoitetaan `pm.test`-lohkoja, joista jokainen testaa yhtä asiaa.

    pm.test("Status on 200", function () {
        pm.response.to.have.status(200);
    });

**Jatkokäyttö.** Tallennetaan arvoja seuraaville pyynnöille.

    pm.collectionVariables.set("firstCourseId", body[0].course_id);

Hyvä testi testaa yhtä asiaa ja antaa ymmärrettävän nimen. Jos testi epäonnistuu, nimen pitää kertoa, mikä sopimus rikkoutui. Nimi `"Testi 1"` ei kerro mitään; nimi `"Kurssin course_id vastaa pyyntöä"` kertoo kaiken.

Postmanissa on myös valmiita skeemoja. **Response body: JSON** -validaattori tarkistaa, että runko on JSONia. **Status code: Code is 200** -validaattori tarkistaa statuskoodin. Ne ovat hyvä alku, mutta eivät korvaa kenttätason tarkistuksia.

---

## 9. Muuttujat ja ympäristöt käytännössä

Kovakoodatut arvot ovat yleisin syy siihen, että kokoelma toimii yhdellä koneella mutta ei toisella. Siksi kaikki ympäristökohtainen tieto viedään muuttujiin.

Paikallinen ympäristö `Local`:

    {
      "baseUrl": "http://localhost:8000",
      "courseId": "fast-english-b1-c2",
      "lessonId": "01-01"
    }

CI-ympäristö `CI`:

    {
      "baseUrl": "http://localhost:8100",
      "courseId": "fast-english-b1-c2",
      "lessonId": "01-01"
    }

Näin sama kokoelma toimii sekä kehittäjän koneella että putkessa. Ympäristö valitaan Postmanin oikeasta yläkulmasta tai Newman-komennon `-e`-parametrilla.

Muuttujien arvot voi myös johtaa toisistaan **Pre-request Script** -skriptissä:

    // Jos lessonId puuttuu, käytetään oletusta.
    if (!pm.collectionVariables.get("lessonId")) {
        pm.collectionVariables.set("lessonId", "01-01");
    }

Tämä on hyödyllistä, mutta sitä pitää käyttää harkiten. Piilotettu oletusarvo voi tehdä testistä vaikeasti ymmärrettävän. Selkeämpi tapa on määritellä oletukset ympäristöön ja pitää skriptit yksinkertaisina.

---

## 10. Ketjuttaminen ja Collection Runner

Postmanin suurin etu yksittäisiin curl-komentoihin verrattuna on **ketjuttaminen**. Pyyntö voi tallentaa vastauksestaan arvon, jonka seuraava pyyntö lukee.

Tyypillinen ketju tälle projektille:

1. `GET /api/health` varmistaa, että palvelin on käynnissä.
2. `GET /api/courses` hakee kurssilistan ja tallentaa ensimmäisen `course_id`:n.
3. `GET /api/courses/{{courseId}}` hakee kyseisen kurssin.
4. `GET /api/courses/{{courseId}}/lessons/{{lessonId}}` hakee oppitunnin.
5. `POST /api/progress/{{courseId}}/{{lessonId}}` merkitsee sen suoritetuksi.
6. `DELETE /api/progress/{{courseId}}/{{lessonId}}` palauttaa tilan.

Toisessa pyynnössä tallennus näyttää tältä:

    const courses = pm.response.json();

    pm.test("Kurssilista ei ole tyhjä", function () {
        pm.expect(courses).to.be.an("array").that.is.not.empty;
    });

    // Tallennetaan ensimmäinen kurssi seuraavia pyyntöjä varten.
    pm.collectionVariables.set("courseId", courses[0].course_id);

**Collection Runner** ajaa kaikki kokoelman pyynnöt valitussa järjestyksessä. Se näyttää yhteenvedon: montako testiä ajettiin, montako meni läpi ja montako epäonnistui. Sama voidaan tehdä komentoriviltä Newmanilla.

Järjestys on tärkeä. Jos DELETE ajetaan ennen POSTia, testi voi mennä läpi väärästä syystä tai kaatua turhaan. Siksi kokoelman järjestys dokumentoidaan ja nimetään niin, että se kertoo kulun: `01 Health`, `02 List courses`, `03 Get course` ja niin edelleen.

---

## 11. Negatiiviset testit

Positiivinen testi kertoo, että asiat toimivat oikein. Negatiivinen testi kertoo, että ne epäonnistuvat oikein. Jälkimmäinen on usein tärkeämpi, koska virhepolut jäävät helposti testaamatta.

Tälle projektille olennaiset negatiiviset testit:

| Pyyntö | Odotettu tulos |
| :--- | :--- |
| `GET /api/courses/olematon` | 404 ja `detail` |
| `GET /api/courses/{{courseId}}/lessons/99-99` | 404 ja `detail` |
| `GET .../lessons/{{lessonId}}?lang=xx` | 404 ja `detail` |
| `POST /api/progress/olematon/01-01` | 404 ja `detail` |
| `DELETE /api/progress/{{courseId}}/99-99` | 404 ja `detail` |

Esimerkki 404-testistä:

    pm.test("Olematon kurssi palauttaa 404", function () {
        pm.response.to.have.status(404);
    });

    pm.test("Virheellä on detail-viesti", function () {
        const body = pm.response.json();
        pm.expect(body).to.have.property("detail");
        pm.expect(body.detail).to.be.a("string").and.not.empty;
    });

Toinen tärkeä negatiivinen testi on väärä kieli. Backend palauttaa 404, jos oppitunnille ei ole pyydettyä kieliversiota. Tämä eroaa siitä, että kieli olisi kokonaan tuntematon: molemmissa tapauksissa vastaus on 404, mutta viesti kertoo eri asiasta.

    GET {{baseUrl}}/api/courses/{{courseId}}/lessons/{{lessonId}}?lang=xx

    pm.test("Tuntematon kieli palauttaa 404", function () {
        pm.response.to.have.status(404);
    });

    pm.test("Viesti mainitsee kielen", function () {
        const body = pm.response.json();
        pm.expect(body.detail).to.include("xx");
    });

Negatiiviset testit paljastavat usein sen, että virhe palautetaan oikealla statuskoodilla mutta väärällä viestillä. Sekin on sopimusrikkomus, jos frontend näyttää viestin käyttäjälle.

---

## 12. Postman vai pytest?

Postman ja `pytest` eivät kilpaile. Ne palvelevat eri tarkoitusta, ja hyvässä projektissa molemmat ovat käytössä.

| Näkökulma | Postman | pytest |
| :--- | :--- | :--- |
| Käyttötarkoitus | Tutkiminen, dokumentointi, manuaalinen tarkistus | Regressiotestaus koodissa |
| Kirjoittamisen nopeus | Nopea aloittaa | Hieman hitaampi |
| Versionhallinta | JSON-kokoelma | Python-koodi |
| Integraatio CI:hin | Newman | Suoraan `pytest` |
| Tietokantafikstuurit | Rajoitetut | Joustavat |
| Raportointi | Visuaalinen | Tekstipohjainen, JUnit |

Tässä projektissa **pytest on ensisijainen regressiotyökalu**. Se ajaa nopeasti, käyttää `TestClient`-asiakasta ilman erillistä palvelinta ja voi käyttää `tmp_path`-fixturea eristettyyn dataan. Postman täydentää tätä kahdella tavalla.

Ensinnäkin Postman on hyvä **tutkimiseen**. Kun uusi reitti rakennetaan, on nopeampaa kokeilla sitä Postmanissa kuin kirjoittaa ensin testi.

Toiseksi Postman on hyvä **sopimuksen dokumentointiin**. Kokoelma näyttää, mitä rajapinta lupaa, ja sen voi jakaa ihmiselle, joka ei lue Python-koodia.

Kolmas mahdollisuus on ajaa sama kokoelma Newmanilla CI:ssä. Se tuo lisävarmuuden erityisesti sellaiseen ympäristöön, jossa palvelin käynnistetään oikeasti eikä vain `TestClient`in kautta. Tämä on hyödyllistä siksi, että `TestClient` ohittaa osan verkkokerroksesta.

---

## 13. Newman ja automaattinen ajo

**Newman** on Postmanin komentorivityökalu. Se ajaa kokoelman ilman graafista käyttöliittymää, joten se sopii CI-putkeen.

Asennus:

    npm install --global newman

Ajo:

    newman run learning-platform.postman_collection.json \
      -e local.postman_environment.json \
      --reporters cli,junit \
      --reporter-junit-export results/newman-report.xml

`--reporters cli,junit` tuottaa sekä luettavan tekstiraportin että JUnit-XML-raportin. JUnit on hyödyllinen, koska GitHub Actions ja GitLab osaavat näyttää sen testituloksina.

Tyypillinen Newman-vaihe CI-putkessa:

    - name: Start backend
      run: |
          cd backend
          python -m uvicorn main:app --host localhost --port 8100 &
          sleep 2

    - name: Run Postman collection
      run: |
          newman run postman/learning-platform.postman_collection.json \
            -e postman/ci.postman_environment.json \
            --reporters cli,junit \
            --reporter-junit-export results/newman-report.xml

    - name: Upload report
      if: always()
      uses: actions/upload-artifact@v4
      with:
          name: newman-report
          path: results/newman-report.xml

Tässä on kolme tärkeää yksityiskohtaa. Backend pitää käynnistää taustalle ja odottaa, että se vastaa. Raportti pitää tallentaa myös epäonnistuneesta ajosta. Ja testidata pitää eristää, kuten edellisessä luvussa kuvattiin.

Windowsilla taustaprosessin käynnistys on hieman erilainen kuin Linuxissa. CI:ssä käytetään yleensä Linux-runneria, joten `&`-merkintä toimii. Paikallisesti kannattaa käynnistää backend omassa terminaalissaan ja ajaa Newman toisessa.

---

## 14. Tietoturva ja hyvät käytännöt

Postman-kokoelma on koodia, ja sitä koskevat samat säännöt kuin muutakin koodia.

**Älä tallenna salaisuuksia kokoelmaan.** API-avaimet, tokenit ja salasanat kuuluvat ympäristöön, jota ei commitoida. Repositorioon voi commitoida esimerkkiympäristön, jossa on tyhjät arvot.

**Käytä `.gitignore`-tiedostoa.** Postman voi tallentaa paikallisia ympäristöjä tiedostoihin, jotka sisältävät oikeita tunnuksia. Ne pitää jättää versionhallinnan ulkopuolelle.

**Älä käytä tuotantoa testiympäristönä.** POST- ja DELETE-pyynnöt muuttavat dataa. Ne pitää ajaa paikalliseen tai erilliseen testiympäristöön, ei tuotantoon.

**Nimeä pyynnöt selkeästi.** `GET kurssi` on parempi kuin `Request 3`. Kokoelma on dokumentaatio, ja sen pitää olla luettava.

**Pidä testit itsenäisinä.** Jos testi vaatii toisen testin suorittamisen, se on hauras. Ketjutus on hyväksyttävää silloin, kun se kuvaa oikeaa käyttöpolkua, mutta jokaisen testin pitäisi silti tarkistaa oma sopimuksensa.

**Tarkista myös otsikot.** `Content-Type: application/json` ja oikea statuskoodi ovat osa sopimusta. Pelkkä rungon tarkistus ei riitä.

**Dokumentoi, miten kokoelma ajetaan.** Uuden kehittäjän pitää pystyä ajamaan kokoelma ilman, että hän kysyy neuvoa. Lyhyt README kokoelman yhteydessä riittää.

---

## 15. Yhteenveto

Tässä luennossa opimme seuraavat asiat:

1. API-testi tarkistaa suoraan HTTP-sopimuksen: statuskoodin, otsikot ja JSON-rungon.
2. Postmanin peruskäsitteet ovat workspace, collection, request ja environment.
3. Muuttujat poistavat kovakoodatut osoitteet ja tekevät kokoelmasta siirrettävän.
4. `pm.test`-lohkot ajetaan vastauksen jälkeen ja raportoidaan erikseen.
5. Polkuparametrit ja kyselyparametrit pitää testata erikseen, myös oletusarvot.
6. POST ja DELETE muuttavat tilaa, joten ne pitää ajaa pareittain ja eristää testidataan.
7. Negatiiviset testit varmistavat, että virheet palautuvat oikein.
8. Postman sopii tutkimiseen ja dokumentointiin, `pytest` regressiotestaukseen.
9. Newman vie kokoelman CI-putkeen ja tuottaa JUnit-raportin.
10. Salaisuudet pidetään poissa kokoelmasta ja tuotantoa ei käytetä testiympäristönä.

---

## 16. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Miksi pelkkä statuskoodin tarkistaminen ei riitä API-testissä?

**Mallivastaus:** Koska `200 OK` kertoo vain, että pyyntö onnistui teknisesti. Se ei kerro, että vastauksen rakenne on oikea. Kenttiä voi puuttua, tyypit voivat olla väärin tai arvot voivat olla vääriä. Siksi pitää tarkistaa myös runko, kentät ja tarvittaessa otsikot.

### Kysymys 2: Mitä eroa on environment- ja collection-muuttujalla?

**Mallivastaus:** Environment-muuttuja kuuluu valittuun ympäristöön ja vaihtuu esimerkiksi paikallisen ja CI-ympäristön välillä. Collection-muuttuja kuuluu kokoelmaan ja on sama kaikissa ympäristöissä. Ympäristökohtainen osoite kannattaa laittaa environmentiin ja jaetut vakiot, kuten kurssin tunniste, kokoelmaan.

### Kysymys 3: Miksi POST- ja DELETE-testit pitää ajaa pareittain?

**Mallivastaus:** Koska ne muuttavat pysyvää tilaa. Jos POST merkitsee oppitunnin suoritetuksi eikä DELETE poista merkintää, seuraava testiajo alkaa eri tilasta ja voi antaa väärän tuloksen. Pari palauttaa alkutilan ja tekee testistä toistettavan.

### Kysymys 4: Miten testidata kannattaa eristää tässä projektissa?

**Mallivastaus:** Käynnistämällä backend `LEARNING_PLATFORM_DATA_DIR`-ympäristömuuttujan kanssa, jolloin edistyminen kirjoitetaan erilliseen hakemistoon, esimerkiksi `.postman-data/`. Näin testit eivät muuta kehityksen oikeaa `data/progress.json`-tiedostoa.

### Kysymys 5: Mitä negatiivinen testi tarkoittaa?

**Mallivastaus:** Testiä, joka varmistaa virhepolun toiminnan. Esimerkiksi olematon kurssi pitää palauttaa 404 ja virheviesti. Negatiivinen testi ei odota onnistumista vaan oikeaa epäonnistumista.

### Kysymys 6: Miksi oletuskielen testaaminen on tärkeää?

**Mallivastaus:** Koska oletusarvo on helppo rikkoa huomaamatta. Jos `lang`-parametri puuttuu, backend käyttää kurssin oletuskieltä. Jos oletus muuttuu vahingossa, käyttäjä saa väärän kieliversion, vaikka yksikään eksplisiittinen kielipyyntö ei hajoaisi.

### Kysymys 7: Milloin Postman on parempi kuin pytest?

**Mallivastaus:** Silloin kun halutaan tutkia rajapintaa nopeasti, dokumentoida sopimus visuaalisesti tai jakaa kokoelma henkilölle, joka ei lue Python-koodia. Postman on myös kätevä manuaaliseen tarkistukseen ennen testin kirjoittamista.

### Kysymys 8: Milloin pytest on parempi kuin Postman?

**Mallivastaus:** Silloin kun testejä ajetaan usein ja ne ovat osa regressiosarjaa. `pytest` integroituu suoraan koodiin, käyttää fixtureja ja toimii nopeasti ilman erillistä palvelinta. Se on parempi työkalu toistettavaan automaatioon.

### Kysymys 9: Mitä Newman tekee?

**Mallivastaus:** Newman ajaa Postman-kokoelman komentoriviltä ilman graafista käyttöliittymää. Se sopii CI-putkeen ja voi tuottaa eri muotoisia raportteja, esimerkiksi JUnit-XML:n, jonka CI-järjestelmä osaa näyttää.

### Kysymys 10: Miksi salaisuuksia ei saa tallentaa kokoelmaan?

**Mallivastaus:** Koska kokoelma commitoidaan repositorioon ja se jää historiaan. Salaisuus olisi kaikkien nähtävissä, vaikka se myöhemmin poistettaisiin. Salaisuudet kuuluvat ympäristöön, jota ei versioida, tai CI-järjestelmän salaisuuksien hallintaan.

### Kysymys 11: Mitä hyötyä on testien nimeämisestä selkeästi?

**Mallivastaus:** Koska epäonnistunut testi pitää pystyä tunnistamaan nopeasti. Nimi `"Kurssin course_id vastaa pyyntöä"` kertoo heti, mikä sopimus rikkoutui. Nimi `"Testi 3"` pakottaa lukemaan koodin ja selvittämään, mitä testattiin.

### Kysymys 12: Mitä seuraavaksi kannattaa tehdä tämän projektin API-testaukselle?

**Mallivastaus:** Seuraavaksi kannattaa luoda Postman-kokoelma, jossa on health-, kurssi-, oppitunti- ja edistymispyynnöt sekä positiiviset että negatiiviset testit. Sen jälkeen kokoelma viedään Newmanilla CI-putkeen eristettyyn datahakemistoon ja raportti tallennetaan artefaktina. Lopuksi tarkistetaan, että sama sopimus on katettu myös `pytest`-testeillä.

---

## 17. Seuraava askel

API-testauksen perusta on nyt hallussa: tiedämme, miten pyyntö rakennetaan, miten vastaus tarkistetaan ja miten kokoelma viedään automaattiajoon. Postman ei korvaa `pytest`-testejä vaan täydentää niitä tutkimisen ja dokumentoinnin työkaluna.

Tämä oli moduulin 4 viimeinen luento. Seuraavaksi siirrymme projektityöhön ja laadimme vaiheen F8 toteutussuunnitelman, jossa nykyinen E2E-työnkulku laajennetaan koko projektin CI-putkeksi ja API-sopimus katetaan sekä `pytest`- että Newman-testeillä.

Sitä ennen on hyvä pitää pieni tarkastuspiste ja varmistaa, että tämän luennon käsitteet ovat hallussa.
