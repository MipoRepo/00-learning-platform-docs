# Julkaisuohje ja rollback (*Release & Rollback Guide*)

Tämä ohje kuvaa, miten oppimisalustan demo julkaistaan, miten julkaisu tarkistetaan ja miten muutos perutaan, jos jokin menee rikki. Ohje on kirjoitettu niin, että F9.6:n pilvijulkaisu voidaan tehdä käsin ilman erillistä sovelluskehitystä.

Ensisijainen vaihtoehto on **A: Vercel + Render + Supabase**, joka pysyy 0 euron budjetissa. Vaihtoehdot **B: AWS** ja **C: Azure** käyttävät 100 dollarin määräaikaisia krediittejä ja vaativat erillisen kustannusvahdin.

Sovelluksessa ei ole tunnistautumista. Julkinen demo on tarkoitettu esittelyyn, ei tuotantokäyttöön. Kuka tahansa voi muuttaa jaettua edistymistä, joten demoon ei saa laittaa henkilötietoja.

Klikkauskohtaiset ohjeet ovat erillisessä [Pilvijulkaisun manuaalissa](pilvijulkaisun-manuaali.md). Tämä sivu antaa kokonaiskuvan ja tarkistuslistat.

---

## 1. Ennen julkaisua

Julkaisu aloitetaan vasta, kun seuraavat asiat ovat kunnossa.

1. `main`-haaran CI on vihreä ja `CI success` -job on läpäissyt kaikki tarkistukset.
2. Paikallinen testisarja on ajettu: `pytest`, E2E ja Newman.
3. `data/progress.json`-tiedoston SHA-256 on ennallaan eikä `data/progress.db` ole versionhallinnassa.
4. Julkaisuvaihtoehto A, B tai C on valittu ja tarvittavat tilit on luotu.
5. Tietokannan salasana ja yhteysosoite on tallennettu salasananhallintaan.
6. Julkaistava versio on merkitty git-tagilla.

Tarvittavat tilit:

| Vaihtoehto | Tilit | Kustannus |
| :--- | :--- | :--- |
| A | GitHub, Vercel, Render, Supabase | 0 € |
| B | GitHub, AWS | 100 $ krediitit, sen jälkeen normaali hinnasto |
| C | GitHub, Azure | 100 $ krediitit, sen jälkeen normaali hinnasto |

---

## 2. Ympäristömuuttujat

Backend lukee asetukset ympäristömuuttujista. Salaisuuksia ei koskaan kirjoiteta repositorioon eikä Docker-kuvaan.

| Muuttuja | Pakollinen | Esimerkki | Salainen |
| :--- | :--- | :--- | :--- |
| `LEARNING_PLATFORM_STORAGE` | Kyllä | `postgres` | Ei |
| `LEARNING_PLATFORM_DATA_DIR` | Ei | `data` | Ei |
| `LEARNING_PLATFORM_DATABASE_URL` | Kyllä, kun tallennus on `postgres` | `postgresql://käyttäjä:salasana@hosti:5432/tietokanta?sslmode=require` | Kyllä |
| `LEARNING_PLATFORM_CORS_ORIGINS` | Kyllä pilvessä | `https://oma-frontend.vercel.app` | Ei |
| `PORT` | Ei | `8000` | Ei |

Frontend tarvitsee yhden muuttujan:

| Muuttuja | Pakollinen | Esimerkki | Huomio |
| :--- | :--- | :--- | :--- |
| `NEXT_PUBLIC_API_BASE_URL` | Kyllä | `https://oma-backend.onrender.com` | Upotetaan koodiin build-vaiheessa, ei salainen |

Tärkeät säännöt:

1. `LEARNING_PLATFORM_DATABASE_URL` sisältää salasanan, joten se annetaan vain julkaisualustan salaisena ympäristömuuttujana.
2. Pilvessä PostgreSQL-yhteyden loppuun lisätään `?sslmode=require`.
3. `NEXT_PUBLIC_API_BASE_URL` pitää asettaa ennen frontendin buildia, koska Next.js upottaa arvon valmiiseen JavaScriptiin.
4. `render.yaml` käyttää `sync: false` -merkintää, joten Render kysyy salaisuudet käyttöliittymässä eikä tallenna niitä repositorioon.
5. Paikallinen `.env` luodaan `.env.example`-tiedoston pohjalta eikä sitä commitoita.

Health-vastaus kertoo käytössä olevan tallennustavan, joten asetusten toimivuuden voi tarkistaa ilman salasanojen tulostamista:

```text
GET /api/health
{"status": "ok", "storage": "postgres"}
```

---

## 3. Vaihtoehto A: Vercel + Render + Supabase

