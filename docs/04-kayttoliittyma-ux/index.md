# 4. Käyttöliittymä ja käyttäjäkokemus (*UI/UX Design*)

Tämä osio määrittelee universaalin oppimisalustan (`00-learning-platform-app`) visuaalisen rakenteen, navigaatiologiikan, käyttäjäpolut (*User Flows*) sekä monikielisyyden ja teeman vaihdon toimintaperiaatteet.

---

## 1. Kolmiportainen näkymäarkkitehtuuri (*3-Tier View Hierarchy*)

Sovelluksen käyttöliittymä rakentuu kolmesta loogisesta tasosta, jotka etenevät yleisestä yksityiskohtaiseen:

1. **Näkymä 1 – Kurssikirjasto (*Course Library / Dashboard*):** Sovelluksen päänäkymä, jossa käyttäjä näkee kaikki alustalle ladatut kurssit kortteina sekä kunkin kurssin kokonaisedistymisprosentin.
2. **Näkymä 2 – Kurssin etusivu (*Course Overview*):** Valitun kurssin yleisnäkymä. Esittää kurssin kuvauksen, kaikki opinto-osamoduulit sekä visuaalisen yhteenvedon suoritetuista ja suorittamattomista osioista (+ pikapainike *"Jatka opiskelua"*).
3. **Näkymä 3 – Opintojakson lukutila (*Lesson Study View*):** Varsinainen opiskelunäkymä, jossa **ylävalikko** sisältää moduulin pääaiheet välilehtinä, **vasen sivupalkki** näyttää valitun pääaiheen alasivut (yksittäiset oppitunnit) ja **keskialue** esittää varsinaisen oppitunnin sisällön.

---

## 2. Käyttäjäpolku (*Core User Flow – MVP*)

```text
[1. Sovelluksen avaus] 
       │
       ▼
[2. Kurssikirjasto] ──(Klikkaa kurssikorttia)──► [3. Kurssin etusivu]
                                                        │
                                   ┌────────────────────┴────────────────────┐
                                   ▼                                         ▼
                      [Klikkaa "Jatka opiskelua"]               [Valitsee opinto-osamoduulin]
                                   │                                         │
                                   └────────────────────┬────────────────────┘
                                                        ▼
                                            [4. Opintojakson lukutila]
                                              - Valitsee kielen (FI / EN)
                                              - Lukee lohkopohjaisen sisällön
                                              - Kuittaa oppitunnin suoritetuksi
                                              - Etenee seuraavaan oppituntiin
```

---

## 3. Visuaaliset periaatteet ja ergonomia

* **Väriteema (*Light / Dark Mode*):** Oletuksena on selkeä ja korkeakontrastinen **vaalea tila (*Light Mode*)**. Yläpalkissa on heti MVP-versiosta alkaen kytkin (`☀️ / 🌙`), jolla käyttäjä voi vaihtaa **tummaan tilaan (*Dark Mode*)** pitkien opiskelusessioiden ajaksi. Valinta tallentuu selaimen muistiin.
* **Kielivalinta (*Internationalization / i18n*):**
  * **Käyttöliittymän kieli (`FI | EN`):** Yläpalkin kielivalitsin kääntää sovelluksen painikkeet ja valikot suomeksi tai englanniksi.
  * **Kurssin opetuskieli:** Kurssikohtainen kielivalitsin vaihtaa oppituntien selityskielen (esim. *Suomi* B1-vaiheessa tai *Englanti* B2–C1-immersiossa), mikäli kurssipaketista on tarjolla useampi kieliversio.
* **Responsiivisuus:** Työpöytänäkymässä vasen sivupalkki on kiinteästi näkyvissä; pienemmillä näytöillä (tabletti/mobiili) se kutistuu avattavaksi hampurilaisvalikoksi.

---

![Käyttöliittymäsuunnitelman esittely](../assets/images/04-kayttoliittyma-ux/ui-mockup.png)

![Käyttöliittymäsuunnitelman esittely](../assets/images/04-kayttoliittyma-ux/ui-mockup2.png)

---

## 4. Kurssinhallinnan näkymät (luonnin ja muokkauksen demo)

Oppijan kolmen päänäkymän lisäksi sovellus saa kurssien luontia ja muokkausta varten hallintanäkymät, jotka esitetään ensin visuaalisina demoina app-sivuilla ja toteutetaan varsinaisesti Versio 3.0:ssa (FR-28):

* **Kurssin luonnin etusivu:** esittelyteksti aiheesta "Luo ja muokkaa kurssia", **Luo uusi kurssi** -painike sekä **Kurssiluettelosi** käyttäjän luomine kursseineen tilamerkkeineen.
* **Kurssinhallinta:** vasemmalla kurssin aihevalikko (aiheet ja niiden osiot), keskellä muokattava lohkoalue (nykyiset tuetut lohkot nyt; kuva-, video-, dokumentti-, linkki- ja litterointilohkot vaiheensa mukaisesti) ja oikealla muokkaustyökalut välilehdittäin: **Lähteet ja materiaalit**, **Luo kurssi (AI-professori)** kuvaus- ja tarkoitus-promptteineen ja **Luo kurssi** -painikkeineen sekä **Muokkaustyökalut** (muotoilu, tila, metatiedot, kieliversiot, kategoria ja validointi).

Rakennetta ja työnkulkua kuvaavat rautalankamallit ovat sivulla [Rautalankamallit](rautalankamallit.md) (Näkymä 4 ja 5). Vaatimuskuvaus on koottuna [toiminnallisten vaatimusten luvussa 3](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md#3-kurssien-luonnin-ja-hallinnan-kokonaisuus).

---

## 5. Dokumentaation osat

* **[Rautalankamallit (Wireframes)](rautalankamallit.md):** Tarkat kaaviot kaikista kolmesta päänäkymästä ja niiden komponenteista.
