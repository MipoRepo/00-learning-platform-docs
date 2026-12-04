# Toteutussuunnitelma – Vaihe F9 (Julkaisu ja pysyvä tallennus)

## 1. Tavoite

F9 vie sovelluksen paikallisesta kehitysversiosta julkaistavaksi demoksi ja korvaa väliaikaisen JSON-tiedostoon perustuvan edistymisen tallennuksen oikealla tietokannalla. Tavoitteena on, että edistyminen säilyy palvelimen uudelleenkäynnistyksen ja uuden julkaisun yli.

Vaiheessa on kaksi yhtä tärkeää osaa:

1. **Pysyvä tallennus:** edistyminen tallennetaan tietokantaan, joka toimii sekä paikallisesti että pilvessä.
2. **Julkaisu:** frontend ja backend viedään ilmaiseen tai krediiteillä katettuun pilvipalveluun, ja julkaisu voidaan toistaa dokumentoidun ohjeen mukaan.

Varsinainen pilveen vienti on viimeinen, manuaalinen osavaihe. Se vaatii käyttäjätilit ja salaisuudet, joita ei voi tallentaa repositorioon. Sitä ennen kaikki muu on toteutettavissa ja testattavissa tässä ympäristössä.

Tavoite ei ole rakentaa tuotantotason monikäyttäjäpalvelua. F9 tuottaa **julkaistavan demon**, jossa on yksi jaettu käyttäjäprofiili. Monen käyttäjän tunnistautuminen ja käyttäjäkohtainen edistyminen kuuluvat versioon 3.0.

## 2. Laajuus

### Mukana

1. Tallennuskerros, joka erottaa rajapintalogiikan tietokantatoteutuksesta.
2. SQLite-toteutus paikalliseen kehitykseen ja testeihin.
3. PostgreSQL-toteutus pilvijulkaisuun.
4. Automaattinen migraatio olemassa olevasta `data/progress.json`-tiedostosta tietokantaan.
5. JSON-toteutus varatienä, jotta vanhaan tallennukseen voi palata ongelmatilanteessa.
6. Transaktiot ja yhtäaikaisten kirjoitusten käsittely.
7. Docker-kuva backendille ja julkaisukonfiguraatio valittuun pilveen.
8. Frontendin julkaisukonfiguraatio valittuun pilveen.
9. Savutestiskripti julkaistua ympäristöä vasten.
10. Julkaisuohje, rollback-ohje ja versiointi.
11. CI-putken laajennus: PostgreSQL-integraatiotesti ja Docker-kuvan rakennus.
12. Dokumentaation päivitys: arkkitehtuuri, tietomalli, testitapaukset, README ja TODO.

### Ei mukana tässä vaiheessa

1. Käyttäjätunnistus, salasanat ja monikäyttäjätuki.
2. Käyttäjäkohtainen edistyminen ja profilien hallinta.
3. Maksulliset pilvipalvelut, kiinteät kuukausikulut tai ajonaikainen AI-riippuvuus.
4. Tietokannan hallintakäyttöliittymä.
5. Automaattinen Continuous Deployment ilman ihmisen hyväksyntää.
6. Mobiilisovellus.
7. Visuaalinen regressiotestaus ja usean selaimen matrix.

Yksi jaettu profiili on tietoinen rajaus. Julkinen demo näyttää saman edistymisen kaikille vierailijoille, joten demo ei sovellu oikeaan opetuskäyttöön ennen tunnistautumista.

## 3. Nykytila ja lähtökohta

F8:n jälkeen sovellus on MVP-valmis ja CI-putki on vihreä. Edistyminen tallennetaan edelleen `data/progress.json`-tiedostoon, ja julkaisu on tekemättä.

| Osa-alue | Nykytila | Puute |
| :--- | :--- | :--- |
| Tallennus | `data/progress.json`, koko tiedosto luetaan ja kirjoitetaan kerralla | Ei transaktioita, ei tietokantaa, ei pysyvyyttä pilvessä |
| Tallennusrajapinta | `read_progress_data` ja `write_progress_data` `main.py`-tiedostossa | Rajapintalogiikka ja tallennus ovat kytketty toisiinsa |
| Migraatio | Ei migraatiota | Olemassa oleva edistyminen pitää siirtää käsin |
| Backendin paketointi | Paikallinen `uvicorn`-komento | Ei Docker-kuvaa eikä julkaisukonfiguraatiota |
| Frontendin julkaisu | Paikallinen `next dev` ja `next build` | Ei julkaisukonfiguraatiota eikä julkaisuohjetta |
| Tietokanta | Ei tietokantaa | Pilvessä JSON-tiedosto katoaa uudelleenjulkaisussa |
| Savutesti | Manuaalinen `GET /api/health` | Ei toistettavaa skriptiä |
| CI | 5 jobia, SQLite puuttuu | Ei PostgreSQL-integraatiotestiä eikä Docker-buildia |

Lähtötila varmistetaan ennen ensimmäistä koodimuutosta: `pytest` 19/19, `lint`, `typecheck`, `build`, E2E 9/9 ja Newman 14/14. Lisäksi `data/progress.json`-tiedostosta otetaan SHA-256-tiiviste ja varmuuskopio.

## 4. Arkkitehtuuri: tallennuskerros ja julkaisu

Tallennus jaetaan kolmeen kerrokseen. Rajapintafunktiot eivät enää tiedä, onko tallennus JSON-tiedosto, SQLite vai PostgreSQL.

