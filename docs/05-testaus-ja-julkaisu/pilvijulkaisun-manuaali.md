# Pilvijulkaisun manuaali (*Cloud Deployment Manual*)

Tämä manuaali antaa klikkauskohtaiset ohjeet oppimisalustan julkaisemiseen. Ensisijainen polku on **Supabase → Render → Vercel**, joka pysyy 0 euron budjetissa. Lopussa ovat AWS- ja Azure-varavaihtoehdot.

Manuaali on tehty käsin tehtävää julkaisua varten. Tekoälyagentti ei voi luoda tilejä, hyväksyä käyttöehtoja eikä syöttää salasanoja puolestasi. Agentti voi sen sijaan tarkistaa konfiguraatiot, ajaa savutestin julkista osoitetta vasten ja kirjata tulokset dokumentaatioon.

**Tärkeä sääntö:** älä koskaan liitä salasanoja, tietokannan yhteysosoitetta tai API-avaimia chattiin, sähköpostiin tai git-commitin. Käytä salasananhallintaa. Jos salaisuus vuotaa, vaihda se heti.

---

## 1. Yhteiset valmistelut

Tee nämä ennen kuin avaat pilvipalvelujen sivut.

1. Varmista, että sinulla on GitHub-tili ja pääsy repositorioon `MipoRepo/learning-platform-app`.
2. Varmista, että `main`-haaran CI on vihreä.
3. Valitse julkaisuvaihtoehto: A (suositus), B tai C.
4. Avaa salasananhallinta ja luo merkintä `learning-platform-demo`.
5. Valitse projektin nimeksi esimerkiksi `learning-platform-demo`. Sama nimi helpottaa palvelujen löytämistä.
6. Valitse alueeksi Eurooppa, esimerkiksi Frankfurt (`eu-central-1`) tai lähin sallittu alue.
7. Pidä kirjaa keräämistäsi arvoista kohdan 5 taulukkoon.

Kerättävät arvot:

| Arvo | Mistä se tulee | Salainen |
| :--- | :--- | :--- |
| Tietokannan yhteysosoite | Supabase, AWS RDS tai Azure PostgreSQL | Kyllä |
| Tietokannan salasana | Tietokannan luonti | Kyllä |
| Backendin julkinen URL | Render, AWS App Runner tai Azure Container Apps | Ei |
| Frontendin julkinen URL | Vercel, AWS Amplify tai Azure | Ei |
| Julkaisupäivä ja versio | Git-tag ja kalenteri | Ei |
| Savutestin tulos | `scripts/smoke_test.py` | Ei |

---

## 2. Vaihtoehto A: Supabase + Render + Vercel

Tämä on ensisijainen polku. Järjestys on tärkeä: tietokanta luodaan ensin, backend toiseksi ja frontend vasta, kun backendin osoite on tiedossa.

### 2.1 Supabase-tietokanta

1. Avaa `https://supabase.com` ja valitse `Start your project`.
2. Kirjaudu GitHub-tilillä.
3. Valitse `New project`.
4. Valitse organisaatio. Jos sinulla ei ole organisaatiota, Supabase luo sellaisen.
5. Anna projektin nimeksi `learning-platform-demo`.
6. Anna tietokannan salasanaksi vähintään 24 merkin satunnainen salasana. Valitse `Generate a password` ja kopioi salasana salasananhallintaan.
7. Valitse alueeksi `Central EU (Frankfurt)` tai lähin Euroopan alue.
8. Valitse suunnitelmaksi `Free`.
9. Valitse `Create new project` ja odota 2–3 minuuttia, että projekti valmistuu.
10. Avaa projektin asetukset ja valitse `Database`.
11. Etsi `Connection string` ja valitse `URI`-välilehti.
12. Valitse **Session pooler** -yhteys. Se toimii IPv4-osoitteella ja sopii Renderin kaltaiselle pitkäkestoiselle palvelimelle.
13. Kopioi yhteysosoite. Se näyttää suunnilleen tältä:

```text
postgresql://postgres.<project-ref>:<salasana>@aws-0-eu-central-1.pooler.supabase.com:5432/postgres
```

14. Korvaa `[YOUR-PASSWORD]` tai vastaava kohta oikealla salasanalla.
15. Varmista, että osoitteen lopussa on `?sslmode=require`. Jos sitä ei ole, lisää se.
16. Tallenna valmis osoite salasananhallintaan nimellä `LEARNING_PLATFORM_DATABASE_URL`.

