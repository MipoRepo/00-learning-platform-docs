# Luento 4.1: AI-skeemat & agentit kurssisisällön tuotannossa

* **Moduuli:** 4. DevOps, testiautomaatio ja AI
* **Liittyy sovelluksen osaan:** Kurssipakettien `content-modules/` tuottaminen ja kääntäminen: `course.json`, kielikohtaiset oppituntitiedostot, lohkorakenne ja Pydantic-validointi. AI ei ole sovelluksen ajonaikainen riippuvuus, vaan sisältötehtaan työkalu.
* **Edellytys:** Luennot 1.2 (JSON & REST API), 2.1 (FastAPI & Pydantic) ja 2.2 (skeemojen validointi). Lisäksi on hyvä tuntea Git-työnkulku luvusta 1.1.

---

## 1. Johdanto: Mihin AI-agenttia tarvitaan?

Oppimisalustan arkkitehtuuri erottaa kaksi asiaa: **sovellusmoottorin** ja **sisällön**. Moottori osaa renderöidä otsikoita, kappaleita, taulukoita ja vinkkilaatikoita, laskea edistymistä ja tallentaa tilan. Sisältö puolestaan tulee `content-modules/`-kansiosta JSON-tiedostoina.

Sisällön tuottaminen on hidasta käsityötä. Yksi kurssi voi sisältää kymmeniä oppitunteja kahdella kielellä. Jokainen oppitunti pitää kirjoittaa, jäsentää lohkoiksi, kääntää ja tarkistaa. Tässä työssä **suuri kielimalli** (*Large Language Model, LLM*) voi auttaa merkittävästi: se osaa tuottaa tekstiä, ehdottaa taulukoita, tiivistää ja kääntää.

Pelkkä chat-ikkunassa kirjoitettu pyyntö ei kuitenkaan riitä. Jos malli tuottaa vapaamuotoista tekstiä, jokainen tiedosto pitää siivota käsin. Jos malli keksii kenttiä, joita skeema ei tunne, sovellus ei osaa lukea tiedostoa. Siksi tarvitaan **skeema**, **validointi** ja **agentti**, joka osaa toimia näiden rajojen sisällä.

Tässä luennossa rakennamme ajatusmallin siitä, miten AI-agentti tuottaa kurssisisältöä turvallisesti: ihminen määrittelee rakenteen ja hyväksyy lopputuloksen, kone hoitaa toistotyön ja tarkistaa muodon. Tavoite ei ole korvata opettajaa vaan poistaa tylsä osa työstä.

---

## 2. Mitä kielimalli osaa ja mitä se ei osaa?

Kielimalli ennustaa seuraavaa tokenia eli tekstinpätkää. Se on erittäin hyvä tuottamaan sujuvaa tekstiä, muotoilemaan taulukoita ja kääntämään. Se ei kuitenkaan ole tietokanta, laskin eikä totuuden lähde.

Tämä johtaa kolmeen tärkeään seuraukseen.

**Malli voi hallusinoida** (*hallucinate*). Se voi keksiä lähteen, tilaston tai kielioppisäännön, joka kuulostaa uskottavalta mutta on väärä. Siksi sisältö pitää tarkistaa, erityisesti faktaväitteet.

**Malli ei ole deterministinen.** Sama pyyntö voi tuottaa eri vastauksen eri kerroilla. Tämä on hyvä luovassa työssä mutta huono testauksessa. Siksi rakennetta ei saa jättää mallin vastuulle, vaan se pakotetaan skeemalla.

**Malli ei tunne projektin sääntöjä.** Se ei tiedä, että `lesson_id` on muotoa `01-01`, että `files`-kenttä osoittaa kieliversioihin tai että lohkon `type` saa olla vain tiettyjä arvoja. Nämä säännöt pitää kertoa promptissa ja tarkistaa koodilla.

Hyvä työnjako on seuraava: malli hoitaa kielen ja ideoinnin, koodi hoitaa rakenteen ja validoinnin, ihminen hoitaa hyväksymisen.

---

## 3. Kurssisisällön skeema

Ennen kuin pyydämme mallilta mitään, meidän pitää tietää, miltä valmis tiedosto näyttää. Kurssipaketti koostuu kahdesta tasosta.

