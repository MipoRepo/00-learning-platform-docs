![Learning Platform – moderni ja sisältöriippumaton oppimisalusta](assets/images/hero-learning-platform.webp)

# Universaali oppimisalusta

Tervetuloa projektin hallinta- ja suunnitteluportaaliin. Tämä dokumentaatio ohjaa **universaalin, modulaarisen oppimisalustan** suunnittelua, arkkitehtuuria ja toteutusta alusta loppuun ohjelmistotuotannon (*Software Development Life Cycle, SDLC*) parhaiden käytäntöjen mukaisesti.

---

## 1. Projektin visio ja tavoite

Tavoitteena on rakentaa **sisältöriippumaton oppimisalustamoottori**, joka erottaa teknisen sovellusrungon ja opetusmateriaalit toisistaan (*Separation of Concerns*).

* **Universaali moottori:** Alustaan voidaan tuoda tulevaisuudessa mitä tahansa aihepiirejä (esim. ohjelmointi, DevOps, B2B-myynti) modulaarisina sisältöpaketteina ilman sovelluskoodin muuttamista.
* **Pilottisisältö (Moduuli 1):** Ensimmäisenä sisältöpakettina alustalle kytketään **Fast English from B1 to C2** -opiskelukokonaisuus (ICT-, ohjelmistokehitys-, DevOps- ja B2B SaaS -painotuksella).

---

## 2. Kahden repositorion arkkitehtuuri (*Multi-Repo*)

Projekti on jaettu kahteen itsenäiseen Git-repositorioon:

| Repositorio | Rooli ja vastuualue | Teknologia |
| :--- | :--- | :--- |
| **`00-learning-platform-docs`** | Projektinhallinta, vaatimusmäärittely, arkkitehtuuri, UX-suunnittelu ja testaus (*Docs-as-Code*). | MkDocs Material, Markdown, YAML |
| **`00-learning-platform-app`** | Varsinainen oppimisalustasovellus, käyttöliittymä, edistymisen seuranta ja sisältömoduulit. | Next.js, React, TypeScript, Tailwind CSS; FastAPI, Pydantic; JSON-tiedostot (MVP) |

---

## 3. Projektin vaihetaulukko (Roadmap)

| Vaihe | Kuvaus ja tavoite | Tila | Dokumentaatio |
| :--- | :--- | :--- | :--- |
| **Vaihe 0** | Ympäristön pystytys, etusivu ja tehtävälista (`TODO`) | 🟢 Valmis | [Tehtävälista](todo.md) |
| **Vaihe 1** | **Vaatimusmäärittely** (*Requirements Specification* & MVP) | 🟢 Valmis | [1. Vaatimusmäärittely](01-vaatimusmaarittely/index.md) |
| **Vaihe 2** | **Projektisuunnitelma** (Työskentelytapa, vaiheet, riskit) | 🟢 Valmis | [2. Projektisuunnitelma](02-projektisuunnitelma/index.md) |
| **Vaihe 3** | **Arkkitehtuuri** (Teknologiavalinnat, tietomalli, rajapinnat) | 🟢 Valmis | [3. Arkkitehtuuri](03-arkkitehtuuri/index.md) |
| **Vaihe 4** | **Käyttöliittymä ja UX** (Rautalankamallit & käyttäjäpolut) | 🟢 Valmis | [4. Käyttöliittymä ja UX](04-kayttoliittyma-ux/index.md) |
| **Vaihe 5** | **Testaus ja julkaisu** (Laadunvarmistus & testitapaukset) | 🟢 Valmis | [5. Testaus ja julkaisu](05-testaus-ja-julkaisu/index.md) |
| **Vaihe 6** | **Sovelluskehitys (`00-learning-platform-app`)** | 🟢 Valmis | Backend v0.2.0 ja 16 `pytest`-testiä; moduulit 3.1–3.4 luennoitu; frontend F0–F6 valmis (QA, Lighthouse 97–98 / 100 / 100 / 100 ja käynnistysohjeet). Julkaisu pilveen on jatkokehitystä |
| **Vaihe 7** | **Käyttö ja asennus** (Asennusohje ja käyttöopas) | 🟢 Valmis | [7. Käyttö ja asennus](07-kaytto-ja-asennus/index.md) |

---

## 4. Työskentelytapa (Iteratiivinen prosessi)

Jokainen projektin vaihe toteutetaan kolmessa askeleessa:

1. **Aivoriihi:** Käydään läpi vaiheen tavoitteet ja kerätään omat ideat ja reunaehdot.
2. **Toteutus ja kertaus:** Tuotetaan dokumentaatio selkeällä suomen kielellä ICT-alan englanninkielistä ammattisanastoa hyödyntäen.
3. **Tarkastuspiste (*Definition of Done*):** Tarkastetaan osio ja kuitataan se valmiiksi [Tehtävälistaan](todo.md) ennen seuraavaan vaiheeseen siirtymistä.
