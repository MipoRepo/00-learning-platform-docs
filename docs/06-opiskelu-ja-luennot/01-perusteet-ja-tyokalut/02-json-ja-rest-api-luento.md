# Luento 1.2: JSON & REST API

* **Moduuli:** 1. Perusteet ja työkalut
* **Liittyy sovelluksen osaan:** Kurssipakettien tietorakenne (`course.json`, `lesson.json`), käyttäjän edistymisen tallennus (`progress.json`) sekä Next.js-käyttöliittymän ja Python FastAPI -taustapalvelimen välinen tiedonsiirto.

---

## 1. Johdanto: Miksi kahden eri ohjelmointikielen pitää oppia puhumaan samaa kieltä?

Kun rakennamme oppimisalustasovellustamme (`00-learning-platform-app`), se jakautuu kahteen itsenäiseen osaan:
1. **Käyttöliittymä (*Frontend*):** Pyörii käyttäjän selaimessa ja on kirjoitettu **TypeScriptillä (React / Next.js)**. Sen tehtävä on piirtää painikkeet, tekstit, taulukot ja edistymispalkit ruudulle.
2. **Taustajärjestelmä (*Backend*):** Pyörii palvelimella ja on kirjoitettu **Pythonilla (FastAPI)**. Sen tehtävä on lukea kurssitiedostot levyltä, tarkistaa niiden oikeellisuus ja tallentaa käyttäjän edistyminen.

Tässä syntyy perustavanlaatuinen haaste: **Python ja TypeScript ovat eri ohjelmointikieliä.** Pythonin sanakirja (*dictionary*) ja TypeScriptin olio (*object*) eivät ymmärrä toisiaan suoraan sellaisinaan. Tarvitsemme väliin yhteisen, universaalin "kirjekuoren", jota molemmat kielet osaavat lukea ja kirjoittaa virheettä. Tämä yhteinen kieli on **JSON**, ja tapa, jolla näitä kirjekuoria lähetetään selaimen ja palvelimen välillä, on **REST API**.

---

## 2. JSON (*JavaScript Object Notation*) – Tiedon yhteinen muoto

### Mikä JSON oikeastaan on?
**JSON** (*JavaScript Object Notation*) on täysin tavallista tekstiä, joka on jäsennelty tiukkojen mutta helppolukuisten sääntöjen mukaan. Vaikka sen nimessä on sana *JavaScript*, se on nykyään koko IT-alan yleisin tiedonsiirtomuoto: Python, TypeScript, C#, Java ja tietokannat osaavat kaikki käsitellä sitä suoraan.

Meidän sovelluksessamme JSON on kaiken datan selkäranka:

* Kurssin yleiset tiedot ja moduulilista tallennetaan tiedostoon **`course.json`**.
* Jokainen yksittäinen oppitunti (otsikot, tekstikappaleet, taulukot, kuvat ja videot) tallennetaan omaan tiedostoonsa, esimerkiksi **`01-01-sanajarjestys.json`**.
* Käyttäjän omat asetukset (vaalea/tumma tila) ja suoritetut oppitunnit tallennetaan tiedostoon **`progress.json`**.

### Miten JSON rakentuu? (Avain–arvo-parit)
JSONin ydinajatus on **avain–arvo-pari (*Key-Value Pair*)** – aivan kuten sanakirjassa tai yhteystietokortissa:

* Vasemmalla puolella on **avain** (kentän nimi, aina lainausmerkeissä `"..."`).
* Keskellä on **kaksoispiste** (`:`).
* Oikealla puolella on **arvo** (varsinainen tieto).

Esimerkki yhdestä avain–arvo-parista:
```json
"lesson_title": "1.1 Sanajärjestys (SVOMPT)"
```

### JSONin viisi perustietotyyppiä
Jotta tietokone osaa käsitellä tietoa oikein (esimerkiksi laskea yhteen opiskeluminuutteja tai käydä läpi listaa), JSON erottelee viisi perustietotyyppiä:

1. **Merkkijono (*String*):** Tavallista tekstiä. Kirjoitetaan **aina kaksoislainausmerkkien sisään**. 
**Esimerkki:** `"course_id": "fast-english-b1-c2"`

2. **Numero (*Number*):** Kokonaisluku tai desimaaliluku (desimaalierottimena käytetään aina pistettä, ei pilkkua). Kirjoitetaan **ilman lainausmerkkejä**, jotta ohjelma voi laskea sillä. 
**Esimerkki:** `"estimated_minutes": 45`

