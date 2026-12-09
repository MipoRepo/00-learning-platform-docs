---
title: Liiketoimintasuunnitelma
---

# AI-professori: Markkinakysyntään perustuva tuote- ja liiketoimintasuunnitelma

Liittyvät sivut: [Hinnoittelumalli](hinnoittelumalli.md) · [Toiminnalliset vaatimukset](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md) · [Julkaisuohje ja rollback](../05-testaus-ja-julkaisu/julkaisu.md)

## 1. Johdanto ja liiketoimintamahdollisuus

Tekoälypohjaisten oppimisratkaisujen kysyntä kasvaa globaalisti 17–26 % vuosivauhtia, ja erityisesti yrityskoulutuksessa (AI-powered Corporate Training) on merkittävä tarve työkaluille, jotka muuttavat olemassa olevan tiedon nopeasti pedagogisesti jäsennellyiksi oppimispoluiksi. Perinteinen kurssituotanto on hidasta ja kallista, minkä vuoksi 74 % yrityksistä kokee jäävänsä jälkeen henkilöstön osaamisen päivittämisessä.

**AI-professori** vastaa tähän tarpeeseen yhdistämällä kolme markkinan keskeistä ajuria:

1. **Sisällöntuotannon automatisointi:** Raakamateriaalista (muistiinpanot, dokumentit) tai pelkästä aiheesta rakentuu minuuteissa valmis kurssi harjoituksineen.
2. **Personoitu mikro-oppiminen:** Kurssit mukautuvat oppijan lähtötasoon ja jakautuvat helposti omaksuttaviin moduuleihin.
3. **Verkostovaikutukseen perustuva kasvu:** Yksityiskäyttäjien luomat julkiset kurssit kasvattavat alustan sisältöpankkia ja toimivat samalla sisäänheittokanavana B2B-asiakkuuksille.

---

## 2. Kohderyhmät ja arvolupaus

| Kohderyhmä | Keskeinen ongelma | AI-professorin ratkaisu | Ansaintalogiikka |
| :--- | :--- | :--- | :--- |
| **Yksityiset oppijat** | Tiedonhaku on hajanaista, ja laadukkaat räätälöidyt kurssit ovat kalliita. | Maksuton julkinen kurssikirjasto sekä henkilökohtainen AI-tuutori omiin muistiinpanoihin. | Freemium + Pro-tilaus (14 pv maksuton kokeilu ilman korttia). |
| **Kouluttajat ja opettajat** | Kurssien rakentaminen vie kymmeniä tunteja ja myyntialustat ovat monimutkaisia. | Raakatekstistä valmiiksi kurssiksi minuuteissa sekä valmis myynti- ja osallistujahallinta. | Creator-kuukausitilaus + 15 % komissio kurssimyynnistä. |
| **Yritykset ja organisaatiot** | Perehdytys- ja tuotekoulutusmateriaalit vanhenevat nopeasti, eikä resursseja kurssisuunnitteluun ole. | Sisäisistä dokumenteista suljetut, brändätyt koulutuspolut ja osaamisen seuranta. | Skaalautuva Team/Enterprise-kuukausilaskutus. |

---

## 3. Tuotestrategia ja vaiheistettu toteutus

### Vaihe 1: Ydinalusta ja avoin kurssikirjasto (Nykyhetki / MVP)

- **Tavoite:** Tuotteen arvolupauksen todentaminen (demokurssi), hakukonenäkyvyys ja varhaisten käyttäjien hankinta.
- **Toimenpiteet:**
  - Etusivun ja kurssikirjaston julkaisu [10 pääkategorian](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md) suodatuksella.
  - Ensimmäisten laadukkaiden esimerkkikurssien (esim. *Fast English B1–C1*) tarjoaminen maksutta.
  - Matalan kynnyksen rekisteröityminen ([FR-14](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md)): ilmaiskäyttäjät voivat luoda rajatun määrän julkisia kursseja (2 kpl/kk), mikä kasvattaa kurssikirjastoa orgaanisesti.

