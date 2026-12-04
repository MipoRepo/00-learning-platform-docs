# Asennus

Tämä ohje näyttää, miten oppimisalusta asennetaan omalle tietokoneelle. Ohje on kirjoitettu Windows 10/11 -käyttöjärjestelmälle ja PowerShellille. macOS- ja Linux-komennot ovat erikseen niissä kohdissa, joissa ne poikkeavat.

Asennus tehdään kahteen osaan: **backend** eli taustapalvelin ja **frontend** eli käyttöliittymä. Molemmat tarvitaan, jotta sovellus toimii.

---

## 1. Vaatimukset

| Ohjelma | Versio | Mihin tarvitaan |
| :--- | :--- | :--- |
| Python | 3.11 tai uudempi | Backend ja testit |
| Node.js | 20.19, 22.13 tai 24 LTS | Frontend |
| npm | Tulee Node.js:n mukana | Frontendin riippuvuudet |
| Git | Uusin versio | Sovelluksen hakeminen GitHubista |
| PowerShell | Windowsin vakio | Komentojen ajaminen |

Tarkista asennetut versiot avaamalla PowerShell ja ajamalla:

```powershell
python --version
node --version
npm --version
git --version
```

Jos jokin komento ei löydy, asenna kyseinen ohjelma ennen jatkamista.

