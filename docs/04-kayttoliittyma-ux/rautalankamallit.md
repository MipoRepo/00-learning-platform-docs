# Rautalankamallit (*Wireframes*)

Alla olevat rautalankamallit kuvaavat sovelluksen kolmen päänäkymän rakenteen ja komponenttien sijoittelun ennen varsinaisen React/Tailwind-koodauksen aloittamista.

---

## Näkymä 1: Kurssikirjasto (*Päänäkymä / Dashboard*)

Näytetään sovelluksen juuriosoitteessa (`/`). Käyttäjä näkee kaikki alustalle tuodut kurssit kortteina.

```text
+---------------------------------------------------------------------------------+

|  00-learning-platform                                      [FI | EN]  [☀️/🌙]  |
+---------------------------------------------------------------------------------+

|                                                                                 |
|  Valitse kurssi (*Select a Course*)                                             |
|                                                                                 |
|  +-----------------------------------+   +-----------------------------------+  |
|  | [Kansikuva / Ikoni]               |   | [Kansikuva / Ikoni]               |  |
|  | Fast English from B1 to C2        |   | Tuleva kurssi (esim. DevOps)      |  |
|  | ICT, DevOps & B2B SaaS -englanti  |   | Esimerkki uuden kurssin kortista  |  |
|  |                                   |   |                                   |  |
|  | Kielet: [FI] [EN]                 |   | Kielet: [EN]                      |  |
|  | Edistyminen: [███░░░░░░░] 25 %    |   | Edistyminen: [░░░░░░░░░░] 0 %     |  |
|  |                                   |   |                                   |  |
|  | [ Avaa kurssi -> ]                |   | [ Avaa kurssi -> ]                |  |
|  +-----------------------------------+   +-----------------------------------+  |
|                                                                                 |
+---------------------------------------------------------------------------------+
```

---

## Näkymä 2: Kurssin etusivu (*Course Overview*)

Avautuu, kun käyttäjä klikkaa kurssikorttia (`/courses/[courseId]`). Näyttää kokonaiskuvan kurssin sisällöstä, suoritetuista osioista ja jäljellä olevista moduuleista.

```text
+---------------------------------------------------------------------------------+

|  [<- Kurssikirjasto]  Fast English from B1 to C2           [FI | EN]  [☀️/🌙]  |
+---------------------------------------------------------------------------------+

|                                                                                 |
|  Kurssin yhteenveto                                                             |
|  Tavoitteellinen opiskelupolku B1-tasolta C1–C2-ammattilaiseksi.                |
|                                                                                 |
|  Kokonaisedistyminen: [████░░░░░░░░░░░░░░░░]  12 / 48 oppituntia (25 %)        |
|  [ ▶ Jatka siitä mihin jäit: 1.2 Aikamuodot ]                                   |
|                                                                                 |
|  -----------------------------------------------------------------------------  |
|  Opinto-osamoduulit (*Modules*)                                                 |
|                                                                                 |
|  +---------------------------------------------------------------------------+  |
|  | ✅ Vaihe 1: Kivijalka ja perusteet                   [ 8 / 8 valmis ]     |  |
|  |    Kieliopin ydin, liimasanat ja tekstin rakenne.     [ Avaa moduuli -> ] |  |
|  +---------------------------------------------------------------------------+  |
|  | 🔵 Vaihe 2: Siirtymä puhumiseen                      [ 1 / 3 valmis ]     |  |
|  |    Ääntämisen mekaniikka, varjostus ja AI-puhelut.    [ Avaa moduuli -> ] |  |
|  +---------------------------------------------------------------------------+  |
|  | ⚪ Vaihe 3: Ammatillinen ICT, DevOps & B2B SaaS      [ 0 / 3 valmis ]     |  |
|  |    Arkkitehtuurikuvaukset, myynti ja C1-neuvottelut.  [ Avaa moduuli -> ] |  |
|  +---------------------------------------------------------------------------+  |
|                                                                                 |
+---------------------------------------------------------------------------------+
```

---

## Näkymä 3: Opintojakson lukutila (*Study View*)

Avautuu, kun käyttäjä valitsee opinto-osamoduulin (`/courses/[courseId]/[moduleId]/[lessonId]`).
* **Ylävalikko:** Moduulin pääaiheet välilehtinä.
* **Vasen sivupalkki:** Valitun pääaiheen alasivut (yksittäiset oppitunnit) ja kestoarviot.
* **Keskialue:** Lohkopohjainen oppituntisisältö ja toimintopainikkeet.

```text
+---------------------------------------------------------------------------------+

|  [<- Kurssin etusivu]  Fast English from B1 to C2          [FI | EN]  [☀️/🌙]  |
+---------------------------------------------------------------------------------+

|  Pääaiheet:  [ Vaihe 1: Perusteet ]  |  [ Vaihe 2: Puhe ]  |  [ Tilanteet ]     |
+------------------------+--------------------------------------------------------+

|  VASEN SIVUPALKKI      |  OPPITUNNIN SISÄLTÖ (Keskialue)                        |
|                        |                                                        |
|  Moduulin edistyminen: |  # 1.2 Aikamuodot (*Verb Tenses*)                      |
|  [████░░░░░░] 40 %     |  Arvioitu kesto: 45 min                                |
|                        |                                                        |
|  Alasivut:             |  ## 1. Yleispreesens vs. Kestomuoto                    |
|  ✅ 1.1 Sanajärjestys  |  Englannissa tehdään selkeä ero pysyvän tilan ja       |
|  🔵 1.2 Aikamuodot     |  juuri nyt tapahtuvan toiminnan välillä...             |
|  ⚪ 1.3 Artikkelit     |                                                        |
|  ⚪ 1.4 Ehtolauseet    |  +--------------------------------------------------+  |
|                        |  | [ Kuva / Kaavio: Aikamuotojen aikajana ]         |  |
|                        |  +--------------------------------------------------+  |
|                        |                                                        |
|                        |  | Suomi                  | Englanti                |  |
|                        |  | :--------------------- | :---------------------- |  |
|                        |  | Kirjoitan koodia nyt.  | I am writing code now.  |  |
|                        |                                                        |
|                        |  ----------------------------------------------------  |
|                        |  [ ✓ Merkitse suoritetuksi ]   [ <- Edell. | Seur. -> ]|
+------------------------+--------------------------------------------------------+
```
