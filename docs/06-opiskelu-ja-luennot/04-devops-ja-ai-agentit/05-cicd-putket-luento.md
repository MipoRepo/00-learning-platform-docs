# Luento 4.5: GitHub Actions, GitLab CI/CD & automaattiset putket

* **Moduuli:** 4. DevOps, testiautomaatio ja AI
* **Liittyy sovelluksen osaan:** F7-vaiheessa aloitettu `.github/workflows/e2e.yml`-työnkulku, backendin `pytest`-testit, frontendin lint-, typecheck- ja build-tarkastukset sekä tuleva pilvijulkaisu.
* **Edellytys:** Luennot 4.3 (Playwright) ja 4.4 (Robot Framework), `pytest`-perusteet luvusta 2.2 sekä Gitin peruskomennot luvusta 1.1.

---

## 1. Johdanto: Miksi testit pitää ajaa automaattisesti?

Edellisissä luvuissa olemme rakentaneet kolme testikerrosta: backendin `pytest`-testit, frontendin Playwright E2E -testit ja työkaluriippumattoman kuvan Robot Frameworkista. Kaikki toimivat, kun ne ajetaan käsin kehittäjän koneella.

Käsin ajaminen on kuitenkin altis inhimillisille virheille. Kiireessä testit jäävät ajamatta, väärä komento unohtuu tai testi ajetaan väärässä ympäristössä. Pahimmassa tapauksessa rikkinäinen muutos päätyy `main`-haaraan ja siitä eteenpäin julkaisuun, koska kukaan ei huomannut ajaa tarkistuksia.

**CI** (*Continuous Integration*) tarkoittaa käytäntöä, jossa jokainen muutos yhdistetään päähaaraan automaattisten tarkistusten kautta. Kun kehittäjä avaa pull requestin tai puskaa commitin, palvelin ottaa muutoksen, asentaa riippuvuudet, ajaa testit ja kertoo tuloksen. Jos jokin hajoaa, se huomataan minuuteissa eikä viikkoja myöhemmin.

**CD** voi tarkoittaa kahta asiaa. *Continuous Delivery* tarkoittaa, että jokainen hyväksytty muutos on valmis julkaistavaksi yhdellä napinpainalluksella. *Continuous Deployment* vie muutoksen automaattisesti tuotantoon asti. Tässä projektissa tavoitteena on ensin Continuous Delivery: putki rakentaa ja testaa, mutta tuotantoon vieminen vaatii vielä erillisen päätöksen.

Tässä luennossa opimme, miten putki rakennetaan GitHub Actionsilla ja miten sama ajatus toteutetaan GitLab CI/CD:llä. Molemmat ovat nykyaikaisia, ilmaisilla tasoillaan tähän projektiin riittäviä työkaluja.

---

## 2. CI/CD-putken rakenne

Putki koostuu vaiheista, jotka etenevät järjestyksessä. Jos jokin vaihe epäonnistuu, seuraavia ei ajeta. Tämä säästää aikaa ja antaa nopean palautteen.

```mermaid
graph LR
    A["git push / pull request"] --> B["Riippuvuuksien asennus"]
    B --> C["Lint & typecheck"]
    C --> D["Yksikkö- ja API-testit"]
    D --> E["E2E-testit"]
    E --> F["Build"]
    F --> G["Artefaktit & raportit"]
    G --> H["Julkaisu (valinnainen)"]
```

Kaaviossa on tärkeä periaate: **nopeat tarkistukset ensin**. Lint ja typecheck vievät sekunteja, `pytest` alle sekunnin ja Playwright noin kymmenen sekuntia. Build ja E2E-testit ovat hitaimpia. Kun hitain vaihe on viimeisenä, kehittäjä saa hyödyllisen virheilmoituksen nopeasti eikä odota turhaan.

Putkessa on kolme keskeistä käsitettä:

**Trigger** eli laukaisin kertoo, milloin putki ajetaan. Yleisimpiä ovat push, pull request, aikataulu ja manuaalinen käynnistys.