**Kurssin manifesti** `course.json` kertoo kurssin metatiedot, moduulit ja oppituntien viitteet:

    {
      "course_id": "fast-english-b1-c2",
      "available_languages": ["fi", "en"],
      "default_language": "fi",
      "titles": {
        "fi": "Fast English (B1 → C2)",
        "en": "Fast English (B1 → C2)"
      },
      "descriptions": {
        "fi": "Kattava englannin teho-ohjelma.",
        "en": "A comprehensive English program."
      },
      "estimated_hours": 36,
      "modules": [
        {
          "module_id": "01-perusrakenteet",
          "order": 1,
          "titles": {
            "fi": "1. Lauseen perusrakenteet ja sanajärjestys",
            "en": "1. Core Sentence Structures & Word Order"
          },
          "lessons": [
            {
              "lesson_id": "01-01",
              "order": 1,
              "titles": {
                "fi": "1.1 Sanajärjestys (SVOMPT)",
                "en": "1.1 Word Order (SVOMPT)"
              },
              "files": {
                "fi": "fi/01-perusrakenteet/01-01-sanajarjestys.json",
                "en": "en/01-basic-structures/01-01-word-order.json"
              },
              "estimated_minutes": 30
            }
          ]
        }
      ]
    }

**Oppituntitiedosto** sisältää varsinaisen sisällön lohkoina:

    {
      "lesson_id": "01-01",
      "language": "fi",
      "title": "1.1 Sanajärjestys (SVOMPT)",
      "estimated_minutes": 30,
      "blocks": [
        {
          "id": "b1",
          "type": "heading",
          "text": "Englannin perussanajärjestys",
          "level": 2
        },
        {
          "id": "b2",
          "type": "paragraph",
          "text": "Englannissa peruslauseen sanajärjestys on yleensä subjekti + verbi + objekti."
        }
      ]
    }

Skeema määrittelee sallitut kentät ja tyypit. Projektissa se on kirjoitettu Pydantic-malleina tiedostoon `backend/schemas.py`. Pydantic ei ole pelkkä dokumentaatio: se validoi JSONin ja hylkää virheellisen rakenteen.

Skeeman voi johtaa myös JSON Schemaksi:

    from schemas import LessonDetail

    schema = LessonDetail.model_json_schema()

Tätä skeemaa voidaan näyttää mallille tai työkalulle, joka tukee rakenteellista ulostuloa (*Structured Outputs*). Tällöin malli ei saa vapaasti keksiä kenttiä, vaan sen vastaus pakotetaan skeeman muotoon.

---

## 4. Promptin rakenne

Hyvä promptti ei ole taikaloitsu vaan jäsennelty tehtäväkuvaus. Se kannattaa jakaa viiteen osaan.

**Rooli ja tavoite.** Kerro, mikä malli on ja mitä siltä halutaan. Esimerkiksi: "Olet kieltenopetuksen sisältösuunnittelija. Tuota yksi oppitunti JSON-muodossa."

**Konteksti.** Kerro kohdeyleisö, taso, kieli ja kurssin tyyli. "Oppijat ovat B1-tasolla, kurssi on suomeksi ja esimerkkilauseet ovat englanniksi."

**Rakenne.** Anna skeema tai esimerkki valmiista tiedostosta. Malli jäljittelee mielellään annettua muotoa.

**Rajoitteet.** Kerro, mitä ei saa tehdä. "Älä lisää kenttiä, joita skeemassa ei ole. Älä käytä HTML:ää. Älä keksi lähteitä."

**Laatukriteerit.** Kerro, milloin vastaus on hyvä. "Jokaisessa taulukossa on otsikot ja vähintään kaksi riviä. Vinkkilaatikko sisältää yhden konkreettisen säännön."

Esimerkki järjestelmäviestistä:

    Olet kieltenopetuksen sisältösuunnittelija.
    Tuotat oppimateriaalia JSON-muodossa annetun skeeman mukaisesti.
    Et koskaan lisää kenttiä, joita skeemassa ei ole.
    Et keksi lähteitä etkä tilastoja.
    Vastaa vain JSONilla, ilman selittävää tekstiä.

