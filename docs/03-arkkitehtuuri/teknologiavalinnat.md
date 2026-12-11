# Teknologiavalinnat (*Tech Stack*)

Kaikki valitut teknologiat täyttävät kolme tiukkaa valintakriteeriä:
1. **Työelämärelevanssi:** Kysyttyjä ja moderneja teknologioita ICT-, SaaS- ja tekoälyalan työpaikoissa.
2. **Kustannustehokkuus (0 €):** Avoimen lähdekoodin (*Open Source*) työkaluja, joilla ei ole lisenssimaksuja.
3. **Evolutiivisuus:** Mahdollistavat sujuvan siirtymän paikallisesta prototyypistä pilveen (SaaS) ja mobiilisovellukseen.

**Toteutunut tilanne 11.12.2026:** Frontend on Next.js 16 (App Router) + React 19 + TypeScript 5 + Tailwind CSS 4; backend Python + FastAPI 0.165 + Pydantic 2.14 + SQLAlchemy 2.0 + psycopg 3, tallennus SQLite/JSON ja PostgreSQL-tuella; CI GitHub Actionsissa (backend-testit, frontend-tarkistukset, Playwright E2E, Newman-API-testit, Docker-rakennus). Sisältölohkot ovat nykyisin `heading`, `paragraph`, `table` ja `callout`; kirjautumista, tiedostolatauksia, puheentunnistusta tai maksuliikennettä ei vielä ole toteutettu – niiden teknologiat on listattu luvussa 4.

---

## 1. Käyttöliittymä (*Frontend*)

| Teknologia | Rooli järjestelmässä | Perustelu ja työelämähyöty |
| :--- | :--- | :--- |
| **TypeScript** | Pääohjelmointikieli | Tuo JavaScriptiin staattisen tyypityksen, ehkäisee bugeja ja on ehdoton vaatimus nykyaikaisessa tuotantokehityksessä. |
| **React** | Käyttöliittymäkirjasto | Maailman suosituin komponenttipohjainen UI-kirjasto. Osaaminen siirtyy suoraan mobiilikoodaukseen (**React Native**). |
| **Next.js (App Router)** | Web-sovelluskehys | Tuotantostandardi React-sovelluksille. Tarjoaa valmiin reitityksen, suorituskykyoptimoinnin ja selkeän projektirakenteen. |
| **Tailwind CSS** | Tyylikirjasto | Nopeuttaa käyttöliittymän rakentamista hyödyntämällä suoraan CSS-ominaisuuksia vastaavia apuluokkia. Toimii myöhemmin myös mobiilissa (*NativeWind*). |

---

## 2. Taustajärjestelmä (*Backend*)

| Teknologia | Rooli järjestelmässä | Perustelu ja työelämähyöty |
| :--- | :--- | :--- |
| **Python 3.11+** | Taustakieli | ICT-, automaatio- ja tekoälyalan ykköskieli. Samat taidot palvelevat suoraan tulevia AI-agentti- ja CI/CD-projekteja. |
| **FastAPI** | REST API -kehys | Erittäin nopea, moderni Python-rajapintakirjasto, joka generoi automaattisesti interaktiivisen API-dokumentaation (`/docs`). |
| **Pydantic** | Datan validointi | Tarkastaa automaattisesti, että tekoälyagenttien tuottamat kurssi-JSON-tiedostot noudattavat täsmälleen sovittua skeemaa. |

---

## 3. Tietovarasto, testaus ja infrastruktuuri (*Data, QA & Infra*)