**Job** on itsenäinen työyksikkö, joka ajetaan yhdellä ajurilla (*runner*). Jobit voivat riippua toisistaan (`needs`), jolloin ne ajetaan järjestyksessä tai rinnakkain.

**Step** on yksittäinen komento jobin sisällä. Askelmat ajetaan samassa ympäristössä peräkkäin, ja ne jakavat työhakemiston.

---

## 3. GitHub Actions: käsitteet ja rakenne

GitHub Actions on GitHubin sisäänrakennettu CI/CD-palvelu. Työnkulut ovat YAML-tiedostoja repositorion `.github/workflows/`-kansiossa. Jokainen tiedosto on yksi työnkulku.

Tärkeimmät käsitteet:

| Käsite | Merkitys |
| :--- | :--- |
| Workflow | Yksi YAML-tiedosto, esimerkiksi `e2e.yml` |
| Event | Laukaisin, esimerkiksi `push` tai `pull_request` |
| Job | Itsenäinen tehtävä, joka ajetaan runnerilla |
| Step | Yksittäinen komento tai valmis action |
| Action | Uudelleenkäytettävä toiminto, esimerkiksi `actions/checkout` |
| Runner | Virtuaalikone, joka suorittaa jobin |
| Artifact | Tiedosto, joka tallennetaan ajon jälkeen |
| Secret | Salainen arvo, jota ei näytetä lokeissa |
| Matrix | Sama job usealla eri parametriyhdistelmällä |

Työnkulun perusrunko näyttää tältä:

    name: CI

    on:
        push:
            branches: [main]
        pull_request:

    permissions:
        contents: read

    jobs:
        test:
            runs-on: ubuntu-latest
            steps:
                - uses: actions/checkout@v4
                - run: echo "Tämä on ensimmäinen askel"

`on`-lohko kertoo laukaisimet. `permissions` rajaa automaattisen tokenin oikeudet. `runs-on` valitsee käyttöjärjestelmän. `steps`-lista ajetaan ylhäältä alas.

---

## 4. Ensimmäinen työnkulku tälle projektille

Rakennetaan putki, joka tarkistaa sekä backendin että frontendin. Tavoitteena on, että yksi pull request ei voi mennä läpi, jos testit, lint tai build epäonnistuvat.

    name: CI

    on:
        push:
            branches: [main]
        pull_request:

    permissions:
        contents: read

    concurrency:
        group: ci-${{ github.ref }}
        cancel-in-progress: true

    jobs:
        backend:
            name: Backend tests
            runs-on: ubuntu-latest
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-python@v5
                  with:
                      python-version: "3.11"
                      cache: pip
                      cache-dependency-path: backend/requirements.txt
                - run: pip install -r backend/requirements.txt
                - run: python -m pytest backend/tests -q

        frontend:
            name: Frontend checks
            runs-on: ubuntu-latest
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-node@v4
                  with:
                      node-version: 22
                      cache: npm
                      cache-dependency-path: frontend/package-lock.json
                - run: npm ci
                  working-directory: frontend
                - run: npm run lint
                  working-directory: frontend
                - run: npm run typecheck
                  working-directory: frontend
                - run: npm run build
                  working-directory: frontend
                  env:
                      NEXT_PUBLIC_API_BASE_URL: http://localhost:8100

Jobit `backend` ja `frontend` ajetaan rinnakkain, koska kummallakaan ei ole `needs`-riippuvuutta. Tämä lyhentää kokonaisaikaa.

`concurrency`-asetus peruu vanhan ajon, jos samaan haaraan tulee uusi commit. Näin vältytään siltä, että vanhentunut ajo kuluttaa runner-aikaa ja tuottaa harhaanjohtavan tuloksen.

`cache`-asetus tallentaa pip- ja npm-välimuistin. Ilman sitä riippuvuudet asennetaan joka ajossa uudelleen. Välimuisti ei ole pakollinen, mutta se nopeuttaa putkea merkittävästi.