```mermaid
graph TD
    A["FastAPI-reitit"] --> B["ProgressRepository-rajapinta"]
    B --> C["SqliteProgressRepository"]
    B --> D["PostgresProgressRepository"]
    B --> E["JsonProgressRepository (varatie)"]
    C --> F["data/progress.db"]
    D --> G["Pilvi: PostgreSQL"]
    E --> H["data/progress.json"]
```

Julkaisussa komponentit ovat erillisiä palveluita:

```mermaid
graph LR
    A["Selain"] --> B["Pilvi: Next.js frontend"]
    B --> C["Pilvi: FastAPI backend"]
    C --> D["Pilvi: PostgreSQL"]
    C --> E["content-modules: kurssien JSON"]
```

Yllä oleva kuva on provider-neutral. Vaihtoehdossa A frontend on Vercelissä, backend Renderissä ja tietokanta Supabasessa. Vaihtoehdoissa B ja C samat roolit toteutetaan AWS:n tai Azuren palveluilla.

Perustelut:

1. **Vercel** sopii Next.js-sovellukselle ja tarjoaa ilmaisen Hobby-tason.
2. **Render** ajaa Docker-kontissa olevan FastAPI-backendin ilmaisella web service -tasolla.
3. **Supabase** tarjoaa ilmaisen PostgreSQL-tietokannan, joka säilyy palvelimen uudelleenkäynnistysten yli.
4. **SQLite** pitää paikallisen kehityksen nopeana eikä vaadi erillistä palvelinta.
5. **JSON-varatie** mahdollistaa paluun vanhaan tallennukseen ilman koodimuutosta.
6. **AWS ja Azure** ovat vaihtoehtoisia kohdealustoja, jos krediitit tai infra-oppiminen painavat enemmän kuin 0 euron pysyvyys.

Vaihtoehdossa A Renderin ilmainen web service sammuu käyttämättömyyden jälkeen. Ensimmäinen pyyntö voi kestää kymmeniä sekunteja. Tämä on hyväksytty demo-rajoitus, ei virhe.

## 5. Tietomalli

Tietokannassa on kolme taulua. Prosenttiosuutta ei tallenneta, koska se voidaan laskea aina suoritettujen oppituntien ja kurssin kokonaismäärän perusteella.

    preferences
        id INTEGER PRIMARY KEY
        ui_language TEXT NOT NULL
        theme TEXT NOT NULL

    courses
        course_id TEXT PRIMARY KEY
        preferred_course_language TEXT NOT NULL
        last_accessed_lesson TEXT NULL

    completed_lessons
        course_id TEXT NOT NULL
        lesson_id TEXT NOT NULL
        completed_at TEXT NOT NULL
        PRIMARY KEY (course_id, lesson_id)
        FOREIGN KEY (course_id) REFERENCES courses(course_id) ON DELETE CASCADE

`preferences`-taulussa on täsmälleen yksi rivi (`id = 1`). Se säilyttää nykyisen `progress.json`-rakenteen yleiset asetukset, vaikka frontend tallentaa kielen ja teeman toistaiseksi selaimeen.

`completed_lessons`-taulun yhdistetty pääavain estää saman oppitunnin merkitsemisen kahdesti. `completed_at` tallentaa UTC-ajan ISO 8601 -muodossa ja mahdollistaa myöhemmän aikajanan ilman skeemamuutosta.

SQLite-tietokanta sijaitsee oletuksena polussa `data/progress.db`. PostgreSQL-yhteys muodostetaan ympäristömuuttujasta.

## 6. Tallennusrajapinta ja migraatio

Uusi tiedosto `backend/storage.py` sisältää rajapinnan ja toteutukset. Rajapinta määrittelee vähintään seuraavat operaatiot:

1. `get_preferences()` palauttaa käyttöliittymän asetukset.
2. `update_preferences(ui_language, theme)` tallentaa asetukset.
3. `get_course_progress(course_id, default_language)` palauttaa kurssin edistymisen.
4. `mark_completed(course_id, lesson_id)` merkitsee oppitunnin suoritetuksi.
5. `unmark_completed(course_id, lesson_id)` poistaa suoritusmerkinnän.
6. `import_from_json(path)` siirtää vanhan JSON-datan tietokantaan.
7. `health()` kertoo tallennuksen tilan ja tietokantayhteyden.

Reitit käyttävät jatkossa vain rajapintaa. Ne eivät avaa tiedostoa eivätkä kirjoita SQL:ää suoraan. Tämä pitää `main.py`-tiedoston lyhyenä ja tekee uusien tallennustapojen lisäämisestä hallittua.

### Ympäristömuuttujat

| Muuttuja | Oletusarvo | Tarkoitus |
| :--- | :--- | :--- |
| `LEARNING_PLATFORM_STORAGE` | `sqlite` | Tallennustapa: `sqlite`, `postgres` tai `json` |
| `LEARNING_PLATFORM_DATA_DIR` | `data/` | SQLiten ja JSON-varmuuskopion hakemisto |
| `LEARNING_PLATFORM_DATABASE_URL` | – | PostgreSQL-yhteys, esimerkiksi Supabase |
| `LEARNING_PLATFORM_CORS_ORIGINS` | `http://localhost:3000,http://localhost:8000` | Sallitut selainten origin-osoitteet |

PostgreSQL-yhteys vaatii SSL-asetuksen (`sslmode=require`). Salasana ei koskaan ole repositoriossa eikä oletusarvossa.

### Migraation kulku