3. **Totuusarvo (*Boolean*):** Kyllä/ei-tieto, joka voi saada vain kaksi arvoa: `true` (tosi) tai `false` (epätosi). Kirjoitetaan aina pienillä kirjaimilla ja ilman lainausmerkkejä. 
**Esimerkki:** `"is_completed": true`

4. **Lista / Taulukko (*Array*):** Järjestetty joukko peräkkäisiä asioita. Merkitään **hakasulkeilla `[ ... ]`**, ja alkiot erotetaan toisistaan pilkulla. 
**Esimerkki:** `"available_languages": ["fi", "en"]`

5. **Objekti (*Object*):** Kokonaisuus, joka niputtaa useita avain–arvo-pareja yhteen. Merkitään **aaltosulkeilla `{ ... }`**. Objekteja voi laittaa sisäkkäin niin monta tasoa kuin tarvitaan.

### Käytännön esimerkki omasta oppimisalustastamme
Katsotaan, miltä pala oikeaa kurssitiedostoa (`course.json`) näyttää, kun kaikki viisi tietotyyppiä yhdistetään:

```json
{
  "course_id": "fast-english-b1-c2",
  "title": "Fast English from B1 to C2",
  "available_languages": ["fi", "en"],
  "estimated_hours": 36,
  "is_published": true,
  "first_module": {
    "module_id": "mod-01",
    "order": 1
  }
}
```

### Aloittelijan yleisimmät JSON-virheet (Varo näitä!)
JSON on erittäin tarkka syntaksistaan. Jos yksikin merkki on väärin, koko tiedoston lukeminen kaatuu virheilmoitukseen:

* **Ylimääräinen pilkku (*Trailing Comma*):** Listan tai objektin **viimeisen** rivin perässä ei saa koskaan olla pilkkua. (Esimerkiksi yllä rivin `"order": 1` perässä ei ole pilkkua, koska se on lohkon viimeinen rivi.)
* **Yksinkertaiset lainausmerkit:** JSON hyväksyy vain kaksoislainausmerkit (`"teksti"`), ei yksinkertaisia heittomerkkejä (`'teksti'`).
* **Kommentit:** JSON-tiedostoon ei voi kirjoittaa `//`- tai `#`-kommentteja.

---
### 2.1 Neljä yleisintä tapaa muuntaa massadataa JSON-muotoon

Tosielämässä mittavia datamääriä ei koskaan kirjoiteta käsin, vaan ne muunnetaan JSON-muotoon automaattisilla ohjelmakoodiskripteillä (*ETL-putkilla*), tietokantaohjelmistoilla tai tekoälyavusteisilla jäsentimillä (*Structured Outputs*). Kun dataa on satoja tai miljoonia rivejä, ihminen määrittelee vain kerran "muuntokoneen" säännöt, ja tietokone tekee varsinaisen muunnoksen sekunneissa.

1. **Ohjelmalliset muuntoskriptit (Python / ETL-putket):** Kun olemassa oleva opetusmateriaali tai muu data on esimerkiksi Excelissä, CSV-taulukoissa, Word-tiedostoissa tai Markdown-dokumenteissa, kehittäjät kirjoittavat pienen Python-skriptin, joka lukee lähdetiedoston rivi riviltä ja sylkee ulos valmiit `.json`-tiedostot.
**Esimerkki:** Jos opettajalla on 500 englannin sanaston riviä Excelissä, 20 rivin Python-skripti (`csv`- ja `json`-kirjastot) muuttaa ne sekunnin murto-osassa valmiiksi `01-02-sanasto.json`-oppituntitiedostoksi ilman yhtäkään kirjoitusvirhettä.

2. **Tietokannat ja ORM-kirjastot (Suorat tietokantakyselyt):** Suurissa verkkopalveluissa, joissa on kymmeniätuhansia käyttäjiä ja tuhansia oppitunteja, tieto asuu pysyvästi tietokannassa (esimerkiksi PostgreSQL tai MongoDB). Kun selain lähettää `GET`-pyynnön, Backend (kuten FastAPI) hakee tiedot tietokannasta ja muuntaa ne lennossa JSON-muotoon (*Serialization*) juuri ennen kuin vastaus lähetetään selaimelle.
**Esimerkki:** Modernit tietokannat (kuten PostgreSQL `JSONB`-kentät) osaavat myös tallentaa ja hakea miljoonia JSON-objekteja suoraan sellaisinaan.

