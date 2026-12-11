# 2. Projektisuunnitelma (*Project Management*)

Tämä dokumentti määrittelee, **miten** `00-learning-platform`-projekti toteutetaan, millaista oppimis- ja kehitysprosessia noudatetaan sekä miten projektin laajuutta (*Scope*) ja riskejä hallitaan.

---

## 1. Projektin tarkoitus ja oppimistavoite

Projektilla on kaksi yhtä tärkeää tavoitetta:

1. **Ohjelmistotuotteen toteutus:** Rakentaa universaali, modulaarinen oppimisalustasovellus (`00-learning-platform-app`), johon kytketään ensimmäisenä sisältöpakettina *Fast English from B1 to C2*.
2. **Ohjelmistokehityksen oppimispolku:** Kertaa ja opeta ohjelmistotuotannon ja koodaamisen perusteet alusta alkaen rauhallisessa tahdissa, aina teorian ja logiikan ymmärtämisestä käytännön toteutukseen.

---

## 2. Työskentelyrytmi ja ajankäyttö

* **Sessioiden kesto:** Tavoitekesto on **noin 45 minuuttia** kerrallaan. Kesto voi joustaa pidemmäksi, jos käsiteltävä aihe tai luentokokonaisuus sitä vaatii.
* **Etenemistahti:** Projekti etenee täysin opiskelijan oman aikataulun ja omaksumiskyvyn ehdoilla ilman keinotekoisia päivämääräpakkoja.

---

## 3. Pakollinen toteutusprosessi (Kaksivaiheinen oppimis- ja koodausmalli)

Jokaista uutta ominaisuutta (*feature*) tai teknistä kokonaisuutta toteutettaessa noudatetaan tiukasti seuraavaa kaksivaiheista prosessia. Seuraavaan vaiheeseen ei koskaan siirrytä ilman eksplisiittistä kuittausta.

### Vaihe A: Teoria, logiikka ja luentomateriaali
1. **Opetus ja perustelut:** Tekoälyavustaja selittää aiheen toimintalogiikan aloittelijaystävällisesti juuritasolta alkaen (*miksi asia tehdään näin*), esittelee vaihtoehtoisia ratkaisutapoja koodiesimerkkeineen ja perustelee, miksi kyseiseen tapaukseen valitaan tietty ratkaisu.
2. **Luentotallenne (`*-luento.md`):** Käsitelty teoria ja esimerkit kootaan erilliseksi luentodokumentiksi (esim. `komponentit-luento.md`) myöhempää kertausta varten.
3. **Keskustelu ja varmistus:** Aiheesta keskustellaan ja varmistetaan, että periaate on ymmärretty.
4. **Tarkastuspiste 1 (Portti):** Tekoäly kysyy: *"Onko oppiminen valmis?"*
   * **`jatka`** → Siirrytään Vaiheeseen B (koodaus).
   * **`ei`** → Jatketaan teorian selittämistä ja esimerkkien läpikäyntiä.

### Vaihe B: Käytännön toteutus (Koodaus)
1. **Valmiit koodilohkot:** Tekoäly tuottaa tarvittavan koodin suoraan kopioitavina Markdown-koodilohkoina (ei tiedostoja ylikirjoittavia bash-komentoja, jotta taustalla pyörivät kehityspalvelimet säilyvät vakaina).
2. **Koodin läpikäynti:** Koodin rakenne käydään läpi ja siitä keskustellaan.
3. **Tarkastuspiste 2 (Portti):** Tekoäly odottaa **`valmis`**-kuittausta ennen seuraavan osion aloittamista.
4. **Vastuun asteittainen siirto:** Osaamisen karttuessa opiskelija ottaa yhä suuremman vastuun koodin kirjoittamisesta itsenäisesti.

---

## 4. Evolutiivinen rajaus (*Adaptive Scope*)

* **Laaja suunnittelupohja:** Projektidokumentaatio laaditaan laajaksi ja selkeäksi ohjelmistotuotannon periaatteiden mukaisesti.
* **Joustava laajentuminen:** Koska kaikkia lopullisia tarpeita ei määritellä lukkoon heti alussa, sovelluksen ominaisuuslistaa (*Backlog*) täydennetään ja laajennetaan projektin edetessä osaamisen ja ideoiden kasvaessa.

---

## 5. Opiskelumateriaalin synkronointi ja `mkdocs.yml`-ylläpito (*Curriculum Sync*)

Tekoälyavustajalla on aktiivinen valvonta- ja ehdotusvastuu siitä, että **6. Opiskelu ja luennot** -osio (`docs/06-opiskelu-ja-luennot/`) pysyy koko ajan ajan tasalla projektin teknisen etenemisen kanssa.

