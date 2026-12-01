# Projektin valmistelu- ja ympäristöohje (`00-learning-platform-docs`)

Tämä ohje kokoaa yhteen projektin kahden repositorion arkkitehtuurin, hakemistorakenteen luonnin, MkDocs Material -dokumentaatioympäristön asennuksen sekä Git-versionhallinnan alustuksen.

---

## 1. Kokonaisarkkitehtuuri (Multi-Repo-malli)

Projekti on jaettu kahteen itsenäiseen repositorioon vastuualueiden selkeyttämiseksi (*Separation of Concerns*). Etuliite `00-` pitää aktiiviset projektikansiot tiedostonhallinnan kärjessä.

* **`00-learning-platform-docs/`** – Projektinhallinta, vaatimusmäärittely, arkkitehtuurikuvaukset, UX-suunnitelmat ja testitapaukset (*Docs-as-Code*, MkDocs Material).
* **`00-learning-platform-app/`** – Varsinainen universaali oppimisalustasovellus ja sen sisältömoduulit (perustetaan suunnitteluvaiheen valmistuttua).

---

## 2. Hakemistopuun ja pohjatiedostojen luonti

Siirry terminaalissa (Git Bash / WSL / Linux / macOS) `00-learning-platform-docs/`-kansion juureen ja aja seuraava komento:

```bash
mkdir -p docs/01-vaatimusmaarittely \
         docs/02-projektisuunnitelma \
         docs/03-arkkitehtuuri \
         docs/04-kayttoliittyma-ux \
         docs/05-testaus-ja-julkaisu \
         docs/assets/images && \
touch mkdocs.yml \
      README.md \
      .gitignore \
      requirements.txt \
      docs/index.md \
      docs/01-vaatimusmaarittely/index.md \
      docs/01-vaatimusmaarittely/toiminnalliset-vaatimukset.md \
      docs/01-vaatimusmaarittely/ei-toiminnalliset-vaatimukset.md \
      docs/01-vaatimusmaarittely/kayttajatarinat.md \
      docs/02-projektisuunnitelma/index.md \
      docs/02-projektisuunnitelma/vaiheet-ja-aikataulu.md \
      docs/02-projektisuunnitelma/riskienhallinta.md \
      docs/03-arkkitehtuuri/index.md \
      docs/03-arkkitehtuuri/teknologiavalinnat.md \
      docs/03-arkkitehtuuri/tietomalli.md \
      docs/04-kayttoliittyma-ux/index.md \
      docs/04-kayttoliittyma-ux/rautalankamallit.md \
      docs/05-testaus-ja-julkaisu/index.md \
      docs/05-testaus-ja-julkaisu/testitapaukset.md
```

---

## 3. Asetus- ja riippuvuustiedostojen luonti

Luo `requirements.txt`, `.gitignore` ja sivuston valikkorakenteen määrittävä `mkdocs.yml`:

```bash
cat << 'EOF' > requirements.txt
mkdocs-material>=9.5.0
EOF

cat << 'EOF' > .gitignore
venv/
.venv/
site/
__pycache__/
.DS_Store
Thumbs.db
EOF

cat << 'EOF' > mkdocs.yml
site_name: "00-learning-platform | Projektinhallinta"
site_description: "Universaalin oppimisalustan ohjelmistotuotantodokumentaatio"

theme:
  name: material
  language: fi
  palette:
    - scheme: default
      primary: indigo
      accent: blue
      toggle:
        icon: material/brightness-7
        name: Vaihda tummaan tilaan
    - scheme: slate
      primary: indigo
      accent: blue
      toggle:
        icon: material/brightness-4
        name: Vaihda vaaleaan tilaan
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.indexes
    - navigation.footer
    - search.suggest
    - search.highlight
    - content.code.copy

markdown_extensions:
  - admonition
  - pymdownx.details
  - pymdownx.superfences
  - pymdownx.tabbed:
      alternate_style: true
  - tables

nav:
  - Etusivu: index.md
  - 1. Vaatimusmäärittely:
      - 01-vaatimusmaarittely/index.md
      - Toiminnalliset vaatimukset: 01-vaatimusmaarittely/toiminnalliset-vaatimukset.md
      - Ei-toiminnalliset vaatimukset: 01-vaatimusmaarittely/ei-toiminnalliset-vaatimukset.md
      - Käyttäjätarinat (User Stories): 01-vaatimusmaarittely/kayttajatarinat.md
  - 2. Projektisuunnitelma:
      - 02-projektisuunnitelma/index.md
      - Vaiheet ja aikataulu: 02-projektisuunnitelma/vaiheet-ja-aikataulu.md
      - Riskienhallinta: 02-projektisuunnitelma/riskienhallinta.md
  - 3. Arkkitehtuuri:
      - 03-arkkitehtuuri/index.md
      - Teknologiavalinnat: 03-arkkitehtuuri/teknologiavalinnat.md
      - Tietomalli: 03-arkkitehtuuri/tietomalli.md
  - 4. Käyttöliittymä ja UX:
      - 04-kayttoliittyma-ux/index.md
      - Rautalankamallit (Wireframes): 04-kayttoliittyma-ux/rautalankamallit.md
  - 5. Testaus ja julkaisu:
      - 05-testaus-ja-julkaisu/index.md
      - Testitapaukset: 05-testaus-ja-julkaisu/testitapaukset.md
EOF
```

---

## 4. Python-virtuaaliympäristö ja paikallinen palvelin

Eristä projektin riippuvuudet omaan virtuaaliympäristöönsä (`venv`) ja käynnistä MkDocs-kehityspalvelin:

```bash
# 1. Luo virtuaaliympäristö
python -m venv venv

# 2. Aktivoi virtuaaliympäristö
# Windows (Git Bash):
source venv/Scripts/activate
# Linux / macOS / WSL:
# source venv/bin/activate

# 3. Asenna riippuvuudet
pip install -r requirements.txt

# 4. Käynnistä paikallinen palvelin
mkdocs serve
```

Sivusto avautuu selaimessa osoitteessa **`http://localhost:8000`**. Palvelin päivittää sivun automaattisesti aina, kun tallennat muutoksia `.md`-tiedostoihin.

---

## 5. Git-versionhallinnan alustus (Suositus)

Alusta paikallinen Git-repositorio heti ympäristön pystytyksen jälkeen, jotta dokumentaation muutoshistoria tallentuu alusta alkaen:

```bash
git init
git add .
git commit -m "chore: initialize MkDocs Material project documentation structure"
```

---

## 6. Työpäivän pikakomennot (Muistilista)

Kun palaat jatkamaan projektia myöhemmin:

```bash
cd 00-learning-platform-docs
source venv/Scripts/activate   # Windows Git Bash (tai venv/bin/activate)
mkdocs serve
```
