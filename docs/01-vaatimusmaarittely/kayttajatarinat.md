# Käyttäjätarinat (*User Stories*)

Ketterässä ohjelmistokehityksessä vaatimukset puetaan käyttäjätarinoiksi, jotka kuvaavat ominaisuuden tuottaman arvon loppukäyttäjälle. Jokaisella tarinalla on **hyväksymiskriteerit (*Acceptance Criteria*)**, joiden avulla toimivuus testataan.

---

## MVP-käyttäjätarinat (Versio 1.0)

### US-01: Kurssien ja moduulien selaus
> **Opiskelijana** haluan nähdä kaikki alustalle ladatut pääaiheet (kurssit) ja niiden alla olevat moduulit sekä oppitunnit selkeässä valikossa, **jotta** voin siirtyä nopeasti haluamaani oppituntiin.

* **Hyväksymiskriteerit:**
  * Pääaiheet näkyvät selkeästi eroteltuina.
  * Moduulia klikkaamalla sen oppitunnit avautuvat näkyviin.
  * Aktiivinen oppitunti on korostettu valikossa.

### US-02: Oppitunnin sisällön lukeminen
> **Opiskelijana** haluan lukea oppitunnin tekstit, esimerkit ja sanastotaulukot selkeästi muotoiltuna selaimessa, **jotta** opiskelu on sujuvaa ilman erillisten Word-tiedostojen availua.

* **Hyväksymiskriteerit:**
  * Otsikot, lihavoinnit, listat ja koodilohkot renderöityvät oikein.
  * Taulukot (esim. Suomi–Englanti-lausepohjat) ovat siistejä ja helppolukuisia.

### US-03: Suorituksen kuittaaminen ja edistymisen seuranta
> **Opiskelijana** haluan merkitä oppitunnin tehdyksi ja nähdä edistymisprosenttini sekä moduuli- että kurssitasolla, **jotta** pysyn motivoituneena ja tiedän tarkalleen missä kohtaa opintopolkua menen.

* **Hyväksymiskriteerit:**
  * Oppituntinäkymässä on painike *"Merkitse suoritetuksi"* (ja mahdollisuus perua merkintä).
  * Suoritettu oppitunti saa visuaalisen merkinnän valikkoon.
  * Moduulin ja koko kurssin edistymismittarit päivittyvät välittömästi.
  * Suoritustieto säilyy tallessa paikallisessa tiedostossa/tietokannassa sivun uudelleenlatauksen jälkeen.

### US-04: Uuden kurssin lisääminen tekoälyavusteisesti
> **Sisällöntuottajana / Opiskelijana** haluan lisätä uuden kurssikansion (esim. Claude Coden generoimana) sisältöhakemistoon ja nähdä sen ilmestyvän sovellukseen automaattisesti, **jotta** alusta toimii universaalina oppimisympäristönä kaikille aiheille.

* **Hyväksymiskriteerit:**
  * Sovellus lukee uuden kurssikansion metatiedot ja Markdown-tiedostot käynnistyksen tai päivityksen yhteydessä ilman koodimuutoksia.

---

## Jatkokehityksen käyttäjätarinat (Versio 2.0)

### US-05: Interaktiiviset harjoitukset
> **Opiskelijana** haluan tehdä oppitunnin lopussa aukkotäydennys- tai monivalintatehtäviä ja saada välittömän palautteen, **jotta** voin testata oppimaani aktiivisesti.

### US-06: Opiskeluajastin ja taukomuistutus
> **Opiskelijana** haluan käynnistää 90 minuutin opiskeluajastimen, joka muistuttaa 10 minuutin tauosta puolivälissä, **jotta** noudatan tehokasta opiskelurytmiä.

### US-07: Omat muistiinpanot
> **Opiskelijana** haluan kirjoittaa oppituntikohtaisia muistiinpanoja suoraan sovellukseen, **jotta** omat oivallukseni tallentuvat oikean aiheen yhteyteen.
