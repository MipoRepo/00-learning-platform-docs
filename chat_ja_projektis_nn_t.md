# Projektin ja keskustelun pelisäännöt

Tämä dokumentti kokoaa kaikki keskusteluissa sovitut ja tarkistetut työtavat, etenemissäännöt, koodauskäytännöt sekä dokumentaation muotoiluvaatimukset.

## 1. Vaiheittainen etenemis- ja tarkastuspistemalli

1. **Yksi vaihe kerrallaan:** Projekti etenee hallitusti vaiheittain, eikä seuraavaan osioon tai vaiheeseen siirrytä ilman erillistä kuittausta.

2. **Aivoriihi aina ensin:** Ennen dokumentaation kirjoittamista uuteen vaiheeseen esitellään vaiheen tavoite ja merkitys sekä kysytään käyttäjän ideat, toiveet ja reunaehdot.

3. **Aloituskeskustelu ja toteutussuunnitelma (.md):** Ennen käytännön koodausta tai tiedostojen luontia käydään yhteinen aloitus- ja suunnittelukeskustelu (tavoite, tiedostojen vastuunjako, rajaukset, testaustapa) ja laaditaan erillinen toteutussuunnitelma (`.md`). Sovelluskoodia tai komentoja annetaan vasta, kun toteutussuunnitelma on hyväksytty.

4. **Tiukat tarkastuspisteet (portit):** Jokaisen aivoriihen, luennon, dokumentin ja toteutusosion jälkeen pysähdytään tarkastuspisteelle.

   * **`jatka`** → siirrytään seuraavaan osioon tai vaiheeseen.
   * **`ei`** → jäädään hiomaan, korjaamaan tai syventämään keskeneräistä kohtaa.
   * **`valmis`** → koodiosioissa vahvistaa, että koodi on viety projektiin ja testattu ennen seuraavaa askelta.

## 2. Kaksivaiheinen oppimis- ja toteutusmalli

1. **Vaihe A – Teoria ja luento:** Ennen koodausta selitetään aihepiirin toimintalogiikka, perustelut, esimerkit ja vaihtoehdot aloittelijaystävällisesti ja kertovalla tyylillä. Oppimateriaali kootaan `*-luento.md`-tiedostoksi, jossa on mukana kertauskysymykset ja niiden mallivastaukset.

2. **Vaihe B – Käytännön toteutus:** Kun opiskeluosio on kuitattu valmiiksi ja toteutussuunnitelma on laadittu, annetaan valmiit, kopioitavat koodilohkot (ilman tiedostoja ylikirjoittavia bash-komentoja, jotta taustapalvelimet kuten `mkdocs serve` pysyvät häiriöttöminä), käydään koodi läpi ja odotetaan `valmis`-kuittausta.

3. **Opiskelurytmi ja vastuun kasvu:** Tavoitteena ovat noin 45 minuutin opiskelu- ja kehityssessiot käyttäjän oman aikataulun mukaan. Käyttäjän vastuu koodin kirjoittamisesta kasvaa asteittain osaamisen karttuessa.

## 3. Koodaus- ja osoitesäännöt

1. **Aloittelijalle sopivat kommentit:** Kaikkiin kooditiedostoihin (esim. Python, TypeScript/React, CSS, YAML) lisätään selkeät, suomenkieliset selittävät kommentit (`# ...` tai `// ...`), jotka avaavat lohko- tai rivitasolla mitä koodi tekee ja miksi.

2. **JSON-tiedostojen poikkeus:** Varsinaisiin `.json`-tiedostoihin ei lisätä kommentteja, koska JSON-standardi ei salli niitä. JSON-rakenteiden kentät selitetään aina erikseen tekstissä koodilohkon yhteydessä.

3. **Paikalliset kehitysosoitteet:** Paikallisista kehitysosoitteista käytetään aina yksiselitteistä `localhost`-muotoa portteineen ja polkuineen (esim. `http://localhost:8000/docs` tai `http://localhost:8000/api/courses`) numero-IP-osoitteiden (`127.0.0.1`) sijaan.

4. **Kustannustehokkuus:** Suositellaan ensisijaisesti avoimia ja maksuttomia ratkaisuja (*0 €* / *Free Tier*).

## 4. Dokumentaation ja luentojen muotoilusäännöt

1. **Ei "Zero to Hero" -merkintöjä:** Luentotekstien otsikoista ja leipätekstistä jätetään *"Zero to Hero"* -merkinnät pois.

2. **Listojen muotoilu (MkDocs-yhteensopivuus):** Jokaisen listan (sekä numero- että luettelomerkkilistan) eteen jätetään aina yksi täysin tyhjä rivi. Numeroidun listan sisälle ei laiteta sisäkkäisiä luettelomerkkejä (`*` tai `-`), vaan esimerkit kirjoitetaan suoraan uuden rivin alkuun (esim. `**Esimerkki:** ...`).

3. **Kaaviot (Mermaid):** Kaavioissa käytetään lainausmerkkejä sisältäviä Mermaid-kaavioita (esim. `A["Solmun teksti"] --> B["Seuraava vaihe"]`), jotta erikoismerkit ja sulkeet renderöityvät virheettä.

4. **Ehjät koodilohkot:** Luentotiedostojen sisällä olevat koodiesimerkit sisennetään neljällä välilyönnillä ilman sisäisiä kolmen backtickin lohkoja, jotta koko tiedosto pysyy yhtenäisenä ja kopioitavana koodilaatikkona.

## 5. Synkronointi- ja laatuvaatimukset

1. **Curriculum Sync:** Tekoäly valvoo `06-opiskelu-ja-luennot/`-osion ja Osaamismatriisin ajantasaisuutta, ehdottaa tarvittavat luennot ennakkoon sekä antaa aina päivitetyn `nav:`-osion `mkdocs.yml`-tiedostoon uusien luentojen ja toteutussuunnitelmien myötä.

2. **Traceability Check (Jäljitettävyys):** Jokaisella tarkastuspisteellä tarkistetaan automaattisesti, vaativatko uudet päätökset päivityksiä aiempiin dokumentteihin (kuten vaatimusmäärittelyyn, tietomalliin, arkkitehtuuriin tai `todo.md`-tehtävälistaan).

3. **Kieli ja termistö:** Dokumentaatio kirjoitetaan selkeällä suomen kielellä niin, että keskeiset ICT- ja ohjelmistotuotantotermit mainitaan suluissa englanniksi.