1. Sovellus käynnistyy ja lukee tallennustavan.
2. SQLite-tietokanta luodaan, jos sitä ei ole.
3. Jos tietokanta on tyhjä ja `data/progress.json` on olemassa, tiedosto validoidaan Pydantic-mallilla.
4. Validoidut kurssit, oppitunnit ja asetukset kirjoitetaan yhdessä transaktiossa.
5. Alkuperäinen JSON jätetään paikalleen varmuuskopioksi.
6. Migraatio kirjaa lokiin siirrettyjen kurssien ja oppituntien määrän.
7. Jos migraatio epäonnistuu, transaktio perutaan eikä tietokantaan jää puolikasta dataa.

Migraatio on idempotentti. Toinen käynnistys ei kopioi samoja rivejä uudelleen, koska taulujen pääavaimet estävät duplikaatit.

Erillinen komento `python backend/migrate_progress.py` mahdollistaa migraation ajamisen käsin ennen julkaisua. Komento tulostaa yhteenvedon ja palauttaa virhekoodin, jos validointi epäonnistuu.

### Varatie

Jos tietokannassa havaitaan ongelma julkaisun jälkeen, tallennustapa voidaan vaihtaa takaisin JSON-tiedostoon asettamalla `LEARNING_PLATFORM_STORAGE=json`. Tämä ei vaadi uutta koodijulkaisua, vain ympäristömuuttujan muutoksen ja palvelun uudelleenkäynnistyksen. Varatienä toimiminen on yksi F9:n hyväksymiskriteereistä.

## 7. PostgreSQL ja CI

PostgreSQL-toteutus käyttää SQLAlchemy 2.0:n Core-rajapintaa ja `psycopg`-ajuria. Uudet riippuvuudet lisätään `backend/requirements.txt`-tiedostoon.

SQLite ja PostgreSQL jakavat saman skeeman ja samat kyselyt. SQLAlchemy huolehtii eroista parametrien ja transaktioiden välillä. Erillistä ORM-mallikerrosta ei tarvita, koska tauluja on vain kolme.

CI-putkeen lisätään PostgreSQL-palvelucontainer:

    services:
        postgres:
            image: postgres:16
            env:
                POSTGRES_USER: test
                POSTGRES_PASSWORD: test
                POSTGRES_DB: learning_platform_test
            ports:
                - 5432:5432
            options: >-
                --health-cmd pg_isready
                --health-interval 10s
                --health-timeout 5s
                --health-retries 5

Testit ajetaan kahtena ajona:

1. Oletusajo SQLite-tietokantaa vasten.
2. PostgreSQL-ajo ympäristömuuttujalla `LEARNING_PLATFORM_TEST_DATABASE_URL`.

PostgreSQL-testit ohitetaan (`skip`) silloin, kun ympäristömuuttujaa ei ole asetettu. Näin paikallinen kehittäjä voi ajaa nopean testisarjan ilman tietokantapalvelinta.

Sama backend-job rakentaa Docker-kuvan ja tarkistaa, että se käynnistyy. Docker-imageä ei työnnetä mihinkään rekisteriin tässä vaiheessa, koska julkaisualusta voi rakentaa kuvan suoraan GitHub-repositoriosta.

## 8. Julkaisuarkkitehtuuri ja pilvivaihtoehdot

Sovelluksen julkaisukelpoiset osat pidetään pilvipalvelusta riippumattomina: backendistä rakennetaan Docker-kuva, konfiguraatio annetaan ympäristömuuttujilla ja tietokanta on PostgreSQL. Siksi sama toteutus voidaan viedä Verceliin ja Renderiin, AWS:ään tai Azureen ilman koodimuutoksia. Pilvikohtainen konfiguraatio tehdään vasta F9.6:ssa, kun julkaisutavoite on valittu.

### 8.1 Vaihtoehtojen vertailu

| Vaihtoehto | Frontend | Backend | Tietokanta | Kustannus | Työmäärä | Sopivuus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| A: Vercel + Render + Supabase | Vercel Hobby | Render Free | Supabase Free | 0 € | Pieni | Ensisijainen demo |
| B: AWS | Amplify Hosting tai S3 + CloudFront | App Runner tai ECS Fargate | RDS PostgreSQL | 100 $ krediitit, sen jälkeen laskutus | Suuri | Infra-oppiminen |
| C: Azure | Static Web Apps tai Container Apps | Container Apps | Azure Database for PostgreSQL | 100 $ krediitit, sen jälkeen laskutus | Suuri | Azure-oppiminen |

AWS:n ja Azuren 100 dollarin krediitit ovat **tilapäinen etu**, eivät pysyvästi ilmainen taso. Krediittien loputtua resursseista voidaan laskuttaa. Siksi ne sopivat opiskeluun ja määräaikaiseen demoon, eivät pitkäaikaiseen 0 euron ylläpitoon ilman kustannusvahtia.

### 8.2 Suositus

Ensisijainen julkaisutavoite on **vaihtoehto A**, koska se on halvin, nopein ja vaatii vähiten pilvi-infrastruktuurin osaamista. Se sopii F9:n demo-tavoitteeseen.

Vaihtoehdot B ja C ovat perusteltuja silloin, kun tavoitteena on oppia AWS- tai Azure-ympäristöä tai kun krediitit halutaan käyttää hyödyksi. Silloin otetaan käyttöön budjettihälytys, resurssit merkitään tunnisteilla ja ne puretaan demon jälkeen. Koodi ja Docker-kuva pysyvät samoina kaikissa vaihtoehdoissa.

### 8.3 Vaihtoehto A: Vercel + Render + Supabase

| Palvelu | Rooli | Ilmaistaso | Rajoitus |
| :--- | :--- | :--- | :--- |
| Vercel | Frontend | Hobby | Kaupallinen käyttö rajoitettu |
| Render | Backend | Free web service | Sammuu käyttämättömyyden jälkeen |
| Supabase | PostgreSQL | Free | Tietokanta voi pysähtyä pitkän käyttämättömyyden jälkeen |
| GitHub Actions | CI | Public repo | Julkisen repositorion minuutit ilmaisia |

