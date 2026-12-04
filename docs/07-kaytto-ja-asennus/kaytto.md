# Käyttö

Tämä ohje kuvaa oppimisalustan käytön: miten kursseja selataan, miten oppitunti merkitään suoritetuksi ja miten uusi kurssi tai oppitunti luodaan.

Ohje olettaa, että sovellus on asennettu ja käynnissä. Asennusohje on sivulla [Asennus](asennus.md).

---

## 1. Sovelluksen käynnistäminen

Sovellus tarvitsee kaksi käynnissä olevaa osaa.

| Osa | Osoite | Tehtävä |
| :--- | :--- | :--- |
| Backend | `http://localhost:8000` | Tarjoaa kurssit ja tallentaa edistymisen |
| Frontend | `http://localhost:3000` | Näyttää käyttöliittymän selaimessa |

Käynnistä backend yhdessä PowerShell-ikkunassa ja frontend toisessa. Avaa sen jälkeen selain osoitteessa `http://localhost:3000`.

---

## 2. Kurssikirjasto

Etusivu on kurssikirjasto. Se näyttää kaikki kurssit, jotka backend löytää `content-modules/`-kansiosta.

| Toiminto | Miten |
| :--- | :--- |
| Kurssin avaaminen | Klikkaa kurssikorttia |
| Kurssin aloittaminen | Klikkaa **Aloita kurssi** |
| Opiskelun jatkaminen | Klikkaa **Jatka opiskelua**, kun kurssilla on jo edistymistä |
| Käyttöliittymän kieli | Yläpalkin kielivalitsin (`FI` / `EN`) |
| Vaalea tai tumma teema | Yläpalkin teemakytkin |

Kurssikortti näyttää kurssin nimen, kuvauksen, kielet, arvioidun keston ja edistymisen.

---

## 3. Kurssisivu

Kurssisivu näyttää kurssin moduulit ja niiden oppitunnit.

| Toiminto | Miten |
| :--- | :--- |
| Moduulin avaaminen | Klikkaa moduulin otsikkoa |
| Oppitunnin avaaminen | Klikkaa oppitunnin nimeä |
| Kurssin opetuskielen vaihto | Kurssin otsikon vieressä oleva kielivalitsin |
| Edistymisen tarkistaminen | Kurssin edistymispalkki ja moduulikohtaiset prosentit |

Kurssin opetuskieli on eri asia kuin käyttöliittymän kieli. Käyttöliittymän kieli vaihtaa valikkojen tekstit. Kurssin opetuskieli vaihtaa oppituntien sisällön.

---

## 4. Oppitunnin lukeminen

Oppitunti koostuu lohkoista: otsikoista, kappaleista, taulukoista ja vinkkilaatikoista.

| Toiminto | Miten |
| :--- | :--- |
| Suoritetuksi merkitseminen | Klikkaa **Merkitse suoritetuksi** |
| Suoritusmerkinnän poistaminen | Klikkaa **Poista suoritusmerkintä** |
| Edellinen oppitunti | Klikkaa **Edellinen** |
| Seuraava oppitunti | Klikkaa **Seuraava** |
| Moduulin vaihto | Klikkaa oppitunnin yläosassa olevaa moduulivälilehteä |
| Oppituntien selaus | Käytä vasemman reunan sivupalkkia |

Sivun alareunan kiinteät nuolinapit vievät edelliselle tai seuraavalle sivulle. Ne pysyvät näkyvissä myös silloin, kun sivua vieritetään.

---

## 5. Edistyminen

Edistyminen tallentuu kursseittain. Sovellus laskee prosentin suoritettujen oppituntien ja kurssin kaikkien oppituntien suhteesta.

| Tieto | Sijainti |
| :--- | :--- |
| Suoritetut oppitunnit | `data/progress.db` (SQLite) |
| Varatiedosto | `data/progress.json` |
| Käyttöliittymän kieli ja teema | Selaimen `localStorage` |