| Osa-alue / Vaihe | Valittu teknologia | Perustelu |
| :--- | :--- | :--- |
| **Tietovarasto (Versio 1.0 – MVP / F9)** | SQLite paikallisesti, PostgreSQL pilvessä, JSON-varatie | SQLite ei vaadi erillistä palvelinta. PostgreSQL mahdollistaa pysyvän tallennuksen pilvijulkaisussa, ja JSON toimii varatienä. |
| **Tietokantakerros (F9)** | SQLAlchemy 2.0 Core + `psycopg` 3 | Sama skeema ja samat kyselyt SQLitelle ja PostgreSQL:lle. CI ajaa PostgreSQL-integraatiotestit `postgres:16`-palvelucontainerilla. |
| **Kontitus ja julkaisupaketointi (F9.4)** | Docker | Backend paketoidaan yhdeksi ajokelpoiseksi kuvaksi, joka ei sisällä salaisuuksia. Sama kuva toimii paikallisesti, Azuressa ja muissa pilvissä, ja CI rakentaa sen sekä ajaa savutestin. Julkaisukohteeksi on valittu Azure VM (ks. [Azure-asennus](../07-kaytto-ja-asennus/azure-asennus.md)); aiempi Render-blueprint ei ole enää käytössä. |
| **Testaus (MVP → Versio 2.0)** | `pytest` (MVP), jatkossa `Postman`, `Playwright` & `Robot Framework` | Kattava ja työelämässä kysytty testausautomaatio-osaaminen sekä rajapinnoille että selainkäyttöliittymälle. |
| **Versionhallinta & CI/CD** | **Git + GitHub** (heti Vaiheesta 1 alkaen), jatkossa **GitHub Actions & GitLab CI/CD** | Teollisuusstandardi koodin hallintaan heti alusta alkaen; Vaiheessa 2 kytketään automaattiset testaus- ja tarkastusputket (CI/CD). |
| **Pilvi-SaaS & Mobiili (Versio 3.0)** | Azure VM + Docker (nykyinen julkaisupolku), PostgreSQL tuotantokantana; Supabase/Vercel/Cloudflare vain vaihtoehtoja vertailussa | Azure VM on jo hankittu opiskelijatilille, ja herätykseen perustuva kustannusmalli (FR-24) rakentuu Azure Functionin varaan. Palvelu siirretään tarvittaessa hallittuun pilvipalveluun, kun käyttäjämäärä ja maksulliset ominaisuudet sen vaativat. |

---

## 4. Suunnitelman vaatima teknologia (Versio 2.0–3.0)