Julkaisun kulku:

1. Supabase-projekti luodaan ja tietokannan yhteysosoite kopioidaan.
2. Renderiin luodaan web service repositoriosta `render.yaml`-tiedoston avulla.
3. Renderiin asetetaan `LEARNING_PLATFORM_STORAGE=postgres`, `LEARNING_PLATFORM_DATABASE_URL` ja `LEARNING_PLATFORM_CORS_ORIGINS`.
4. Backend julkaistaan ja `GET /api/health` tarkistetaan.
5. Verceliin yhdistetään repositorion `frontend/`-hakemisto.
6. Verceliin asetetaan `NEXT_PUBLIC_API_BASE_URL` osoittamaan Renderin backendin.
7. Frontend julkaistaan ja CORS-asetus päivitetään vastaamaan Vercelin osoitetta.
8. Ajetaan savutestiskripti julkaistua ympäristöä vasten.
9. Kirjataan julkaisun versio, päivämäärä ja savutestin tulos.

### 8.4 Vaihtoehto B: AWS

| Palvelu | Rooli | Huomio |
| :--- | :--- | :--- |
| AWS Amplify Hosting | Next.js-frontend | Tukee SSR:ää; S3 + CloudFront vain, jos frontend viedään staattisena |
| AWS App Runner | Docker-backend | Yksinkertaisin tapa ajaa FastAPI-konttia |
| Amazon RDS for PostgreSQL | Tietokanta | Free tier on määräaikainen; varmista ehdot ennen käyttöönottoa |
| AWS Budgets | Kustannusvahti | Hälytys esimerkiksi 1, 5 ja 10 dollarin kohdalla |

AWS:n kuluriskit liittyvät erityisesti RDS-instanssiin, NAT Gateway -palveluun, kuormantasaajiin ja jatkuvasti käynnissä oleviin kontteihin. Demo pidetään mahdollisimman pienenä: yksi backend-kontti, yksi pieni tietokanta ja staattinen frontend, jos SSR ei ole välttämätön.

### 8.5 Vaihtoehto C: Azure

| Palvelu | Rooli | Huomio |
| :--- | :--- | :--- |
| Azure Static Web Apps | Next.js-frontend | Tarkista Next.js-tuen rajoitukset ennen julkaisua |
| Azure Container Apps | Docker-backend | Skaalautuu nollaan, mutta voi silti laskuttaa vähimmäismäärän |
| Azure Database for PostgreSQL | Tietokanta | Flexible Server; valitse pienin kehitystaso |
| Azure Cost Management | Kustannusvahti | Budjetti ja hälytys ennen ensimmäistä julkaisua |

Azuren edu on valmiiksi rakennettu ympäristöjen ja salaisuuksien hallinta. Haittana on suurempi määrä konfiguroitavia resursseja ja se, että ilmaisen tilin krediitit ovat määräaikaisia.

### 8.6 Yhteinen toteutus kaikissa vaihtoehdoissa

Riippumatta pilvestä käytössä ovat samat rakennuspalikat:

1. Backend ajetaan Docker-kuvana ja kuuntelee ympäristömuuttujan `PORT` osoittamaa porttia.
2. Tietokantayhteys annetaan muuttujalla `LEARNING_PLATFORM_DATABASE_URL`.
3. Tallennustapa valitaan muuttujalla `LEARNING_PLATFORM_STORAGE=postgres`.
4. CORS sallii vain julkaistun frontendin osoitteen.
5. Terveystarkistus on `GET /api/health`.
6. Savutesti ajetaan `scripts/smoke_test.py`-skriptillä.
7. Salaisuudet annetaan vain pilvipalvelun ympäristömuuttujina.

Näin F9.1–F9.5 voidaan toteuttaa ilman päätöstä pilvestä. Vasta F9.6:ssa valitaan A, B tai C ja tehdään kyseisen palvelun konfiguraatio.

### 8.7 Savutesti

Uusi tiedosto `scripts/smoke_test.py` käyttää vain Pythonin standardikirjastoa. Se ei vaadi asennettavia riippuvuuksia.

Skripti tarkistaa:

1. `GET /api/health` palauttaa `200` ja tilan `ok`.
2. `GET /api/courses` palauttaa vähintään yhden kurssin.
3. `GET /api/progress/{course_id}` palauttaa validin rakenteen.
4. Tallennustapa raportoidaan health-vastauksessa.

Skripti ei kirjoita dataa, joten se voidaan ajaa tuotantoa vasten turvallisesti. Se palauttaa virhekoodin `1`, jos jokin tarkistus epäonnistuu.

### 8.8 Rollback

Jos julkaisu epäonnistuu:

1. Frontendissä palataan edelliseen onnistuneeseen deploymentiin.
2. Backendissä palataan edelliseen imageen tai committiin.
3. Jos vika on tietokannassa, vaihdetaan `LEARNING_PLATFORM_STORAGE=json` ja käynnistetään backend uudelleen.
4. AWS:ssä ja Azuressa tarkistetaan lisäksi, ettei epäonnistunut julkaisu jättänyt käyntiin laskutettavia resursseja.
5. Kirjataan vian syy ja korjaava toimenpide.

Tietokantaskeema on yhteensopiva taaksepäin: F9 ei poista sarakkeita eikä muuta olemassa olevien sarakkeiden merkitystä. Siksi vanha backend-versio voi lukea samaa tietokantaa.