Tietokantaan ei tarvitse ajaa SQL-komentoja käsin. Backend luo taulut ensimmäisellä yhteydellä. Voit tarkistaa yhteyden Supabasen `SQL Editor` -näkymässä komennolla:

```sql
select 1;
```

Taulut ilmestyvät vasta, kun backend on käynnistynyt ensimmäisen kerran.

Jos et löydä `Session pooler` -vaihtoehtoa, valitse `Direct connection` ja käytä annettua osoitetta. Jos yhteys epäonnistuu Renderistä, palaa takaisin ja kokeile pooler-osoitetta.

### 2.2 Render-backend

1. Avaa `https://render.com` ja valitse `Get Started`.
2. Kirjaudu GitHub-tilillä ja salli Renderille pääsy repositorioon.
3. Valitse ylhäällä `New +` ja sitten `Blueprint`.
4. Yhdistä repositorio `MipoRepo/learning-platform-app`.
5. Valitse haaraksi `main`.
6. Anna blueprintille nimi `learning-platform-demo` ja valitse `Apply`.
7. Render lukee `render.yaml`-tiedoston ja luo palvelun `learning-platform-backend`.
8. Kun Render kysyy salaisuuksia, täytä `LEARNING_PLATFORM_DATABASE_URL`-kenttään Supabasen koko yhteysosoite.
9. Täytä `LEARNING_PLATFORM_CORS_ORIGINS`-kenttään väliaikaisesti `http://localhost:3000`. Päivitä se Vercelin osoitteeseen kohdassa 2.4.
10. Valitse instanssityypiksi `Free` ja alueeksi Frankfurt tai lähin Euroopan alue.
11. Vahvista luonti ja odota ensimmäistä buildia. Docker-kuvan rakentaminen kestää muutaman minuutin.
12. Avaa palvelun `Logs`-näkymä. Onnistunut käynnistys näyttää rivin, jossa lukee `Uvicorn running on http://0.0.0.0:8000`.
13. Kopioi palvelun julkinen osoite muodossa `https://learning-platform-backend.onrender.com`.
14. Avaa selaimessa `https://<backend-url>/api/health`.
15. Varmista, että vastaus on `{"status":"ok","storage":"postgres"}`.

Jos health-vastaus ei tule, tarkista seuraavat asiat:

| Oire | Tarkistus |
| :--- | :--- |
| Build epäonnistuu | `Logs`-välilehden ensimmäinen virherivi ja `Dockerfile`-polku |
| `storage` on `sqlite` | `LEARNING_PLATFORM_STORAGE` puuttuu tai on väärä |
| Tietokantavirhe | Yhteysosoite, salasana ja `?sslmode=require` |
| Health aikakatkaisee | Free-tason kylmäkäynnistys; odota 60 sekuntia ja yritä uudelleen |
| 502 tai 503 | Palvelu ei ole vielä käynnistynyt; seuraa `Logs`-näkymää |

Renderin ilmainen palvelu sammuu noin 15 minuutin käyttämättömyyden jälkeen. Ensimmäinen pyyntö herättää sen, ja kylmäkäynnistys voi kestää noin minuutin.

### 2.3 Vercel-frontend

1. Avaa `https://vercel.com` ja valitse `Sign Up`.
2. Kirjaudu GitHub-tilillä.
3. Valitse `Add New` ja sitten `Project`.
4. Etsi repositorio `MipoRepo/learning-platform-app` ja valitse `Import`.
5. Anna projektin nimeksi `learning-platform-demo`.
6. Valitse `Framework Preset` -kohdaksi `Next.js`.
7. Avaa `Root Directory` ja valitse `frontend`.
8. Jätä `Build Command`, `Output Directory` ja `Install Command` oletusarvoihin.
9. Avaa `Environment Variables`.
10. Lisää muuttuja `NEXT_PUBLIC_API_BASE_URL` ja arvoksi Renderin backendin osoite ilman lopun vinoviivaa.
11. Valitse ympäristöiksi vähintään `Production`. Voit valita myös `Preview`.
12. Valitse `Deploy` ja odota, että build valmistuu.
13. Kopioi tuotannon osoite muodossa `https://learning-platform-demo.vercel.app`.
14. Avaa osoite selaimessa. Etusivun pitäisi näyttää kurssikirjasto.

