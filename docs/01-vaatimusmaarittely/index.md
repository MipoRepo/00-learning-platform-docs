# 1. Vaatimusmäärittely (*Requirements Engineering*)

Tämä osio määrittelee universaalin oppimisalustan (`00-learning-platform-app`) vaatimukset. Ohjelmistotuotannossa vaatimusmäärittely vastaa kysymykseen **MITÄ** järjestelmän tulee tehdä ja millaisia laatuvaatimuksia sen on täytettävä ennen varsinaista koodausta.

---

## 1. Järjestelmän visio ja evoluutiopolku

Projekti toteutetaan vaiheittaisena oppimis- ja tuotekehitysmatkana, jossa arkkitehtuuri kasvaa hallitusti paikallisesta työkalusta kohti täysimittaista pilvipalvelua:

| Vaihe / Versio | Nimi | Keskeinen sisältö ja tavoite |
| :--- | :--- | :--- |
| **Versio 1.0** | **MVP (*Minimum Viable Product*)** | Paikallisesti toimiva selainpohjainen oppimisalusta. Monitasoinen kurssivalikko, Markdown/taulukkonäkymä, suoritusten kuittaus, edistymismittarit sekä vakioitu sisältöskeema (tekoälyagenttien kuten Claude Coden tuottamaa sisältöä varten). |
| **Versio 2.0** | **Interaktiivinen oppiminen** | Aukkotäydennys- ja monivalintavisailut, opiskeluajastin (Pomodoro / 90 min rytmi), sovelluksen sisäiset muistiinpanot, valinnainen (opt-in) tekoälyintegraatio sekä kuvien, videoiden ja dokumenttien tuki (FR-25), media- ja linkkikirjasto (FR-30) ja kieliversioiden hallinta (FR-31). |
| **Versio 3.0** | **Pilvi-SaaS & Mobiili** | Monen käyttäjän tunnistautuminen (*Authentication*), pilvitietokanta, SaaS-julkaisu, mobiiliystävällinen käyttöliittymä / mobiilisovellus sekä kurssien integrointi asiakkaan omiin järjestelmiin ja brändäys. Lisäksi kurssien luonnin ja hallinnan kokonaisuus: sisällönhallintakäyttöliittymä lähde- ja lisenssihallintoineen (FR-28–FR-29), videoiden ja kokouslitterointien tuonti sekä litteroinnin muokkaus (FR-26, FR-27, FR-32) – kuvattu koottuna [toiminnallisten vaatimusten luvussa 3](toiminnalliset-vaatimukset.md#3-kurssien-luonnin-ja-hallinnan-kokonaisuus). |

---

## 2. Vaatimusmäärittelyn rakenne

* **[Toiminnalliset vaatimukset](toiminnalliset-vaatimukset.md):** Yksilöidyt järjestelmän toiminnot ja ominaisuudet (`FR`-tunnisteet).
* **[Ei-toiminnalliset vaatimukset](ei-toiminnalliset-vaatimukset.md):** Tekniset reunaehdot, suorituskyky, tiedon pysyvyys ja laajennettavuus (`NFR`-tunnisteet).
* **[Käyttäjätarinat (User Stories)](kayttajatarinat.md):** Käyttäjälähtöiset tarinat ja niiden hyväksymiskriteerit (*Acceptance Criteria*).