Edistyminen ei ole sidottu käyttäjätiliin. Jos jaat sovelluksen usealle henkilölle, he näkevät saman edistymisen.

### 5.1 Edistymisen nollaus

Pysäytä ensin backend. Varmuuskopioi tiedosto ja poista sen jälkeen tietokanta:

```powershell
Copy-Item data\progress.db data\progress-backup.db
Remove-Item data\progress.db
```

Kun käynnistät backendin uudelleen, tietokanta luodaan tyhjänä. Jos `data/progress.json` on olemassa, sen sisältö tuodaan automaattisesti ensimmäisellä käynnistyksellä. Jos haluat aloittaa täysin tyhjästä, siirrä myös `progress.json` pois.

---

## 6. Kieliversiot

Kurssin `course.json` kertoo tuetut kielet `available_languages`-listassa. Jokaisella oppitunnilla on `files`-kartta, joka osoittaa kielikohtaisiin tiedostoihin.

Hyvä sääntö: jos kieli on `available_languages`-listassa, jokaisella oppitunnilla pitää olla tiedosto myös sillä kielellä. Muuten kielen valitseminen voi johtaa 404-virheeseen kyseisellä oppitunnilla.

Kieliversioissa kannattaa säilyttää samat lohkojen `id`-tunnisteet ja sama järjestys. Se helpottaa käännösten vertailua ja myöhempää kuvien lisäämistä.

---

## 7. Uuden kurssin luominen

Kurssi on kansio `content-modules/`-hakemistossa. Kurssin juuressa on `course.json` ja sen lisäksi kielikohtaiset kansiot.

