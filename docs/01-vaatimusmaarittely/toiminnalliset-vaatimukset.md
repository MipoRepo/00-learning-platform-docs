# Toiminnalliset vaatimukset (*Functional Requirements*)

Toiminnalliset vaatimukset kuvaavat konkreettiset ominaisuudet ja toiminnot, joita käyttäjä voi järjestelmässä tehdä. Vaatimukset on priorisoitu **MoSCoW-menetelmällä** (*Must have* = pakollinen MVP:ssä, *Should have* = tärkeä, *Could have* = Versio 2.0/3.0).

---

## 1. Versio 1.0 (MVP) – Ydintoiminnot

| Tunniste | Vaatimus | Kuvaus | Prioriteetti |
| :--- | :--- | :--- | :--- |
| **FR-01** | **Kolmiportainen sisältöhierarkia** | Järjestelmä tukee rakennetta: **Kurssi** (päänäkymä) → **Opinto-osamoduuli** (ylävalikon pääaiheet) → **Oppitunti** (vasemman sivupalkin alasivut). | Must have |
| **FR-02** | **Kurssin yleisnäkymä ja tilan yhteenveto** | Kurssin etusivu näyttää yhteenvedon sisällöstä, kaikki moduulit sekä selkeän tilan suoritetuista ja suorittamattomista osioista. | Must have |
| **FR-03** | **Lohkopohjainen sisällön renderöinti** | Sovellus muuntaa rakenteiset JSON-oppitunnit HTML-näkymäksi, tukien otsikoita, tekstiä, koodia, taulukoita, kuvia ja videoita tarkasti oikeissa kohdissa. | Must have |
| **FR-04** | **Oppitunnin kuittaaminen tehdyksi** | Käyttäjä voi merkitä yksittäisen oppitunnin suoritetuksi (*Completed*) tai perua suorituksen (*Undo*) yhdellä klikkauksella. | Must have |
| **FR-05** | **Edistymismittarit (Progress Tracking)** | Käyttöliittymä näyttää visuaaliset edistymispalkit ja prosenttiluvut sekä **yksittäisen moduulin** että **koko kurssikokonaisuuden** osalta. | Must have |
| **FR-06** | **Automaattinen kurssien tunnistus (Plugin-malli)** | Kun sisältöhakemistoon lisätään uusi standardoidun rakenteen mukainen kurssikansio, sovellus tunnistaa ja lataa sen ilman sovelluskoodin muokkaamista. | Must have |
| **FR-07** | **Tekoälyavusteinen sisällön alustus (*AI-Ready*)** | Kurssipakettien rakenne on määritelty yksiselitteisellä skeemalla, jotta tekoälyagentit (kuten Claude Code) voivat generoida uusia opetusmoduuleja ja käännöksiä suoraan alustan hakemistoon. | Should have |
| **FR-08** | **Kielivalinta ja sisällön lokalisointi** | Käyttäjä voi vaihtaa käyttöliittymän kieltä (FI/EN) sekä valita kurssin opetuskielen kurssipaketissa tarjolla olevien kieliversioiden välillä. Kurssisisällön tuettuja kieliä ovat muun muassa suomi, englanti, ruotsi, saksa, ranska, espanja, italia, japani, kiina ja korea sekä muut luonnolliset kielet. | Must have |
| **FR-09** | **Vaalea ja tumma tila (*Light / Dark Mode*)** | Oletuksena on vaalea tila, ja yläpalkin kytkimellä voi vaihtaa tummaan tilaan. | Must have |

---

## 2. Versio 2.0 ja 3.0 – Jatkokehitysvaatimukset

