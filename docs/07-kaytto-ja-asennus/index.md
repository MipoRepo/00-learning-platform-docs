# 7. Käyttö ja asennus

Tämä osio opastaa oppimisalustan asentamiseen ja käyttöön. Ohjeet on kirjoitettu niin, että aiempaa kokemusta ohjelmistokehityksestä ei tarvita. Jokainen komento selitetään auki.

Sovelluksen lähdekoodi on GitHubissa: [MipoRepo/learning-platform-app](https://github.com/MipoRepo/learning-platform-app).

---

## 7.1 Viimeisin versio

| Versio | Tila | Huomio |
| :--- | :--- | :--- |
| `v1.0.0-rc.1` | Release candidate | Viimeisin tagattu versio. Asennusohje käyttää tätä. |
| `v1.0.0` | Julkaistaan myöhemmin | Luodaan, kun pilvijulkaisu ja savutesti on kirjattu valmiiksi. |
| `main` | Kehitysversio | Uusin koodi. Voi sisältää keskeneräisiä muutoksia. |

Julkinen pilvidemo ei ole vielä käytössä. Pilvijulkaisun valmistelu on kuvattu osiossa [5. Testaus ja julkaisu](../05-testaus-ja-julkaisu/index.md).

---

## 7.2 Tämän osion sisältö

* **[Asennus](asennus.md):** Vaiheittainen ohje Pythonin, Node.js:n, backendin ja frontendin asentamiseen sekä sovelluksen käynnistämiseen.
* **[Käyttö](kaytto.md):** Kurssikirjaston, oppituntien ja edistymisen käyttö sekä uuden kurssin luominen.
* **[Asennus Azure-palvelimelle](azure-asennus.md):** Oppimisalustan asentaminen Ubuntu-palvelimelle Azuressa (Docker-backend, frontend ja palomuurisäännöt).

---

## 7.3 Nopea aloitus

Jos haluat päästä nopeasti alkuun, tee nämä vaiheet järjestyksessä.

1. Asenna Python 3.11 tai uudempi, Node.js 20.19, 22.13 tai 24 LTS sekä Git.
2. Hae sovellus: `git clone https://github.com/MipoRepo/learning-platform-app.git`.
3. Asenna backendin riippuvuudet ja käynnistä backend porttiin `8000`.
4. Asenna frontendin riippuvuudet ja käynnistä frontend porttiin `3000`.
5. Avaa selain osoitteessa `http://localhost:3000`.

Tarkat komennot ja vianetsintä ovat [Asennus](asennus.md)-sivulla.

---

## 7.4 Mihin data tallentuu

| Data | Sijainti | Huomio |
| :--- | :--- | :--- |
| Kurssisisältö | `content-modules/` | JSON-tiedostoja, joita sovellus lukee |
| Edistyminen | `data/progress.db` | SQLite-tietokanta |
| Vanha edistyminen | `data/progress.json` | Varatie ja varmuuskopio |
| Käyttöliittymän asetukset | Selaimen `localStorage` | Kieli ja teema |

Edistyminen ei ole sidottu käyttäjätiliin, koska sovelluksessa ei ole tunnistautumista. Älä käytä julkista demoa henkilötietojen tallentamiseen.