Käytännössä promptti kannattaa pitää versiohallinnassa. Kun sisältöä tuotetaan uudelleen, sama promptti tuottaa samankaltaisen tuloksen. Promptin muutos on silloin dokumentoitu muutos, ei muistinvarainen kokeilu.

---

## 5. Rakenteellinen ulostulo ja JSON-tila

Kielimallit voivat tuottaa JSONia kahdella tavalla. Ensimmäinen on **vapaa muoto**: pyydät JSONia ja toivot parasta. Toinen on **rakenteellinen ulostulo**: annat skeeman, ja malli tai sen rajapinta pakottaa vastauksen skeeman mukaiseksi.

Rakenteellinen ulostulo on selvästi luotettavampi. Se ei kuitenkaan poista validointia. Rajapinta voi taata, että JSON on syntaktisesti kelvollista ja kentät ovat oikeaa tyyppiä, mutta se ei takaa, että sisältö on hyvää tai että liiketoimintasäännöt täyttyvät.

Siksi tarvitaan kaksi porttia:

1. **Syntaktinen portti:** onko vastaus kelvollista JSONia?
2. **Semanttinen portti:** läpäiseekö se Pydantic-validoinnin ja projektin omat säännöt?

Esimerkki semanttisesta säännöstä: `lesson_id`-kentän pitää vastata manifestin viitettä ja `language`-kentän pitää olla yksi kurssin kielistä. Pydantic tarkistaa tyypit, mutta nämä ristiriidat vaativat omaa koodia.

---

## 6. Validointisilmukka

Pelkkä "generoi ja tallenna" on huono malli. Parempi on **validointisilmukka** (*Validation Loop*): generoi, tarkista, korjaa ja tarkista uudelleen. Vasta hyväksytty tulos kirjoitetaan levylle.

```mermaid
graph TD
    A["Prompt + skeema"] --> B["Malli generoi JSONin"]
    B --> C{"Onko JSON kelvollinen?"}
    C -->|"Ei"| D["Palauta virhe mallille"]
    D --> B
    C -->|"Kyllä"| E{"Läpäiseekö Pydantic-validoinnin?"}
    E -->|"Ei"| D
    E -->|"Kyllä"| F{"Läpäiseekö projektin säännöt?"}
    F -->|"Ei"| D
    F -->|"Kyllä"| G["Tallenna luonnos"]
    G --> H["Ihmisen tarkistus"]
```

Silmukalla on kolme tärkeää ominaisuutta.

**Rajallinen määrä yrityksiä.** Älä anna silmukan pyöriä ikuisesti. Esimerkiksi kolme yritystä riittää; sen jälkeen tehtävä merkitään epäonnistuneeksi ja ihminen katsoo sen.

**Virheilmoitus mukana.** Kun palautat virheen mallille, kerro täsmällisesti, mikä kenttä ja mikä sääntö rikkoutui. "Kenttä `blocks[2].level` puuttuu" on paljon hyödyllisempi kuin "JSON oli väärin".

**Ei suoraa kirjoitusta tuotantoon.** Malli kirjoittaa luonnoksen (`drafts/`), ei lopullista kurssihakemistoa. Ihminen hyväksyy ja siirtää tiedoston `content-modules/`-kansioon.

---

## 7. Mikä tekee työkalusta agentin?

Termi **agentti** on muodikas, mutta sillä on melko tarkka merkitys. Agentti on järjestelmä, joka voi havainnoida ympäristöä, tehdä päätöksiä ja käyttää työkaluja tavoitteen saavuttamiseksi. Pelkkä kielimalli ei ole agentti, koska se ei voi toimia itsenäisesti.

Agentilla on tyypillisesti neljä osaa:

| Osa | Tehtävä | Esimerkki tässä projektissa |
| :--- | :--- | :--- |
| Tavoite | Mitä pitää saada aikaan | "Tuota oppitunti 01-02 molemmilla kielillä" |
| Työkalut | Mitä agentti voi tehdä | Lue skeema, validoi JSON, kirjoita luonnos |
| Muisti | Mitä se muistaa | Aiemmat virheet, hyväksytyt esimerkit |
| Päätöksenteko | Miten se valitsee seuraavan askeleen | "Validoi ensin, korjaa sitten" |