Tämä on ensisijainen vaihtoehto. Kaikki kolme palvelua tarjoavat ilmaisen tason, joka riittää yhteen demoon. Klikkauskohtaiset vaiheet ovat [Pilvijulkaisun manuaalissa](pilvijulkaisun-manuaali.md#2-vaihtoehto-a-supabase--render--vercel).

### 3.1 Supabase-tietokanta

1. Luo Supabaseen uusi projekti ja valitse ilmainen taso.
2. Kopioi tietokannan yhteysosoite kohdasta `Project Settings → Database`.
3. Valitse yhteys, joka sopii pitkäkestoiseen palvelinyhteyteen, ja lisää loppuun `?sslmode=require`.
4. Tallenna salasana salasananhallintaan. Supabase näyttää sen vain projektin luonnin yhteydessä.
5. Anna tietokannan levätä hetki ennen ensimmäistä yhteyttä.

### 3.2 Render-backend

1. Valitse Renderissä `New → Blueprint` ja yhdistä sovellusrepositorio.
2. Render lukee `render.yaml`-tiedoston ja luo Docker-pohjaisen web-palvelun.
3. Anna `LEARNING_PLATFORM_DATABASE_URL`-muuttujalle Supabasen yhteysosoite.
4. Anna `LEARNING_PLATFORM_CORS_ORIGINS`-muuttujalle väliaikainen arvo, esimerkiksi `http://localhost:3000`. Arvo päivitetään Vercelin osoitteeseen kohdassa 3.4.
5. Käynnistä julkaisu ja odota, että terveystarkistus `GET /api/health` menee läpi.
6. Kopioi backendin julkinen osoite, esimerkiksi `https://learning-platform-backend.onrender.com`.

### 3.3 Vercel-frontend

1. Valitse Vercelissä `Add New → Project` ja tuo sama repositorio.
2. Aseta juurihakemistoksi `frontend`. Next.js havaitaan automaattisesti.
3. Aseta ympäristömuuttuja `NEXT_PUBLIC_API_BASE_URL` Renderin backendin osoitteeseen ilman lopun vinoviivaa.
4. Julkaise ja kopioi tuotannon osoite, esimerkiksi `https://learning-platform.vercel.app`.

### 3.4 CORS ja lopputarkistus

1. Palaa Renderiin ja vaihda `LEARNING_PLATFORM_CORS_ORIGINS` Vercelin tuotanto-osoitteeseen.
2. Käynnistä backend uudelleen, jotta uusi CORS-asetus tulee voimaan.
3. Aja savutesti backendin osoitetta vasten.
4. Avaa frontend selaimessa ja merkitse yksi oppitunti suoritetuksi.
5. Päivitä sivu ja varmista, että merkintä säilyy.
6. Kirjaa julkaisun päivämäärä, versio, commit ja savutestin tulos.

Savutesti:

```powershell
.\venv\Scripts\python.exe scripts\smoke_test.py --base-url https://learning-platform-backend.onrender.com --wait 60
```

Odotettu tulos:

```text
OK: GET /api/health - status=ok, storage=postgres
OK: GET /api/courses - HTTP 200, kursseja 1
OK: GET /api/progress/{course_id} - HTTP 200, kurssi fast-english-b1-c2
Savutesti onnistui
```

---

## 4. Vaihtoehto B: AWS

AWS sopii opiskeluun, mutta ei ole pysyvästi ilmainen. Ennen julkaisua otetaan käyttöön budjettihälytykset. Klikkauskohtaiset vaiheet ovat [Pilvijulkaisun manuaalissa](pilvijulkaisun-manuaali.md#3-vaihtoehto-b-aws).

| Palvelu | Rooli | Huomio |
| :--- | :--- | :--- |
| AWS Amplify Hosting | Frontend | Tukee Next.js:n palvelinpuolen renderöintiä |
| AWS App Runner | Backend | Ajaa saman Docker-kuvan kuin Render |
| Amazon RDS for PostgreSQL | Tietokanta | Pienin kehitystaso, määräaikainen free tier |
| AWS Budgets | Kustannusvahti | Hälytys 1, 5 ja 10 dollarin kohdalla |

Julkaisun kulku:

1. Luo budjetti ja hälytykset ennen ensimmäistä resurssia.
2. Luo RDS-instanssi pienimmällä kehitystasolla ja kopioi yhteysosoite.
3. Luo App Runner -palvelu repositoriosta. Anna `LEARNING_PLATFORM_STORAGE=postgres`, tietokantayhteys ja CORS-osoite.
4. Varmista, että App Runner käyttää porttia `8000` tai ympäristömuuttujan `PORT` arvoa.
5. Julkaise frontend Amplifyyn ja aseta `NEXT_PUBLIC_API_BASE_URL`.
6. Päivitä CORS frontendin osoitteeseen.
7. Aja savutesti ja kirjaa tulos.
8. Merkitse resursseille purkamispäivä ja tarkista laskutus.

Vältä NAT Gatewaytä, kuormantasaajia ja muita taustaresursseja, jotka laskuttavat myös silloin, kun demoa ei käytetä. RDS-instanssi pysäytetään, kun demoa ei tarvita.

---

## 5. Vaihtoehto C: Azure

Azure tarjoaa valmiin ympäristöjen ja salaisuuksien hallinnan, mutta vaatii enemmän konfiguroitavia resursseja kuin vaihtoehto A. Klikkauskohtaiset vaiheet ovat [Pilvijulkaisun manuaalissa](pilvijulkaisun-manuaali.md#4-vaihtoehto-c-azure).

| Palvelu | Rooli | Huomio |
| :--- | :--- | :--- |
| Azure Static Web Apps | Frontend | Tarkista Next.js-tuen rajoitukset ennen julkaisua |
| Azure Container Apps | Backend | Skaalautuu nollaan, mutta voi laskuttaa vähimmäismäärän |
| Azure Database for PostgreSQL | Tietokanta | Flexible Server, pienin kehitystaso |
| Azure Cost Management | Kustannusvahti | Budjetti ja hälytys ennen julkaisua |

Julkaisun kulku:

1. Luo budjetti ja hälytys ennen ensimmäistä resurssia.
2. Luo PostgreSQL Flexible Server ja kopioi yhteysosoite.
3. Rakenna backendin Docker-kuva CI:ssä tai Container Apps -buildilla ja ota kontti käyttöön.
4. Anna samat ympäristömuuttujat kuin vaihtoehdossa A.
5. Julkaise frontend Static Web Appsiin ja aseta `NEXT_PUBLIC_API_BASE_URL`.
6. Päivitä CORS frontendin osoitteeseen.
7. Aja savutesti ja kirjaa tulos.
8. Merkitse resurssien purkamispäivä ja tarkista kustannusnäkymä.

---

## 6. Julkaisun jälkeinen savutesti

Savutesti ajetaan aina julkaisun jälkeen ja aina ennen rollbackia koskevaa päätöstä. Skripti ei kirjoita dataa, joten se sopii myös tuotantoa vasten.

| Oire | Todennäköinen syy | Toimenpide |
| :--- | :--- | :--- |
| Health ei vastaa | Ilmaisen tason kylmäkäynnistys | Aja uudelleen `--wait 60` -valitsimella |
| Health palauttaa 404 | Väärä osoite tai väärä polku | Tarkista `--base-url` ja `/api/health` |
| Kurssilista on tyhjä | `content-modules/` puuttuu kuvasta | Tarkista Dockerfilen `COPY`-rivit ja build-loki |
| Edistyminen palauttaa 500 | Tietokantayhteys tai SSL puuttuu | Tarkista yhteysosoite, salasana ja `sslmode=require` |
| Selain näyttää CORS-virheen | CORS-osoite ei vastaa frontendia | Päivitä `LEARNING_PLATFORM_CORS_ORIGINS` ja käynnistä backend uudelleen |
| Frontend kutsuu väärää osoitetta | `NEXT_PUBLIC_API_BASE_URL` puuttuu buildista | Aseta muuttuja ja tee uusi frontend-build |

Kun savutesti on vihreä, julkaisu kirjataan versiolokiin.

---

## 7. Versiointi

Versiot merkitään git-tageilla muodossa `vMAJOR.MINOR.PATCH`. Release candidate -versio saa loppuun `-rc.N`. Tag osoittaa aina commitiin, josta julkaisu on tehty.

Nykyinen tilanne:

| Kohde | Versio | Commit |
| :--- | :--- | :--- |
| Sovellusrepositorio | `v1.0.0-rc.1` | `22d49a5` |
| Backend | `0.2.0` | `backend/main.py` |
| Frontend | `0.1.0` | `frontend/package.json` |

Tagin luonti ja työntäminen:

```powershell
git tag -a v1.0.0-rc.1 -m "Release candidate 1"
git push origin v1.0.0-rc.1
```

Lopullinen `v1.0.0` luodaan vasta, kun F9.6:n pilvijulkaisu ja savutesti ovat onnistuneet. Silloin tagiin lisätään julkaisun päivämäärä ja savutestin tulos.

Julkaisuloki:

| Päivämäärä | Versio | Commit | CI-ajo | Savutesti | Julkaisija |
| :--- | :--- | :--- | :--- | :--- | :--- |
| – | – | – | – | – | – |

Loki täytetään jokaisesta julkaisusta. Jos julkaisu perutaan, lokiin kirjataan myös rollbackin syy ja aika.

---

## 8. Rollback

Rollback tarkoittaa paluuta edelliseen toimivaan versioon. Julkaisun pitää olla peruttavissa ilman tietokannan palautusta, koska skeema on taaksepäin yhteensopiva: F9 ei poista sarakkeita eikä muuta olemassa olevien sarakkeiden merkitystä.

### 8.1 Frontend

1. Avaa Vercelin `Deployments`-näkymä.
2. Valitse edellinen onnistunut tuotantodeployment.
3. Valitse `Promote to Production` tai vastaava palautustoiminto.
4. Aja savutesti uudelleen.

### 8.2 Backend

1. Avaa Renderin palvelun `Events`- tai `Deploys`-näkymä.
2. Valitse edellinen onnistunut deploy.
3. Käynnistä se uudelleen tai deploysaa edellinen commit.
4. Varmista health-vastaus ja aja savutesti.

AWS:ssä ja Azuressa vastaava toimenpide tehdään palvelun versiohistoriasta. Jos edellistä versiota ei ole saatavilla, checkoutataan edellinen git-tag ja rakennetaan kuva uudelleen.

### 8.3 Tietokantaongelma

1. Jos vika on tietokantayhteydessä, vaihda väliaikaisesti `LEARNING_PLATFORM_STORAGE=json`.
2. Käynnistä backend uudelleen. JSON-varatie ei kaada sovellusta, vaikka tietokanta olisi alhaalla.
3. Korjaa tietokantayhteys ja palauta `LEARNING_PLATFORM_STORAGE=postgres`.
4. Aja savutesti.

JSON-varatie on vain väliaikainen ratkaisu. Ilmaisen tason levytila ei ole pysyvä, joten varatietä ei käytetä pidempään kuin korjauksen ajan.

### 8.4 Kustannusten tarkistus

1. AWS:ssä ja Azuressa tarkista, ettei epäonnistunut julkaisu jättänyt käyntiin laskutettavia resursseja.
2. Pysäytä tai poista ylimääräiset instanssit ja kontit.
3. Tarkista budjettinäkymä seuraavana päivänä.
4. Kirjaa havainto ja korjaava toimenpide.

### 8.5 Rollbackin kirjaaminen

1. Kirjaa vian syy ja havaitsemisaika.
2. Kirjaa, mihin versioon palattiin.
3. Kirjaa savutestin tulos rollbackin jälkeen.
4. Lisää tarvittaessa uusi testitapaus, joka estää saman vian jatkossa.

---

## 9. Tietoturva ja tunnetut rajoitukset

1. Sovelluksessa ei ole tunnistautumista, joten kuka tahansa voi muuttaa jaettua edistymistä. Tämä on hyväksytty demo-rajoitus.
2. Salaisuudet annetaan vain julkaisualustan ympäristömuuttujina. Repositorioon ei lisätä `.env`-tiedostoa.
3. PostgreSQL-yhteys vaatii SSL:n.
4. Health-vastaus ei paljasta salasanoja eikä yhteysosoitetta.
5. CORS sallii vain tunnetut frontend-osoitteet.
6. Tietokantaan kirjoitetaan vain kurssi- ja oppituntitunnisteita, ei käyttäjän syöttämää tekstiä.
7. Ilmaisten palvelujen backend sammuu käyttämättömyyden jälkeen, joten ensimmäinen pyyntö voi kestää kymmeniä sekunteja.
8. Supabasen ilmainen projekti voi pysähtyä pitkän käyttämättömyyden jälkeen, jolloin tietokantayhteys palautuu vasta herätyksen jälkeen.
9. Renderin ilmainen palvelu voi nollautua, joten ympäristömuuttujat tarkistetaan julkaisun jälkeen.

---

## 10. Tarkistuslista

Ennen julkaisua:

1. CI on vihreä ja `CI success` on läpäissyt.
2. Paikalliset testit ovat läpäisseet.
3. Julkaisuvaihtoehto ja tilit on valittu.
4. Salaisuudet ovat salasananhallinnassa.
5. Versio on tagitettu.

Julkaisun jälkeen:

1. Health-vastaus on `ok` ja tallennustapa on oikein.
2. Savutesti on vihreä.
3. Frontend avautuu ja yksi oppitunti voidaan merkitä suoritetuksi.
4. Merkintä säilyy sivun päivityksen jälkeen.
5. CORS ei tuota selainvirhettä.
6. Julkaisu on kirjattu versiolokiin.
7. Kustannusvahti on käytössä, jos vaihtoehto on B tai C.

---

## 11. Linkit

* [F9-toteutussuunnitelma](../06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/07-toteutussuunnitelma-f9.md)
* [Testitapaukset](testitapaukset.md)
* [Testauksen ja julkaisun tulokset](index.md)
* [Teknologiavalinnat](../03-arkkitehtuuri/teknologiavalinnat.md)