### 1. Ennakoiva tarkistus ja ehdotus ennen uutta vaihetta
Aina kun projekti siirtyy uuteen vaiheeseen tai uuteen tekniseen ominaisuuteen:
1. **Tilan tarkistus:** Tekoäly tarkistaa [Osaamismatriisista](../06-opiskelu-ja-luennot/index.md), onko seuraavaksi tarvittava teoriaoppitunti (`*-luento.md`) jo tuotettu ja opiskeltu.
2. **Aktiivinen ehdotus:** Jos luentomateriaalia ei ole vielä luotu (tai aihe vaatii uuden syventävän luennon), tekoäly **ehdottaa oma-aloitteisesti**, mikä luento lisätään ja miksi se tarvitaan juuri tässä kohdassa.

### 2. Navigaation (`mkdocs.yml`) ja matriisin päivitysvastuu
Aina kun uusi `*-luento.md`-tiedosto tuotetaan:
1. **Navigaation päivitys:** Tekoäly antaa päivitetyn `nav:`-osion **`mkdocs.yml`**-tiedostoon, jotta uusi luento ilmestyy heti ylä- ja sivuvalikkoon ilman rikkinäisiä polkuja.
2. **Osaamismatriisin päivitys:** Tekoäly ohjeistaa päivittämään luennon tilan (`⚪ Odottaa` → `🟡 Luento käyty` → `🟢 Hallussa`) sekä `docs/06-opiskelu-ja-luennot/index.md`-taulukkoon että `docs/todo.md`-tehtävälistaan.

---

## 6. Dokumentaation yhdenmukaisuuden valvonta tarkastuspisteissä (*Traceability Check*)

Jokaisella tarkastuspisteellä (sekä aivoriihen päätteeksi että valmiiden dokumenttien tai koodiosioiden tarkastuksessa) tekoälyavustaja suorittaa automaattisesti **ristiintarkastuksen (*Consistency Check*)**:

1. **Vaikutusanalyysi:** Tekoäly arvioi oma-aloitteisesti, aiheuttavatko uudet ideat, rajaukset tai tekniset päätökset muutostarpeita aiemmin lukittuihin dokumentteihin (esim. vaatimusmäärittelyyn, tietomalliin, testitapauksiin tai tehtävälistaan).
2. **Päivitysehdotus:** Jos päivitystarpeita löytyy, tekoäly yksilöi tarkasti mitkä tiedostot kaipaavat muutosta ja toimittaa niihin valmiit korjauslohkot samassa yhteydessä.

---

## 7. Hinnoittelumalli

Alustan liiketoimintamalli on kuvattu sivulla **[Hinnoittelumalli](hinnoittelumalli.md)**: ilmainen julkisten kurssien käyttö, maksulliset Pro-, Creator- ja Team-paketit sekä suositteluohjelma. Hinnoittelu liittyy jatkokehitysvaatimuksiin FR-15–FR-23 sekä hallintaominaisuuksiin FR-28–FR-31. Markkinaperusteet, kohderyhmät, vaiheistettu toteutus, mittarit ja riskienhallinta on koottu sivulle **[Liiketoimintasuunnitelma](liiketoimintasuunnitelma.md)**.

---

## 8. Kurssien luonnin ja hallinnan visuaalinen demo

Kurssien luonnin ja hallinnan kokonaisuus (vaatimukset FR-16, FR-25–FR-32) on kuvattu koottuna [toiminnallisten vaatimusten luvussa 3](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md#3-kurssien-luonnin-ja-hallinnan-kokonaisuus). Ennen varsinaista toteutusta suunnitelmasta on tehty geneerinen HTML-visuaalinen malli materiaali-repon kansioon `kurssinluontimalli/` (tiedostot `etusivu.html` ja `malli.html`): etusivulla on esittelyteksti "Luo ja muokkaa kurssia", "Luo uusi kurssi" -painike ja Kurssiluettelosi; hallintamallissa vasen aihevalikko, keskellä Lorem ipsum -muokkausalue ja oikealla välilehdet Lähteet ja materiaalit / Luo kurssi (AI-professori) / Muokkaustyökalut. Demo on tarkoitettu liitettäväksi app-repon MVP-web-sivuille esittelytasoksi; varsinaista toiminnallisuutta (tallennus, AI-luonti, litterointi) se ei vielä sisällä, ja toteutus etenee vaiheittain Versio 2.0:ssa ja 3.0:ssa.