MVP-stackin (luvut 1–3) lisäksi kurssien luonnin ja hallinnan kokonaisuus ([vaatimusten luku 3](../01-vaatimusmaarittely/toiminnalliset-vaatimukset.md#3-kurssien-luonnin-ja-hallinnan-kokonaisuus)) tarvitsee seuraavat teknologiat. Taulukko luetaan vasemmalta oikealle: ensimmäinen sarake nimeää teknologian, toinen selittää, mihin ominaisuuksiin tai toimintoihin sitä tarvitaan, ja sarake *Tila* kertoo, onko valinta lukittu vai vielä selvitettävä ennen toteutusvaihetta.

| Teknologia | Selite – mihin ominaisuuksiin tai toimintoihin sitä tarvitaan | FR | Tila |
| :--- | :--- | :--- | :--- |
| **Oma lohkoeditori + `@dnd-kit`** (tekstin muotoiluun arvioidaan TipTap-tyyppinen rich-text-editori) | Kurssinhallinnan sisältöeditori: oppitunnin lohkojen lisäys, poisto ja järjestys sekä tekstin muotoilu keskimmäisessä muokkausalueessa | FR-28 | Selvitys kesken |
| **Pydantic-skeema** (laajeneva) | Editorin tila- ja validointivastaukset: lähdeviitteiden, kieliversioiden ja lohkotyyppien tarkistus samalla mallilla hubissa ja appissa | FR-28, FR-29, FR-31 | Valittu perusta |
| **JWT-istunnot tai Auth.js** | Käyttäjätilit, kirjautuminen ja roolipohjainen käyttöoikeus (oppija / kouluttaja / ylläpitäjä) – vaihtoehdoista päätetään ennen Versio 3.0:n hallintatoimintoja | FR-14, FR-17, FR-18, FR-20 | Avoin päätös |
| **Azure Blob Storage** | Kuvien, videoiden ja dokumenttien tallennus ja tarjoilu oppitunneissa; latausten tiedostotyyppien ja koon validointi | FR-25, FR-30 | Suunta valittu |
| **PostgreSQL-metatiedot** (Blob-tallennuksen rinnalla) | Media- ja linkkikirjasto: aineiston uudelleenkäyttö, alt-tekstit, linkkien tila ja rikkinäisten linkkien tarkistus | FR-30 | Suunta valittu |
| **Whisper** (faster-whisper itsehostattuna tai ASR-API) **+ VTT/SRT-kirjasto** | Videoiden (esim. YouTube-linkkien) äänen litterointi tekstiksi ja tekstityksiksi sekä Teams/Zoom-litterointien käsittely | FR-26, FR-27, FR-32 | Selvitys kesken (todo) |
| **Segmenttieditori** (oma frontend-komponentti) | Litteroinnin korjaus segmenteittäin puhujatunnisteineen; valittujen segmenttien vienti oppitunnin lohkoiksi TXT/SRT/VTT-muodoissa | FR-32 | Suunta valittu |
| **FastAPI BackgroundTasks → jono** (esim. Azure Queue) | Pitkien töiden (litterointi, AI-luonti) suoritus taustalla niin, etteivät käyttäjäpyynnöt esty | FR-16, FR-26 | Vaiheittainen |
| **Toimittajaneutraali AI-asiakaspalikka** | AI-professorin kurssin luonti ja AI-avusteiset harjoitukset sekä osaamiskokeet; promptit versioidaan hubin `promptit/`-kansiossa, käyttäjän oma avain opt-in -periaatteella | FR-16, FR-21, FR-13 | Suunta valittu |
| **PostgreSQL full-text-haku** (tsvector) | Kurssien julkinen haku ja suodatus pääkategorian, tagien, kurssikielen ja tason mukaan; erillinen hakupalvelu (esim. Meilisearch) vasta skaalaustarpeessa | FR-22 | Suunta valittu |
| **Stripe / Stripe Connect** | Hinnoittelupaketit ja tilaukset sekä Creator-kurssien myynti alustan kautta (komissio 15 %); webhookit tilausten tilan ylläpitoon | FR-23 | Valittu liiketoimintasuunnitelmassa |
| **Azure Communication Services tai SMTP** | Sähköpostikutsut ja ilmoitukset opettajan työpöydän osallistujahallinnassa | FR-17 | Avoin päätös |
| **Azure Functions** (managed identity) | Wake-on-Visit: virtuaalikoneen herätys profiilisivun linkistä ja terveystarkistus `GET /api/health` | FR-24 | Suunta valittu |
| **Azure Monitor / Application Insights + OpenTelemetry** | Lokitus, metriikat ja virheiden havaittavuus tuotannossa; OpenTelemetry-kirjastot ovat jo backendin riippuvuuksissa | NFR | Vaiheittainen |

---

## 5. Avoimet teknologia-päätökset ennen toteutusta

Seuraavat valinnat tehdään ennen kyseisten ominaisuuksien toteutusvaihetta, käytännön selvityksellä ja pienellä demolla:

1. **Kirjautumistekniikka** (FR-14): JWT backendissä vs. Auth.js frontendissä – kumpi tukee rooleja ja ryhmärajauksia (FR-17, FR-20) yksinkertaisimmin.
2. **Puheentunnistuksen toteutus** (FR-26): itsehostattu Whisper vs. API; vaikutus kustannuksiin (0 € -periaate), nopeuteen ja suomen kielen tarkkuuteen. Selvitys on jo TODO-listalla.
3. **Rich-text-editorin laajuus** (FR-28): riittääkö pelkkä lohkolista ja muotoilupainikkeet, vai tarvitaanko WYSIWYG-editori (TipTap)? Lähtökohtana on kevyt lohkoeditori samaan tapaan kuin nykyinen renderöinti.
4. **Taustajono** (FR-16, FR-26): BackgroundTasks riittää demovaiheessa; jonon tarve arvioidaan litterointien ja AI-luonnin kuormasta.
5. **Sähköposti** (FR-17): Azure Communication Services vs. ulkoinen SMTP-palvelu osallistujakutsuihin.