## 9. Turvallisuus ja käyttöoikeudet

1. Salaisuudet annetaan vain julkaisualustan ympäristömuuttujina.
2. Repositorioon ei lisätä `.env`-tiedostoa eikä tietokannan salasanaa.
3. PostgreSQL-yhteys vaatii SSL:n.
4. Backend ei paljasta health-vastauksessa salasanoja eikä yhteysosoitetta.
5. CORS sallii vain tunnetut frontend-osoitteet.
6. Julkinen demo ei sisällä henkilötietoja eikä tunnistautumista.
7. Tietokantaan kirjoitetaan vain kurssitunnisteita ja oppituntitunnisteita, ei käyttäjän syöttämää tekstiä.

Koska tunnistautumista ei ole, kuka tahansa voi muuttaa jaettua edistymistä. Tämä on hyväksytty demo-rajoitus ja kirjataan sekä README-tiedostoon että julkaisuohjeeseen.

## 10. Kustannukset

Ensisijainen tavoite on edelleen 0 euron infrastruktuuri. Vaihtoehto A pysyy siinä.

1. Vercel Hobby on ilmainen.
2. Renderin free web service on ilmainen.
3. Supabase Free -taso riittää yhden käyttäjän demoon.
4. GitHub Actions on julkisessa repositoriossa ilmainen.
5. Docker-kuva rakennetaan CI:ssä, ei erillisellä maksullisella palvelulla.
6. Tietokanta sijaitsee Supabasessa, joten Render ei tarvitse maksullista levyä.

AWS:n ja Azuren 100 dollarin krediitit eivät muuta pysyvää tavoitetta. Ne ovat määräaikainen opiskelu- ja demobudjetti. Kun krediitit loppuvat, resursseista voidaan laskuttaa normaalihinnaston mukaan.

Kustannusvahdit otetaan käyttöön ennen B- tai C-vaihtoehdon julkaisua:

1. Budjettihälytys 1, 5 ja 10 dollarin kohdalla.
2. Kaikki resurssit merkitään tunnisteella `project=learning-platform` ja `environment=demo`.
3. Vältetään NAT Gatewaytä, kuormantasaajia ja muita jatkuvasti laskutettavia taustaresursseja.
4. Tietokanta pidetään pienimmässä kehityskoossa ja pysäytetään, kun demoa ei käytetä.
5. Resurssit puretaan demon jälkeen tai siirretään takaisin vaihtoehtoon A.
6. Ennen julkaisua tarkistetaan palvelun ajantasaiset ilmaistasoehdot, koska ne voivat muuttua.

Kustannusriski syntyy siitä, että pilvipalvelu muuttaa ilmaistasoaan, krediitit loppuvat kesken demon tai jokin taustaresurssi jää käyntiin. Siksi jokainen B/C-julkaisu kirjataan erikseen ja sille asetetaan purkamispäivä.

## 11. Hyväksymiskriteerit

F9 on valmis, kun kaikki seuraavat ehdot täyttyvät.

1. Tallennusrajapinta on erotettu `main.py`-tiedostosta ja reitit käyttävät sitä.
2. SQLite on paikallinen oletustallennus ja API käyttäytyy kuten ennen.
3. PostgreSQL-toteutus toimii ja sen testit ajetaan CI:ssä.
4. JSON-migraatio siirtää olemassa olevan edistymisen ja on idempotentti.
5. JSON-varatie toimii ympäristömuuttujalla ilman koodimuutosta.
6. Yhtäaikaiset kirjoitukset eivät katoa eivätkä riko tietokantaa.
7. Kaikki aiemmat testit ja uudet tallennus- ja migraatiotestit menevät läpi.
8. `data/progress.json`-tiedoston SHA-256 ei muutu testiajon aikana.
9. Docker-kuva rakentuu CI:ssä ja käynnistyy.
10. Savutestiskripti toimii paikallista backendia vasten.
11. Julkaisuohje, rollback-ohje ja ympäristömuuttujat on dokumentoitu.
12. Pilvijulkaisu on tehty valittuun vaihtoehtoon (A, B tai C) ja savutesti on kirjattu tuloksineen.
13. `mkdocs build --strict` ja traceability menevät läpi.
14. Kaikki muutokset on commitoitu ja CI on vihreä.
15. Jos julkaisutavoite on B tai C, budjettihälytys ja resurssien purkusuunnitelma on dokumentoitu.

Kohta 12 on manuaalinen, koska se vaatii käyttäjän pilvitilit ja salaisuudet. Jos tilit eivät ole käytettävissä, F9 voidaan päättää kohtaan 11 ja merkitä julkaisu erilliseksi avoimeksi tehtäväksi.

## 12. Toteutusjärjestys

| Osavaihe | Sisältö | Tarkistus |
| :--- | :--- | :--- |
| F9.1 | Tallennusrajapinta, SQLite-toteus ja skeema | `pytest`, API-testit |
| F9.2 | JSON-migraatio, varatie ja migraatiokomento | Migraatiotestit, SHA-vertailu |
| F9.3 | PostgreSQL-toteutus ja CI-palvelucontainer | PostgreSQL-testit CI:ssä |
| F9.4 | Dockerfile, provider-neutral julkaisukonfiguraatio ja savutesti | Docker-build, savutesti |
| F9.5 | Julkaisuohjeet (A/B/C), rollback, versiointi ja dokumentaatio | `mkdocs build --strict` |
| F9.6 | Valitun pilven julkaisu ja savutesti | Julkaistu demo, kirjattu tulos |

