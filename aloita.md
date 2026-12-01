# Aloita tästä – verkkosivujärjestelmän käynnistys paikallisesti

Tämä ohje näyttää vaihe vaiheelta, miten oppimisalustan verkkosivujärjestelmä
otetaan käyttöön omalla tietokoneella. Ohje on tarkoitettu aloittelijalle:
jokainen komento ja odotettu lopputulos selitetään.

Järjestelmä koostuu kahdesta osasta:

* **Backend** on FastAPI-palvelin, joka tarjoaa kurssit, oppitunnit ja
  edistymisen. Se käynnistetään Pythonilla.
* **Frontend** on Next.js-verkkosivusto, jonka käyttäjä näkee selaimessa. Se
  käynnistetään Nodella.

Molemmat tarvitsevat oman terminaalin. Backendin on oltava käynnissä ennen
kuin frontend voi ladata kursseja.

---

## 1. Mitä tarvitset

Asenna koneelle:

* **Python 3.11 tai uudempi**
* **Node.js 20.19, 22.13 tai 24 LTS**
* **npm**, joka asentuu Noden mukana
* **Git**, jos haet projektin GitHubista
* Nykyaikainen selain, esimerkiksi Edge, Chrome tai Firefox

Ohjeen komennot on kirjoitettu **Windows PowerShellille**. macOS- ja
Linux-käyttöjärjestelmissä komennot ovat lähes samat, mutta polkujen
vinoviivat ja virtuaaliympäristön polku poikkeavat hieman.

---

## 2. Tarkista työkalut

Avaa PowerShell ja aja:

```powershell
python --version
node --version
npm --version
git --version
```

Esimerkki odotetusta tuloksesta:

    Python 3.12.4
    v22.13.0
    10.9.0
    git version 2.45.0

Versionumerot voivat poiketa hieman. Olennaista on, että jokainen komento
löytyy ja että Python ja Node täyttävät kohdan 1 vähimmäisvaatimukset.
Uudempi versio on yleensä kelvollinen.

Jos jokin komento sanoo, ettei sitä tunnisteta, asenna kyseinen työkalu ja
avaa PowerShell uudelleen. Uusi asennus ei tule käyttöön vanhassa
terminaalissa.

---

## 3. Hae tai avaa projekti

Jos sinulla ei ole projektia vielä:

```powershell
git clone https://github.com/MipoRepo/learning-platform-app.git
cd learning-platform-app
```

Jos projekti on jo koneellasi, avaa PowerShell sen juurikansiossa. Juurikansiossa
näkyvät ainakin kansiot `backend`, `frontend`, `content-modules` ja `data`.

Tarkista sijainti:

```powershell
Get-Location
Get-ChildItem
```

---

## 4. Luo Python-virtuaaliympäristö

Virtuaaliympäristö (*virtual environment*) pitää projektin Python-paketit
erillään koneen muista projekteista. Luo se projektin juurikansiossa:

```powershell
python -m venv venv
```

Aktivoi ympäristö:

```powershell
.\venv\Scripts\Activate.ps1
```

Onnistumisen jälkeen komentorivin alussa näkyy `(venv)`.

Jos PowerShell estää aktivoinnin, salli se vain tässä terminaalissa:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Voit myös ohittaa aktivoinnin ja käyttää virtuaaliympäristön Pythonia suoraan
polulla `.\venv\Scripts\python.exe`.

Asenna backendin riippuvuudet:

```powershell
python -m pip install --upgrade pip
pip install -r backend\requirements.txt
```

Jos et aktivoinut ympäristöä, käytä komentoa:

```powershell
.\venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

---

## 5. Käynnistä backend

Siirry backend-kansioon:

```powershell
cd backend
```

Käynnistä palvelin:

```powershell
..\venv\Scripts\python.exe -m uvicorn main:app --reload --host localhost --port 8000
```

Jos virtuaaliympäristö on aktiivinen, riittää:

```powershell
python -m uvicorn main:app --reload --host localhost --port 8000
```

Onnistunut käynnistys näyttää suunnilleen tältä:

    INFO:     Uvicorn running on http://localhost:8000 (Press CTRL+C to quit)
    INFO:     Application startup complete.

**Älä sulje tätä terminaalia.** Backendin pitää pysyä käynnissä, kun käytät
verkkosivua.

Tarkista backend selaimessa:

* Terveystarkistus: `http://localhost:8000/api/health`
* Swagger-käyttöliittymä: `http://localhost:8000/docs`

Terveystarkistuksen pitäisi palauttaa JSON, jossa on `"status":"ok"`.

---

## 6. Asenna frontend

Avaa **toinen** PowerShell-ikkuna. Jätä backendin terminaali rauhaan.

Siirry projektin frontend-kansioon:

```powershell
cd frontend
```

Asenna riippuvuudet:

```powershell
npm install
```

Kopioi ympäristöesimerkki. Tämä on **suositus, ei pakollinen**: jos tiedostoa
ei ole, sovellus käyttää oletusosoitetta `http://localhost:8000`.

```powershell
Copy-Item .env.local.example .env.local
```

Tiedoston `.env.local` pitäisi sisältää:

    NEXT_PUBLIC_API_BASE_URL=http://localhost:8000

Muuttuja kertoo, mistä osoitteesta frontend hakee kurssit. Jos backend on
toisessa portissa, muuta arvo tähän tiedostoon.

Voit avata tiedoston esimerkiksi Notepadilla:

```powershell
notepad .env.local
```

Älä commitoi `.env.local`-tiedostoa Git-repositorioon. `frontend/.gitignore`-
tiedoston sääntö `.env*` jättää sen Gitin ulkopuolelle. Sama sääntö kattaa
myös tiedoston `.env.local.example`, mutta se on jo lisätty repositorioon,
joten se tulee mukana myös uusissa klooneissa.

---

## 7. Käynnistä frontend

Aja frontend-kansiossa:

```powershell
npm run dev
```

Onnistunut käynnistys näyttää suunnilleen tältä:

    ▲ Next.js 16.4.6 (Turbopack)
    - Local: http://localhost:3000
    ✓ Ready

Avaa selain osoitteessa:

    http://localhost:3000

---

## 8. Tarkista, että järjestelmä toimii

Käy läpi tämä lista:

- [ ] Kurssikirjasto avautuu osoitteessa `http://localhost:3000`.
- [ ] Kurssikortti näkyy ja sen voi avata.
- [ ] Kurssin etusivulla näkyvät moduulit ja edistyminen.
- [ ] Oppitunti avautuu ja sisältö näkyy.
- [ ] "Merkitse suoritetuksi" -painike toimii ja tila säilyy sivun päivityksen jälkeen.
- [ ] Kurssin kielivalitsin vaihtaa oppituntisisällön kieltä.
- [ ] Yläpalkin kielivalitsin vaihtaa käyttöliittymän kieltä.
- [ ] Teemakytkin vaihtaa vaalean ja tumman tilan välillä.
- [ ] Teema ja kielivalinnat säilyvät sivun päivityksen jälkeen.

Jos jokin kohta ei toimi, katso kohta **Vianetsintä** alempaa.

---

## 9. Jatkokäynnistys – miten järjestelmä käynnistetään seuraavalla kerralla

Kun asennus on tehty kerran (kohdat 1–7), seuraavilla kerroilla riittää alla
oleva rutiini. Asennusta ei tarvitse toistaa, ellei `venv`- tai
`node_modules`-kansiota ole poistettu.

**Vaihe 1 – avaa kaksi PowerShell-ikkunaa.** Molemmat avataan projektin
juurikansioon. Esimerkki:

```powershell
cd F:\00-Learning-platform-app
```

Korvaa polku sillä kansiolla, johon latasit projektin. Voit tarkistaa
sijainnin komennolla `Get-Location`.

**Vaihe 2 – käynnistä backend (terminaali 1).**

```powershell
cd backend
..\venv\Scripts\python.exe -m uvicorn main:app --reload --host localhost --port 8000
```

**Vaihe 3 – varmista, että backend vastaa.** Avaa selain osoitteessa
`http://localhost:8000/api/health` tai aja PowerShellissa:

```powershell
Invoke-RestMethod http://localhost:8000/api/health
```

Vastauksessa pitää näkyä `status: ok`. Jätä terminaali 1 käyntiin.

**Vaihe 4 – käynnistä frontend (terminaali 2).**

```powershell
cd frontend
npm run dev
```

Jos muutat `.env.local`-tiedostoa, käynnistä frontend tämän jälkeen uudelleen.

**Vaihe 5 – avaa verkkosivu.**

    http://localhost:3000

**Lopetus:** paina kummassakin terminaalissa `Ctrl + C`.

Jos portti `8000` on varattu, käynnistä backend portissa `8100` (ks. kohta 11),
päivitä `.env.local` vastaamaan samaa porttia ja käynnistä frontend uudelleen.

---

## 10. Palvelujen pysäytys

Pysäytä kumpikin palvelu painamalla sen terminaalissa:

    Ctrl + C

Jos PowerShell kysyy vahvistusta, vastaa `Y` ja paina Enter.

---

## 11. Portit ja ympäristömuuttujat

Oletusportit ovat:

| Osa | Osoite |
| :--- | :--- |
| Frontend | `http://localhost:3000` |
| Backend | `http://localhost:8000` |
| Backendin Swagger | `http://localhost:8000/docs` |

