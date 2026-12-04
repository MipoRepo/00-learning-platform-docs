# 3. Järjestelmäarkkitehtuuri (*Software Architecture*)

Tämä osio kuvaa universaalin oppimisalustan (`00-learning-platform-app`) teknisen kokonaisarkkitehtuurin, komponenttien välisen työnjaon sekä tavan, jolla alusta skaalautuu paikallisesta MVP-versiosta kohti pilvipalvelua (SaaS) ja mobiilisovellusta.

---

## 1. Arkkitehtuurin pääperiaatteet

1. **Kerrosarkkitehtuuri (*Layered Architecture*):** Käyttöliittymä (Frontend), sovelluslogiikka ja rajapinnat (Backend) sekä sisältö-/tietovarasto (Data Layer) on erotettu selkeästi toisistaan.
2. **Sisältöriippumattomuus (*Content-Agnostic Engine*):** Sovelluskoodi ei sisällä kovakoodattuja oppitunteja. Kaikki kurssit, moduulit ja oppitunnit luetaan dynaamisesti vakioidusta sisältöhakemistosta.
3. **Lohkopohjainen multimedia (*Block-Based Content*):** Tuotantosisältö ei perustu pelkkään raakaan Markdowniin, vaan rakenteiseen JSON-muotoon, joka mahdollistaa tekstin, koodin, taulukoiden, kuvien ja videoiden tarkan kohdentamisen kaikilla päätelaitteilla.
4. **Evolutiivinen skaalautuvuus:** Tallennus- ja tunnistautumiskerrokset suunnitellaan rajapintojen (*Repository Pattern*) taakse, jotta paikallinen JSON/SQLite-tallennus voidaan myöhemmin vaihtaa pilvitietokantaan rikkomatta sovelluslogiikkaa.

---

## 2. Kokonaisarkkitehtuurin rakennekaavio

```text
+-------------------------------------------------------------------+

|                   KÄYTTÖLIITTYMÄ (FRONTEND)                       |
|         Next.js (App Router) + React + TypeScript + Tailwind      |
|  (Tulevaisuudessa rinnalla: React Native / Expo -mobiilisovellus) |
+---------------------------------+---------------------------------+
                                  |
                                  | REST API (JSON / HTTP)
                                  v
+---------------------------------+---------------------------------+

|                   TAUSTAPALVELIN (BACKEND API)                    |
|                Python 3.11+ + FastAPI + Pydantic                  |
|   - Kurssien ja oppituntien luku & skeemavalidointi               |
|   - Edistymisen seuranta & mittarilaskenta                        |
|   - (Tulevaisuudessa: AI-agenttiputket & käyttäjähallinta)        |
+----------------+----------------------------------+---------------+

                 |                                  |
                 v                                  v
+----------------+----------------+  +--------------+---------------+

|     SISÄLTÖKERROS (CONTENT)     |  |  KÄYTTÄJÄDATA (PERSISTENCE)  |
|  Vakioidut kurssipaketit (JSON) |  |  MVP: Paikallinen progress   |
|  + mediatiedostot (kuvat/video) |  |       (JSON / SQLite)        |
|  (Tuotettu AI-agenteilla)       |  |  v3.0: Pilvi-PostgreSQL      |
+---------------------------------+  +------------------------------+
```

---

## 3. Arkkitehtuuridokumentaation osat

* **[Teknologiavalinnat (Tech Stack)](teknologiavalinnat.md):** Valitut ohjelmointikielet, kehykset ja kirjastot perusteluineen (työelämärelevanssi, kustannustehokkuus ja oppimispolku).
* **[Tietomalli (Data Model & Schema)](tietomalli.md):** Kurssien, moduulien ja lohkopohjaisten oppituntien tarkka JSON-rakenne sekä AI-agenttien alustusstandardi.
* **[Sisällön luonti (Content Authoring)](sisallon-luonti.md):** Käytännön ohje, promptipohjat, JSON-mallit ja tarkistuslista uuden oppitunnin tai kurssin tekemiseen.