Tarkempi skeemakuvaus on sivulla [Tietomalli](../03-arkkitehtuuri/tietomalli.md). Valmis promptipohja ja tarkistuslista ovat sivulla [Sisällön luonti](../03-arkkitehtuuri/sisallon-luonti.md). Valmiit kurssin luontipromptit ovat luvussa [7.6 Valmiit promptit](#76-valmiit-promptit).

### 7.1 Materiaalikansion rakenne

Kurssimateriaalit pidetään erillään sovelluksen lähdekoodista. Sovi niille oma kansio, esimerkiksi:

```text
C:\Users\<oma-kayttajatunnus>\Documents\kurssimateriaalit\
└── devops-perusteet\
    ├── 1-johdanto.md
    ├── 1.1-mita-devops-on.md
    ├── 1.2-devops-elinkaari.md
    ├── 2-tyokalut.pdf
    ├── 2.1-git.md
    └── 2.2-docker.docx
```

Kansion nimi ja tiedostojen nimet saavat olla vapaasti valittuja, mutta numerointi ratkaisee hierarkian. Tulkinta on seuraava.

| Materiaalissa | Kurssirakenteessa | Esimerkki |
| :--- | :--- | :--- |
| `1`, `2`, `3` | Moduuli | `module_id`: `01-johdanto` |
| `1.1`, `1.2`, `2.1` | Oppitunti | `lesson_id`: `01-01`, `01-02`, `02-01` |
| `1.1.1` | Oppitunnin väliotsikko | `heading`-lohko, `level`: 3 |

Tuetut tiedostomuodot ovat Markdown (`.md`), teksti (`.txt`), Word (`.doc`, `.docx`) ja PDF (`.pdf`). Jos materiaali on Google Docsissa, vie se ensin `.docx`- tai `.pdf`-muotoon. Jos materiaalissa on useita otsikoita samassa tiedostossa, jaa sisältö otsikoiden perusteella moduuleihin ja oppitunteihin. Jos tiedostoja on enemmän kuin otsikkotasoja, käytä tiedostonimeä ensisijaisena järjestyksen lähteenä.

Materiaalikansio on vain lähde. Generoidut JSON-tiedostot kirjoitetaan aina sovelluksen `content-modules/<course_id>/`-kansioon.

### 7.2 Luo kansiorakenne

Avaa PowerShell sovelluksen juuressa ja luo esimerkkikurssi:

```powershell
cd content-modules
New-Item -ItemType Directory -Path "demo-course\fi\01-aloitus" -Force
```

Rakenne on nyt:

```text
content-modules/
└── demo-course/
    └── fi/
        └── 01-aloitus/
```

### 7.3 Luo `course.json`

Luo tiedosto `content-modules/demo-course/course.json` ja tallenna siihen seuraava sisältö. Käytä UTF-8-koodausta, jotta ääkköset säilyvät.

```json
{
  "course_id": "demo-course",
  "available_languages": ["fi"],
  "default_language": "fi",
  "titles": {
    "fi": "Demo-kurssi"
  },
  "descriptions": {
    "fi": "Lyhyt esimerkki uudesta kurssista."
  },
  "estimated_hours": 1,
  "modules": [
    {
      "module_id": "01-aloitus",
      "order": 1,
      "titles": {
        "fi": "1. Aloitus"
      },
      "lessons": [
        {
          "lesson_id": "01-01",
          "order": 1,
          "titles": {
            "fi": "1.1 Tervetuloa"
          },
          "files": {
            "fi": "fi/01-aloitus/01-01-tervetuloa.json"
          },
          "estimated_minutes": 10
        }
      ]
    }
  ]
}
```

### 7.4 Luo oppituntitiedosto

Luo tiedosto `content-modules/demo-course/fi/01-aloitus/01-01-tervetuloa.json`:

```json
{
  "lesson_id": "01-01",
  "language": "fi",
  "title": "1.1 Tervetuloa",
  "estimated_minutes": 10,
  "blocks": [
    {
      "id": "b1",
      "type": "heading",
      "text": "Tervetuloa demo-kurssille",
      "level": 2
    },
    {
      "id": "b2",
      "type": "paragraph",
      "text": "Tämä on pienin toimiva kurssipaketti. Voit muokata sisältöä vapaasti."
    },
    {
      "id": "b3",
      "type": "callout",
      "text": "Jokaisella lohkolla on oltava yksilöllinen id ja sallittu type.",
      "variant": "tip",
      "title": "Vinkki"
    }
  ]
}
```

### 7.5 Validoi ja avaa kurssi

Aja validointi sovelluksen juuresta:

```powershell
cd ..
.\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q
```

Jos testi menee läpi, palaa selaimeen ja päivitä kurssikirjasto. Backend lukee manifestin jokaisen pyynnön yhteydessä, joten erillistä uudelleenkäynnistystä ei tarvita.

### 7.6 Valmiit promptit

Nämä promptit on tarkoitettu työkalulle, jolla on pääsy paikallisiin tiedostoihin. Esimerkkejä ovat Claude Code, Cursor, OpenCode ja vastaavat koodausagentit. Kopioi prompti, täytä kulmasulkeisiin merkityt kohdat ja anna agentin lukea materiaalikansio.

Jos työkalu ei osaa lukea PDF- tai Word-tiedostoa suoraan, muunna tiedosto ensin tekstiksi tai kerro käyttäjälle, ettei tiedostoa voitu lukea. Älä anna agentin arvata sisältöä.

#### 7.6.1 Täytettävät kohdat

| Kohta | Merkitys | Esimerkki |
| :--- | :--- | :--- |
| `<KURSSIMATERIAALIN_POLKU>` | Paikallinen kansio, jossa lähdemateriaali on | `C:\Users\<oma-kayttajatunnus>\Documents\kurssimateriaalit\devops-perusteet` |
| `<SOVELLUKSEN_POLKU>` | Sovellusrepositorion juurikansio | `F:\00-Learning-platform-app` |
| `<COURSE_ID>` | Kurssin tunniste ja kansio `content-modules`-hakemistossa | `devops-perusteet` |
| `<KURSSIN_NIMI>` | Ihmiselle näkyvä kurssin nimi | `DevOps-perusteet` |
| `<KOHDEKIELI>` | Kurssin opetuskieli | `fi` tai `en` |
| `<LAHDEKIELI>` | Kieli, josta käännös tehdään | `fi` |
| `<KOHDEYLEISO>` | Kenelle kurssi on tarkoitettu | `Aloitteleva ohjelmistokehittäjä` |
| `<TAVOITE>` | Mitä oppija osaa kurssin jälkeen | `Ymmärtää DevOpsin perusteet ja osaa käyttää Gitiä` |

#### 7.6.2 Prompti 1: Luo kurssi materiaaleista

Tämä on tärkein prompti. Se lukee lähdekansion, muodostaa hierarkian ja kirjoittaa `course.json`-tiedoston sekä oppituntien JSON-tiedostot.

```text
Olet kurssisisällön tuottaja. Tehtäväsi on muuttaa paikallinen kurssimateriaali oppimisalustan JSON-kurssipaketiksi.

Lähdemateriaali:
- Kansio: <KURSSIMATERIAALIN_POLKU>
- Esimerkki: C:\Users\<oma-kayttajatunnus>\Documents\kurssimateriaalit\devops-perusteet
- Tiedostomuodot: .md, .txt, .doc, .docx, .pdf
- Hierarkia: 1, 1.1, 1.2, 2, 2.1, 2.2, ...

Kohde:
- Kurssin tunniste: <COURSE_ID>
- Kurssin nimi: <KURSSIN_NIMI>
- Opetuskieli: <KOHDEKIELI>
- Kohdeyleisö: <KOHDEYLEISO>
- Tavoite: <TAVOITE>
- Kohdekansio: <SOVELLUKSEN_POLKU>\content-modules\<COURSE_ID>

Skeema:
- Lue <SOVELLUKSEN_POLKU>\backend\schemas.py.
- Lue esimerkki <SOVELLUKSEN_POLKU>\content-modules\fast-english-b1-c2\course.json.
- Noudata malleja CourseManifest, ModuleInfo, LessonReference, LessonDetail ja ContentBlock.
- Älä lisää kenttiä, joita skeemassa ei ole.

Tehtävät:
1. Käy läpi kaikki lähdekansion tiedostot rekursiivisesti.
2. Muodosta sisällysluettelo tiedostonimien numeroiden ja dokumenttien otsikoiden perusteella.
3. Tulkitse ylimmän tason numero (1, 2, 3) moduuliksi ja toisen tason numero (1.1, 1.2) oppitunniksi.
4. Luo jokaisesta oppitunnista oma JSON-tiedosto.
5. Kirjoita course.json ja oppituntitiedostot kohdekansioon.
6. Säilytä sisällön järjestys ja merkitys. Älä keksi faktoja äläkä lähteitä.
7. Jos materiaali on puutteellinen, kirjoita näkyvä TODO-teksti ja listaa puutteet loppuyhteenvedossa.

Lohkot:
- Otsikko -> heading. Käytä level 2 pääotsikolle ja level 3 alaotsikolle.
- Kappale -> paragraph.
- Taulukko -> table. Säilytä headers ja rows.
- Vinkki, huomio tai varoitus -> callout. Käytä variant-arvoa tip, info tai warning.
- Älä käytä image- tai video-lohkoja.
- Älä käytä HTML:ää.
- Koodiesimerkit kirjoitetaan paragraph-lohkoon, koska code-lohkoa ei vielä tueta.

Nimeäminen:
- Moduulikansio: NN-<slug>, esimerkiksi 01-johdanto.
- Oppituntitiedosto: NN-MM-<slug>.json, esimerkiksi 01-01-mita-devops-on.json.
- lesson_id: NN-MM.
- files-polku course.jsonissa: <kieli>/<moduulikansio>/<tiedosto>.json.
- Käytä poluissa vinoviivoja myös Windowsissa.

Laatu:
- Jokaisessa oppitunnissa on vähintään yksi heading- ja yksi paragraph-lohko.
- Jokaisessa taulukossa on headers ja vähintään yksi rivi.
- Arvioitu kesto on 10-60 minuuttia oppitunnin pituuden mukaan.
- Kirjoita opetuskielellä ja pidä englanninkieliset ammattitermit tarvittaessa englanniksi.
- Kirjoita tiedostot UTF-8-koodauksella.
- Älä lisää JSONiin kommentteja.

Lopuksi:
- Aja <SOVELLUKSEN_POLKU>-kansiossa:
  .\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q
- Korjaa virheet, kunnes testi menee läpi.
- Tulosta yhteenveto: moduulit, oppitunnit, luodut tiedostot ja TODO-kohdat.
```

#### 7.6.3 Prompti 2: Käännä hyväksytty kurssi toiselle kielelle

Käännä aina hyväksytystä lähdekieliversiosta. Silloin kieliversiot kertovat saman asian ja lohkorakenne pysyy samana.

```text
Olet kurssisisällön kääntäjä. Käännä valmis kurssipaketti kielelle <KOHDEKIELI>.

Lähde:
- Manifesti: <SOVELLUKSEN_POLKU>\content-modules\<COURSE_ID>\course.json
- Lähdekieli: <LAHDEKIELI>
- Kohdekieli: <KOHDEKIELI>
- Kohdekansio: <SOVELLUKSEN_POLKU>\content-modules\<COURSE_ID>\<KOHDEKIELI>

Tehtävät:
1. Lue manifesti ja kaikki lähdekielen oppituntitiedostot.
2. Käännä vain ihmiselle näkyvät tekstit: title, text, headers, rows sekä calloutin title.
3. Säilytä täsmälleen lesson_id, jokaisen lohkon id, type ja lohkojen järjestys.
4. Älä lisää, poista tai järjestä lohkoja uudelleen.
5. Älä käännä JSON-avaimia, tiedostonimiä, polkuja, komentoja äläkä koodiesimerkkejä.
6. Kirjoita käännetyt tiedostot kohdekansioon.
7. Lisää jokaisen oppitunnin files-karttaan kohdekielen polku.
8. Päivitä course.jsonin available_languages ja tarvittaessa titles sekä descriptions.
9. Älä käytä image- tai video-lohkoja.

Lopuksi:
- Aja <SOVELLUKSEN_POLKU>-kansiossa:
  .\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q
- Vertaa jokaisen oppitunnin lohkojen määrää, id-tunnisteita ja tyyppejä lähdekieleen.
- Raportoi mahdolliset erot ja korjaa ne.
```

#### 7.6.4 Prompti 3: Tarkista ja korjaa kurssipaketti

Käytä tätä promptia ennen kurssin hyväksymistä. Pyydä agenttia listaamaan löydökset ensin ja korjaamaan vasta sen jälkeen.

```text
Tarkista kurssipaketti <SOVELLUKSEN_POLKU>\content-modules\<COURSE_ID>.

Älä muuta sisältöä ennen kuin olet listannut löydökset. Korjaa vain selvät virheet.

Tarkista vähintään:
1. course.json on syntaktisesti kelvollista JSONia ja vastaa CourseManifest-skeemaa.
2. Jokainen files-polku osoittaa olemassa olevaan tiedostoon.
3. Jokaisen oppitunnin lesson_id ja language vastaavat manifestia.
4. Jokaisella lohkolla on id ja sallittu type.
5. Käytössä on vain tyypit heading, paragraph, table ja callout.
6. Tiedostoissa ei ole image- tai video-lohkoja.
7. Jokaisessa oppitunnissa on vähintään yksi heading- ja yksi paragraph-lohko.
8. Jokaisessa taulukossa on headers ja vähintään yksi rivi.
9. Kieliversioissa on sama määrä lohkoja samoilla id-tunnisteilla ja tyypeillä.
10. Moduulien ja oppituntien järjestys vastaa lähdemateriaalin numerointia.
11. Valmiiseen sisältöön ei ole jäänyt TODO-merkintöjä ilman selitystä.

Aja lopuksi:
.\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q

Raportoi tulokset taulukkona: tiedosto, ongelma, vakavuus ja korjaus.
```

#### 7.6.5 Promptien käyttö järjestyksessä

1. Kopioi kurssimateriaalit omaan kansioonsa ja nimeä tiedostot hierarkian mukaan.
2. Täytä promptin 1 kohdat ja anna agentin luoda kurssi.
3. Tarkista agentin listaamat TODO-kohdat ja täydennä puuttuva materiaali.
4. Aja prompti 3 ja korjaa löydökset.
5. Tarkista sisältö ihmisenä: kieli, pedagogiikka ja faktat.
6. Käännä kurssi promptilla 2, jos kurssille tarvitaan useampi kieli.
7. Aja validointi vielä kerran ennen committia.

---

## 8. Uuden oppitunnin lisääminen

Uusi oppitunti lisätään kahteen paikkaan: manifestiin ja omaksi JSON-tiedostoksi.

1. Luo oppituntitiedosto oikeaan kielikansioon.
2. Lisää merkintä `course.json`-tiedoston moduulin `lessons`-listaan.
3. Anna oppitunnille seuraava vapaa `order`-arvo.
4. Varmista, että `files`-polku vastaa tiedoston sijaintia.
5. Aja `pytest`-validointi.
6. Päivitä selain.

Manifestin merkintä näyttää tältä:

```json
{
  "lesson_id": "01-02",
  "order": 2,
  "titles": {
    "fi": "1.2 Seuraava aihe",
    "en": "1.2 Next Topic"
  },
  "files": {
    "fi": "fi/01-aloitus/01-02-seuraava-aihe.json",
    "en": "en/01-start/01-02-next-topic.json"
  },
  "estimated_minutes": 20
}
```

Jos lisäät englanninkielisen version, luo vastaava tiedosto `en/`-kansioon ja lisää sen polku `files`-karttaan.

---

## 9. Sisällön tarkistaminen

Aja aina validointi muutoksen jälkeen:

```powershell
.\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q
```

Testi tarkistaa, että jokainen `course.json` on kelvollinen, jokainen `files`-polku osoittaa olemassa olevaan tiedostoon ja että jokaisen oppitunnin `lesson_id` ja `language` vastaavat manifestia.

Koko testisarja kannattaa ajaa ennen committia:

```powershell
.\venv\Scripts\python.exe -m pytest -q
```

---

## 10. Yleisiä ongelmia

| Ongelma | Syy | Ratkaisu |
| :--- | :--- | :--- |
| Kurssi ei näy kirjastossa | `course.json` puuttuu tai JSON on rikki | Tarkista tiedoston polku ja aja validointi |
| Oppitunti näyttää 404-virheen | `files`-polku on väärä tai tiedosto puuttuu | Tarkista polku ja tiedostonimi |
| Kielivalinta ei toimi | Valitulle kielelle ei ole tiedostoa | Lisää kieliversio tai poista kieli `available_languages`-listasta |
| Teksti näkyy väärin | Tiedosto ei ole UTF-8 | Tallenna tiedosto UTF-8-koodauksella |
| Suoritusmerkintä ei tallennu | Backend ei ole käynnissä | Tarkista backend ja `http://localhost:8000/api/health` |
| Edistyminen ei päivity | Selain näyttää välimuistista | Päivitä sivu tai käynnistä frontend uudelleen |

---

## 11. Tietoturva

Sovelluksessa ei ole tunnistautumista eikä käyttäjätilejä. Kaikki käyttäjät näkevät ja muuttavat samaa edistymistä. Siksi sovellusta ei pidä käyttää julkisessa verkossa ilman erillistä suojausta.

Älä tallenna sovellukseen henkilötietoja, salaisuuksia tai luottamuksellista materiaalia. Julkinen demo on tarkoitettu esittelyyn, ei tuotantokäyttöön.
