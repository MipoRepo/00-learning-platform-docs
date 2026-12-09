---
title: Asennus Azure-palvelimelle (Ubuntu)
---

# Asennus Azure-palvelimelle (Ubuntu)

Tämä ohje näyttää, miten oppimisalusta asennetaan omalle Ubuntu-palvelimelle Microsoft Azuressa. Sovellus koostuu kahdesta osasta: **backend** eli taustapalvelin (Python/FastAPI, portti 8000) ja **frontend** eli käyttöliittymä (Next.js, portti 3000). Backendin Docker-kuva sisältää myös kurssisisällön (`content-modules/`), joten kurssi tulee mukaan automaattisesti, kun kuva rakennetaan `main`-haarasta.

Tämä ohje on tarkoitettu ensimmäiseen julkaisuun yhdelle virtuaalikoneelle. Varsinaisen tuotantojulkaisun (tietokanta, domain, TLS) vaiheet on kuvattu sivulla [Julkaisuohje ja rollback](../05-testaus-ja-julkaisu/julkaisu.md).

---

## 1. Esivaatimukset

Tarvitset:

- Azure-virtuaalikoneen, jossa ajaa **Ubuntu** (esim. 24.04)
- SSH-yhteyden koneeseen omalla käyttäjätunnuksellasi
- GitHub-tunnuksen ja pääsyn repositorioon [MipoRepo/learning-platform-app](https://github.com/MipoRepo/learning-platform-app)

---

## 2. Asenna työkalut palvelimelle

Kirjaudu palvelimelle SSH:lla ja päivitä paketit:

```bash
sudo apt update
sudo apt install -y docker.io git curl
sudo systemctl enable --now docker
docker --version
```

Frontend tarvitsee **Node.js 22:n**. Ubuntu-pakettien Node saattaa olla vanhempi versio, joten asenna se virallisesta NodeSource-lähteestä:

```bash
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt install -y nodejs
node --version
```

Tuloksen tulee olla `v22.x`.

---

## 3. Hae sovellus palvelimelle

```bash
git clone https://github.com/MipoRepo/learning-platform-app.git
cd learning-platform-app
```

Varmista, että `main`-haara sisältää kurssin (pull request on mergattu) ja että kurssisisällön kansio on olemassa:

```bash
git pull
ls content-modules/fast-english-b1-c2
```

---

!!! note "Backendin rooli Azure-asennuksessa"
    Backend on FastAPI-sovellus, joka tarjoaa kurssisisällön ja edistymisen rajapinnat portissa 8000. Docker-kuva sisältää backendin koodin, riippuvuudet ja `content-modules/`-kurssisisällön, joten erillistä sisällön siirtoa ei tarvita. Terveystarkistus on osoitteessa `GET /api/health`, ja tallennustilaksi riittää alkuun SQLite (`LEARNING_PLATFORM_STORAGE=sqlite`); varsinaiseen julkaisuun käytetään PostgreSQL-tietokantaa. Selaimen kutsut sallitaan ympäristömuuttujalla `LEARNING_PLATFORM_CORS_ORIGINS`. Virtuaalikoneen ollessa sammutettuna (dealloikoituna) backend ei kuuntele pyyntöjä — tulevaisuudessa herätyksen hoitaa profiilisivun linkistä laukaistava Azure Function (FR-24).

## 4. Käynnistä backend Docker-kontissa

Backend rakennetaan Docker-kuvana repositorion juuresta. Kuva sisältää backendin riippuvuudet, koodin ja `content-modules/`-sisällöt:

```bash
docker build -t learning-platform-backend .
```

Käynnistä kontti taustalle (`-d`) ja niin, että se käynnistyy uudelleen palvelimen uudelleenkäynnistyksessä (`--restart unless-stopped`):

```bash
docker run -d --name lp-backend --restart unless-stopped \
  -p 8000:8000 \
  -e LEARNING_PLATFORM_STORAGE=sqlite \
  -e LEARNING_PLATFORM_CORS_ORIGINS=http://<PALVELIMESI_IP>:3000 \
  learning-platform-backend
```

Korvaa `<PALVELIMESI_IP>` virtuaalikoneesi julkisella IP-osoitteella. Kontti kuuntelee porttia 8000; ympäristömuuttuja `PORT` voi yliajaa sen pilvipalvelun niin vaatiessa.

---

## 5. Rakenna ja käynnistä frontend

```bash
cd frontend
npm ci
NEXT_PUBLIC_API_BASE_URL=http://<PALVELIMESI_IP>:8000 npm run build
nohup npm run start > /tmp/frontend.log 2>&1 &
```

Huomio: `NEXT_PUBLIC_`-alkuiset ympäristömuuttujat upotetaan koodiin jo build-vaiheessa, joten osoite on asetettava **ennen** `npm run build` -komentoa. Käynnistys `nohup`-komennolla riittää ensimmäiseen testaukseen; pysyvämpään käyttöön suositellaan systemd-palvelua tai pm2:ta.

---

## 6. Avaa palomuuri (Azure NSG) ja tarkista

Luo Azuren verkkosuojausryhmässä (NSG) saapuvat liikennesäännöt (inbound security rules):

| Portti | Palvelu | Huomio |
| :--- | :--- | :--- |
| 22 | SSH | Rajaa omaan IP-alueeseesi |
| 3000 | Frontend | Avaa testaukseen |
| 8000 | Backend API | Avaa testaukseen |

Tarkista palvelimella, että backend vastaa:

```bash
curl http://localhost:8000/api/health
python3 ../scripts/smoke_test.py --base-url http://localhost:8000
```

Avaa selaimessa `http://<PALVELIMESI_IP>:3000` — kurssin **Fast English (B1–C2)** pitäisi näkyä kurssilistassa ja oppituntien aueta.

---

## 7. Huomioitavaa

- **SQLite riittää alkuun** yhdellä palvelimella. Tieto katoaa, jos kontti luodaan uusiksi ilman tallennusvolyymiä (volume). Varsinaiseen julkaisuun käytetään PostgreSQL-tietokantaa (`LEARNING_PLATFORM_STORAGE=postgres`, `LEARNING_PLATFORM_DATABASE_URL` sekä `LEARNING_PLATFORM_CORS_ORIGINS`) — katso [Julkaisuohje ja rollback](../05-testaus-ja-julkaisu/julkaisu.md).
- **Domain ja TLS (https)** lisätään myöhemmin käänteisvälityksen (esim. nginx tai Caddy) kautta. Silloin frontendin ja backendin osoitteet voidaan piilottaa yhden portin 443 taakse eikä portteja 3000/8000 tarvitse avata julkisesti.
- **Päivitys myöhemmin:** `git pull`, rakenna Docker-kuva uudelleen (`docker build`), käynnistä kontti uudelleen, rakenna frontend uudelleen ja aja savutesti (`scripts/smoke_test.py`).

---

*Versio 1.0 — 2026-12-09. Ohje liittyy Fast English (B1–C2) -kurssin vientiin kurssituotannon hubista.*