### Vaihe 2: Kasvumoottori ja maksulliset yksityiskäyttäjät (Q1–Q2)

- **Tavoite:** Käyttäjämäärän skaalaaminen suosittelumallilla ja ensimmäisten SaaS-tilaajien konvertointi.
- **Toimenpiteet:**
  - **[14 päivän maksuton Pro-kokeilu](hinnoittelumalli.md)** (ilman luottokorttia, katto 3 yksityistä kurssia) yksityishenkilöille.
  - **Suositteluohjelma (Referral):** Kutsuja saa +1 kk ilmaista käyttöaikaa aktivoidusta kutsusta; kutsuttu saa pidennetyn 30 päivän kokeilujakson.
  - AI-kustannusten hallinta porrastamalla tekoälymallit (kevyempi malli ilmaistasolla, syvä tutkimushaku maksullisilla tasoilla).

### Vaihe 3: Kouluttajien markkinapaikka ja rahaliikenne (Q2–Q3)

- **Tavoite:** Asiantuntijasisällön houkuttelu alustalle ja transaktiopohjaisen liikevaihdon käynnistäminen.
- **Toimenpiteet:**
  - **[Creator-tilauspaketin](hinnoittelumalli.md)** julkaisu (opettajan työpöytä, osallistujaseuranta, kurssitodistukset).
  - **Stripe Connect -integraatio:** Mahdollistaa maksullisten kurssien myynnin alustalla. Tilityksestä vähennetään automaattisesti maksunvälityskulut, 15 % alustakomissio ja mahdolliset lisä-AI-krediitit.

### Vaihe 4: Yritysratkaisut ja B2B-skaalaus (Q3–Q4)

- **Tavoite:** Ennustettavan, korkeakatteisen B2B-liikevaihdon kasvattaminen.
- **Toimenpiteet:**
  - **Team / Yritys -paketti:** Suljetut organisaatioympäristöt, oma brändäys, upotettavuus (embed) ja API-integraatiot ([FR-15](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md)).
  - Keskitetty käyttäjähallinta (SSO) ja tiimikohtainen raportointi perehdytysten ja tuotekoulutusten seurantaan.

---

## 4. Keskeiset mittarit (KPI)

- **Aktivointiaste:** Kuinka suuri osa rekisteröityneistä käyttäjistä aloittaa kurssin tai luo oman kurssin ensimmäisen 24 tunnin aikana.
- **Julkisen kirjaston kasvu:** Uusien julkaistujen kurssien määrä kuukaudessa (orgaaninen sisältömoottori).
- **Kokeilusta tilaajaksi (Trial-to-Paid):** Pro-kokeilujakson aloittaneiden konversioprosentti maksaviksi asiakkaiksi.
- **Suosittelukerroin (Viral Coefficient):** Kuinka monta uutta aktiivista käyttäjää yksi nykyinen käyttäjä tuo alustalle.
- **B2B-asiakaspysyvyys (Net Revenue Retention):** Yritysasiakkaiden lisenssimäärän kasvu ja sopimusten uusimisaste.

---

## 5. Riskit ja niiden hallinta

- **AI-rajapintakulujen kasvu ilmaiskäyttäjillä:** Hallitaan kuukausittaisilla generointikiintiöillä (krediiteillä), kevyemmillä kielimalleilla ilmaistasolla sekä sillä, että valmiiden julkisten kurssien lukeminen ei vaadi uusia AI-kutsuja.
- **Julkisen kurssikirjaston laatu:** Varmistetaan pakollisella pääkategoriavalinnalla (10 kategoriaa), hakusanatageilla, käyttäjäarvioilla sekä sillä, että maksullisten kurssien myynti edellyttää aktiivista Creator-tilausta.
- **Paikallinen kilpailuetu:** Keskitytään suomenkielisen pedagogiikan ja suomalaisten pk-yritysten tarpeiden erinomaiseen laatuun ennen laajempaa kansainvälistä skaalausta.