Huomaa, että build tarvitsee `NEXT_PUBLIC_API_BASE_URL`-ympäristömuuttujan, koska Next.js upottaa sen koodiin build-vaiheessa. Tässä se osoittaa paikalliseen backend-porttiin, koska build ei tee oikeita verkkopyyntöjä.

---

## 5. Riippuvuudet, välimuisti ja artefaktit

### Riippuvuuksien asennus

Pythonissa käytetään `pip install -r requirements.txt`. Nodessa käytetään `npm ci`-komentoa, ei `npm install`-komentoa. Ero on tärkeä: `npm ci` asentaa täsmälleen `package-lock.json`-tiedoston mukaiset versiot ja epäonnistuu, jos lock-tiedosto ja `package.json` ovat ristiriidassa. Se on CI-ympäristössä toivottu ominaisuus, koska se tekee asennuksesta toistettavan.

### Välimuisti

GitHub Actionsissa välimuisti määritellään `setup-*`-actionin `cache`-asetuksella. Avaimena toimii yleensä lock-tiedoston tiiviste. Kun riippuvuudet eivät muutu, välimuisti osuu ja asennus on nopea.

GitLabissa vastaava tehdään `cache:`-lohkolla:

    cache:
        key:
            files:
                - frontend/package-lock.json
        paths:
            - frontend/node_modules/

### Artefaktit

Artefaktit ovat tiedostoja, jotka säilytetään ajon jälkeen. Niitä ovat esimerkiksi testiraportit, kuvakaappaukset ja build-tuotteet. Ilman artefakteja epäonnistuneen ajon tiedot katoavat, kun runner sammuu.

    - uses: actions/upload-artifact@v4
      if: always()
      with:
          name: playwright-report
          path: frontend/playwright-report/
          retention-days: 7

`if: always()` on tässä ratkaiseva. Ilman sitä artefakti ladataan vain onnistuneesta ajosta — juuri silloin kun sitä vähiten tarvitaan.

---

## 6. Salaisuudet, ympäristömuuttujat ja oikeudet

CI-putkessa käsitellään usein salaisuuksia: API-avaimia, tietokannan salasanoja ja julkaisutunnuksia. Niitä ei koskaan kirjoiteta repositorioon eikä työnkulun YAML-tiedostoon.

GitHubissa salaisuudet tallennetaan repositorion asetuksiin kohtaan **Settings → Secrets and variables → Actions**. Työnkulussa niihin viitataan `secrets`-kontekstilla:

    env:
        DATABASE_URL: ${{ secrets.DATABASE_URL }}

GitLabissa vastaava on **Settings → CI/CD → Variables**. Muuttuja merkitään *Protected*-valinnalla, jos se saa näkyä vain suojatuissa haaroissa, ja *Masked*-valinnalla, jos arvo pitää piilottaa lokeista.

Salaisuuksien lisäksi on hyvä noudattaa **vähimmän oikeuden periaatetta** (*Least Privilege*). GitHub Actionsin tokenilla on oletuksena laajat oikeudet. Siksi työnkulun alkuun kannattaa kirjoittaa:

    permissions:
        contents: read

Jos työnkulku tarvitsee enemmän oikeuksia, ne annetaan vain sille jobille, joka niitä tarvitsee. Esimerkiksi pull requestin kommentointi vaatii `pull-requests: write` -oikeuden, mutta testijob ei tarvitse sitä mihinkään.

Kolmas turvallisuusasia on **actionien versiointi**. `actions/checkout@v4` on turvallisempi kuin `actions/checkout@main`, koska `v4`-tunniste ei muutu ilman uutta julkaisua. Kaikkein tiukin vaihtoehto on kiinnittää actionin commit-tiivisteeseen, mutta se vaatii aktiivista ylläpitoa.

---

## 7. Matrix, riippuvuudet ja rinnakkaisuus

