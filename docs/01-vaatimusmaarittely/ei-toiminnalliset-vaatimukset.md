# Ei-toiminnalliset vaatimukset (*Non-Functional Requirements*)

Ei-toiminnalliset vaatimukset määrittelevät, **miten hyvin** järjestelmän tulee toimia, millaisessa ympäristössä sitä ajetaan ja millaisia arkkitehtuurisia reunaehtoja sen on noudatettava.

---

## 1. Ympäristö ja tiedon pysyvyys

| Tunniste | Kategoria | Vaatimus ja perustelu |
| :--- | :--- | :--- |
| **NFR-01** | **Paikallinen ajettavuus (MVP)** | Versio 1.0 ajetaan paikallisesti kehittäjän omalla työasemalla (localhost) ilman riippuvuutta ulkoisista pilvipalveluista tai internet-yhteydestä. |
| **NFR-02** | **Paikallinen tietovarasto** | Opiskelijan edistymistiedot (suoritetut oppitunnit ja aikaleimat) tallennetaan paikalliseen tiedostopohjaiseen tietovarastoon (JSON-tiedosto tai kevyt SQLite-tietokanta) omalle koneelle, jotta tiedot säilyvät selaimen välimuistin tyhjennyksestä huolimatta. |
| **NFR-03** | **Sisällön ja koodin eriyttäminen** | Opetusmateriaalit sijaitsevat omassa selkeässä sisältöhakemistossaan erillään sovelluslogiikasta (*Separation of Concerns*). |

---

## 2. Laajennettavuus ja evoluutiovalmius

| Tunniste | Kategoria | Vaatimus ja perustelu |
| :--- | :--- | :--- |
| **NFR-04** | **SaaS- ja pilvivalmius (Versio 3.0)** | Tietomalli ja tallennusrajapinta suunnitellaan modulaarisesti (Repository-malli), jotta paikallinen JSON/SQLite-tallennus voidaan myöhemmin vaihtaa pilvitietokantaan (esim. PostgreSQL/Supabase) kirjoittamatta käyttöliittymää uusiksi. |
| **NFR-05** | **Responsiivisuus ja mobiilivalmius** | Käyttöliittymän asettelu mukautuu työpöytänäytön lisäksi pienemmille ruuduille, ja sovelluksen rajapinnat tukevat tulevaa mobiilisovellusta. |
| **NFR-06** | **Nollakustannus peruskäytössä** | Sovelluksen ydinominaisuudet eivät saa vaatia maksullisia ulkoisia rajapintoja (esim. pakollisia LLM-kutsuja). |

---

## 3. Käytettävyys ja luettavuus

| Tunniste | Kategoria | Vaatimus ja perustelu |
| :--- | :--- | :--- |
| **NFR-07** | **Typografia ja luettavuus** | Pitkien opiskelusessioiden (45–120 min) tukemiseksi tekstin rivipituus, kontrasti, taulukoiden muotoilu ja valinnainen tumma tila (*Dark Mode*) optimoidaan silmien rasituksen vähentämiseksi. |