Jokainen osavaihe päättyy paikallisiin tarkistuksiin ja erilliseen commitiin. Näin vika paikantuu pieneen muutokseen eikä koko julkaisuketjuun.

## 13. Riskit ja niiden hallinta

| Riski | Vaikutus | Hallinta |
| :--- | :--- | :--- |
| Migraatio kadottaa dataa | Käyttäjän edistyminen katoaa | Varmuuskopio, validointi, transaktio, idempotentti import |
| SQLite ja PostgreSQL käyttäytyvät eri tavoin | Testit menevät läpi vain toisella alustalla | Sama skeema ja samat testit molemmille |
| Ilmaistaso sammuu | Ensimmäinen pyyntö hidastuu | Dokumentoidaan demo-rajoitus, ei käytetä tuotantoon |
| A: Supabase-projekti pysähtyy | Tietokantayhteys epäonnistuu | Herätys ohjeistetaan; health kertoo tilan |
| A: Renderin free service nollautuu | Ympäristömuuttujat katoavat | Julkaisuohje ja `render.yaml` versioidaan |
| Salaisuus päätyy repositorioon | Tietoturvavuoto | `.gitignore`, ympäristömuuttujat, salaisuuksien tarkistus |
| Docker ei ole paikallisesti | Paketointia ei voi testata käsin | CI rakentaa kuvan jokaisesta muutoksesta |
| Pilvitilit puuttuvat | Julkaisua ei voi tehdä | F9.6 merkitään manuaaliseksi; muu valmistelu tehdään loppuun |
| AWS/Azure-krediitit loppuvat | Odottamaton lasku | Budjettihälytys, pienin resurssikoko, purkusuunnitelma |
| Pilvipalvelun ilmaistaso muuttuu | Kustannus tai julkaisun estyminen | Ehdot tarkistetaan ennen julkaisua; A-vaihtoehto varalla |
| AWS/Azure-konfiguraatio monimutkainen | Julkaisu viivästyy | Docker ja ympäristömuuttujat pidetään provider-neutral; vaiheittainen ohje |
| Taustaresurssi jää käyntiin | Jatkuva laskutus | Tunnisteet, budjettihälytys ja erillinen purkuvaihe |
| JSON-varatie ja tietokanta eriytyvät | Data näyttää erilaiselta | Yksi lähde kerrallaan, ei rinnakkaista kirjoitusta |

## 14. Dokumentaatiopäivitykset

1. `docs/03-arkkitehtuuri/tietomalli.md`: tietokantaskeema ja tallennuskerros.
2. `docs/03-arkkitehtuuri/teknologiavalinnat.md`: SQLite, PostgreSQL ja julkaisupalvelut.
3. `docs/05-testaus-ja-julkaisu/index.md`: F9:n testi- ja julkaisutulokset.
4. `docs/05-testaus-ja-julkaisu/testitapaukset.md`: tallennuksen ja migraation testitapaukset.
5. `docs/05-testaus-ja-julkaisu/julkaisu.md`: julkaisu- ja rollback-ohjeet vaihtoehdoille A, B ja C.
6. `docs/06-opiskelu-ja-luennot/index.md`: osaamismatriisi ja tarkastuspiste.
7. `docs/todo.md`: F9:n osavaiheet ja avoimet kohdat.
8. Sovellusrepositorion `README.md`: tallennustavat, migraatio, Docker ja julkaisu.
9. `mkdocs.yml`: F9-suunnitelman ja julkaisuohjeen navigaatio.

## 15. Tila ja seuraava askel

Tämä suunnitelma laadittiin 3.12.2026. Sitä päivitettiin samana päivänä lisäämällä AWS- ja Azure-julkaisuvaihtoehdot sekä kustannusvahdit. F9.1–F9.3 toteutettiin 3.12.2026, F9.4 4.12.2026 ja F9.5 4.12.2026.

| Osavaihe | Tila | Tulos |
| :--- | :--- | :--- |
| F9.1 Tallennusrajapinta ja SQLite | 🟢 Valmis | `ProgressRepository`, SQLite/PostgreSQL-toteutus ja automaattinen JSON-tuonti; commit `f59ea28`, CI 5/5 |
| F9.2 JSON-migraatio ja varatie | 🟢 Valmis | Validoitu `migrate_progress.py`, varatien API-testi ja BOM-tuki; commit `bc1efd4`, CI 5/5 |
| F9.3 PostgreSQL ja CI | 🟢 Valmis | `psycopg`-ajuri, URL-normalisointi, 8 integraatiotestiä ja `postgres:16`-palvelucontainer; commit `d0074c2`, CI 5/5 |
| F9.4 Paketointi ja julkaisukonfiguraatio | 🟢 Valmis | `Dockerfile`, `render.yaml`, `.env.example`, `.dockerignore` ja savutesti; commit `5f463f7`, CI 5/5 (ajo `47242860595`) |
| F9.5 Julkaisuohje ja dokumentaatio | 🟢 Valmis | Julkaisuohje A/B/C, ympäristömuuttujat, versiointi `v1.0.0-rc.1` ja rollback-ohje; `julkaisu.md`, commit `b292f49`, CI 5/5 |
| F9.6 Pilvijulkaisu ja savutesti | 🟡 Valmisteltu | Klikkauskohtainen `pilvijulkaisun-manuaali.md` valmis; odottaa käyttäjän tilejä ja julkaisua |

### F9.1 toteutuksen todisteet

F9.1 lisäsi `backend/storage.py`-tiedostoon tallennusrajapinnan ja kolme toteutusta: SQLiten, PostgreSQL:n ja JSON-varatien. `main.py` käyttää rajapintaa lazy-olion kautta, joten testit voivat vaihtaa datahakemiston ilman globaalia tietokantayhteyttä.