Next.js upottaa `NEXT_PUBLIC_`-alkuiset muuttujat koodiin build-vaiheessa. Jos muutat backendin osoitetta myöhemmin, käy `Deployments`-näkymässä ja valitse `Redeploy`, jotta uusi arvo tulee mukaan.

Jos sivu näyttää tyhjää tai verkkopyyntö epäonnistuu:

| Oire | Tarkistus |
| :--- | :--- |
| 404 etusivulla | `Root Directory` ei ole `frontend` |
| `Failed to fetch` | `NEXT_PUBLIC_API_BASE_URL` puuttuu tai on väärä |
| CORS-virhe konsolissa | Renderin `LEARNING_PLATFORM_CORS_ORIGINS` ei vastaa Vercelin osoitetta |
| Vanha backend-osoite | Tee uusi deploy, pelkkä ympäristömuuttujan muutos ei riitä |

### 2.4 CORS-asetus ja lopputarkistus

1. Palaa Renderiin ja avaa palvelu `learning-platform-backend`.
2. Valitse `Environment`.
3. Muuta `LEARNING_PLATFORM_CORS_ORIGINS` arvoksi Vercelin tuotanto-osoite, esimerkiksi `https://learning-platform-demo.vercel.app`.
4. Älä lisää loppuun vinoviivaa. Useita osoitteita voi erottaa pilkulla.
5. Tallenna muutos.
6. Valitse `Manual Deploy` ja `Deploy latest commit`, jotta uusi ympäristömuuttuja tulee voimaan.
7. Odota, että health-vastaus on jälleen `ok`.
8. Avaa Vercelin sivu uudelleen ja avaa selaimen kehittäjätyökalut.
9. Valitse `Network`-välilehti ja lataa sivu uudelleen.
10. Varmista, että `/api/courses`-pyyntö palauttaa tilan `200` eikä konsolissa ole CORS-virhettä.
11. Merkitse yksi oppitunti suoritetuksi.
12. Päivitä sivu ja varmista, että merkintä säilyy.
13. Aja savutesti backendin osoitetta vasten.

Savutesti PowerShellissä:

```powershell
.\venv\Scripts\python.exe scripts\smoke_test.py --base-url https://learning-platform-backend.onrender.com --wait 60
```

Odotettu tulostus:

```text
OK: GET /api/health - status=ok, storage=postgres
OK: GET /api/courses - HTTP 200, kursseja 1
OK: GET /api/progress/{course_id} - HTTP 200, kurssi fast-english-b1-c2
Savutesti onnistui
```

### 2.5 Vaihtoehdon A hyväksymislista

1. Supabase-projekti on käynnissä ja yhteysosoite on tallennettu.
2. Renderin backend vastaa `/api/health`-reitillä ja `storage` on `postgres`.
3. Vercelin frontend näyttää kurssikirjaston.
4. CORS sallii Vercelin osoitteen.
5. Oppitunnin suoritusmerkintä säilyy sivun päivityksen jälkeen.
6. Savutesti on vihreä.
7. Julkaisu on kirjattu versiolokiin.

---

## 3. Vaihtoehto B: AWS

AWS sopii opiskeluun, mutta ei ole pysyvästi ilmainen. 100 dollarin krediitit ovat määräaikaisia. Ota budjettihälytykset käyttöön ennen ensimmäistä resurssia.

### 3.1 Tilin turvallisuus

1. Luo AWS-tili ja kirjaudu konsoliin.
2. Ota root-käyttäjälle monivaiheinen tunnistautuminen (`MFA`) käyttöön.
3. Luo IAM-käyttäjä, jolla on vähintään `AdministratorAccess` tätä demoa varten.
4. Älä käytä root-käyttäjää päivittäiseen työhön.
5. Ota käyttöön budjetti kohdan 3.2 mukaisesti.

### 3.2 Budjetti ja hälytykset

