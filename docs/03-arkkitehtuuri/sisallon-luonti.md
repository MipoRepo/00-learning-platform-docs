# Sisällön luonti (*Content Authoring*)

Tämä ohje kuvaa, miten uusi oppitunti tai kurssi luodaan nykyiseen lohkopohjaiseen sisältömalliin. Ohje on tarkoitettu ihmiselle, joka kirjoittaa sisältöä itse tai tekoälyn avustuksella.

Skeeman kanoninen toteutus on sovellusrepositorion tiedostossa `backend/schemas.py`. Rakenteen kuvaus on tiedostossa [Tietomalli](tietomalli.md).

Jos sinulla on valmis kurssimateriaalikansio, käyttöoppaan luvussa [Uuden kurssin luominen](../07-kaytto-ja-asennus/kaytto.md#7-uuden-kurssin-luominen) on valmiit promptit materiaalien lukemiseen ja JSON-kurssipaketin luomiseen.

---

## 1. Periaatteet

Sisältö on dataa, ei koodia. Sovellus lukee kurssit `content-modules/`-kansiosta eikä sisällä kovakoodattuja oppitunteja. Uuden kurssin tai oppitunnin lisääminen ei vaadi muutoksia backendin tai frontendin koodiin.

Tekoäly on **sisältötehtaan työkalu**, ei sovelluksen ajonaikainen riippuvuus. Sovellus ei kutsu AI-palvelua käyttäjän pyynnöstä. AI avustaa kirjoittamisessa ja kääntämisessä, mutta ihminen hyväksyy lopputuloksen.

Sisältöä ei koskaan kirjoiteta suoraan tuotantokansioon ilman validointia. Työjärjestys on aina: luonnostele, validoi, korjaa, tarkista ihmisenä ja tallenna.

---

## 2. Ennen aloitusta

Tarvitset seuraavat asiat.

| Asia | Mistä |
| :--- | :--- |
| Kurssin tunniste | Olemassa oleva `course_id` tai uusi slug, esimerkiksi `fast-english-b1-c2` |
| Moduulin tunniste | Olemassa oleva `module_id` tai uusi, esimerkiksi `02-aikamuodot` |
| Oppitunnin tunniste | Muotoa `VV-NN`, esimerkiksi `02-01` |
| Kohdekieli | `fi`, `en` tai muu `available_languages`-listassa oleva kieli |
| Kohdeyleisö ja taso | Esimerkiksi B1-tason ICT-ammattilainen |
| Tavoite | Yksi lause siitä, mitä oppija osaa oppitunnin jälkeen |
| Arvioitu kesto | Minuutteina, esimerkiksi 30 |

Tarkista lisäksi, että kurssin `course.json` on olemassa ja että sen `available_languages` sisältää käytettävän kielen.

---

## 3. Työvaiheet

1. **Lue manifesti.** Avaa `content-modules/<course_id>/course.json` ja tarkista moduulien ja oppituntien nykyinen rakenne.
2. **Suunnittele oppitunti.** Kirjoita muistiin tavoite, kohdeyleisö, keskeiset käsitteet ja yksi konkreettinen esimerkki.
3. **Valitse lähdekieli.** Kirjoita ensin yksi kieliversio, yleensä suomi. Käännä vasta hyväksytystä versiosta.
4. **Generoi tai kirjoita JSON.** Käytä luvun 4 promptipohjaa tai luvun 5 mallipohjaa.
5. **Validoi.** Aja pytest-validointi ja korjaa virheet. Älä ohita virheilmoituksia.
6. **Tarkista ihmisenä.** Lue teksti läpi ja arvioi kieli, pedagogiikka, faktat ja tyyli.
7. **Tallenna kurssikansioon.** Siirrä tiedosto oikeaan kielikansioon ja lisää viite `course.json`-manifestiin.
8. **Käännä hyväksytystä versiosta.** Säilytä `lesson_id`, lohkojen `id`-tunnisteet, tyypit ja järjestys.
9. **Validoi uudelleen.** Aja sama testi molemmille kieliversioille.
10. **Committoi.** Committoi sekä sisältö että manifestin muutos samassa muutoksessa.

---

## 4. Promptipohja

Kopioi pohja ja täytä kulmasulkeisiin merkityt kohdat. Anna mallille mukaan joko Pydantic-skeema tai yksi hyväksytty esimerkkioppitunti. Pelkkä sanallinen kuvaus ei riitä, koska malli tarvitsee konkreettisen rakenteen.

### 4.1 Järjestelmäviesti

```text
Olet kieltenopetuksen sisältösuunnittelija.
Tuotat oppimateriaalia JSON-muodossa annetun skeeman mukaisesti.
Et koskaan lisää kenttiä, joita skeemassa ei ole.
Et keksi lähteitä, tilastoja etkä kielioppisääntöjä.
Vastaa vain JSONilla, ilman selittävää tekstiä.
```

### 4.2 Käyttäjäviesti

```text
Tehtävä: Tuota yksi oppitunti JSON-muodossa.

Kurssi: <course_id>
Moduuli: <module_id>
Oppitunti: <lesson_id>
Kieli: <fi|en>
Kohdeyleisö: <esimerkiksi B1-tason ICT-ammattilainen>
Tavoite: <mitä oppija osaa oppitunnin jälkeen>
Arvioitu kesto: <minuutteina>

Skeema:
<liitä tähän LessonDetail-skeema tai hyväksytty esimerkkioppitunti>

Sallitut lohkotyypit: heading, paragraph, table, callout.
Pakolliset kentät: lesson_id, language, title, estimated_minutes, blocks.
Jokaisella lohkolla on oltava id ja type.
heading käyttää kenttiä text ja level.
paragraph käyttää kenttää text.
table käyttää kenttiä headers ja rows.
callout käyttää kenttiä text, variant ja title.

Rajoitteet:
- Älä käytä image- tai video-lohkoja.
- Älä lisää module_id-kenttää.
- Älä käytä HTML:ää.
- Älä keksi lähteitä, tilastoja tai kielioppisääntöjä.
- Älä lisää kenttiä, joita skeemassa ei ole.
- Kirjoita opetuskieli valitulla kielellä, mutta pidä englanninkieliset esimerkit englanniksi.

Laatukriteerit:
- Oppitunnissa on vähintään yksi heading- ja yksi paragraph-lohko.
- Jokaisessa taulukossa on otsikot ja vähintään kaksi riviä.
- Callout sisältää yhden konkreettisen säännön.
- Teksti on kohdeyleisön tasolle sopivaa eikä sisällä tarpeetonta toistoa.
```

### 4.3 Käännösprompti

Käännä aina hyväksytystä lähdekieliversiosta, ei alkuperäisestä ideasta. Muuten kieliversiot voivat kertoa eri asian.

```text
Käännä oheinen hyväksytty oppitunti kielelle <en>.

Säilytä täsmälleen:
- lesson_id
- jokaisen lohkon id
- jokaisen lohkon type
- lohkojen järjestys

Käännä vain kenttien title, text, headers, rows ja calloutin title sisältö.
Älä lisää, poista tai järjestä lohkoja uudelleen.
Älä käytä image- tai video-lohkoja.
Vastaa vain JSONilla.
```

---

## 5. JSON-mallipohjat

### 5.1 Oppituntitiedosto

Tämä pohja on valmis `LessonDetail`-skeemaa varten. Tallenna se polkuun `content-modules/<course_id>/<kieli>/<moduulikansio>/<lesson_id>-<nimi>.json`.

```json
{
  "lesson_id": "<lesson_id>",
  "language": "<fi|en>",
  "title": "<oppitunnin otsikko>",
  "estimated_minutes": 30,
  "blocks": [
    {
      "id": "b1",
      "type": "heading",
      "text": "<väliotsikko>",
      "level": 2
    },
    {
      "id": "b2",
      "type": "paragraph",
      "text": "<leipäteksti>"
    },
    {
      "id": "b3",
      "type": "table",
      "headers": ["<sarake 1>", "<sarake 2>"],
      "rows": [
        ["<rivi 1, solu 1>", "<rivi 1, solu 2>"],
        ["<rivi 2, solu 1>", "<rivi 2, solu 2>"]
      ]
    },
    {
      "id": "b4",
      "type": "callout",
      "text": "<konkreettinen sääntö>",
      "variant": "tip",
      "title": "<vinkin otsikko>"
    }
  ]
}
```

### 5.2 Uusi oppitunti olemassa olevaan moduuliin

Lisää tämä `course.json`-tiedoston moduulin `lessons`-listaan. Korota `order`-arvoa, jos oppitunti ei mene viimeiseksi.

```json
{
  "lesson_id": "<lesson_id>",
  "order": 2,
  "titles": {
    "fi": "<oppitunnin otsikko>",
    "en": "<lesson title>"
  },
  "files": {
    "fi": "fi/<moduulikansio>/<lesson_id>-<nimi>.json",
    "en": "en/<module-folder>/<lesson_id>-<name>.json"
  },
  "estimated_minutes": 30
}
```

`files`-kartan avainten pitää olla kurssin `available_languages`-listassa. Polut ovat suhteellisia kurssikansioon, eivät repositorion juureen.

### 5.3 Uusi kurssi

Luo uusi kansio `content-modules/<course_id>/` ja sen alle `course.json` sekä kielikansiot. Backend löytää kurssin automaattisesti, koska se lukee manifestin jokaisen pyynnön yhteydessä. Erillistä rekisteröintiä ei tarvita.

```json
{
  "course_id": "<course_id>",
  "available_languages": ["fi", "en"],
  "default_language": "fi",
  "titles": {
    "fi": "<kurssin otsikko>",
    "en": "<course title>"
  },
  "descriptions": {
    "fi": "<kurssin kuvaus>",
    "en": "<course description>"
  },
  "estimated_hours": 10,
  "modules": [
    {
      "module_id": "<module_id>",
      "order": 1,
      "titles": {
        "fi": "<moduulin otsikko>",
        "en": "<module title>"
      },
      "lessons": []
    }
  ]
}
```

---

## 6. Validointi

Aja validointi jokaisen muutoksen jälkeen. Testi käy läpi kaikki `course.json`-tiedostot, seuraa niiden `files`-polut ja validoi jokaisen oppituntitiedoston Pydantic-mallilla.

```powershell
cd F:\00-Learning-platform-app
.\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q
```

Koko testisarja kannattaa ajaa ennen committia:

```powershell
.\venv\Scripts\python.exe -m pytest -q
```

Jos haluat antaa skeeman mallille, tulosta se JSON Schemana:

```powershell
.\venv\Scripts\python.exe -c "import json, sys; sys.path.insert(0, 'backend'); from schemas import LessonDetail; print(json.dumps(LessonDetail.model_json_schema(), indent=2, ensure_ascii=False))"
```

Validoinnin jälkeen tarkista vielä, että sovellus renderöi oppitunnin oikein. Käynnistä backend ja frontend ja avaa oppitunti selaimessa.

---

## 7. Tarkistuslista

Kopioi lista osaksi pull requestin kuvausta tai committiviestiä.

- [ ] Kurssin `course.json` on olemassa ja JSON on syntaktisesti kelvollista.
- [ ] `lesson_id` on muotoa `VV-NN` ja yksilöllinen kurssin sisällä.
- [ ] `order`-arvot ovat moduulin sisällä kasvavassa järjestyksessä.
- [ ] Jokainen `files`-polku osoittaa olemassa olevaan tiedostoon.
- [ ] Jokainen `files`-avain löytyy `available_languages`-listasta.
- [ ] Oppitunnin `lesson_id` vastaa manifestin viitettä.
- [ ] Oppitunnin `language` vastaa tiedoston kielikoodia.
- [ ] `estimated_minutes` on positiivinen kokonaisluku.
- [ ] Jokaisella lohkolla on yksilöllinen `id` ja sallittu `type`.
- [ ] `heading`-lohkossa on `text` ja `level`.
- [ ] `paragraph`-lohkossa on `text`.
- [ ] `table`-lohkossa on `headers` ja vähintään yksi rivi.
- [ ] `callout`-lohkossa on `text`, `variant` ja `title`.
- [ ] Kuvia tai videoita ei ole käytetty, koska niitä ei vielä tueta.
- [ ] Kieliversioissa on sama määrä lohkoja samoilla `id`-tunnisteilla.
- [ ] Teksti on kohdeyleisön tasolle sopivaa ja kieliopillisesti tarkistettua.
- [ ] Faktaväitteet ja esimerkit on tarkistettu ihmisen toimesta.
- [ ] `pytest`-validointi menee läpi.
- [ ] Muutos on commitoitu sekä sisällön että manifestin osalta.

---

## 8. Yleiset virheet

| Virhe | Seuraus | Korjaus |
| :--- | :--- | :--- |
| Käytetty kenttää `content` kentän `text` sijaan | Teksti ei renderöidy | Vaihda kentän nimeksi `text` |
| Lisätty `module_id` oppituntitiedostoon | Ohitetaan, koska skeema ei tunne sitä | Poista kenttä |
| Väärä `lesson_id` manifestissa ja tiedostossa | Testi epäonnistuu | Käytä samaa tunnistetta molemmissa |
| Väärä `language`-arvo | Testi epäonnistuu | Vastaa `files`-kartan avainta |
| Kirjoitusvirhe `files`-polussa | Testi epäonnistuu | Tarkista polku ja tiedostonimi |
| Tuntematon lohkotyyppi | Pydantic hyväksyy, mutta frontend ei renderöi | Käytä vain tyyppejä `heading`, `paragraph`, `table`, `callout` |
| `image`- tai `video`-lohko | Ei renderöidy | Poista lohko tai odota skeeman laajennusta |
| Tyhjä `blocks`-lista | Oppitunti näyttää tyhjältä | Lisää vähintään yksi lohko |
| Kieliversioissa eri määrä lohkoja | Automaattinen testi ei havaitse, mutta sisällöt eroavat | Vertaa lohkojen `id`-tunnisteet käsin |
| HTML-tagit tekstissä | Renderöityvät raakana tekstinä | Käytä puhdasta tekstiä |

---

## 9. Turvallisuus ja tekijänoikeudet

Älä syötä tekoälylle henkilötietoja, salaisuuksia tai julkaisematonta kolmannen osapuolen materiaalia. Älä kopioi tekstiä suoraan tekijänoikeuden alaisesta lähteestä. Tarkista faktaväitteet erikseen, koska kielimalli voi tuottaa uskottavalta kuulostavaa mutta väärää tietoa.

Promptit kannattaa pitää versiohallinnassa. Silloin sisällön uudelleentuottaminen on toistettavaa ja promptin muutos on dokumentoitu, ei muistinvarainen kokeilu.

---

## 10. Hallintakäyttöliittymä ja AI-professori (tuleva)

Tämän sivun tiedostopohjainen työnkulku (luonnostele → validoi → tarkista → tallenna) on nykytilan tapa tuottaa sisältöä. Kurssien luonnin ja hallinnan kokonaisuus (vaatimukset FR-16 ja FR-25–FR-32) tuo saman työnkulun sovelluksen käyttöliittymään: kurssinhallinnassa (FR-28) käyttäjä lisää lähteet ja materiaalit (FR-29, FR-30), kuvaa kurssin tarkoituksen AI-professorin paneelissa ja saa luonnoksen tarkistettavakseen. Samat säännöt pätevät käyttöliittymässäkin: tuetut lohkotyypit ovat heading, paragraph, table ja callout, lähdeviitteet ovat pakollisia, ihminen hyväksyy sisällön ennen julkaisua eikä tekoälytuotos mene tuotantoon suoraan. Videoiden äänen litterointi (FR-26, esim. YouTube-linkit) ja kokouslitterointien tuonti (FR-27) tuovat materiaalia samaan putkeen; litterointi korjataan editorissa (FR-32) ennen julkaisua. Visuaalinen demo on kansiossa `kurssinluontimalli/` materiaali-repossa, ja koottu vaatimuskuvaus on [toiminnallisten vaatimusten luvussa 3](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md#3-kurssien-luonnin-ja-hallinnan-kokonaisuus).