| Tunniste | Vaatimus | Kuvaus | Versio |
| :--- | :--- | :--- | :--- |
| **FR-10** | **Interaktiiviset harjoitukset ja visailut** | Oppitunteihin voidaan liittää automaattisesti tarkastettavia aukkotäydennys- ja monivalintatehtäviä sekä sanastokorttien kääntöharjoituksia. | Versio 2.0 |
| **FR-11** | **Opiskeluajastin (Pomodoro / 90 min rytmi)** | Sisäänrakennettu ajastin, joka tukee 45–120 minuutin opiskelusessioita ja muistuttaa tauosta puolivälissä. | Versio 2.0 |
| **FR-12** | **Oppituntikohtaiset muistiinpanot** | Käyttäjä voi kirjoittaa ja tallentaa omia muistiinpanoja jokaisen oppitunnin yhteyteen. | Versio 2.0 |
| **FR-13** | **Valinnainen tekoälyavustaja (Opt-in)** | Mahdollisuus kytkeä oma API-avain niin, että peruskäyttö toimii täysin ilman API-kustannuksia. | Versio 2.0 |
| **FR-14** | **Käyttäjätilit ja pilvisynkronointi** | Rekisteröityminen, kirjautuminen ja opiskeludatan synkronointi pilvitietokantaan useiden laitteiden välillä. | Versio 3.0 |
| **FR-15** | **Backend ja integraatio omiin järjestelmiin** | Järjestelmä tarjoaa valmiin backendin ja integraatiorajapinnan: alustalle luotu kurssi voidaan upottaa sellaisenaan asiakkaan omiin järjestelmiin (esim. upotusnäkymä ja API) tai viimeistellä kurssin laatijan oman brändin mukaiseksi (logo, värit ja domain). | Versio 3.0 |
| **FR-16** | **Tekoälyavusteinen kurssin luonti** | Käyttäjä tuo materiaalia eri muodoissa tai linkkeinä tekoälyavustajalle ja määrittelee, mitä haluaa opiskella. AI-professori rakentaa kurssin tarpeisiin sopivaksi: tieto muuttuu uudeksi oppimispoluksi ja selkeiksi muistiinpanoiksi. | Versio 2.0 |
| **FR-17** | **Kurssinhallinta ja osallistujat** | Opettajan työpöytä kurssin osallistujien hallintaan: opiskelijoiden lisääminen ja kutsuminen, osallistujien etenemisen seuranta sekä avoimien kurssien osallistujien hallinta yhdestä näkymästä. | Versio 3.0 |
| **FR-18** | **Oma hallintapaneeli** | Käyttäjäkohtainen näkymä omiin kursseihin, edistymiseen ja asetuksiin. | Versio 3.0 |
| **FR-19** | **Kurssitodistukset** | Suoritetusta kurssista ladattava todistus, kun kaikki moduulit on käyty läpi. | Versio 3.0 |
| **FR-20** | **Kurssien näkyvyys: julkinen, yksityinen tai ryhmän sisäinen** | Kurssi voidaan määrittää avoimeksi kaikille, kutsuperusteisesti yksityiseksi tai rajatuksi tietyn ryhmän sisäiseksi. Näkyvyys määrittää, ketkä kurssin näkevät ja voivat osallistua siihen. | Versio 3.0 |
| **FR-21** | **Tekoälyavusteiset harjoitukset ja osaamiskokeet** | AI-professori laatii kurssin sisällöstä harjoitteita ja kokeita, joilla opiskelija rakentaa ja testaa osaamistaan kurssin edetessä. | Versio 2.0 |
| **FR-22** | **Kurssikategoriat ja luokittelu** | Kurssit luokitellaan julkisiin kategorioihin alakategorioineen: kielet ja viestintä; ohjelmistokehitys ja IT; liiketoiminta ja johtaminen; talous, juridiikka ja hallinto; tuotteet, palvelut ja prosessit; perehdytys ja työelämätaidot; opiskelu ja oppimismenetelmät; terveys, hyvinvointi ja arki; luovat alat, media ja muotoilu; muut ja erikoisaiheet. Jokaisella kurssilla on yksi pääkategoria sekä vapaat tagit (enintään 3–5), jotta julkinen haku ja suodatus pysyvät siisteinä; tarkemmat osumat (esim. taso, teknologia tai käyttötarkoitus) löytyvät hauilla ja tageilla. Kieli ja osaamistaso ovat erillisiä suodattimia aihe- ja käyttötarkoituskategorioiden rinnalla. Perehdytyksen ja tuotteiden/prosessien välinen raja arvioidaan kurssikohtaisesti: yleinen perehdytyskurssi eroaa organisaatiokohtaisesta tuote- tai prosessikoulutuksesta, ja julkaisija valitsee luontevamman kategorian. | Versio 3.0 |
| **FR-23** | **Hinnoittelupaketit ja tilaukset** | Alustalla on porrastetut paketit (Free, Pro, Creator, Team/Yritys): julkisten kurssien opiskelu on maksutonta kaikilla tasoilla, maksulliset paketit lisäävät yksityiset kurssit, syvemmän AI-haun, kurssien myyntityökalut, hallintaominaisuudet ja brändäyksen. Creator-tilaaja voi myydä kurssejaan alustan kautta (komissio 15 %); ominaisuuksien käyttöönotto, kokeilujaksot ja suositteluohjelma on kuvattu hinnoittelumallissa. | Versio 3.0 |
| **FR-24** | **Herätys profiilisivun linkistä (Wake-on-Visit)** | Profiilisivun (GitHub Pages) linkki tai painike herättää taustalla olevan Azure Functionin kautta virtuaalikoneen, ja vierailija ohjataan sovellukseen, kun terveystarkistus vastaa. Palvelin on sammutettuna (dealloikoitu) silloin, kun sitä ei käytetä; yöaikainen auto-shutdown toimii varmistuksena kustannusten hallinnassa. | Versio 3.0 |
| **FR-25** | **Kuvien, videoiden ja dokumenttien tuki** | Oppitunneissa voidaan käyttää kuvia, upotettuja videoita sekä dokumenttiviittauksia ja -liitteitä; skeema, muunnin ja renderöinti tukevat näitä lohkoja ja assettien tallennus sekä tarjoilu on järjestetty. Tämä toteuttaa FR-03:n lupauksen käytännössä. | Versio 2.0 |
| **FR-26** | **Äänen ja puheen tunnistus** | Puheentunnistus oppitunneilla (esim. ääntämisharjoitusten palaute) sekä videoiden ääniraidan litterointi tekstiksi (esim. YouTube-linkit) kurssimateriaalin pohjaksi. | Versio 3.0 |
| **FR-27** | **Teams- ja Zoom-litterointien tuonti** | Opetustallenteiden litteroinnit (esim. VTT, SRT, DOCX, TXT) voidaan tuoda järjestelmään ja muuntaa kurssimateriaaliksi ja muistiinpanoiksi. | Versio 3.0 |
| **FR-28** | **Kurssisisällön hallintakäyttöliittymä** | Visuaalinen hallintakäyttöliittymä kurssisisällön rakentamiseen app-sivuille: rakennepuu (kurssi → moduulit → oppitunnit), lohkoeditori (nykyiset tuetut lohkot; media-, linkki- ja litterointilohkot vaiheensa mukaisesti), esikatselu oppijan näkymässä (vaalea/tumma tila), tallennustila ja validointitulokset näkymässä. Sisällön tilatyönkulku: luonnos → tarkistettu → hyväksytty → viety → julkaistu; julkaisu edellyttää ihmisen hyväksynnän. Visuaalinen demo on suunniteltu dokumentissa "Visuaalinen demo -suunnitelma: Kurssisisällön hallintajärjestelmä v2". | Versio 3.0 |
| **FR-29** | **Lähde- ja lisenssirekisterin hallinta** | Hallintanäkymä lähdeluettelon ylläpitoon: lähde tunnisteineen (esim. SRC-XXX), lähdetyyppi, lisenssitieto, julkisen viittauksen tila ja lähteen tarkistustila. Oppitunnin lähdeviitteet valitaan rekisteristä, ja näkymä varoittaa lähteistä, joista lisenssi- tai julkisuustieto puuttuu. | Versio 3.0 |
| **FR-30** | **Media- ja linkkikirjasto** | Yhteinen kirjasto kuville, videoille, dokumenteille ja linkeille kurssien välillä: tiedostojen ja linkkien uudelleenkäyttö, esikatselu, vaihtoehtoisen tekstin (alt text) vaatimus kuville sekä rikkoutuneiden linkkien tarkistus. Tukee kuvien, videoiden ja dokumenttien tukea (FR-25). | Versio 2.0 |
| **FR-31** | **Kieliversioiden hallinta ja käännöstila** | Käännöstilamatriisi oppitunneittain ja kielittäin: kunkin oppitunnin kieliversioiden tila (valmis, käännettävänä, puuttuu), puuttuvien kieliversioiden lista sekä niiden seuranta. Rakentaa käytännön pohjan monikielisille kurssipaikoille (FR-08). | Versio 2.0 |
| **FR-32** | **Litteroinnin muokkauseditori** | Aikakoodattu litterointieditori puhujatunnisteineen: automaattisen puheentunnistuksen (FR-26) ja tuotujen litterointien (FR-27) korjaus segmentti kerrallaan, segmenttien valinta oppitunnin lohkoiksi sekä vienti teksti- ja tekstitysmuodoissa ennen materiaalin julkaisua. | Versio 3.0 |