1. Avaa `Billing and Cost Management`.
2. Valitse `Budgets` ja `Create budget`.
3. Valitse `Use a template` ja `Zero-Spend Budget` tai `Monthly cost budget`.
4. Anna budjetin nimeksi `learning-platform-demo`.
5. Aseta kuukausibudjetiksi `1` dollari ensimmäistä hälytystä varten.
6. Lisää sähköpostiosoite, johon hälytys lähetetään.
7. Luo toinen budjetti 5 dollarille ja kolmas 10 dollarille, jos haluat porrastetut hälytykset.
8. Merkitse kaikki resurssit tunnisteilla `project=learning-platform` ja `environment=demo`.

### 3.3 Tietokanta

Suositus: käytä myös AWS-vaihtoehdossa Supabasen ilmaista PostgreSQL:ää. Silloin vältät RDS-instanssin, VPC-konfiguraation ja jatkuvan laskutuksen. Tämä on sallittua, koska tietokanta on ulkoinen palvelu eikä sido julkaisua yhteen pilveen.

Jos haluat käyttää RDS:ää:

1. Avaa `RDS` ja valitse `Create database`.
2. Valitse `Standard create` ja tietokantamoottoriksi `PostgreSQL`.
3. Valitse versioksi PostgreSQL 16.
4. Valitse `Templates`-kohdasta `Free tier`, jos tilisi on oikeutettu siihen.
5. Anna instanssin nimeksi `learning-platform-db`.
6. Anna pääkäyttäjän nimeksi `lpadmin`.
7. Valitse `Auto generate a password` ja tallenna salasana heti.
8. Valitse instanssikooksi `db.t4g.micro` tai `db.t3.micro`.
9. Aseta tallennustilaksi 20 GiB ja poista automaattinen skaalaus käytöstä.
10. Valitse oletus-VPC ja salli julkinen pääsy vain, jos ymmärrät tietoturvariskin. Muussa tapauksessa käytä App Runnerin VPC-yhdistintä.
11. Rajaa turvaryhmän portti 5432 mahdollisimman tarkasti.
12. Kopioi yhteysosoite ja lisää loppuun `?sslmode=require`.

RDS:n free tier on määräaikainen. Tarkista ajantasaiset ehdot ennen käyttöönottoa.

### 3.4 Backend AWS App Runnerissa

Helpoin tapa on rakentaa Docker-kuva Amazon ECR:ään ja käynnistää se App Runnerissa. Tarvitset AWS CLI:n ja Dockerin.

1. Luo ECR-repositorio:

```powershell
aws ecr create-repository --repository-name learning-platform-backend --region eu-north-1
```

2. Kirjaudu Dockeriin ECR-osoitteella. Korvaa `<ACCOUNT_ID>` omalla tilinumerollasi:

```powershell
aws ecr get-login-password --region eu-north-1 | docker login --username AWS --password-stdin <ACCOUNT_ID>.dkr.ecr.eu-north-1.amazonaws.com
```

3. Rakenna ja työnnä kuva:

```powershell
docker build -t learning-platform-backend .
docker tag learning-platform-backend:latest <ACCOUNT_ID>.dkr.ecr.eu-north-1.amazonaws.com/learning-platform-backend:latest
docker push <ACCOUNT_ID>.dkr.ecr.eu-north-1.amazonaws.com/learning-platform-backend:latest
```

4. Avaa `App Runner` ja valitse `Create service`.
5. Valitse lähteeksi `Container registry` ja `Amazon ECR`.
6. Valitse juuri työnnetty kuva ja tagi `latest`.
7. Valitse `Deployment settings` -kohdasta `Manual`.
8. Aseta palvelun portiksi `8000`.
9. Aseta health check -poluksi `/api/health`.
10. Lisää ympäristömuuttujat `LEARNING_PLATFORM_STORAGE=postgres`, `LEARNING_PLATFORM_DATABASE_URL` ja `LEARNING_PLATFORM_CORS_ORIGINS`.
11. Valitse pienin sallittu instanssikoko.
12. Luo palvelu ja kopioi julkinen URL.
13. Aja savutesti samalla tavalla kuin vaihtoehdossa A.

### 3.5 Frontend AWS Amplifyssa