3. **Rakenteinen tekoälyjäsennys (*LLM Structured Outputs*):** Kun lähdemateriaali on vapaamuotoista tekstiä (esimerkiksi vanhoja luentomuistiinpanoja, PDF-kirjoja tai raakatekstiä ilman valmista taulukkorakennetta), käytetään nykyään tekoälymalleja yhdessä tiukan JSON-skeeman (Pydantic) kanssa. Tekoälylle annetaan raakateksti sekä tarkka malli, ja se pakotetaan palauttamaan vastaus 100 % validina JSON-datana.
**Esimerkki:** Voit syöttää vanhan vapaamuotoisen luentomuistiinpanon Python-skriptille, joka pyytää tekoälyä jakamaan tekstin otsikko-, kappale- ja taulukkolohkoiksi täsmälleen oppimisalustamme JSON-rakenteen mukaisesti.

4. **Hajautetut tiedonkäsittelykoneet (*Big Data* ja *JSON Lines*):** Kun dataa on teratavuja (esimerkiksi miljardeja lokirivejä tai anturidataa), yksittäinen jätti-JSON-tiedosto kaataisi tietokoneen keskusmuistin, koska koko tiedosto pitäisi lukea muistiin kerralla. Ratkaisuna käytetään `JSONL`-muotoa (*JSON Lines*), jossa jokainen rivi on oma itsenäinen JSON-objektinsa ilman ympäröivää `[ ... ]`-listaa.
**Esimerkki:** Apache Spark, DuckDB ja pilvipalveluiden tiedonkäsittelyputket käsittelevät miljoonia `JSONL`-rivejä sekunnissa yksi rivi kerrallaan.

---
## 3. REST API – Miten Frontend ja Backend keskustelevat?

Kun meillä on data siististi JSON-muodossa palvelimen levyllä, miten käyttäjän selain saa sen näkyviin? Tähän tarvitaan **API** (*Application Programming Interface*, ohjelmointirajapinta) ja tarkemmin **REST API** (*Representational State Transfer*).

### Ravintolavertaus: Näin REST API toimii käytännössä
Ajattele ravintolaa:

* **Sinä (Käyttäjä selaimessa / Next.js Frontend)** istut pöydässä ja haluat annoksen (esimerkiksi oppitunnin *1.1 Sanajärjestys*). Et voi kävellä suoraan keittiöön penkomaan kattiloita.
* **Keittiö (Python FastAPI Backend)** valmistaa annoksen ja hakee raaka-aineet varastosta (`content-modules/`-kansiosta).
* **Tarjoilija (REST API)** kulkee pöydän ja keittiön väliä: vie tilauksesi (*HTTP Request*) keittiöön ja tuo valmiin annoksen (*HTTP Response*, joka sisältää JSON-datan) pöytääsi.

```mermaid
sequenceDiagram
    participant FE as "Next.js Frontend (Selain)"
    participant BE as "Python FastAPI Backend (Palvelin)"

    FE->>BE: "1. HTTP-pyyntö: GET /api/courses"
    Note right of BE: "Lukee course.json-tiedostot levyltä"
    BE-->>FE: "2. HTTP-vastaus: 200 OK + JSON-lista kursseista"

    FE->>BE: "3. HTTP-pyyntö: POST /api/progress/fast-english/01-01"
    Note right of BE: "Tallentaa suorituksen progress.json-tiedostoon"
    BE-->>FE: "4. HTTP-vastaus: 201 Created + päivitetty edistyminen"
```


### HTTP-metodit – Mitä haluamme tehdä datalle?
Jokaiseen API-pyyntöön liittyy **HTTP-metodi** (verbi), joka kertoo palvelimelle, millaisesta toimenpiteestä on kyse:

1. **`GET` (Hae / Lue):** Pyytää palvelimelta tietoa muuttamatta mitään. Esimerkiksi kun avaat kurssisivun, selain lähettää `GET`-pyynnön.
2. **`POST` (Luo / Lähetä uutta):** Lähettää palvelimelle uutta tietoa tallennettavaksi. Esimerkiksi kun klikkaat *"Merkitse oppitunti suoritetuksi"*, selain lähettää `POST`-pyynnön.
3. **`PUT` / `PATCH` (Päivitä / Muokkaa):** Muuttaa jo olemassa olevaa tietoa. (`PUT` korvaa koko kohteen, `PATCH` muuttaa vain yksittäisen kentän, kuten asetuksen `"theme": "dark"`.)
4. **`DELETE` (Poista):** Poistaa tiedon. Esimerkiksi jos painat *"Peru suoritusmerkintä"*, selain lähettää `DELETE`-pyynnön.

### HTTP-tilakoodit (*Status Codes*) – Miten palvelin vastaa?
Palvelin liittää jokaiseen vastaukseensa kolminumeroisen **tilakoodin**, josta selain tietää heti, onnistuiko pyyntö vai menikö jotain pieleen:

* **`200 OK`:** Kaikki meni täydellisesti, ja pyydetty JSON-data on mukana vastauksessa.
* **`201 Created`:** Uusi merkintä (esimerkiksi oppitunnin suoritustieto) luotiin ja tallennettiin onnistuneesti.
* **`404 Not Found`:** Pyydettyä osoitetta, kurssia tai oppituntia ei ole olemassa palvelimella.
* **`422 Unprocessable Entity`:** Selain lähetti palvelimelle virheellistä tai puutteellista JSON-dataa, joka ei läpäissyt Pythonin Pydantic-tarkistusta.
* **`500 Internal Server Error`:** Palvelimen omassa Python-koodissa tapahtui odottamaton virhe.

### Osoitteen rakenne (*Endpoint* ja *Query Parameter*)
REST API -osoite eli **päätepiste (*Endpoint*)** rakennetaan loogiseksi poluksi. Esimerkiksi:
`GET /api/courses/fast-english-b1-c2/lessons/01-01?lang=fi`

Puretaan tämä osoite osiin:
* `/api/courses/` = Kertoo, että käsittelemme kursseja.
* `fast-english-b1-c2` = Polkuparametri (*Path Parameter*), joka yksilöi tarkan kurssin.
* `/lessons/01-01` = Yksilöi kyseisen kurssin oppitunnin `01-01`.
* `?lang=fi` = Kyselyparametri (*Query Parameter*, alkaa aina `?`-merkillä), jolla selain kertoo suodattimen tai lisätoiveen: *"Anna tämän oppitunnin suomenkielinen versio."*

### Sovelluksemme keskeiset REST-rajapinnat (*Endpoints*)

| HTTP-metodi | Osoite (*Endpoint*) | Tehtävä sovelluksessa | Vastauksen tilakoodi |
| :--- | :--- | :--- | :--- |
| `GET` | `/api/courses` | Hakee kaikki `content-modules/`-kansion kurssit päänäkymään | `200 OK` |
| `GET` | `/api/courses/{course_id}` | Hakee yhden kurssin moduulit ja yhteenvedon | `200 OK` / `404 Not Found` |
| `GET` | `/api/courses/{course_id}/lessons/{lesson_id}?lang=fi` | Hakee yksittäisen oppitunnin lohkot valitulla kielellä | `200 OK` / `404 Not Found` |
| `POST` | `/api/progress/{course_id}/{lesson_id}` | Merkitsee oppitunnin suoritetuksi `progress.json`-tiedostoon | `200 OK` / `201 Created` |
| `DELETE` | `/api/progress/{course_id}/{lesson_id}` | Peruu oppitunnin suoritusmerkinnän | `200 OK` |

---

## 4. Kertauskysymykset (*Self-Check*)

Testaa ymmärrystäsi pohtimalla näitä kolmea kysymystä ennen käytännön toteutukseen siirtymistä:

1. **Syntaksi:** Miksi seuraava JSON-pätkä aiheuttaa virheen?
   ```json
   {
     "lesson_id": "01-01",
     "estimated_minutes": 45,
   }
   ```
2. **HTTP-metodit:** Jos käyttäjä haluaa **perua** oppitunnin suoritusmerkinnän, mitä HTTP-metodia selain käyttää? Entä kun hän **avaa** oppitunnin luettavaksi?

3. **Parametrit:** Mikä ero on osoitteen osilla `fast-english-b1-c2` ja `?lang=en` pyynnössä `GET /api/courses/fast-english-b1-c2/lessons/01-01?lang=en`?

### Mallivastaukset

1. **Syntaksi:** Rivin `"estimated_minutes": 45,` lopussa on **ylimääräinen pilkku (*Trailing Comma*)**. JSON-sääntöjen mukaan objektin viimeisen rivin jälkeen ei saa olla pilkkua.

2. **HTTP-metodit:** Suoritusmerkinnän perumiseen käytetään **`DELETE`**-metodia (koska poistetaan olemassa oleva suoritusmerkintä). Oppitunnin avaamiseen luettavaksi käytetään **`GET`**-metodia (koska vain haetaan tietoa muuttamatta mitään).

3. **Parametrit:**
   * `fast-english-b1-c2` on **polkuparametri (*Path Parameter*)**, joka kuuluu kiinteästi osoitepolkuun ja yksilöi **mikä resurssi** (tarkka kurssi) haetaan.
   * `?lang=en` on **kyselyparametri (*Query Parameter*)**, joka lisätään osoitteen perään `?`-merkillä ja toimii suodattimena tai valintana: se kertoo **missä muodossa tai kielellä** (englanniksi) kyseinen oppitunti halutaan hakea.
