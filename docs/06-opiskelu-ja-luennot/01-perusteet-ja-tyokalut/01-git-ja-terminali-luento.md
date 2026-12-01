# Luento 1.1: Git, GitHub & Terminaali

* **Moduuli:** 1. Perusteet ja työkalut
* **Liittyy sovelluksen osaan:** Molempien repositorioiden (`00-learning-platform-docs` ja `00-learning-platform-app`) versionhallinta, varmuuskopiointi GitHubiin ja kehitysympäristön hallinta.

---

## 1. Ydinkäsitteet: Git vs. GitHub

Moni aloittelija sekoittaa Gitin ja GitHubin toisiinsa, mutta ne ovat kaksi eri asiaa:

| Käsite | Missä toimii? | Tehtävä |
| :--- | :--- | :--- |
| **Git** | Omalla tietokoneellasi (paikallisesti) | Seuraa tiedostojen muutoksia rivi riviltä ja tallentaa versionhistorian (*commits*). Toimii ilman nettiyhteyttä. |
| **GitHub** | Pilvessä (`github.com`) | Etäpalvelin (*Remote*), jonne Git-historia synkronoidaan. Mahdollistaa varmuuskopioinnin, tiimityön, GitHub Pages -julkaisut ja CI/CD-automaation. |

---

## 2. Gitin kolme aluetta (*Working Directory → Staging → Repository*)

Kun muokkaat tiedostoa ja tallennat sen Gitiin, tieto kulkee kolmen vaiheen kautta:

```text
[1. Working Directory]  ──( git add )──►  [2. Staging Area]  ──( git commit )──►  [3. Local Repo]  ──( git push )──►  [4. GitHub]
  Muokatut tiedostot                        Valitut muutokset                      Pysyvä tilannekuva                   Pilvivarmuuskopio
```

1. **Working Directory (Työhakemisto):** Kansio koneellasi, jossa muokkaat koodia VS Codessa.
2. **Staging Area (Valmistelualue):** Välivaihe, johon poimit ne tiedostot (`git add`), jotka haluat niputtaa seuraavaan loogiseen kokonaisuuteen.
3. **Local Repository (`.git`-kansio):** Paikallinen tietokanta, johon `git commit` tallentaa pysyvän tilannekuvan aikaleiman ja viestin kera.

---

## 3. Tärkeimmät terminaali- ja Git-komennot

### Liikkuminen terminaalissa
```bash
pwd               # Näyttää nykyisen kansion täyden polun (Print Working Directory)
ls -la            # Listaa kaikki tiedostot, myös piilotetut (esim. .git, .gitignore)
cd kansio         # Siirtyy alikansioon
cd ..             # Palaa yhden tason ylöspäin
```

### Uuden projektin kytkeminen Gitiin ja GitHubiin
```bash
git init                              # 1. Alustaa Gitin nykyiseen kansioon
git branch -M main                    # 2. Nimeää päähaaran standardin mukaisesti 'main'-nimiseksi
git add .                             # 3. Lisää kaikki tiedostot valmistelualueelle
git commit -m "Initial commit"        # 4. Luo ensimmäisen tallennuspisteen
git remote add origin <GITHUB-URL>    # 5. Kytkee paikallisen kansion GitHub-repositorioon
git push -u origin main               # 6. Lähettää koodin GitHubiin
```

### Päivittäinen työnkulku
```bash
git status                            # Tarkista aina ensin mitä on muuttunut
git add .                             # Valmistele muutokset
git commit -m "Lisätty kurssinäkymä"  # Tallenna selkeällä viestillä
git push                              # Päivitä muutokset GitHubiin
```

---

## 4. `.gitignore` – Mitä EI koskaan viedä Gitiin?

`.gitignore`-tiedosto kertoo Gitille, mitkä kansiot ja tiedostot jätetään huomiotta:
* **Salaisuudet ja API-avaimet:** `.env`, `.claude/settings.local.json`, SSH-avaimet.
* **Virtuaaliympäristöt ja riippuvuudet:** `venv/`, `.venv/`, `node_modules/` (nämä ovat satoja megatavuja ja asennetaan aina `requirements.txt`- tai `package.json`-tiedostosta).
* **Käännetyt tulosteet ja välimuistit:** `site/`, `.next/`, `__pycache__/`.

---

## 5. Kertauskysymykset (*Self-Check*)

1. Mikä ero on komennoilla `git commit` ja `git push`?
2. Miksi `venv/`- ja `node_modules/`-kansioita ei koskaan tallenneta GitHubiin, ja miten toinen kehittäjä (tai sinä toisella koneella) saa ne asennettua?
3. Mitä `git status` -komento kertoo sinulle?
