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

---

## Analyysiyhteenveto: AI-koulutuksen ja yrityskoulutuksen markkinatutkimukset

### 1. Keskeiset tunnusluvut

| Tutkimus / Lähde | Markkinan koko (2026) | Kasvuennuste | Vuosikasvu (CAGR) | Keskeinen löydös |
| :--- | :--- | :--- | :--- | :--- |
| **Grand View Research**<br>*(AI in Education)* | **11,4 mrd. $** | **57,2 mrd. $** (2033) | **25,9 %** | Nopein kasvu on pilvipohjaisissa oppimisalustoissa ja luonnollisen kielen käsittelyssä (NLP). |
| **Precedence Research**<br>*(AI in Education)* | **9,58 mrd. $** | **136,79 mrd. $** (2035) | **34,5 %** | Generatiivinen tekoäly ja räätälöidyt oppimispolut ovat markkinan tärkeimmät ajurit. |
| **Mordor Intelligence**<br>*(AI Corporate Training)* | **7,49 mrd. $** | **18,19 mrd. $** (2031) | **19,4 %** | Pk-yritykset (SME) ovat nopeimmin kasvava ostajaryhmä (**21,9 %** CAGR), kun ratkaisut halpenevat ja helpottuvat. |
| **The Josh Bersin Company**<br>*(Corporate Learning)* | **~400 mrd. $**<br>*(koko yrityskoulutus)* | Murroksessa kohti AI-natiivia oppimista | – | **74 %** yrityksistä ei pysy mukana uusien taitojen kouluttamisessa perinteisillä kursseilla. |
| **Companies History**<br>*(Tilastokatsaus 2026)* | – | – | – | **88–95 %** opiskelijoista ja **77 %** opettajista käyttää tekoälyä, mutta koulutuslaitosten omat työkalut laahaavat perässä. |

---

### 2. Tutkimusten pääsisältö ja trendit

- **Perinteinen kurssituotanto on liian hidasta:** Yritykset käyttävät globaalisti yli 400 miljardia dollaria koulutukseen, mutta 74 % kokee silti jäävänsä jälkeen osaamistarpeista. Perinteisten verkkokurssien rakentaminen kestää kuukausia ja sisältö vanhenee nopeasti. Ratkaisu on **AI-natiivi oppiminen**, jossa yrityksen omasta sisäisestä tiedosta ja asiantuntijamateriaalista generoidaan dynaamisesti kursseja, kysymys-vastaus-polkuja ja harjoituksia.
- **Kysyntä siirtyy suuryrityksistä pk-yrityksiin:** Vaikka suuryritykset tuovat edelleen merkittävän osan yrityskoulutuksen liikevaihdosta, pk-yritykset ovat nopeimmin kasvava segmentti (lähes 22 % vuosikasvu). Pilvipohjaiset, helppokäyttöiset AI-työkalut mahdollistavat laadukkaan perehdytyksen ja tuotekoulutuksen myös pienemmille organisaatioille ilman raskasta L&D-osastoa.
- **Käyttäjien valmius on jo korkea, mutta työkalut puuttuvat:** Valtaosa opiskelijoista (88–95 %) hyödyntää tekoälyä oppimisessa, mutta vain noin 36–38 % kokee saavansa oppilaitokseltaan tai organisaatioltaan kunnollisia tekoälytyökaluja. Samaan aikaan viikoittain tekoälyä käyttävät opettajat ja kouluttajat säästävät keskimäärin **5,9 tuntia viikossa**.
- **Sisällöntuotannon automatisointi ja mikro-oppiminen:** Markkinakasvun ytimessä ovat ratkaisut, jotka muuttavat raakadatan rakenteelliseksi oppimateriaaliksi, luovat harjoituksia ja arvioivat edistymistä automaattisesti.

---

### 3. Johtopäätökset AI-professorin kannalta

- **Oikea tuotekärki:** Raakamateriaalin muuttaminen valmiiksi pedagogiseksi kurssiksi ja harjoituksiksi osuu suoraan suurimpaan pullonkaulaan eli hitaaseen ja kalliiseen sisällöntuotantoon.
- **Pk-yritykset B2B-kohderyhmänä:** Suomalaiset pk-yritykset ovat luonteva kohderyhmä Team/Yritys-paketille, koska ne tarvitsevat perehdytys- ja tuotekoulutustyökaluja ilman raskaita IT-projekteja.
- **Kouluttajien ajansäästö myyntivalttina:** Kun viikoittainen AI-käyttö säästää opettajilta lähes 6 tuntia viikossa, Creator-tilauksen kuukausimaksu on helppo perustella ajansäästöllä ja myyntimahdollisuudella.

---

### 4. Lähteet

- **Grand View Research:** [AI In Education Market Report](https://www.grandviewresearch.com/industry-analysis/artificial-intelligence-ai-education-market-report)
- **Precedence Research:** [AI in Education Market](https://www.precedenceresearch.com/ai-in-education-market)
- **Mordor Intelligence:** [AI-powered Corporate Training Market](https://www.mordorintelligence.com/industry-reports/ai-powered-corporate-training-market)
- **The Josh Bersin Company:** [New Research: How AI Transforms $400 Billion of Corporate Learning](https://joshbersin.com/2026/02/new-research-how-ai-transforms-400-billion-of-corporate-learning/)
- **Companies History:** [AI in Education Market Statistics 2026](https://www.companieshistory.com/ai-in-education-market/)