1. Avaa `AWS Amplify`.
2. Valitse `New app` ja `Host web app`.
3. Yhdistä GitHub ja valitse repositorio `MipoRepo/learning-platform-app`.
4. Valitse haaraksi `main`.
5. Aseta monorepon juurihakemistoksi `frontend`.
6. Valitse kehykseksi `Next.js`.
7. Anna ympäristömuuttujaksi `NEXT_PUBLIC_API_BASE_URL` App Runnerin osoite.
8. Tallenna ja käynnistä deploy.
9. Kopioi Amplifyn julkinen URL.
10. Päivitä App Runnerin CORS-asetus Amplifyn osoitteeseen.
11. Aja savutesti ja tarkista selaimessa yksi suoritusmerkintä.

### 3.6 Purku ja kustannusten tarkistus

1. Pysäytä App Runner -palvelu, kun demoa ei käytetä.
2. Poista RDS-instanssi tai pysäytä se.
3. Poista ECR-kuvat, joita et enää tarvitse.
4. Tarkista `Billing`-näkymä seuraavana päivänä.
5. Kirjaa purkamispäivä ja säilytä tiedot dokumentaatiossa.

---

## 4. Vaihtoehto C: Azure

Azure sopii, jos haluat harjoitella portaalin kautta tehtävää pilvikonfiguraatiota. 100 dollarin krediitit ovat määräaikaisia.

### 4.1 Budjetti

1. Avaa `Cost Management + Billing`.
2. Valitse `Budgets` ja `Add`.
3. Anna budjetin nimeksi `learning-platform-demo`.
4. Aseta kuukausirajaksi `1` euro tai dollari.
5. Lisää hälytys sähköpostiin.
6. Merkitse resurssit tunnisteilla `project=learning-platform` ja `environment=demo`.

### 4.2 Resurssiryhmä

1. Avaa `Resource groups` ja valitse `Create`.
2. Anna nimeksi `rg-learning-platform-demo`.
3. Valitse alueeksi `West Europe` tai lähin Euroopan alue.
4. Valitse `Review + create` ja sitten `Create`.

### 4.3 PostgreSQL Flexible Server

1. Avaa `Azure Database for PostgreSQL flexible servers` ja valitse `Create`.
2. Valitse resurssiryhmä `rg-learning-platform-demo`.
3. Anna palvelimen nimeksi `learning-platform-db`.
4. Valitse alueeksi sama kuin resurssiryhmässä.
5. Valitse versioksi PostgreSQL 16.
6. Valitse työkuormaksi `Development`.
7. Valitse suorituskykyluokaksi `Burstable B1ms`.
8. Aseta tallennustilaksi 32 GiB.
9. Anna pääkäyttäjän nimi ja vahva salasana. Tallenna salasana.
10. Valitse `Networking`-välilehdeltä `Public access`.
11. Salli pääsy Azure-palveluista ja lisää oma IP-osoitteesi.
12. Luo palvelin ja kopioi yhteysosoite.
13. Lisää osoitteen loppuun `?sslmode=require`.

### 4.4 Backend Azure Container Appsissa

Helpoin tapa ilman paikallista Dockeria on rakentaa kuva Azure Container Registryn (ACR) avulla.

1. Luo Container Registry:

```powershell
az acr create --resource-group rg-learning-platform-demo --name learningplatformacr --sku Basic --location westeurope
```

2. Rakenna kuva pilvessä ACR Tasks -toiminnolla:

```powershell
az acr build --registry learningplatformacr --image learning-platform-backend:latest .
```

3. Avaa `Container Apps` ja valitse `Create`.
4. Valitse `Consumption`-suunnitelma.
5. Anna nimeksi `learning-platform-backend`.
6. Valitse resurssiryhmä ja alue.
7. Valitse kuvaksi ACR:n `learning-platform-backend:latest`.
8. Ota ingress käyttöön ja aseta kohdeportiksi `8000`.
9. Lisää ympäristömuuttujat `LEARNING_PLATFORM_STORAGE=postgres`, `LEARNING_PLATFORM_DATABASE_URL` ja `LEARNING_PLATFORM_CORS_ORIGINS`.
10. Aseta health probe -poluksi `/api/health`.
11. Luo sovellus ja kopioi julkinen URL.
12. Aja savutesti.

### 4.5 Frontend Azuressa

Azure Static Web Apps tukee Next.js:ää rajoitetusti. Jos sovellus tarvitsee palvelinpuolen renderöintiä, käytä Azure App Serviceä (Linux, Node 22) Static Web Appsin sijaan.

Static Web Apps -polku:

1. Avaa `Static Web Apps` ja valitse `Create`.
2. Valitse suunnitelmaksi `Free`.
3. Yhdistä GitHub-repositorio ja valitse `main`.
4. Aseta sovelluksen sijainniksi `frontend`.
5. Valitse kehykseksi `Next.js`.
6. Anna `NEXT_PUBLIC_API_BASE_URL`-ympäristömuuttuja.
7. Luo sovellus ja odota GitHub Actions -deployta.
8. Kopioi julkinen URL ja päivitä backendin CORS.

Jos Next.js:n dynaaminen renderöinti ei toimi Static Web Appsissa, vaihda App Serviceen:

1. Luo `Web App`, valitse `Code` ja `Node 22 LTS`.
2. Valitse `Linux` ja mahdollisuuksien mukaan ilmainen `F1`-taso.
3. Aseta startup-komennoksi `npm start`.
4. Aseta `NEXT_PUBLIC_API_BASE_URL` build-aikaiseksi asetukseksi.
5. Julkaise GitHub Actionsilla tai Azure CLI:llä.

### 4.6 Purku ja kustannusten tarkistus

1. Poista Container App, kun demoa ei käytetä.
2. Pysäytä tai poista PostgreSQL Flexible Server.
3. Poista ACR, jos et tarvitse kuvia.
4. Tarkista `Cost Management` -näkymä seuraavana päivänä.
5. Kirjaa purkamispäivä.

---

## 5. Julkaisun kirjaaminen

Täytä tämä taulukko jokaisesta julkaisusta. Älä kirjoita salaisuuksia taulukkoon.

| Kenttä | Arvo |
| :--- | :--- |
| Päivämäärä | – |
| Versio ja git-tag | `v1.0.0-rc.1` |
| Commit | `b292f49` |
| Vaihtoehto | A / B / C |
| Backendin URL | – |
| Frontendin URL | – |
| Tietokannan alue | – |
| Savutestin tulos | – |
| Rollback tarpeen | Kyllä / Ei |

Kun julkaisu on onnistunut, luo lopullinen versiotagi:

```powershell
git tag -a v1.0.0 -m "First cloud release"
git push origin v1.0.0
```

---

## 6. Turvallisuus

1. Älä commitoi `.env`-tiedostoa.
2. Älä liitä tietokannan yhteysosoitetta chattiin tai sähköpostiin.
3. Käytä vähintään 24 merkin satunnaista tietokantasalasanaa.
4. Pidä PostgreSQL-yhteydessä `sslmode=require`.
5. Rajaa CORS vain julkaistuun frontend-osoitteeseen.
6. Älä laita demoon henkilötietoja.
7. Jos salaisuus vuotaa, vaihda salasana ja käynnistä palvelu uudelleen.
8. Poista tai pysäytä laskutettavat resurssit demon jälkeen.

---

## 7. Mitä agentti voi tehdä puolestasi

Agentti voi tehdä seuraavat asiat, kun kerrot julkiset URL-osoitteet ja tulokset ilman salaisuuksia:

1. Tarkistaa `render.yaml`- ja `.env.example`-tiedostojen yhdenmukaisuuden.
2. Ajaa savutestin julkista backendia vasten.
3. Tulkita health- ja virhevastauksia.
4. Päivittää julkaisulokin ja versiotagin dokumentaatioon.
5. Korjata CORS- tai konfiguraatiovirheitä koodista.

Agentti ei voi luoda tilejä, hyväksyä käyttöehtoja, syöttää maksutietoja eikä lukea salasanoja.

---

## 8. Pika-aloitus: vaihtoehto A

1. Luo Supabase-projekti ja kopioi Session pooler -yhteysosoite.
2. Lisää osoitteeseen `?sslmode=require`.
3. Luo Renderissä Blueprint repositoriosta.
4. Syötä `LEARNING_PLATFORM_DATABASE_URL` ja väliaikainen CORS-arvo.
5. Odota, että `/api/health` palauttaa `storage=postgres`.
6. Luo Vercel-projekti, valitse juurihakemistoksi `frontend`.
7. Aseta `NEXT_PUBLIC_API_BASE_URL` Renderin osoitteeseen.
8. Päivitä Renderin CORS Vercelin osoitteeseen ja deployaa uudelleen.
9. Aja savutesti.
10. Kirjaa julkaisu ja luo `v1.0.0`-tagi.