Ensimmäisellä tietokantakäytöllä vanha `data/progress.json` tuodaan automaattisesti, jos tietokanta on tyhjä. `storage_meta`-tauluun kirjataan `json_import_completed`, joten tuonti tapahtuu vain kerran. Vanha JSON-tiedosto jää paikoilleen varmuuskopioksi.

Paikalliset tarkistukset:

- `pytest` 27/27, joista 8 uutta tallennus- ja migraatiotestiä.
- E2E 9/9 ja Newman 52/52 assertiota.
- `lint`, `typecheck` ja `build` läpi.
- `data/progress.json` SHA256 pysyi samana: `C727E61B...4517A4`.
- `data/progress.db` ei päätynyt versionhallintaan.

CI-ajo `47047025616` valmistui 5/5 jobilla vihreänä. Seuraavaksi F9.2 viimeisteli migraatiokomennon, validoinnin ja varatien testit.

### F9.2 toteutuksen todisteet

F9.2 lisäsi `backend/migrate_progress.py`-komentotyökalun. Se validoi `data/progress.json`-tiedoston Pydantic-mallilla ennen tietokantayhteyden avaamista, tukee `--dry-run`-tilaa ja käyttää `auto_import=False`-asetusta, jotta komento voi itse kertoa migraation tuloksen.

Migraatio on idempotentti. Jos `storage_meta`-taulussa on jo merkintä `json_import_completed`, komento ei muuta tietokantaa. Rikkinäinen JSON palauttaa virhekoodin `1` eikä kirjoita tietokantaan mitään. UTF-8 BOM hyväksytään, koska Windows-työkalut voivat lisätä sen tiedoston alkuun.

JSON-varatie testataan API-tasolla: `LEARNING_PLATFORM_STORAGE=json` ohjaa edistymisen `data/progress.json`-tiedostoon, ei luo SQLite-tietokantaa ja raportoi health-vastauksessa tallennustavan `json`.

Paikalliset tarkistukset:

- `pytest` 42/42, joista 15 uutta migraatio- ja validointitestiä.
- E2E 9/9 ja Newman 52/52 assertiota.
- `lint`, `typecheck` ja `build` läpi.
- `data/progress.json` SHA256 pysyi samana: `C727E61B...4517A4`.
- `data/progress.db` ei päätynyt versionhallintaan.

CI-ajo `47048781911` valmistui 5/5 jobilla vihreänä. Seuraavaksi F9.3 otti käyttöön PostgreSQL-ajurin ja integraatiotestit CI:ssä.

### F9.3 toteutuksen todisteet

F9.3 otti käyttöön `psycopg`-ajurin ja PostgreSQL-integraatiotestit. `storage.py` sai `normalize_database_url`-apufunktion, joka muuntaa pilvipalvelun `postgres://`- ja `postgresql://`-osoitteet muotoon `postgresql+psycopg://`. Ilman tätä SQLAlchemy yrittäisi käyttää psycopg2-ajuria, jota ei ole asennettu.

`backend/tests/test_postgres.py` sisältää kahdeksan integraatiotestiä: health-vastaus, ajurin valinta, merkintä ja poisto, tuntemattoman kurssin oletusarvot, JSON-migraatio, migraation idempotenssi, käyttöliittymän asetusten kierrätys ja `is_empty`-tilan vaihtuminen. Testit ohitetaan, jos `LEARNING_PLATFORM_TEST_DATABASE_URL` puuttuu, joten paikallinen nopea testisarja toimii ilman tietokantapalvelinta.

CI:n backend-job sai `postgres:16`-palvelucontainerin ja erillisen vaiheen, joka ajaa PostgreSQL-testit ja tallentaa `pytest-postgres-report`-artefaktin. Näin PostgreSQL-validointi tapahtuu oikeaa palvelinta vasten jokaisessa ajossa.

Paikalliset tarkistukset:

- `pytest` 44/44 ja 8 ohitettua ilman testitietokantaa.
- E2E 9/9 ja Newman 52/52 assertiota.
- `lint`, `typecheck` ja `build` läpi.
- `data/progress.json` SHA256 pysyi samana: `C727E61B...4517A4`.
- `data/progress.db` ei päätynyt versionhallintaan.
- Paikallinen PostgreSQL puuttui (ei Dockeria eikä `psql`-komentoa), joten varsinainen PostgreSQL-validointi tapahtui CI:ssä.

CI-ajo `47049917845` valmistui 5/5 jobilla vihreänä. Backend-jobin vaihe `Aja PostgreSQL-integraatiotestit` onnistui ja `pytest-postgres-report`-artefakti syntyi. Koko testisarja on nyt 52 testiä: 21 API-, 17 tallennus-, 6 migraatio- ja 8 PostgreSQL-testiä.

### F9.4 toteutuksen todisteet

F9.4 paketoi backendin Docker-kuvaksi ja lisäsi toimittajariippumattoman julkaisukonfiguraation. `Dockerfile` käyttää `python:3.11-slim`-kuvaa, asentaa riippuvuudet `backend/requirements.txt`-tiedostosta ja kopioi `backend/`- sekä `content-modules/`-hakemistot. Kuvaa ei ajeta juurikäyttäjänä, ja se käynnistyy ympäristömuuttujan `PORT` osoittamaan porttiin. Terveystarkistus käyttää `/api/health`-reittiä.