Jos sovellusta pitää testata usealla Node- tai Python-versiolla, käytetään **matrix**-strategiaa. Se luo jokaisesta yhdistelmästä oman jobin.

    jobs:
        backend:
            runs-on: ubuntu-latest
            strategy:
                fail-fast: false
                matrix:
                    python-version: ["3.11", "3.12"]
            steps:
                - uses: actions/checkout@v4
                - uses: actions/setup-python@v5
                  with:
                      python-version: ${{ matrix.python-version }}
                - run: pip install -r backend/requirements.txt
                - run: python -m pytest backend/tests -q

`fail-fast: false` tarkoittaa, että yhden version epäonnistuminen ei peru muita. Se on hyödyllistä, koska haluamme tietää, toimiiko sovellus kaikilla versioilla.

Matrix kasvattaa runner-aikojen määrää. Ilmaisella tasolla kannattaa testata vain ne versiot, joita oikeasti tuetaan. Tässä projektissa Python 3.11 ja Node 22 riittävät.

Jobien väliset riippuvuudet määritellään `needs`-avainsanalla:

    deploy:
        needs: [backend, frontend]
        if: github.ref == 'refs/heads/main'
        runs-on: ubuntu-latest
        steps:
            - run: echo "Julkaistaan vasta kun testit ovat läpi"

Näin julkaisu ei voi alkaa ennen kuin testit ovat onnistuneet.

---

## 8. GitLab CI/CD: sama ajatus eri syntaksilla

GitLab CI/CD käyttää `.gitlab-ci.yml`-tiedostoa repositorion juuressa. Käsitteet ovat samat, mutta nimet eroavat hieman.

| GitHub Actions | GitLab CI/CD |
| :--- | :--- |
| Workflow | Pipeline |
| Job | Job |
| Step | Script-rivi |
| Runner | Runner |
| Secret | CI/CD Variable |
| Artifact | Artifact |
| Matrix | Parallel matrix |
| Environment | Environment |

Alla on vastaava putki GitLab-muodossa:

    stages:
        - test
        - build

    variables:
        PIP_CACHE_DIR: "$CI_PROJECT_DIR/.cache/pip"

    default:
        image: python:3.11

    backend:
        stage: test
        cache:
            key:
                files:
                    - backend/requirements.txt
            paths:
                - .cache/pip
        script:
            - pip install -r backend/requirements.txt
            - python -m pytest backend/tests -q
        artifacts:
            when: always
            reports:
                junit: backend/test-results.xml

    frontend:
        stage: test
        image: node:22
        cache:
            key:
                files:
                    - frontend/package-lock.json
            paths:
                - frontend/node_modules/
        script:
            - cd frontend
            - npm ci
            - npm run lint
            - npm run typecheck
            - npm run build
        artifacts:
            when: always
            paths:
                - frontend/playwright-report/

    deploy:
        stage: build
        rules:
            - if: '$CI_COMMIT_BRANCH == "main"'
        script:
            - echo "Julkaisu tehdään myöhemmin"

GitLabissa `stages` määrittelee järjestyksen. Saman stageen kuuluvat jobit ajetaan rinnakkain. `rules` korvaa vanhan `only`/`except`-syntaksin ja mahdollistaa ehtojen kirjoittamisen selkeästi.

`artifacts.reports.junit` on hyödyllinen, koska GitLab osaa näyttää JUnit-muotoiset testitulokset suoraan merge requestin yhteenvedossa. Sama idea toimii GitHubissa, jos testitulokset julkaistaan erillisellä actionilla.

---

## 9. Pull request -putki ja branch protection

CI:n arvo syntyy vasta, kun se estää rikkinäisen muutoksen yhdistämisen. Pelkkä testien ajaminen ei riitä, jos kukaan ei katso tulosta.

GitHubissa tämä tehdään **branch protection** -säännöillä. `main`-haaralle voidaan asettaa vaatimukset:

1. Pull request vaaditaan ennen yhdistämistä.
2. Vähintään yksi hyväksyntä vaaditaan.
3. CI-putken pitää mennä läpi ennen yhdistämistä.
4. Vanhentuneet hyväksynnät perutaan, kun uusi commit tulee.
5. Suora push `main`-haaraan estetään.

GitLabissa vastaava ominaisuus on **merge request approvals** ja **protected branches**. Molemmissa ideana on, että päähaara on aina testattu ja hyväksytty.

Pull request -putkessa on yksi turvallisuusriski: forkista tuleva pull request voi muokata työnkulun tiedostoa ja yrittää varastaa salaisuuksia. GitHub ei oletuksena anna fork-pull requestille salaisuuksia, ja `pull_request_target`-tapahtumaa pitää käyttää erittäin varoen. Tässä projektissa riittää tavallinen `pull_request`-tapahtuma ja `contents: read` -oikeus.

---

## 10. Julkaisuputki ja ympäristöt

Kun testit menevät läpi, seuraava askel on julkaisu. Julkaisu voi tapahtua kolmelle tasolle:

| Ympäristö | Tarkoitus | Tyypillinen laukaisin |
| :--- | :--- | :--- |
| Preview | Jokaisen pull requestin esikatselu | Pull request |
| Staging | Testaus ennen tuotantoa | `main`-haaran push |
| Production | Oikeat käyttäjät | Manuaalinen hyväksyntä |

GitHub Actionsissa ympäristöt määritellään `environment`-avainsanalla. Ympäristöön voi liittää hyväksyntävaatimuksen, jolloin julkaisu odottaa ihmisen kuittausta.

    deploy:
        needs: [backend, frontend]
        if: github.ref == 'refs/heads/main'
        runs-on: ubuntu-latest
        environment:
            name: production
            url: https://example.com
        steps:
            - run: echo "Julkaise tähän"

Tässä projektissa varsinainen pilvijulkaisu on vielä tekemättä. Suunnitelma on viedä frontend Verceliin ja backend Renderiin tai vastaavaan ilmaiseen palveluun. F9.4 valmisteli tätä paketoimalla backendin Docker-kuvaksi ja lisäämällä savutestin, jonka CI ajaa käynnistettyä konttia vasten. Silloin putki voi julkaista preview-version jokaisesta pull requestista ja tuotantoversion vasta hyväksynnän jälkeen.

Julkaisuun liittyy aina **rollback**-suunnitelma. Jos uusi versio rikkoo sovelluksen, pitää pystyä palaamaan edelliseen. Yksinkertaisin tapa on säilyttää edellinen onnistunut build artefaktina ja dokumentoida, miten se otetaan uudelleen käyttöön.

---

## 11. Kustannukset ja ilmaiset tasot

Projektin tavoite on 0 euron infrastruktuuri. CI/CD onnistuu ilmaisilla tasoilla, mutta rajoitukset pitää tuntea.

GitHub Actionsin ilmainen taso tarjoaa julkisille repositorioille rajattoman määrän minuutteja ja yksityisille repositorioille kiinteän kuukausikiintiön. Tässä projektissa työnkulut ovat kevyitä: `pytest` vie alle sekunnin, Playwright noin kymmenen sekuntia ja build alle minuutin. Kuukausikiintiö riittää hyvin kehitykseen.

GitLabin ilmainen taso sisältää rajatun määrän laskenta-aikaa kuukaudessa. Myös siellä kevyet testiajot mahtuvat hyvin ilmaiseen tasoon.

Kustannusten hallinnan periaatteet:

1. Älä aja raskaita testejä jokaisesta commitista, jos kevyempi tarkistus riittää.
2. Käytä `concurrency`-asetusta peruuttamaan vanhentuneet ajot.
3. Käytä välimuistia riippuvuuksille.
4. Rajoita matrix vain tuettuihin versioihin.
5. Aseta artefakteille säilytysaika, esimerkiksi 7 päivää.

Nämä eivät ole pelkästään kustannuskysymyksiä. Nopea putki antaa nopeampaa palautetta, ja nopea palaute parantaa kehityksen laatua.