Tässä projektissa agentti ei tarvitse olla monimutkainen. Yksinkertaisin hyödyllinen agentti on **putki**, jossa on kiinteät vaiheet: lue manifesti, generoi oppitunti, validoi, korjaa, tallenna luonnos. Tämä on itse asiassa luotettavampi kuin avoin agentti, joka päättää itse, mitä tekee seuraavaksi.

Avoin agentti sopii tutkimiseen ja epäselviin tehtäviin. Kiinteä putki sopii tuotantoon, koska se on ennustettava, testattava ja halpa ajaa.

---

## 8. Generaattoriputki tälle projektille

Alla on ehdotettu putki, joka tuottaa yhden oppitunnin molemmilla kielillä. Se ei ole vielä osa sovelluksen ajonaikaista koodia, vaan erillinen sisältötyökalu.

```mermaid
sequenceDiagram
    participant H as "Ihminen"
    participant O as "Orkestraattori"
    participant M as "Kielimalli"
    participant V as "Validaattori"
    participant F as "Tiedostot"

    H->>O: "Tuota oppitunti 01-02"
    O->>F: "Lue course.json ja skeema"
    F-->>O: "Manifesti + Pydantic-skeema"
    O->>M: "Prompt + skeema + esimerkki"
    M-->>O: "JSON-luonnos (fi)"
    O->>V: "Validoi luonnos"
    V-->>O: "OK tai virhelista"
    O->>M: "Käännä hyväksytty sisältö englanniksi"
    M-->>O: "JSON-luonnos (en)"
    O->>V: "Validoi käännös ja kieliversioiden vastaavuus"
    V-->>O: "OK tai virhelista"
    O->>F: "Kirjoita drafts/-kansioon"
    F-->>H: "Luonnokset tarkistettavaksi"
```

Putkessa on tärkeää, että käännös tehdään **hyväksytystä lähteestä**, ei suoraan alkuperäisestä ideasta. Muuten suomen- ja englanninkieliset versiot voivat kertoa eri asian. Käännösvaiheessa tarkistetaan myös, että lohkojen määrä ja tyypit vastaavat toisiaan.

---

## 9. Esimerkki: validointi Pythonilla

Seuraava esimerkki näyttää, miten generoitu luonnos validoidaan ennen tallennusta. Koodi on tarkoituksella yksinkertainen ja havainnollistava.

    import json
    from pathlib import Path

    from pydantic import ValidationError

    from schemas import LessonDetail

    # Luetaan mallin tuottama JSON tekstitiedostosta.
    def load_draft(path: Path) -> dict:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)

    # Validoidaan rakenne ja tarkistetaan projektin omat säännöt.
    def validate_draft(draft: dict, expected_lesson_id: str,
                       expected_language: str) -> list[str]:
        errors: list[str] = []

        try:
            lesson = LessonDetail(**draft)
        except ValidationError as error:
            # Pydantic kertoo tarkasti, mikä kenttä ja sääntö rikkoutui.
            return [str(item) for item in error.errors()]

        if lesson.lesson_id != expected_lesson_id:
            errors.append(
                f"lesson_id: odotettiin {expected_lesson_id}, "
                f"saatiin {lesson.lesson_id}"
            )

        if lesson.language != expected_language:
            errors.append(
                f"language: odotettiin {expected_language}, "
                f"saatiin {lesson.language}"
            )

        # Jokaisella lohkolla pitää olla yksilöllinen id.
        block_ids = [block.id for block in lesson.blocks]
        if len(block_ids) != len(set(block_ids)):
            errors.append("blocks: lohkojen id-arvot eivät ole yksilöllisiä")

        return errors

    # Vasta kun virhelista on tyhjä, luonnos hyväksytään.
    draft = load_draft(Path("drafts/01-02.fi.json"))
    problems = validate_draft(draft, "01-02", "fi")

    if problems:
        print("Luonnos hylättiin:")
        for problem in problems:
            print("-", problem)
    else:
        print("Luonnos hyväksyttiin tarkistettavaksi.")