Jos portti `8000` on jo käytössä, käynnistä backend toisella portilla:

```powershell
..\venv\Scripts\python.exe -m uvicorn main:app --reload --host localhost --port 8100
```

Päivitä silloin `.env.local`-tiedostoon:

    NEXT_PUBLIC_API_BASE_URL=http://localhost:8100

Käynnistä frontend tämän jälkeen uudelleen. `NEXT_PUBLIC_`-alkuiset
ympäristömuuttujat luetaan käynnistyksen yhteydessä, joten pelkkä tiedoston
tallentaminen ei riitä.

Frontendin pitää käynnistyä osoitteessa `http://localhost:3000`, koska backendin
CORS-asetus sallii tämän kehitysosoitteen. Jos 3000 on varattu, vapauta portti
tai päivitä backendin CORS-asetus tiedostossa `backend/main.py`.

---

## 12. Vianetsintä

| Oire | Todennäköinen syy | Korjaus |
| :--- | :--- | :--- |
| `python` ei ole tunnistettu | Python puuttuu tai ei ole PATHissa | Asenna Python ja avaa PowerShell uudelleen. |
| `node` tai `npm` ei ole tunnistettu | Node.js puuttuu | Asenna Node.js LTS ja avaa PowerShell uudelleen. |
| `ModuleNotFoundError: fastapi` | Riippuvuuksia ei asennettu tai väärä Python | Aktivoi `venv` ja aja `pip install -r backend\requirements.txt`. |
| Backend ei käynnisty | Väärä kansio | Aja komento `backend`-kansiosta. |
| Selain näyttää "Kurssien lataus epäonnistui" | Backend ei ole käynnissä tai osoite on väärä | Tarkista `http://localhost:8000/api/health` ja `.env.local`. |
| Portti on varattu | Toinen palvelu käyttää samaa porttia | Käytä backendille porttia 8100 tai pysäytä vanha palvelu. |
| CORS-virhe selaimen konsolissa | Frontend ei ole osoitteessa `localhost:3000` | Käynnistä frontend portissa 3000 tai päivitä CORS-asetus. |
| Muutos `.env.local`-tiedostoon ei vaikuta | Frontend käynnistettiin ennen muutosta | Pysäytä frontend ja aja `npm run dev` uudelleen. |
| `Activate.ps1` ei suostu käynnistymään | PowerShellin suorituskäytäntö | Aja `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`. |
| Sivu näyttää vanhaa sisältöä | Selain tai kehityspalvelin välimuisti | Päivitä sivu, käynnistä frontend uudelleen tai tyhjennä selaimen välimuisti. |
| Edistyminen ei tallennu | Backendin kirjoitusoikeus puuttuu | Tarkista backendin loki ja tiedoston `data/progress.json` oikeudet. |

Jos virhe jatkuu, kopioi terminaalin viimeiset rivit ja selaimen konsolin
virheilmoitus. Ne kertovat yleensä tarkimmin, mikä osa ei toimi.

---

## 13. Testien ajaminen

Backendin testit ajetaan projektin juurikansiossa:

```powershell
.\venv\Scripts\python.exe -m pytest backend\tests -q
```

Odotettu tulos:

    16 passed

Frontendin tarkastukset ajetaan `frontend`-kansiossa:

```powershell
npm run lint
npm run typecheck
npm run build
```

Testit käyttävät väliaikaisia tiedostoja, joten ne eivät muuta oikeaa
`data/progress.json`-tiedostoa.

---

## 14. Dokumentaation sivusto (valinnainen)

Dokumentaatio on erillisessä repositoriossa. Jos haluat selata sitä paikallisesti,
siirry dokumentaatiorepositorion juureen ja käynnistä MkDocs:

```powershell
.\venv\Scripts\python.exe -m mkdocs serve --dev-addr localhost:8001
```

Avaa selain osoitteessa `http://localhost:8001`.

Käytä dokumentaatiolle porttia `8001`, jos backend käyttää porttia `8000`.
Näin molemmat voivat olla käynnissä samaan aikaan.

---

## 15. Mihin seuraavaksi

Kun järjestelmä pyörii paikallisesti, voit tutustua:

* kurssin etusivuun ja oppituntinäkymään selaimessa,
* backendin rajapintoihin Swaggerissa osoitteessa `http://localhost:8000/docs`,
* projektin testitapauksiin dokumentaation osiossa **5. Testaus ja julkaisu**,
* frontendin toteutussuunnitelmaan osiossa **6. Oppimisalustan toteutus**.

Jos olet uusi projektissa, aloita selaimesta ja kokeile rauhassa kurssin avaamista,
kielivalintaa, teeman vaihtoa ja suoritusmerkintää. Kaikki nämä toimivat
paikallisesti ilman pilvipalveluita.
