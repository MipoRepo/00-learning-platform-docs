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

Tarkempi skeemakuvaus on sivulla [Tietomalli](../03-arkkitehtuuri/tietomalli.md). Valmis promptipohja ja tarkistuslista ovat sivulla [Sisällön luonti](../03-arkkitehtuuri/sisallon-luonti.md).

### 7.1 Luo kansiorakenne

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

### 7.2 Luo `course.json`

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

### 7.3 Luo oppituntitiedosto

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

### 7.4 Validoi ja avaa kurssi

Aja validointi sovelluksen juuresta:

```powershell
cd ..
.\venv\Scripts\python.exe -m pytest backend\tests\test_api.py::test_all_content_json_files_validate -q
```

Jos testi menee läpi, palaa selaimeen ja päivitä kurssikirjasto. Backend lukee manifestin jokaisen pyynnön yhteydessä, joten erillistä uudelleenkäynnistystä ei tarvita.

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