Tässä on kolme opetusta. Ensimmäinen: Pydantic hoitaa tyyppien ja pakollisten kenttien tarkistuksen. Toinen: projektin omat säännöt (tunnisteet, kieliversiot, yksilölliset lohkot) kirjoitetaan erikseen, koska ne eivät ole pelkkiä tyyppejä. Kolmas: virheet kerätään listaan ja palautetaan sellaisessa muodossa, että ne voidaan antaa takaisin mallille korjattavaksi.

---

## 10. Käännösten generointi

Kurssi on kaksikielinen. Käännös ei ole pelkkä tekstin vaihto, vaan koko sisältörakenne pitää säilyttää. Jos suomenkielisessä versiossa on taulukko ja vinkkilaatikko, englanninkielisessä pitää olla samat lohkot samassa järjestyksessä.

Hyvä käännöspromptti sisältää seuraavat ohjeet:

1. Käännä jokainen tekstikenttä, myös taulukon solut ja vinkin otsikko.
2. Älä lisää, poista tai järjestä lohkoja uudelleen.
3. Säilytä `id`-arvot ja `type`-kentät ennallaan.
4. Käännä `title` ja `estimated_minutes`-kenttä säilyttäen sen arvo.
5. Palauta vain JSONia.

Käännöksen jälkeen tehdään **rakennevertailu**: lohkojen määrä, tyypit ja id-arvot pitää olla samat kuin lähteessä. Tämä on halpa ja tehokas tarkistus, joka estää yleisimmän virheen: mallin tekemän ylimääräisen lohkon tai puuttuvan taulukon.

---

## 11. Laadunvarmistus: kone ja ihminen

AI-generoidun sisällön laadunvarmistus ei ole yksi tarkistus vaan kerros portteja.

**Automaattiset portit** ovat nopeita ja toistettavia:

1. JSON on syntaktisesti kelvollista.
2. Pydantic hyväksyy rakenteen.
3. `lesson_id` ja `language` vastaavat manifestia.
4. Lohkojen `id`-arvot ovat yksilöllisiä.
5. Kieliversioiden lohkorakenne vastaa toisiaan.
6. Tiedostopolut ovat olemassa ja niihin viitataan oikein.

**Ihmisen portit** ovat hitaita mutta välttämättömiä:

1. Kielellinen sujuvuus ja oikeakielisyys.
2. Faktaväitteiden oikeellisuus.
3. Pedagoginen järkevyys: eteneekö oppitunti loogisesti.
4. Kohdeyleisön taso: sopiiko sisältö B1-oppijalle.
5. Tyylin yhtenäisyys muiden oppituntien kanssa.

Automaatio ei korvaa ihmistä, mutta se vapauttaa ihmisen keskittymään juuri näihin asioihin. Kone tarkistaa muodon, ihminen tarkistaa merkityksen.

---

## 12. Tietoturva, tekijänoikeudet ja kustannukset

AI-työkaluun liittyy riskejä, jotka pitää tiedostaa ennen kuin sitä käytetään tuotannossa.

**Tekijänoikeudet.** Mallin tuottama teksti voi muistuttaa olemassa olevaa materiaalia. Siksi sisältö tarkistetaan ja tarvittaessa muokataan. Lähteitä ei kopioida sellaisenaan.

**Tietosuoja.** Älä syötä malleihin henkilötietoja, salaisuuksia tai julkaisematonta liiketoimintadataa, ellet tiedä, miten palvelu käsittelee dataa. Tässä projektissa syötteet ovat julkista kurssimateriaalia ja skeemoja.

**Prompt injection.** Jos mallille annetaan ulkopuolista tekstiä, esimerkiksi web-sivun sisältöä, siinä voi olla piilotettuja ohjeita. Siksi agentin työkalut pitää rajata: sillä ei saa olla pääsyä tiedostoihin tai komentoihin, joita tehtävä ei vaadi.

**Kustannukset.** Projektin tavoite on 0 euron infrastruktuuri. Sisällön generointi on offline-työtä, joten se ei lisää sovelluksen ajonaikaisia kustannuksia. Generointiin voidaan käyttää ilmaisia tai paikallisia malleja, ja valmis sisältö commitoidaan repositorioon. Sovellus ei siis tarvitse AI-palvelua toimiakseen.