---

## 12. Putken debuggaaminen

CI-putken epäonnistuminen voi johtua kolmesta asiasta: koodi on rikki, ympäristö eroaa paikallisesta tai putken konfiguraatio on väärin.

**Koodi on rikki.** Tämä on helpoin tapaus. Aja sama komento paikallisesti ja korjaa virhe. Jos paikallisesti menee läpi mutta CI:ssä ei, siirry seuraavaan kohtaan.

**Ympäristö eroaa.** Yleisiä syitä ovat eri Python- tai Node-versio, puuttuva ympäristömuuttuja, eri käyttöjärjestelmä ja erilainen tiedostopolkujen kirjoitusasu. Windowsilla polut voivat toimia, mutta Linuxissa kirjainkoko on merkitsevä. Siksi CI:ssä kannattaa käyttää samoja versioita kuin tuotannossa.

**Konfiguraatio on väärin.** YAML on tarkka syntaksista: sisennykset, kaksoispisteet ja lainausmerkit. Hyvä tapa debugata on ajaa työnkulku manuaalisesti `workflow_dispatch`-laukaisimella ja lisätä väliaikaisia `echo`-askelia, jotka tulostavat ympäristön tiedot.

GitHub Actionsissa lokit näkyvät jokaisen jobin ja stepin alta. Epäonnistunut step näytetään punaisella, ja siitä voi avata tarkemman lokin. GitLabissa vastaava näkymä on jobin **Trace**-välilehti.

Hyödyllisiä komentoja paikalliseen testaukseen:

    act -j backend
    gitlab-runner exec shell backend

`act` on työkalu, joka ajaa GitHub Actions -työnkulkuja paikallisesti Dockerissa. Se ei ole täydellinen, mutta auttaa nopeassa kokeilussa. GitLabissa vastaava paikallinen ajo on rajoitetumpi: vanhemmissa Runner-versioissa oli `exec`-komento, mutta uusimmissa se on poistettu. GitLabin CI Lint-työkalu auttaa vähintään syntaksin tarkistamisessa.

---

## 13. Parhaat käytännöt

Hyvä CI/CD-putki on nopea, luotettava ja ymmärrettävä. Seuraavat periaatteet auttavat.

1. Pidä putki nopeana. Alle kymmenen minuutin putki on hyvä; yli puolen tunnin putki jää helposti huomiotta.
2. Aja nopeat tarkistukset ensin ja hitaimmat viimeisenä.
3. Käytä välimuistia, mutta älä luota siihen sokeasti. Välimuistin pitää pystyä mitätöitymään, kun riippuvuudet muuttuvat.
4. Tallenna raportit ja artefaktit myös epäonnistuneista ajoista.
5. Älä koskaan tulosta salaisuuksia lokiin.
6. Rajoita tokenin oikeudet minimiin.
7. Käytä `concurrency`-asetusta, jotta vanhat ajot peruuntuvat.
8. Testaa putki itse. Riko tarkoituksella testi ja varmista, että putki epäonnistuu.
9. Pidä työnkulut pieninä. Yksi valtava tiedosto on vaikea ylläpitää; useampi pieni työnkulku on selkeämpi.
10. Dokumentoi, mitä putki tekee ja miten sen saa ajettua uudelleen.

Viimeinen kohta on tärkeä siksi, että CI on osa projektin infrastruktuuria. Jos vain yksi henkilö ymmärtää putken, se on riski. Hyvä putki on sellainen, jonka uusi kehittäjä voi lukea ja ymmärtää.

---

## 14. Yhteenveto

Tässä luennossa opimme seuraavat asiat:

1. CI tarkoittaa automaattista tarkistusta jokaiselle muutokselle; CD tarkoittaa valmiutta julkaista tai automaattista julkaisua.
2. Putki koostuu laukaisimesta, jobeista ja askeleista.
3. GitHub Actionsissa työnkulku on YAML-tiedosto `.github/workflows/`-kansiossa.
4. GitLab CI/CD käyttää `.gitlab-ci.yml`-tiedostoa ja stage-jakoa.
5. Välimuisti nopeuttaa asennuksia, artefaktit säilyttävät raportit.
6. Salaisuudet pidetään poissa repositoriosta ja tokenin oikeudet rajataan.
7. Branch protection ja pakolliset tarkistukset estävät rikkinäisen koodin yhdistämisen.
8. Julkaisu voidaan jakaa preview-, staging- ja production-ympäristöihin.
9. Ilmaiset tasot riittävät tähän projektiin, kun putki pidetään kevyenä.
10. Putkea pitää debugata kuin mitä tahansa koodia: lue lokit, toista paikallisesti ja korjaa syy, ei oire.

---

## 15. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Mitä eroa on CI:llä ja CD:llä?

**Mallivastaus:** CI (*Continuous Integration*) tarkoittaa, että jokainen muutos yhdistetään päähaaraan automaattisten tarkistusten kautta. CD tarkoittaa joko *Continuous Delivery* -mallia, jossa muutos on aina valmis julkaistavaksi, tai *Continuous Deployment* -mallia, jossa muutos viedään automaattisesti tuotantoon. Tässä projektissa tavoitellaan ensin Continuous Delivery -mallia, koska tuotantojulkaisu vaatii vielä erillisen päätöksen.

### Kysymys 2: Mitä eroa on jobilla ja stepillä?

**Mallivastaus:** Job on itsenäinen työyksikkö, joka ajetaan omalla runnerillaan. Step on yksittäinen komento jobin sisällä. Samaan jobiin kuuluvat stepit ajetaan samassa ympäristössä peräkkäin ja ne jakavat työhakemiston. Eri jobit voivat ajautua rinnakkain ja ne voivat riippua toisistaan `needs`-avainsanalla.

### Kysymys 3: Miksi `npm ci` on parempi kuin `npm install` CI-ympäristössä?

**Mallivastaus:** Koska `npm ci` asentaa täsmälleen `package-lock.json`-tiedoston mukaiset versiot eikä muuta lock-tiedostoa. Se epäonnistuu, jos lock-tiedosto ja `package.json` ovat ristiriidassa. Tämä tekee asennuksesta toistettavan: sama commit tuottaa samat riippuvuudet jokaisessa ajossa. `npm install` voi päivittää riippuvuuksia ja aiheuttaa eroja ympäristöjen välillä.

### Kysymys 4: Miksi artefaktit pitää tallentaa myös epäonnistuneesta ajosta?

**Mallivastaus:** Koska epäonnistuneen ajon raportit ja kuvakaappaukset ovat juuri niitä tietoja, joita tarvitaan vian selvittämiseen. Jos artefaktit tallennetaan vain onnistuneesta ajosta, epäonnistumisen jälkeen ei ole mitään, mitä tutkia. Siksi käytetään `if: always()` -ehtoa.

### Kysymys 5: Mitä `concurrency`-asetus tekee?

**Mallivastaus:** Se rajaa samanaikaisia ajoja samaan ryhmään. Kun samaan haaraan tulee uusi commit, vanha ajo voidaan peruuttaa, koska se tuottaisi vanhentuneen tuloksen. Tämä säästää runner-aikaa ja antaa kehittäjälle nopeammin tuoreen tuloksen.

### Kysymys 6: Miksi salaisuuksia ei saa kirjoittaa YAML-tiedostoon?

**Mallivastaus:** Koska repositorioon kirjoitettu salaisuus on kaikkien repositorion lukijoiden nähtävissä ja jää historiaan, vaikka se myöhemmin poistettaisiin. Salaisuudet tallennetaan erilliseen salaisuuksien hallintaan, josta ne injektoidaan ympäristömuuttujina ajon aikana. Lisäksi lokit pitää suunnitella niin, etteivät ne tulosta salaisuuksia vahingossa.