| Ohjelma | Latausohje |
| :--- | :--- |
| Python | [python.org/downloads](https://www.python.org/downloads/) – valitse asennuksessa **Add Python to PATH** |
| Node.js | [nodejs.org](https://nodejs.org/) – valitse **LTS**-versio |
| Git | [git-scm.com/downloads](https://git-scm.com/downloads) |

---

## 2. Hae sovellus

Avaa PowerShell ja siirry kansioon, johon haluat tallentaa projektin. Esimerkiksi:

```powershell
cd C:\Users\<oma-kayttajatunnus>\Documents
```

Hae sovellus GitHubista ja siirry viimeisimpään julkaistuun versioon:

```powershell
git clone https://github.com/MipoRepo/learning-platform-app.git
cd learning-platform-app
git checkout v1.0.0-rc.1
```

`git clone` kopioi koko projektin omalle koneelle. `git checkout` valitsee version `v1.0.0-rc.1`, joka on tämänhetkinen release candidate.

Jos haluat uusimman kehitysversion, jätä `git checkout` -komento pois. Silloin käytössäsi on `main`-haara, joka voi sisältää keskeneräisiä muutoksia.

---

## 3. Asenna backend

Backend on Python-sovellus, joka tarjoaa kurssit ja tallentaa edistymisen.

### 3.1 Luo virtuaaliympäristö

Virtuaaliympäristö pitää projektin Python-kirjastot erillään tietokoneen muista projekteista.

```powershell
python -m venv venv
```

Komennon jälkeen projektikansioon syntyy `venv`-kansio. Sitä ei tarvitse avata käsin.

### 3.2 Asenna riippuvuudet

```powershell
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

Ensimmäinen komento päivittää `pip`-asennustyökalun. Toinen asentaa backendin tarvitsemat kirjastot, kuten FastAPI:n, Pydanticin ja SQLAlchemyn.

### 3.3 Käynnistä backend

```powershell
cd backend
..\venv\Scripts\python.exe -m uvicorn main:app --reload --host localhost --port 8000
```

Backend käynnistyy osoitteeseen `http://localhost:8000`. Älä sulje tätä PowerShell-ikkunaa, kun käytät sovellusta.

`--reload` käynnistää backendin automaattisesti uudelleen, kun koodi muuttuu. Se on kätevä kehityksen aikana.

### 3.4 Tarkista backend

Avaa selain ja mene osoitteeseen:

```text
http://localhost:8000/api/health
```

Odotettu vastaus näyttää tältä:

```json
{
  "status": "ok",
  "message": "FastAPI-taustapalvelin toimii!",
  "content_dir_exists": true,
  "storage": "sqlite"
}
```

Jos `status` on `ok` ja `content_dir_exists` on `true`, backend toimii ja löytää kurssikansion.

API-dokumentaatio on osoitteessa `http://localhost:8000/docs`.

---

## 4. Asenna frontend

Frontend on Next.js-sovellus, jonka käyttäjä näkee selaimessa. Avaa **toinen** PowerShell-ikkuna ja siirry frontend-kansioon:

```powershell
cd C:\Users\<oma-kayttajatunnus>\Documents\learning-platform-app\frontend
```

### 4.1 Asenna riippuvuudet

```powershell
npm install
```

### 4.2 Luo ympäristötiedosto

```powershell
Copy-Item .env.local.example .env.local
```

Tiedosto `.env.local` kertoo frontendille, mistä backend löytyy. Oletusarvo on `http://localhost:8000`, joten muutoksia ei tarvita, jos käytit edellisen vaiheen porttia.

### 4.3 Käynnistä frontend

```powershell
npm run dev
```

Frontend käynnistyy osoitteeseen `http://localhost:3000`. Avaa se selaimessa.

---

## 5. Pysäytä sovellus

Kun lopetat työskentelyn, paina `Ctrl + C` molemmissa PowerShell-ikkunoissa. Järjestys ei ole tärkeä.

Käynnistä seuraavalla kerralla vain backend ja frontend uudelleen. Riippuvuuksia ei tarvitse asentaa uudelleen, ellei `requirements.txt` tai `package.json` ole muuttunut.

---

## 6. Päivitä uusimpaan versioon

Hae ensin uusimmat versiotiedot:

```powershell
git fetch --tags
git tag --list
```

Valitse listasta uusin versio ja siirry siihen:

```powershell
git checkout v1.0.0-rc.1
```

Päivitä riippuvuudet, jos ne ovat muuttuneet:

```powershell
.\venv\Scripts\python.exe -m pip install -r backend\requirements.txt
cd frontend
npm install
```

Kun lopullinen `v1.0.0` julkaistaan, käytä samaa `git checkout v1.0.0` -komentoa.

---

## 7. Docker-vaihtoehto backendille

Jos Docker Desktop on asennettu, backendin voi ajaa kontissa. Frontend asennetaan silti Node.js:llä.

```powershell
docker build --tag learning-platform-backend .
docker run --rm --publish 8000:8000 --env LEARNING_PLATFORM_STORAGE=sqlite learning-platform-backend
```

Kontti kuuntelee porttia `8000`. Tämä vaihtoehto on hyödyllinen, jos haluat testata samaa pakettia, jota käytetään pilvijulkaisussa.

---

## 8. Vianetsintä

| Ongelma | Mahdollinen syy | Ratkaisu |
| :--- | :--- | :--- |
| `python` ei ole tunnistettu | Python puuttuu tai PATH ei ole päivittynyt | Asenna Python uudelleen ja valitse **Add Python to PATH**; käynnistä PowerShell uudelleen |
| `npm` ei ole tunnistettu | Node.js puuttuu | Asenna Node.js LTS ja käynnistä PowerShell uudelleen |
| `npm.ps1` ei voi suorittaa | PowerShellin suorituskäytäntö estää skriptit | Aja `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` tai käytä komentoa `npm.cmd install` |
| Portti `8000` on varattu | Jokin toinen prosessi käyttää porttia | Sulje aiempi backend tai vaihda porttia ja päivitä `.env.local` |
| Portti `3000` on varattu | Aiempi frontend on yhä käynnissä | Sulje vanha PowerShell-ikkuna tai vaihda porttia |
| Frontend näyttää tyhjää | Backend ei ole käynnissä | Käynnistä backend ja tarkista `http://localhost:8000/api/health` |
| `content_dir_exists` on `false` | Backend käynnistettiin väärästä kansiosta | Aja backend `backend`-kansiosta, jolloin `content-modules/` löytyy repositorion juuresta |
| Kurssi ei ilmesty listaan | `course.json` puuttuu tai on rikki | Tarkista JSON ja aja `pytest`-validointi |

---

## 9. Lisenssi

Sovellusrepositorion lisenssi on **view-only**. Tämä asennusohje on tarkoitettu projektin omistajan ja valtuutettujen käyttäjien käyttöön. Älä kopioi tai jaa sovellusta ilman lupaa.