**Toistettavuus.** Tallenna promptti, mallin nimi, parametrit ja luonnoksen versio. Kun sisältöä joskus päivitetään, tiedetään, miten se on tuotettu.

---

## 13. Yhteenveto

Tässä luennossa opimme seuraavat asiat:

1. Kielimalli on hyvä tuottamaan kieltä mutta huono takaamaan rakennetta ja totuutta.
2. Skeema määrittelee sallitut kentät, tyypit ja rakenteen.
3. Promptti kannattaa jakaa rooliin, kontekstiin, rakenteeseen, rajoitteisiin ja laatukriteereihin.
4. Rakenteellinen ulostulo vähentää virheitä mutta ei korvaa validointia.
5. Validointisilmukka generoi, tarkistaa, korjaa ja tallentaa vasta hyväksytyn tuloksen.
6. Agentti eroaa mallista siten, että sillä on tavoite, työkalut, muisti ja päätöksenteko.
7. Kiinteä putki on tuotannossa luotettavampi kuin avoin agentti.
8. Käännös tehdään hyväksytystä lähteestä ja sen rakenne vertaillaan.
9. Automaattiset portit tarkistavat muodon, ihminen tarkistaa merkityksen.
10. AI on sisältötehtaan työkalu, ei sovelluksen ajonaikainen riippuvuus.

---

## 14. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Miksi pelkkä kielimalli ei riitä kurssisisällön tuotantoon?

**Mallivastaus:** Koska kielimalli tuottaa vapaamuotoista tekstiä eikä tunne projektin skeemaa. Se voi keksiä kenttiä, unohtaa pakollisia tietoja, hallusinoida faktoja ja tuottaa eri rakenteen joka kerralla. Tarvitaan skeema, validointi ja ihmisen tarkistus, jotta lopputulos on yhdenmukainen ja turvallinen.

### Kysymys 2: Mitä eroa on syntaktisella ja semanttisella validoinnilla?

**Mallivastaus:** Syntaktinen validointi tarkistaa, että teksti on kelvollista JSONia ja että kentät ovat oikeaa tyyppiä. Semanttinen validointi tarkistaa merkityksen ja liiketoimintasäännöt, esimerkiksi että `lesson_id` vastaa manifestia, kieliversiot ovat olemassa ja lohkojen id-arvot ovat yksilöllisiä. Molemmat tarvitaan.

### Kysymys 3: Miksi promptti kannattaa pitää versiohallinnassa?

**Mallivastaus:** Koska promptti on osa tuotantoprosessia. Kun sama promptti ja sama malli tuottavat sisältöä, tulokset ovat vertailukelpoisia. Jos prompttia muutetaan, muutos on nähtävissä ja dokumentoitavissa. Ilman versiohallintaa kukaan ei tiedä, millä ohjeella jokin tiedosto on tuotettu.

### Kysymys 4: Mitä rakenteellinen ulostulo tarkoittaa ja mitä se ei takaa?

**Mallivastaus:** Rakenteellisessa ulostulossa mallille annetaan skeema, ja rajapinta pakottaa vastauksen sen muotoon. Se takaa yleensä sen, että JSON on syntaktisesti kelvollista ja kentät ovat oikeaa tyyppiä. Se ei takaa sisällön oikeellisuutta, kielen laatua eikä sitä, että projektin omat säännöt täyttyvät.

### Kysymys 5: Miksi validointisilmukassa pitää olla rajallinen määrä yrityksiä?

**Mallivastaus:** Koska muuten järjestelmä voi jäädä ikuiseen korjausyritykseen, jos malli ei osaa korjata virhettä. Rajallinen määrä yrityksiä takaa, että tehtävä joko onnistuu tai siirtyy ihmiselle. Samalla estetään turha laskenta ja kustannusten kasvu.

### Kysymys 6: Mikä ero on agentilla ja kiinteällä putkella?