### Kysymys 7: Mitä hyötyä branch protection -säännöistä on?

**Mallivastaus:** Ne estävät rikkinäisen tai hyväksymättömän koodin päätymisen päähaaraan. Kun `main`-haaralle vaaditaan pull request, hyväksyntä ja läpimennyt CI-putki, päähaara pysyy aina testattuna. Tämä tekee julkaisuista turvallisempia ja helpottaa virheiden jäljittämistä, koska jokainen muutos on käynyt läpi saman prosessin.

### Kysymys 8: Miksi nopeat tarkistukset kannattaa ajaa ennen hitaita?

**Mallivastaus:** Koska kehittäjä saa hyödyllisen virheilmoituksen nopeasti. Lint- ja typecheck-virheet havaitaan sekunneissa, kun taas E2E-testit ja build vievät minuutteja. Kun nopeat tarkistukset ovat ensin, turhaa odotusta ei synny. Samalla säästetään runner-aikaa, koska hitaita vaiheita ei ajeta ollenkaan, jos nopea vaihe epäonnistuu.

### Kysymys 9: Mitä eroa on GitHub Actionsin ja GitLab CI/CD:n peruskäsitteillä?

**Mallivastaus:** Ajatus on sama, mutta nimet eroavat. GitHubissa on workflow, job, step ja runner; GitLabissa on pipeline, job, script ja runner. GitHubissa laukaisimet määritellään `on`-lohkossa, GitLabissa `rules`-ehdoilla. Molemmissa on välimuisti, artefaktit, salaisuudet ja ympäristöt. Kun yhden oppii, toisen oppii nopeasti.

### Kysymys 10: Miten putki kannattaa jakaa preview-, staging- ja production-ympäristöihin?

**Mallivastaus:** Preview-ympäristö syntyy jokaisesta pull requestista ja mahdollistaa muutoksen katselun ennen yhdistämistä. Staging on `main`-haaran testiympäristö, jossa voidaan ajaa laajemmat testit. Production on oikea tuotantoympäristö, johon julkaisu tapahtuu vasta hyväksynnän jälkeen. Tämä porrastus vähentää riskiä ja antaa mahdollisuuden havaita ongelmat ennen käyttäjiä.

### Kysymys 11: Mitä riskejä suuriin matrix-strategioihin liittyy?

**Mallivastaus:** Jokainen matrix-yhdistelmä on oma job, joka kuluttaa runner-aikaa. Jos versioita ja käyttöjärjestelmiä on paljon, putki hidastuu ja kustannukset kasvavat. Siksi kannattaa testata vain ne versiot, joita oikeasti tuetaan. `fail-fast: false` on hyödyllinen, jos halutaan tietää kaikkien versioiden tila, mutta sekin lisää ajoaikaa.

### Kysymys 12: Mitä seuraavaksi kannattaa tehdä tämän projektin CI/CD-putkelle?

**Mallivastaus:** Seuraavaksi kannattaa yhdistää nykyinen E2E-työnkulku ja `pytest`-testit samaan CI-putkeen, lisätä branch protection `main`-haaralle ja varmistaa, että pull request ei voi mennä läpi ilman läpimennyttä putkea. Tämän jälkeen voidaan rakentaa preview-julkaisu ja suunnitella tuotantojulkaisu ilmaisilla palveluilla. Lopuksi putken toimivuus testataan rikkomalla testi tarkoituksella.

---

## 16. Seuraava askel

CI/CD:n perusta on nyt hallussa: tiedämme, miten putki rakennetaan, miten salaisuudet ja oikeudet hoidetaan ja miten julkaisu porrastetaan. Seuraavaksi siirrymme takaisin projektityöhön ja laadimme vaiheen F8 toteutussuunnitelman, jossa nykyinen E2E-työnkulku laajennetaan koko projektin CI-putkeksi.

Sitä ennen on hyvä pitää pieni tarkastuspiste ja varmistaa, että tämän luennon käsitteet ovat hallussa.