`render.yaml` sisältää Renderin blueprintin, joka käyttää samaa Dockerfileä. Tietokantayhteys ja CORS-osoite kysytään palvelua luotaessa (`sync: false`), joten salaisuudet eivät päädy repositorioon. `.env.example` dokumentoi kaikki ympäristömuuttujat, ja `.dockerignore` pitää build-kontekstin pienenä.

`scripts/smoke_test.py` tarkistaa health-, kurssilista- ja edistymisreitit pelkällä Pythonin standardikirjastolla. Se ei kirjoita dataa ja palauttaa virhekoodin `1`, jos jokin tarkistus epäonnistuu. `--wait`-valitsimella voidaan odottaa ilmaisten pilvipalvelujen hidasta käynnistymistä.

CI:n backend-job rakentaa Docker-kuvan, käynnistää kontin ja ajaa savutestin oikeaa konttia vasten.

Paikalliset tarkistukset:

- `pytest` 44/44 ja 8 ohitettua ilman testitietokantaa.
- E2E 9/9 ja Newman 52/52 assertiota.
- `lint`, `typecheck` ja `build` läpi.
- Savutesti paikallista backendia vasten: health, kurssilista ja edistyminen OK; virhepolku palautti virhekoodin `1`.
- `actionlint` hyväksyi `.github/workflows/ci.yml`-tiedoston.
- `data/progress.json` SHA256 pysyi samana: `C727E61B...4517A4`.
- Paikallinen Docker puuttui, joten Docker-build ja kontin savutesti validoitiin CI:ssä.

CI-ajo `47242860595` (commit `22d49a5`) valmistui 5/5 jobilla vihreänä. Backend-jobin Docker-build ja savutesti onnistuivat. GitHub Actions -palvelussa oli samaan aikaan hetkellinen häiriö, minkä vuoksi ensimmäiset ajot peruuntuivat; lopullinen vihreä ajo tehtiin häiriön väistyttyä.

### F9.5 toteutuksen todisteet

F9.5 kirjoitti julkaisun kokonaisohjeen tiedostoon `docs/05-testaus-ja-julkaisu/julkaisu.md`. Ohje kattaa esivalmistelut, ympäristömuuttujat, vaihtoehdon A (Vercel + Render + Supabase) askel askeleelta, vaihtoehdot B (AWS) ja C (Azure) kustannusvahteineen, julkaisun jälkeisen savutestin, versioinnin, rollbackin sekä tietoturvan ja tunnetut rajoitukset.

Ympäristömuuttujat dokumentoitiin sekä julkaisuohjeessa että sovellusrepositorion `.env.example`- ja `README.md`-tiedostoissa. Salaisuudet annetaan vain julkaisualustan ympäristömuuttujina, ja PostgreSQL-yhteys vaatii `sslmode=require`-asetuksen.

Versiointi otettiin käyttöön git-tagilla `v1.0.0-rc.1`, joka osoittaa committiin `22d49a5`. Lopullinen `v1.0.0` luodaan vasta, kun F9.6:n pilvijulkaisu ja savutesti ovat onnistuneet. Julkaisuohjeessa on versioloki, johon jokainen julkaisu ja rollback kirjataan.

Rollback-ohje etenee järjestyksessä frontend, backend, tietokanta ja kustannusten tarkistus. Tietokantaskeema on taaksepäin yhteensopiva, joten vanha backend-versio voi lukea samaa tietokantaa. Jos tietokanta on alhaalla, väliaikainen `LEARNING_PLATFORM_STORAGE=json` pitää sovelluksen käynnissä korjauksen ajan.

Dokumentaation tarkistukset:

- `mkdocs build --strict` läpäisi.
- Traceability: 37 navigaatiopolkua ja 20 luentotiedostoa, ei puuttuvia tiedostoja.
- `git diff --check` läpäisi.
- Julkaisuohje lisättiin `mkdocs.yml`-navigaatioon ja testausosion dokumenttiluetteloon.

Sovellusrepositorion `README.md` täydennettiin julkaisun päävaiheilla ja rollbackin tiivistelmällä. Muutos commitoitiin (`b292f49`), ja CI-ajo `47244886601` valmistui 5/5 jobilla vihreänä.

### F9.6 valmistelu

F9.6:n toteutus vaatii käyttäjän pilvitilit ja salaisuudet, joten varsinainen julkaisu on manuaalinen. Valmisteluna kirjoitettiin `docs/05-testaus-ja-julkaisu/pilvijulkaisun-manuaali.md`, joka antaa klikkauskohtaiset ohjeet ensisijaiseen polkuun Supabase → Render → Vercel sekä varavaihtoehtoihin AWS ja Azure.

Manuaali kattaa tilien luonnin, Supabasen Session pooler -yhteysosoitteen, Renderin blueprintin ja ympäristömuuttujat, Vercelin juurihakemiston ja build-aikaisen `NEXT_PUBLIC_API_BASE_URL`-muuttujan, CORS-asetuksen päivityksen, savutestin, AWS-budjetit ja ECR/App Runner -polun, Azuren resurssiryhmän ja Container Apps -polun sekä julkaisun kirjaamisen ja salaisuuksien käsittelyn.

Manuaali lisättiin `mkdocs.yml`-navigaatioon ja testausosion dokumenttiluetteloon. Seuraava askel on, että käyttäjä suorittaa valitun vaihtoehdon vaiheet ja toimittaa julkiset URL-osoitteet ilman salaisuuksia. Tämän jälkeen savutesti ajetaan julkaistua backendia vasten ja tulos kirjataan.

Seuraavaksi F9.6 suorittaa varsinaisen pilvijulkaisun manuaalisesti ja kirjaa savutestin tuloksen. Julkaisu vaatii käyttäjän pilvitilit ja salaisuudet.