**Mallivastaus:** Agentti voi itse päättää, mitä työkalua ja askelta se käyttää seuraavaksi. Kiinteä putki taas etenee ennalta määritellyssä järjestyksessä. Tuotannossa kiinteä putki on usein luotettavampi, koska se on ennustettava ja testattava. Agentti sopii paremmin tutkimiseen ja epäselviin tehtäviin.

### Kysymys 7: Miksi käännös pitää tehdä hyväksytystä lähteestä?

**Mallivastaus:** Koska muuten suomen- ja englanninkieliset versiot voivat kertoa eri asian. Jos molemmat versiot generoidaan erikseen samasta ideasta, toinen voi sisältää taulukon ja toinen ei, tai esimerkit voivat poiketa toisistaan. Hyväksytystä lähteestä kääntäminen ja rakennevertailu pitävät kieliversiot yhdenmukaisina.

### Kysymys 8: Mitä automaattiset portit tarkistavat ja mitä ihmiselle jää?

**Mallivastaus:** Automaattiset portit tarkistavat JSONin syntaksin, Pydantic-rakenteen, tunnisteet, kieliversioiden vastaavuuden ja tiedostopolut. Ihmiselle jää kielellinen sujuvuus, faktaväitteiden oikeellisuus, pedagoginen järkevyys, kohdeyleisön taso ja tyylin yhtenäisyys. Automaatio ei korvaa merkityksen arviointia.

### Kysymys 9: Miten prompt injection voidaan estää agenttityökalussa?

**Mallivastaus:** Rajataan agentin työkalut ja oikeudet minimiin. Agentille annetaan vain ne tiedostot ja komennot, joita tehtävä vaatii. Ulkopuolista tekstiä kohdellaan datana, ei ohjeina. Lisäksi tarkistetaan, mitä agentti yrittää tehdä, ja estetään kirjoitukset tuotantokansioihin ilman ihmisen hyväksyntää.

### Kysymys 10: Miksi AI ei ole tämän sovelluksen ajonaikainen riippuvuus?

**Mallivastaus:** Koska sovellus lukee valmista JSON-sisältöä `content-modules/`-kansiosta eikä kutsu AI-palvelua käyttäjän pyynnöstä. AI on offline-työkalu, jolla sisältöä tuotetaan ja käännetään. Tämä tekee sovelluksesta halvan, nopean ja toimivan myös ilman verkkoyhteyttä tai AI-palvelun tilausta.

### Kysymys 11: Mitä riskejä AI-generoituun sisältöön liittyy?

**Mallivastaus:** Hallusinointi eli keksityt faktat, tekijänoikeusongelmat, tietosuojariskit, tyylin epäjohdonmukaisuus ja mallin taipumus tuottaa eri rakenne joka kerralla. Näitä hallitaan validoinnilla, lähteiden tarkistuksella, ihmisen hyväksynnällä ja vakioidulla promptilla.

### Kysymys 12: Mitä seuraavaksi kannattaa tehdä AI-sisältöputkelle?

**Mallivastaus:** Seuraavaksi kannattaa määritellä tarkka skeema ja esimerkkioppitunti, kirjoittaa validointiskripti ja kokeilla generaatiota yhteen oppituntiin. Kun putki toimii yhdellä oppitunnilla, sitä voidaan laajentaa koko moduuliin. Tämän jälkeen kannattaa automatisoida validointi osaksi CI-putkea ja dokumentoida promptien versiot.

---

## 15. Seuraava askel

AI-skeemojen ja agenttien perusta on nyt hallussa: tiedämme, miten malli rajataan skeemalla, miten luonnos validoidaan ja miten ihminen pidetään mukana hyväksynnässä.

Seuraavaksi siirrymme moduuliin 4.2 eli API-testaukseen Postmanilla. Siinä opimme testaamaan FastAPI-rajapinnan reittejä systemaattisesti ja viemään samat pyynnöt osaksi CI-putkea. Sitä ennen on hyvä pitää pieni tarkastuspiste ja varmistaa, että tämän luennon käsitteet ovat hallussa.

Käytännön prompti- ja JSON-pohjat sekä tarkistuslista ovat ohjeessa [Sisällön luonti](../../03-arkkitehtuuri/sisallon-luonti.md).
