# Teknologiavalinnat (*Tech Stack*)

Kaikki valitut teknologiat täyttävät kolme tiukkaa valintakriteeriä:
1. **Työelämärelevanssi:** Kysyttyjä ja moderneja teknologioita ICT-, SaaS- ja tekoälyalan työpaikoissa.
2. **Kustannustehokkuus (0 €):** Avoimen lähdekoodin (*Open Source*) työkaluja, joilla ei ole lisenssimaksuja.
3. **Evolutiivisuus:** Mahdollistavat sujuvan siirtymän paikallisesta prototyypistä pilveen (SaaS) ja mobiilisovellukseen.

---

## 1. Käyttöliittymä (*Frontend*)

| Teknologia | Rooli järjestelmässä | Perustelu ja työelämähyöty |
| :--- | :--- | :--- |
| **TypeScript** | Pääohjelmointikieli | Tuo JavaScriptiin staattisen tyypityksen, ehkäisee bugeja ja on ehdoton vaatimus nykyaikaisessa tuotantokehityksessä. |
| **React** | Käyttöliittymäkirjasto | Maailman suosituin komponenttipohjainen UI-kirjasto. Osaaminen siirtyy suoraan mobiilikoodaukseen (**React Native**). |
| **Next.js (App Router)** | Web-sovelluskehys | Tuotantostandardi React-sovelluksille. Tarjoaa valmiin reitityksen, suorituskykyoptimoinnin ja selkeän projektirakenteen. |
| **Tailwind CSS** | Tyylikirjasto | Nopeuttaa käyttöliittymän rakentamista hyödyntämällä suoraan CSS-ominaisuuksia vastaavia apuluokkia. Toimii myöhemmin myös mobiilissa (*NativeWind*). |

---

## 2. Taustajärjestelmä (*Backend*)

| Teknologia | Rooli järjestelmässä | Perustelu ja työelämähyöty |
| :--- | :--- | :--- |
| **Python 3.11+** | Taustakieli | ICT-, automaatio- ja tekoälyalan ykköskieli. Samat taidot palvelevat suoraan tulevia AI-agentti- ja CI/CD-projekteja. |
| **FastAPI** | REST API -kehys | Erittäin nopea, moderni Python-rajapintakirjasto, joka generoi automaattisesti interaktiivisen API-dokumentaation (`/docs`). |
| **Pydantic** | Datan validointi | Tarkastaa automaattisesti, että tekoälyagenttien tuottamat kurssi-JSON-tiedostot noudattavat täsmälleen sovittua skeemaa. |

---

## 3. Tietovarasto, testaus ja infrastruktuuri (*Data, QA & Infra*)

| Osa-alue / Vaihe | Valittu teknologia | Perustelu |
| :--- | :--- | :--- |
| **Tietovarasto (Versio 1.0 – MVP / F9)** | SQLite paikallisesti, PostgreSQL pilvessä, JSON-varatie | SQLite ei vaadi erillistä palvelinta. PostgreSQL mahdollistaa pysyvän tallennuksen pilvijulkaisussa, ja JSON toimii varatienä. |
| **Tietokantakerros (F9)** | SQLAlchemy 2.0 Core + `psycopg` 3 | Sama skeema ja samat kyselyt SQLitelle ja PostgreSQL:lle. CI ajaa PostgreSQL-integraatiotestit `postgres:16`-palvelucontainerilla. |
| **Kontitus ja julkaisupaketointi (F9.4)** | Docker + Render blueprint | Backend paketoidaan yhdeksi ajokelpoiseksi kuvaksi, joka ei sisällä salaisuuksia. Sama kuva toimii Renderissä, AWS:ssä ja Azuressa, ja CI rakentaa sen sekä ajaa savutestin. |
| **Testaus (MVP → Versio 2.0)** | `pytest` (MVP), jatkossa `Postman`, `Playwright` & `Robot Framework` | Kattava ja työelämässä kysytty testausautomaatio-osaaminen sekä rajapinnoille että selainkäyttöliittymälle. |
| **Versionhallinta & CI/CD** | **Git + GitHub** (heti Vaiheesta 1 alkaen), jatkossa **GitHub Actions & GitLab CI/CD** | Teollisuusstandardi koodin hallintaan heti alusta alkaen; Vaiheessa 2 kytketään automaattiset testaus- ja tarkastusputket (CI/CD). |
| **Pilvi-SaaS & Mobiili (Versio 3.0)** | PostgreSQL (esim. Supabase Free Tier) + Vercel / Cloudflare *(tarkennetaan myöhemmin)* | Ilmaiset pilvipalvelutasot (*Free Tier*) mahdollistavat myöhemmän julkaisun ilman kiinteitä kuukausikuluja. |

