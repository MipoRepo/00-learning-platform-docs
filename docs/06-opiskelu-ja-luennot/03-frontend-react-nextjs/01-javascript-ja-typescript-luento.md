# Luento 3.1: JavaScript & TypeScript

* **Moduuli:** 3. Frontend (Next.js, React & TypeScript)
* **Liittyy sovelluksen osaan:** Käyttöliittymän sovelluslogiikka, API-vastausten tyypitys, kurssi- ja oppituntitietojen käsittely sekä edistymisen näyttäminen.
* **Edellytys:** Luennot 1.2 (JSON & REST API) ja 2.2 (REST-päätepisteet, tiedostonkäsittely & `pytest`). Backend v0.2.0 toimii osoitteessa `http://localhost:8000`.

---

## 1. Johdanto: Miksi frontend alkaa JavaScriptistä ja TypeScriptistä?

Backend on nyt valmis ensimmäiseen versioonsa. Se osaa listata kurssit, hakea yksittäisen oppitunnin kielivalinnalla ja tallentaa käyttäjän edistymisen tiedostoon `data/progress.json`. Seuraava suuri askel on rakentaa käyttöliittymä, jonka kautta opiskelija voi selata kursseja, lukea oppitunteja ja merkitä niitä suoritetuiksi.

Selain ei kuitenkaan ymmärrä Pythonia eikä Reactia. Selain ymmärtää **JavaScriptiä**. React, Next.js ja Tailwind CSS ovat työkaluja, jotka tuottavat tai käyttävät JavaScriptiä. Siksi frontendin opiskelu alkaa kielen perusteista, ei suoraan komponenteista.

**TypeScript** on JavaScriptin laajennus, joka lisää kieleen staattiset tyypit. TypeScript käännetään ennen suoritusta tavalliseksi JavaScriptiksi, jota selain osaa ajaa. Tyypit eivät siis jää elämään selaimessa, mutta ne auttavat meitä löytämään virheet jo ennen kuin sovellus avataan selaimessa.

Tässä luennossa opimme juuri sen verran JavaScriptiä ja TypeScriptiä, että pystymme seuraavassa moduulissa rakentamaan React-komponentteja ja myöhemmin kutsumaan omaa FastAPI-backendiamme tyyppiturvallisesti.

### Mitä tässä luennossa opitaan?

1. JavaScriptin perusrakenteet: muuttujat, funktiot, objektit, taulukot ja moduulit.
2. Asynkroninen ohjelmointi: `Promise`, `async`/`await` ja `fetch`.
3. TypeScriptin tyypit, `interface`- ja `type`-määrittelyt sekä tyypin kaventaminen.
4. API-vastausten tyypittäminen backendin Pydantic-skeemojen mukaisesti.
5. Tyyppiturvallisen `fetch`-apufunktion rakentaminen.
6. Yleisimpien virheiden välttäminen ja hyvät käytännöt.

### Miten palaset liittyvät toisiinsa?

```mermaid
flowchart LR
    "Kehittäjä kirjoittaa TypeScriptiä" -->|"tsc-kääntäjä tai Next.js build"| "JavaScript selaimelle"
    "JavaScript selaimelle" -->|"fetch GET /api/courses"| "FastAPI (localhost:8000)"
    "FastAPI (localhost:8000)" -->|"JSON-vastaus"| "JavaScript selaimelle"
    "JavaScript selaimelle" -->|"React renderöi"| "Käyttöliittymä"
    "Käyttöliittymä" -->|"Käyttäjän toiminto"| "JavaScript selaimelle"
```

Kuvasta näkee tärkeän ajatuksen: TypeScript on **kehitysaikainen työkalu**, mutta selaimessa pyörii aina JavaScriptiä. Backend puolestaan puhuu selaimen kanssa JSONia HTTP-pyyntöjen yli.

---

## 2. JavaScriptin perusteet

### 2.1 Missä JavaScript suoritetaan?

JavaScript syntyi selaimen kieleksi, mutta nykyään sitä ajetaan myös palvelimella **Node.js**-nimisen ajoympäristön avulla. Meidän projektissamme JavaScriptiä tarvitaan kahdessa paikassa:

1. **Selaimessa:** React-komponentit ja käyttäjän toiminnot pyörivät selaimen JavaScript-moottorissa.
2. **Kehitysympäristössä:** Next.js:n kehityspalvelin, kääntäjä ja npm-paketinhallinta pyörivät Node.js:n päällä.

Voit kokeilla JavaScriptiä ilman erillistä asennusta avaamalla selaimen kehittäjätyökalut (`F12`) ja kirjoittamalla **Console**-välilehdelle esimerkiksi `2 + 2`. Vastaus on `4`. Tämä on nopein tapa testata pieniä koodinpätkiä.

### 2.2 Muuttujat: `const`, `let` ja `var`

Muuttuja on nimetty säiliö, johon tallennetaan arvo. JavaScriptissä on kolme tapaa määritellä muuttuja, mutta nykyään käytämme vain kahta ensimmäistä.

    // const tarkoittaa, että muuttujaan ei voi sijoittaa uutta arvoa
    const courseId = "fast-english-b1-c2";

    // let tarkoittaa, että arvo voi vaihtua myöhemmin
    let completedLessons = 0;
    completedLessons = completedLessons + 1;

    // var on vanha tapa, jota ei enää suositella
    var oldStyle = "vältä tätä";

**Tärkeä nyanssi:** `const` estää vain muuttujan uudelleensijoittamisen. Se ei tee oliosta muuttumatonta. Jos `const`-muuttuja osoittaa objektiin tai taulukkoon, objektin sisältöä voi yhä muuttaa.

    const lesson = { title: "Sanajärjestys", completed: false };

    // Sallittua: objektin ominaisuuden muuttaminen
    lesson.completed = true;

    // Ei sallittua: kokonaan uuden objektin sijoittaminen muuttujaan
    // lesson = { title: "Toinen oppitunti", completed: false };

Käytännön sääntö: käytä `const` aina, kun arvo ei vaihdu. Käytä `let` vain silloin, kun arvo todella muuttuu. Näin lukija näkee yhdellä silmäyksellä, mitkä asiat ovat vakioita.

### 2.3 Perustietotyypit ja `typeof`

JavaScriptissä on seitsemän primitiivistä perustietotyyppiä: `string`, `number`, `boolean`, `null`, `undefined`, `symbol` ja `bigint`. Meille tärkeimmät niistä ovat `string`, `number`, `boolean`, `null` ja `undefined`. Lisäksi käsittelemme objektia ja taulukkoa, jotka ovat rakenteellisia tietotyyppejä.

    const title = "Fast English";        // string
    const lessonCount = 12;              // number
    const isPublished = true;            // boolean
    const missingValue = null;           // null
    let notYetAssigned;                  // undefined
    const lesson = { id: "01-01" };      // object

`typeof`-operaattori kertoo, minkä tyyppinen arvo on kyseessä.

    console.log(typeof title);        // "string"
    console.log(typeof lessonCount);  // "number"
    console.log(typeof isPublished);  // "boolean"
    console.log(typeof lesson);       // "object"
    console.log(typeof null);         // "object" – historiallinen erikoisuus

Viimeinen rivi on kuuluisa JavaScriptin erikoisuus: `typeof null` palauttaa `"object"`, vaikka `null` tarkoittaa tyhjää arvoa. Tämä on historiallinen bugi, jota ei voi enää korjata rikkomatta vanhoja sovelluksia. TypeScript auttaa tässä: se tietää, että `null` on oma tyyppinsä.

### 2.4 Merkkijonot ja mallimerkkijonot

Merkkijono (*string*) on tekstiä. Sen voi kirjoittaa lainausmerkeillä, heittomerkeillä tai niin sanotuilla **mallimerkkijonoilla** (*template literal*), jotka käyttävät takakenoja.

    const course = "Fast English";
    const lesson = "Sanajärjestys";

    // Tavallinen yhdistäminen
    const label1 = course + " – " + lesson;

    // Mallimerkkijono: muuttujat sijoitetaan ${...}-merkinnällä
    const label2 = `${course} – ${lesson}`;

    console.log(label2); // "Fast English – Sanajärjestys"

Mallimerkkijonot ovat luettavampia erityisesti silloin, kun yhdistetään useita muuttujia tai rakennetaan URL-osoitteita.

    const courseId = "fast-english-b1-c2";
    const lessonId = "01-01";
    const url = `http://localhost:8000/api/courses/${courseId}/lessons/${lessonId}?lang=fi`;

Tavallisimpia merkkijonomenetelmiä:

    const text = "  Sanajärjestys  ";

    console.log(text.trim());              // "Sanajärjestys"
    console.log(text.trim().toLowerCase()); // "sanajärjestys"
    console.log(text.includes("järjestys")); // true
    console.log(text.split(" "));          // ["", "", "Sanajärjestys", "", ""]

### 2.5 Vertailu ja totuusarvot

JavaScriptissä on kaksi vertailuoperaattoria: `==` ja `===`. Käytämme aina kolmoisyhtäsuuruutta `===`, koska se vertaa sekä arvoa että tyyppiä ilman automaattista tyyppimuunnosta.

    console.log(1 == "1");   // true – tyyppimuunnos tehdään automaattisesti
    console.log(1 === "1");  // false – eri tyypit
    console.log(1 === 1);    // true

Kaksoisyhtäsuuruus on yksi yleisimmistä bugien lähteistä. Esimerkiksi `0 == ""` on `true`, mikä on harvoin haluttu tulos.

JavaScriptissä bizarrimpi piirre on **truthiness**: jokainen arvo voidaan tulkita todeksi tai epätodeksi. Seuraavat arvot ovat epätosia (*falsy*):

1. `false`
2. `0`
3. `-0`
4. `0n` (BigInt-nolla)
5. `""` (tyhjä merkkijono)
6. `null`
7. `undefined`
8. `NaN`

Kaikki muut arvot ovat tosia (*truthy*), myös tyhjä taulukko `[]` ja tyhjä objekti `{}`. Tämä kannattaa muistaa, kun kirjoittaa ehtolauseita.

    const lessons = [];

    if (lessons) {
        console.log("Tämä tulostuu, koska tyhjä taulukko on truthy");
    }

    if (lessons.length > 0) {
        console.log("Tämä on turvallisempi tapa tarkistaa, onko alkioita");
    }

### 2.6 Funktiot

Funktio on nimetty lohko koodia, joka voidaan suorittaa uudelleen. JavaScriptissä on kolme yleistä tapaa määritellä funktio.

    // 1. Funktiomäärittely (function declaration)
    function calculatePercentage(completed, total) {
        if (total <= 0) {
            return 0;
        }
        return Math.round((completed / total) * 1000) / 10;
    }

    // 2. Funktiolauseke (function expression)
    const calculatePercentage2 = function (completed, total) {
        return total > 0 ? Math.round((completed / total) * 1000) / 10 : 0;
    };

    // 3. Nuolifunktio (arrow function)
    const calculatePercentage3 = (completed, total) => {
        return total > 0 ? Math.round((completed / total) * 1000) / 10 : 0;
    };

Nuolifunktio on nykyaikainen ja tiivis tapa kirjoittaa funktioita. Jos funktio palauttaa yhden lausekkeen, aaltosulkeet ja `return`-sana voidaan jättää pois.

    const double = (value) => value * 2;

    console.log(double(5)); // 10

Nuolifunktioilla on myös erilainen `this`-käyttäytyminen kuin tavallisilla funktioilla. React-komponenteissa tämä tulee vastaan myöhemmin, mutta aluksi riittää tietää, että nuolifunktio ei sido omaa `this`-viitettä.

Funktioille voi antaa oletusarvoja ja vaihtelevan määrän argumentteja.

    function greet(name = "opiskelija") {
        return `Hei, ${name}!`;
    }

    console.log(greet());          // "Hei, opiskelija!"
    console.log(greet("käyttäjä")); // "Hei, käyttäjä!"

    function sum(...numbers) {
        return numbers.reduce((total, number) => total + number, 0);
    }

    console.log(sum(1, 2, 3)); // 6

### 2.7 Objektit ja taulukot

Objekti (*object*) niputtaa yhteen avain–arvo-pareja. Se vastaa JSONin objektia ja Pythonin sanakirjaa.

    const course = {
        course_id: "fast-english-b1-c2",
        title: "Fast English from B1 to C2",
        default_language: "fi",
        modules: [],
    };

    // Ominaisuuteen viitataan pisteellä
    console.log(course.title);

    // Hakasulkeilla voidaan käyttää muuttujaa avaimena
    const field = "course_id";
    console.log(course[field]);

Taulukko (*array*) on järjestetty lista arvoja. Taulukon alkioihin viitataan indeksillä, joka alkaa nollasta.

    const lessons = ["01-01", "01-02", "01-03"];

    console.log(lessons[0]);      // "01-01"
    console.log(lessons.length);  // 3

    lessons.push("01-04");        // lisää loppuun
    console.log(lessons.length);  // 4

Taulukon `push` muuttaa alkuperäistä taulukkoa. Reactissa tämä on tärkeä huomata: tilaa ei yleensä saa muuttaa suoraan, vaan siitä pitää luoda uusi kopio.

### 2.8 Destrukturointi ja spread-operaattori

**Destrukturointi** (*destructuring*) purkaa objektin tai taulukon arvoja yksittäisiksi muuttujiksi.

    const lesson = {
        lesson_id: "01-01",
        title: "Sanajärjestys",
        estimated_minutes: 30,
    };

    // Objektin destrukturointi
    const { lesson_id, title } = lesson;
    console.log(lesson_id); // "01-01"
    console.log(title);     // "Sanajärjestys"

    // Uudelleennimeäminen
    const { title: lessonTitle } = lesson;
    console.log(lessonTitle); // "Sanajärjestys"

    // Taulukon destrukturointi
    const [first, second] = ["01-01", "01-02"];
    console.log(first); // "01-01"

**Spread-operaattori** `...` levittää taulukon tai objektin sisällön uuteen rakenteeseen. Sitä käytetään usein kopioiden tekemiseen.

    const original = { title: "Sanajärjestys", completed: false };
    const updated = { ...original, completed: true };

    console.log(original.completed); // false – alkuperäinen ei muuttunut
    console.log(updated.completed);  // true

    const firstGroup = ["01-01", "01-02"];
    const secondGroup = ["01-03"];
    const allLessons = [...firstGroup, ...secondGroup];

Spread on Reactissa keskeinen työkalu, koska sen avulla voidaan päivittää tilaa muuttamatta alkuperäistä oliota.

### 2.9 Taulukon metodit

Taulukon metodit ovat funktioita, jotka kutsutaan taulukon kautta. Ne ovat jokapäiväisiä työkaluja, kun käsittelemme backendista tulevaa JSON-dataa.

**`map`** muuntaa jokaisen alkion ja palauttaa uuden taulukon.

    const lessons = [
        { lesson_id: "01-01", title: "Sanajärjestys" },
        { lesson_id: "01-02", title: "Aikamuodot" },
    ];

    const titles = lessons.map((lesson) => lesson.title);
    console.log(titles); // ["Sanajärjestys", "Aikamuodot"]

**`filter`** valitsee alkioita ehdon perusteella ja palauttaa uuden taulukon.

    const completed = ["01-01"];

    const unfinished = lessons.filter(
        (lesson) => !completed.includes(lesson.lesson_id)
    );

    console.log(unfinished); // [{ lesson_id: "01-02", title: "Aikamuodot" }]

**`find`** palauttaa ensimmäisen ehdon täyttävän alkion tai `undefined`.

    const target = lessons.find((lesson) => lesson.lesson_id === "01-02");
    console.log(target.title); // "Aikamuodot"

**`some`** ja **`every`** palauttavat totuusarvon.

    const hasCompleted = lessons.some((lesson) =>
        completed.includes(lesson.lesson_id)
    );

    const allCompleted = lessons.every((lesson) =>
        completed.includes(lesson.lesson_id)
    );

    console.log(hasCompleted); // true
    console.log(allCompleted); // false

**`reduce`** kerää taulukon arvot yhdeksi arvoksi, esimerkiksi summaksi.

    const minutes = [30, 45, 20];
    const totalMinutes = minutes.reduce((total, value) => total + value, 0);

    console.log(totalMinutes); // 95

**`forEach`** käy läpi alkiot mutta ei palauta uutta taulukkoa. Sitä käytetään sivuvaikutuksiin, kuten tulostamiseen.

    lessons.forEach((lesson) => {
        console.log(lesson.title);
    });

Käytännön sääntö: jos tarvitset uuden taulukon, käytä `map`-, `filter`- tai `reduce`-metodia. Jos haluat vain tehdä jotain jokaiselle alkiolle, käytä `forEach`-metodia.

### 2.10 Moduulit

JavaScriptissä koodi jaetaan **moduuleihin** (*modules*). Jokainen tiedosto on oma moduulinsa, ja se voi viedä (*export*) ulos funktioita, tyyppejä tai vakioita sekä tuoda (*import*) niitä toisista tiedostoista.

    // tiedosto: src/lib/progress.ts
    export function calculatePercentage(completed: number, total: number): number {
        if (total <= 0) {
            return 0;
        }
        return Math.round((completed / total) * 1000) / 10;
    }

    export const API_BASE_URL = "http://localhost:8000";

    // tiedosto: src/app/page.tsx
    import { calculatePercentage, API_BASE_URL } from "../lib/progress";

    console.log(API_BASE_URL);
    console.log(calculatePercentage(5, 10)); // 50

On myös mahdollista käyttää oletusvientiä (*default export*), mutta nimetty vienti on yleensä selkeämpi, koska importissa näkyy suoraan, mitä ollaan tuomassa.

    // Oletusvienti
    export default function Page() {
        return null;
    }

    // Oletusviennin tuonti
    import Page from "./page";

### 2.11 Virheenkäsittely

Virheet ovat osa ohjelmointia. Verkkopyyntö voi epäonnistua, JSON voi olla väärän muotoinen tai käyttäjä voi antaa odottamattoman arvon. JavaScriptissä virheet hoidetaan `try`/`catch`-rakenteella.

    function parseProgress(raw: string) {
        try {
            const data = JSON.parse(raw);
            return data;
        } catch (error) {
            console.error("JSONin jäsentäminen epäonnistui:", error);
            return null;
        }
    }

Virhe voidaan myös heittää itse `throw`-lauseella.

    function requirePositive(value: number) {
        if (value <= 0) {
            throw new Error("Arvon täytyy olla positiivinen.");
        }
        return value;
    }

`finally`-lohko suoritetaan aina, riippumatta siitä, tuliko virhe vai ei. Sitä käytetään esimerkiksi latausindikaattorin sammuttamiseen.

    let isLoading = true;

    try {
        // tehdään jotain hidasta
    } catch (error) {
        console.error(error);
    } finally {
        isLoading = false;
    }

### 2.12 Asynkronisuus: `Promise` ja `async`/`await`

Verkkopyyntö kestää aikaa. JavaScript ei pysäytä koko selainta odottamaan vastausta, vaan käyttää **asynkronista** ohjelmointimallia. Vanha tapa oli käyttää callback-funktioita, mutta nykyään käytämme **Promise**-olioita ja `async`/`await`-syntaksia.

Promise edustaa tulevaisuudessa valmistuvaa operaatiota. Sillä on kolme tilaa:

1. **pending:** operaatio on kesken.
2. **fulfilled:** operaatio onnistui ja tuotti arvon.
3. **rejected:** operaatio epäonnistui ja tuotti virheen.

`async`-avainsanalla merkitty funktio palauttaa aina Promisen. `await`-avainsana odottaa, että Promise valmistuu, mutta ei estä muun selaimen toimintaa.

    async function loadCourses() {
        const response = await fetch("http://localhost:8000/api/courses");
        const courses = await response.json();
        return courses;
    }

Käytännössä `await`-kutsut kannattaa kääriä `try`/`catch`-rakenteeseen, jotta virheet eivät jää käsittelemättä.

    async function loadCoursesSafely() {
        try {
            const response = await fetch("http://localhost:8000/api/courses");

            if (!response.ok) {
                throw new Error(`Palvelin vastasi tilakoodilla ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error("Kurssien lataaminen epäonnistui:", error);
            return [];
        }
    }

Jos useita pyyntöjä voi tehdä rinnakkain, `Promise.all` odottaa niitä kaikkia.

    const [courses, progress] = await Promise.all([
        fetch("http://localhost:8000/api/courses").then((response) => response.json()),
        fetch("http://localhost:8000/api/progress/fast-english-b1-c2").then((response) => response.json()),
    ]);

### 2.13 `fetch` ja JSON

`fetch` on selaimen sisäänrakennettu funktio HTTP-pyyntöjen tekemiseen. Se palauttaa Promisen, joka ratkeaa `Response`-olioksi.

    const response = await fetch("http://localhost:8000/api/courses");

    console.log(response.status); // esimerkiksi 200
    console.log(response.ok);     // true, jos status on 200–299

    const courses = await response.json();

On tärkeää ymmärtää, että `fetch` ei heitä virhettä pelkän HTTP-virhetilakoodin vuoksi. Jos palvelin vastaa `404`, `fetch` onnistuu silti ja `response.ok` on `false`. Siksi tarkistus täytyy tehdä itse.

    const response = await fetch("http://localhost:8000/api/courses/olematon-kurssi");

    console.log(response.ok); // false

POST-pyynnössä lähetetään dataa palvelimelle. Meidän backendimme ei tarvitse tässä tapauksessa pyyntörunkoa, koska kurssi ja oppitunti ovat jo URL-polussa.

    async function markLessonCompleted(courseId: string, lessonId: string) {
        const response = await fetch(
            `http://localhost:8000/api/progress/${courseId}/${lessonId}`,
            { method: "POST" }
        );

        if (!response.ok) {
            throw new Error(`Merkintä epäonnistui: ${response.status}`);
        }

        return await response.json();
    }

Kun lähetetään JSONia pyyntörungossa, tarvitaan otsake `Content-Type: application/json` ja `JSON.stringify`.

    async function sendJson(url: string, payload: unknown) {
        const response = await fetch(url, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify(payload),
        });

        if (!response.ok) {
            throw new Error(`Pyyntö epäonnistui: ${response.status}`);
        }

        return await response.json();
    }

Meidän backendimme sallii pyynnöt osoitteesta `http://localhost:3000` CORS-asetuksilla. Siksi frontendin ja backendin portit voivat olla eri, eikä selain estä pyyntöjä.

### 2.14 Muuttumattomuus ja puhtaat funktiot

Reactin tärkein suunnitteluperiaate on **muuttumattomuus** (*immutability*). Tilaa ei muuteta suoraan, vaan siitä luodaan uusi versio. Tämä tekee muutosten seuraamisesta ennustettavaa.

    // Huono tapa: alkuperäistä taulukkoa muutetaan
    const lessons = ["01-01", "01-02"];
    lessons.push("01-03");

    // Parempi tapa: luodaan uusi taulukko
    const originalLessons = ["01-01", "01-02"];
    const updatedLessons = [...originalLessons, "01-03"];

**Puhdas funktio** (*pure function*) palauttaa saman tuloksen samoilla syötteillä eikä muuta ulkoista tilaa. Sellaisia funktioita on helppo testata ja ymmärtää.

    // Puhdas funktio
    function addLesson(lessons, lessonId) {
        return [...lessons, lessonId];
    }

    // Epäpuhdas funktio: muuttaa ulkoista taulukkoa
    function addLessonInPlace(lessons, lessonId) {
        lessons.push(lessonId);
    }

Reactissa puhtaat funktiot ovat arkipäivää erityisesti silloin, kun päivitetään listoja ja objekteja.

---

## 3. TypeScript

### 3.1 Miksi TypeScript?

JavaScript on joustava kieli, mutta joustavuus kostautuu suurissa sovelluksissa. Kirjoitusvirhe, väärä property-nimi tai puuttuva kenttä huomataan vasta silloin, kun sovellus kaatuu selaimessa.

TypeScript lisää JavaScriptiin **staattisen tyypityksen**. Tyypit tarkistetaan käännösvaiheessa, joten virheet löytyvät ennen sovelluksen ajamista. TypeScript ei kuitenkaan muuta suorituksen aikana tapahtuvaa toimintaa: tyypit poistetaan, kun koodi käännetään JavaScriptiksi.

TypeScriptin hyödyt meidän projektissamme:

1. API-vastausten rakenne on kuvattu tyyppeinä, joten editori osaa ehdottaa oikeita kenttiä.
2. Vääränlainen data huomataan jo kääntäessä, ei vasta selaimessa.
3. Refaktorointi on turvallisempaa, kun kääntäjä kertoo, mitä paikkoja muutos rikkoo.
4. Backendin Pydantic-skeemat ja frontendin tyypit voidaan pitää samanmuotoisina.

### 3.2 Asennus ja `tsconfig.json`

Next.js tukee TypeScriptiä suoraan. Kun luomme Next.js-projektin, se kysyy, haluammeko käyttää TypeScriptiä, ja luo tarvittavat asetukset. Erillisessä TypeScript-projektissa asennus tehdään npm:llä.

    npm install --save-dev typescript

TypeScriptin asetukset kirjoitetaan tiedostoon `tsconfig.json`. Meille tärkein asetus on `strict`, joka kytkee päälle tiukan tyyppitarkistuksen.

    {
        "compilerOptions": {
            "target": "ES2022",
            "module": "ESNext",
            "moduleResolution": "Bundler",
            "strict": true,
            "noEmit": true,
            "jsx": "preserve"
        }
    }

`noEmit` tarkoittaa, että TypeScriptiä käytetään vain tyyppien tarkistamiseen eikä se tuota JavaScript-tiedostoja. Next.js hoitaa varsinaisen kääntämisen.

Tyyppitarkistus voidaan ajaa erikseen komennolla:

    npx tsc --noEmit

Tämä komento on hyvä lisätä `package.json`-tiedoston skripteihin, jotta tyypit tarkistetaan ennen julkaisua.

### 3.3 Tyypin päättely

TypeScript osaa päätellä tyypin (*type inference*) monissa tilanteissa automaattisesti. Kaikkia muuttujia ei siis tarvitse tyypittää käsin.

    const courseId = "fast-english-b1-c2"; // TypeScript päättelee: string
    const lessonCount = 12;                // TypeScript päättelee: number
    const isCompleted = false;             // TypeScript päättelee: boolean

Kun tyyppi on itsestään selvä, lisämerkintä on turhaa melua. Kun tyyppi ei ole itsestään selvä tai se halutaan lukita, tyyppi kannattaa kirjoittaa näkyviin.

    // Epäselvä: mitä arvoja status voi saada?
    let status = "loading";

    // Selkeämpi: tyyppi on lukittu kolmeen vaihtoehtoon
    let status2: "loading" | "success" | "error" = "loading";

### 3.4 Perustyypit ja taulukot

TypeScriptin perustyypit vastaavat JavaScriptin tyyppejä, mutta ne kirjoitetaan näkyviin.

    const title: string = "Sanajärjestys";
    const minutes: number = 30;
    const isCompleted: boolean = false;
    const missing: null = null;
    const notAssigned: undefined = undefined;

Taulukon tyyppi voidaan kirjoittaa kahdella tavalla. Molemmat tarkoittavat samaa asiaa.

    const lessons1: string[] = ["01-01", "01-02"];
    const lessons2: Array<string> = ["01-01", "01-02"];

**Tuple** on taulukko, jonka pituus ja alkioiden tyypit on kiinnitetty.

    const coordinate: [number, number] = [60.17, 24.94];

Tuplea käytetään silloin, kun alkioiden järjestyksellä on merkitys. Useimmiten tavallinen taulukko on kuitenkin selkeämpi.

### 3.5 `type` ja `interface`

TypeScriptissä oman rakenteen voi määritellä kahdella tavalla: `interface`- tai `type`-avainsanalla. Molemmat sopivat objektien kuvailuun.

    interface Course {
        course_id: string;
        title: string;
        default_language: string;
    }

    type Lesson = {
        lesson_id: string;
        title: string;
        estimated_minutes: number;
    };

`interface`-määrittelyä voi laajentaa (*extend*) ja yhdistää useassa paikassa. `type` puolestaan sopii erityisesti union-tyyppeihin ja monimutkaisempiin yhdistelmiin.

    interface Named {
        title: string;
    }

    interface CourseWithName extends Named {
        course_id: string;
    }

    type Language = "fi" | "en";

Käytännön sääntö: käytä `interface`-määrittelyä objektien ja API-vastausten kuvaamiseen. Käytä `type`-määrittelyä silloin, kun tarvitset union-tyyppiä, literaalityyppiä tai muuta yhdistelmää.

### 3.6 Union-, literaali- ja valinnaiset tyypit

**Union-tyyppi** kertoo, että arvo voi olla useaa eri tyyppiä.

    let language: "fi" | "en" = "fi";
    language = "en";

    function formatId(id: string | number): string {
        return String(id);
    }

**Literaalityyppi** rajaa arvon tarkkaan joukkoon. Se on hyödyllinen esimerkiksi silloin, kun kielikoodi voi olla vain `"fi"` tai `"en"`.

    type SupportedLanguage = "fi" | "en";

    function getLessonPath(language: SupportedLanguage): string {
        return `/lessons/${language}`;
    }

**Valinnainen ominaisuus** merkitään kysymysmerkillä. Se tarkoittaa, että kenttä voi puuttua tai olla `undefined`.

    interface ContentBlock {
        id: string;
        type: string;
        text?: string;
        level?: number;
    }

### 3.7 Funktioiden tyypitys

Funktion parametrit ja paluuarvo voidaan tyypittää. Paluuarvon tyyppi kirjoitetaan sulkujen jälkeen.

    function calculatePercentage(completed: number, total: number): number {
        if (total <= 0) {
            return 0;
        }
        return Math.round((completed / total) * 1000) / 10;
    }

Jos funktio ei palauta mitään, paluuarvon tyyppi on `void`.

    function logLesson(title: string): void {
        console.log(title);
    }

Funktiotyyppi voidaan kirjoittaa myös muuttujaan tai parametriin.

    type Formatter = (value: number) => string;

    const formatMinutes: Formatter = (value) => `${value} min`;

Callback-funktion tyyppi kirjoitetaan samalla tavalla.

    function processLessons(
        lessons: string[],
        callback: (lessonId: string) => void
    ): void {
        lessons.forEach(callback);
    }

### 3.8 Generics

**Generics** eli tyyppiparametrit mahdollistavat uudelleenkäytettävät funktiot ja rakenteet, jotka toimivat eri tyypeillä. Tutuin esimerkki on `Array<T>`, jossa `T` on alkion tyyppi.

    const lessons: Array<string> = ["01-01", "01-02"];
    const progress: Promise<CourseProgress> = fetchProgress();

Oman generisen funktion voi kirjoittaa näin:

    function firstItem<T>(items: T[]): T | undefined {
        return items[0];
    }

    const firstLesson = firstItem(["01-01", "01-02"]); // string | undefined
    const firstNumber = firstItem([1, 2, 3]);           // number | undefined

Genericia voi rajoittaa (`extends`), jos sen täytyy toteuttaa jokin rakenne.

    function getTitle<T extends { title: string }>(item: T): string {
        return item.title;
    }

### 3.9 Tyypin kaventaminen

**Tyypin kaventaminen** (*narrowing*) tarkoittaa, että TypeScript tarkentaa tyyppiä ehtolauseen sisällä. Esimerkiksi `string | number` -tyyppinen arvo voidaan käsitellä eri tavalla sen mukaan, kumpi tyyppi on kyseessä.

    function formatValue(value: string | number): string {
        if (typeof value === "string") {
            return value.toUpperCase();
        }
        return value.toFixed(2);
    }

Tyypin voi kaventaa myös `in`-operaattorilla, `instanceof`-operaattorilla tai discriminated union -rakenteella.

    type Success = { status: "success"; data: string[] };
    type Failure = { status: "error"; message: string };
    type Result = Success | Failure;

    function handleResult(result: Result): void {
        if (result.status === "success") {
            console.log(result.data);
        } else {
            console.error(result.message);
        }
    }

Oman tyyppivartijan (*type guard*) voi kirjoittaa funktiona, jonka paluutyyppi on `value is Type`.

    function isString(value: unknown): value is string {
        return typeof value === "string";
    }

### 3.10 `any`, `unknown` ja `never`

`any` kytkee tyyppitarkistuksen pois päältä. Sitä voi käyttää hätäratkaisuna, mutta se on yleensä merkki siitä, että tyyppi pitäisi määritellä tarkemmin.

    let anything: any = "teksti";
    anything = 42;
    anything = { foo: "bar" };

`unknown` on turvallisempi vaihtoehto silloin, kun tyyppiä ei vielä tiedetä. Sitä ei voi käyttää suoraan ennen kuin tyyppi on kavennettu.

    function handleUnknown(value: unknown): string {
        if (typeof value === "string") {
            return value;
        }
        return "Tuntematon arvo";
    }

`never` tarkoittaa arvoa, jota ei voi koskaan syntyä. Sitä käytetään esimerkiksi funktiossa, joka heittää aina virheen.

    function fail(message: string): never {
        throw new Error(message);
    }

### 3.11 Hyötytyypit

TypeScriptissä on valmiita **hyötytyyppejä** (*utility types*), jotka muokkaavat olemassa olevaa tyyppiä.

    interface Course {
        course_id: string;
        title: string;
        default_language: string;
    }

    // Kaikki kentät valinnaisiksi
    type PartialCourse = Partial<Course>;

    // Kaikki kentät pakollisiksi
    type RequiredCourse = Required<Course>;

    // Valitaan tietyt kentät
    type CourseTitle = Pick<Course, "course_id" | "title">;

    // Jätetään tietyt kentät pois
    type CourseWithoutLanguage = Omit<Course, "default_language">;

    // Avaimet ja arvot
    type CourseMap = Record<string, Course>;

    // Vain luku -tyyppi
    type ReadonlyCourse = Readonly<Course>;

Nämä ovat hyödyllisiä erityisesti silloin, kun sama perustyyppi palvelee useaa käyttötarkoitusta: listanäkymää, lomaketta, päivityspyyntöä ja niin edelleen.

### 3.12 Tyypit vastaamaan backendin skeemoja

Backendin Pydantic-mallit määrittelevät, miltä JSON-vastaus näyttää. Frontendissä kirjoitamme saman rakenteen TypeScript-tyyppeinä. Kenttien nimet kannattaa pitää samoina kuin API:ssa, jotta ylimääräistä muunnosta ei tarvita.

    interface LessonReference {
        lesson_id: string;
        order: number;
        titles: Record<string, string>;
        files: Record<string, string>;
        estimated_minutes: number;
    }

    interface ModuleInfo {
        module_id: string;
        order: number;
        titles: Record<string, string>;
        lessons: LessonReference[];
    }

    interface CourseManifest {
        course_id: string;
        available_languages: string[];
        default_language: string;
        titles: Record<string, string>;
        descriptions: Record<string, string>;
        estimated_hours: number;
        modules: ModuleInfo[];
    }

    interface ContentBlock {
        id: string;
        type: string;
        text?: string;
        level?: number;
        headers?: string[];
        rows?: string[][];
        variant?: string;
        title?: string;
    }

    interface LessonDetail {
        lesson_id: string;
        language: string;
        title: string;
        estimated_minutes: number;
        blocks: ContentBlock[];
    }

    interface CourseProgress {
        preferred_course_language: string;
        completed_lessons: string[];
        last_accessed_lesson: string | null;
        completion_percentage: number;
    }

Nämä tyypit vastaavat lähes suoraan `backend/schemas.py`-tiedoston malleja. Jos backendin skeema muuttuu, myös frontendin tyyppi täytyy päivittää. Tämä on tietoinen **sopimus** (*contract*) kahden sovelluksen välillä.

### 3.13 Tyypitetty `fetch`-apufunktio

Toistuva `fetch`-koodi kannattaa kääriä yhteen apufunktioon. Generics mahdollistaa sen, että sama funktio palauttaa eri tyyppisiä vastauksia.

    const API_BASE_URL = "http://localhost:8000";

    async function fetchJson<T>(path: string): Promise<T> {
        const response = await fetch(`${API_BASE_URL}${path}`);

        if (!response.ok) {
            throw new Error(`Pyyntö epäonnistui: ${response.status}`);
        }

        return (await response.json()) as T;
    }

Käyttö on yksinkertaista:

    async function loadCourses(): Promise<CourseManifest[]> {
        return fetchJson<CourseManifest[]>("/api/courses");
    }

    async function loadLesson(
        courseId: string,
        lessonId: string,
        language: "fi" | "en"
    ): Promise<LessonDetail> {
        return fetchJson<LessonDetail>(
            `/api/courses/${courseId}/lessons/${lessonId}?lang=${language}`
        );
    }

**Tärkeä varoitus:** `as T` on tyyppiväite (*type assertion*), ei ajonaikainen validointi. Se kertoo TypeScriptille, että uskomme vastauksen olevan haluttua muotoa. Jos backend palauttaa odottamattoman rakenteen, virhe näkyy vasta myöhemmin. Tuotantosovelluksessa vastaus kannattaa validoida esimerkiksi Zod-kirjastolla. Tässä vaiheessa riittää, että ymmärrämme eron käännösaikaisen tyypin ja ajonaikaisen datan välillä.

### 3.14 Esimerkki: kurssilistan hakeminen ja suodattaminen

Seuraava esimerkki hakee kurssit backendista ja suodattaa ne, joilla on suomenkielinen otsikko.

    async function loadFinnishCourses(): Promise<CourseManifest[]> {
        const courses = await fetchJson<CourseManifest[]>("/api/courses");

        return courses.filter((course) => Boolean(course.titles.fi));
    }

    async function printCourseTitles(): Promise<void> {
        try {
            const courses = await loadFinnishCourses();

            courses.forEach((course) => {
                console.log(`${course.course_id}: ${course.titles.fi}`);
            });
        } catch (error) {
            console.error("Kurssien lataaminen epäonnistui:", error);
        }
    }

Tässä yhdistyvät monet aiemmin opitut asiat: generinen apufunktio, `async`/`await`, `try`/`catch`, `filter` ja `forEach`.

### 3.15 Esimerkki: edistymisen merkitseminen

Kun käyttäjä painaa "Merkitse suoritetuksi" -painiketta, frontend lähettää POST-pyynnön. Vastaus sisältää päivitetyn edistymisen, jonka voi näyttää käyttöliittymässä.

    async function markLessonCompleted(
        courseId: string,
        lessonId: string
    ): Promise<CourseProgress> {
        const response = await fetch(
            `${API_BASE_URL}/api/progress/${courseId}/${lessonId}`,
            { method: "POST" }
        );

        if (!response.ok) {
            throw new Error(`Merkintä epäonnistui: ${response.status}`);
        }

        return (await response.json()) as CourseProgress;
    }

Poisto toimii samalla periaatteella, mutta HTTP-metodi on `DELETE`.

    async function unmarkLessonCompleted(
        courseId: string,
        lessonId: string
    ): Promise<CourseProgress> {
        const response = await fetch(
            `${API_BASE_URL}/api/progress/${courseId}/${lessonId}`,
            { method: "DELETE" }
        );

        if (!response.ok) {
            throw new Error(`Poisto epäonnistui: ${response.status}`);
        }

        return (await response.json()) as CourseProgress;
    }

### 3.16 React-komponenttien tyypitys (esikatselu)

React-komponentit ovat funktioita, jotka saavat **props**-olion ja palauttavat käyttöliittymän. TypeScriptillä propsien rakenne voidaan kuvata tarkasti.

    type LessonCardProps = {
        lesson: LessonReference;
        isCompleted: boolean;
        onComplete: (lessonId: string) => void;
    };

    function LessonCard({ lesson, isCompleted, onComplete }: LessonCardProps) {
        return (
            <button onClick={() => onComplete(lesson.lesson_id)}>
                {lesson.titles.fi} {isCompleted ? "✓" : ""}
            </button>
        );
    }

Tämä on kuitenkin vasta esikatselu. React-komponentteihin, tilanhallintaan ja tapahtumiin palaamme Moduulissa 3.2.

---

## 4. Työkalut ja työnkulku

### 4.1 `package.json` ja npm-skriptit

Frontend-projektin juuressa on `package.json`, joka kertoo projektin riippuvuudet ja komentosarjat. JSON-tiedostoon ei voi kirjoittaa kommentteja, joten tiedosto pidetään puhtaana.

    {
        "name": "learning-platform-frontend",
        "private": true,
        "scripts": {
            "dev": "next dev",
            "build": "next build",
            "start": "next start",
            "lint": "next lint",
            "typecheck": "tsc --noEmit"
        },
        "dependencies": {
            "next": "latest",
            "react": "latest",
            "react-dom": "latest"
        },
        "devDependencies": {
            "typescript": "latest",
            "@types/node": "latest",
            "@types/react": "latest",
            "@types/react-dom": "latest"
        }
    }

Kun riippuvuudet on asennettu komennolla `npm install`, kehityspalvelin käynnistetään komennolla `npm run dev`. Tyypit tarkistetaan komennolla `npm run typecheck`.

### 4.2 Koodin laatu: ESLint ja Prettier

**ESLint** etsii koodista mahdollisia virheitä ja huonoja käytäntöjä. **Prettier** puolestaan muotoilee koodin yhtenäisesti. Next.js luo projektille yleensä ESLint-asetukset valmiiksi.

Näiden työkalujen tarkoitus ei ole kiusata kehittäjää, vaan vähentää turhaa kohinaa koodikatselmuksissa. Kun muotoilu on automatisoitu, keskustelu voi keskittyä logiikkaan.

### 4.3 Virheenjäljitys selaimessa

Selaimen kehittäjätyökalut ovat frontend-kehittäjän tärkein työkalu. **Console**-välilehti näyttää lokit ja virheet. **Network**-välilehti näyttää verkkopyynnöt, niiden tilakoodit ja vastaukset. **Sources**-välilehdellä voi asettaa keskeytyspisteitä (*breakpoint*) ja seurata koodin suoritusta rivi riviltä.

Kun backend ja frontend keskustelevat, ensimmäinen tarkistus on yleensä Network-välilehti: lähtikö pyyntö oikeaan osoitteeseen, tuliko vastaus ja oliko tilakoodi odotettu.

### 4.4 Testauksen esikatselu

Frontendin testausta käsitellään tarkemmin myöhemmissä moduuleissa. TypeScriptin tyyppitarkistus on jo eräänlainen testi: se varmistaa, että koodi on sisäisesti johdonmukaista. Yksikkötesteihin sopii esimerkiksi Vitest ja selainautomaatioon Playwright, mutta ne tulevat ajankohtaisiksi vasta kun käyttöliittymä on olemassa.

---

## 5. Yhteenveto tärkeimmistä käsitteistä

| Käsite | Merkitys | Esimerkki projektissa |
| :--- | :--- | :--- |
| `const` | Muuttujan arvo ei vaihdu | `const API_BASE_URL = "http://localhost:8000"` |
| `let` | Muuttujan arvo voi vaihtua | `let isLoading = true` |
| Template literal | Merkkijono, johon voi upottaa muuttujia | `` `${courseId}/${lessonId}` `` |
| `map` | Muuntaa taulukon uudeksi taulukoksi | Kurssien otsikoiden poiminta |
| `filter` | Valitsee alkioita ehdon perusteella | Suorittamattomat oppitunnit |
| `Promise` | Tulevaisuudessa valmistuva operaatio | `fetch`-pyynnön tulos |
| `async`/`await` | Asynkronisen koodin kirjoittaminen synkronisen näköisesti | Kurssien lataaminen |
| `interface` | Objektin rakenteen kuvaus | `CourseManifest` |
| `type` | Tyypin alias tai union | `type Language = "fi" \| "en"` |
| Generic | Tyypistä riippumaton uudelleenkäytettävä rakenne | `fetchJson<T>` |
| `unknown` | Turvallinen tuntematon tyyppi | API-datan käsittely ennen validointia |

---

## 6. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Miksi TypeScriptiä käytetään, vaikka selain ymmärtää vain JavaScriptiä?

**Mallivastaus:** TypeScript on kehitysaikainen työkalu, joka käännetään JavaScriptiksi ennen selaimessa suorittamista. Se ei siis korvaa JavaScriptiä vaan lisää siihen tyypit. Tyypit auttavat löytämään virheitä jo kääntäessä, parantavat editorin tukea ja tekevät suurten kokonaisuuksien refaktoroinnista turvallisempaa. Selaimessa pyörii lopulta aina JavaScriptiä, koska selain ei osaa suorittaa TypeScriptiä sellaisenaan.

### Kysymys 2: Mikä ero on `let`- ja `const`-muuttujilla?

**Mallivastaus:** `const` estää muuttujan uudelleensijoittamisen, eli muuttuja osoittaa aina samaan arvoon. `let` sallii arvon vaihtamisen myöhemmin. `const` ei kuitenkaan tee objektista tai taulukosta muuttumatonta: objektin ominaisuuksia ja taulukon alkioita voi yhä muuttaa. Siksi Reactissa käytetään usein `const`-muuttujia yhdessä uusien kopioiden tekemisen kanssa.

### Kysymys 3: Miksi `===` on turvallisempi kuin `==`?

**Mallivastaus:** `===` vertaa sekä arvoa että tyyppiä eikä tee automaattista tyyppimuunnosta. `==` sen sijaan muuntaa tyyppejä vertailun aikana, mikä johtaa yllättäviin tuloksiin. Esimerkiksi `1 == "1"` on `true`, vaikka toinen arvo on numero ja toinen merkkijono. Kolmoisyhtäsuuruus tekee vertailusta ennustettavaa ja vähentää hiljaisia bugeja.

### Kysymys 4: Mitä eroa on `map`- ja `forEach`-metodeilla?

**Mallivastaus:** `map` käy läpi taulukon, kutsuu jokaiselle alkiolle annettua funktiota ja palauttaa uuden taulukon, jossa on funktion paluuarvot. `forEach` käy läpi alkiot mutta palauttaa `undefined`, joten se sopii sivuvaikutuksiin kuten tulostamiseen. Jos tarvitset muunnetun taulukon, käytä `map`-metodia. Jos haluat vain suorittaa jotain jokaiselle alkiolle, `forEach` riittää.

### Kysymys 5: Miten `async`/`await` liittyy Promiseen?

**Mallivastaus:** `async`-funktio palauttaa aina Promisen. `await`-avainsana odottaa, että Promise ratkeaa, ja palauttaa sen arvon. Se ei kuitenkaan estä koko selaimen toimintaa, vaan muut tehtävät voivat jatkua odotuksen aikana. `async`/`await` on syntaktinen helpotus Promise-ketjujen käsittelyyn: se tekee asynkronisesta koodista helpommin luettavaa ja virheiden käsittelyn `try`/`catch`-rakenteella selkeämpää.

### Kysymys 6: Mitä `fetch`-funktio palauttaa ja miten virheet käsitellään?

**Mallivastaus:** `fetch` palauttaa Promisen, joka ratkeaa `Response`-olioksi. `Response` sisältää muun muassa tilakoodin, otsakkeet ja metodin `json()`, jolla vastauksen runko voidaan jäsentää JavaScript-olioksi. `fetch` ei heitä virhettä HTTP-virhetilakoodin vuoksi, joten `response.ok` täytyy tarkistaa itse. Verkkovirheet ja muut poikkeukset käsitellään `try`/`catch`-rakenteella.

### Kysymys 7: Miksi `response.ok` tarkistetaan ennen `response.json()`-kutsua?

**Mallivastaus:** Jos palvelin vastaa esimerkiksi `404`- tai `500`-tilakoodilla, vastauksen runko ei välttämättä ole sitä JSON-muotoa, jota sovellus odottaa. `response.ok` kertoo, onnistuiko pyyntö tilakoodin perusteella. Tarkistamalla sen ensin voimme käsitellä virheen selkeästi sen sijaan, että yrittäisimme jäsentää virhevastausta normaalina datana. Tämä tekee virhetilanteista ennustettavampia.

### Kysymys 8: Mitä tarkoittaa, että TypeScriptin tyypit poistetaan suorituksen aikana?

**Mallivastaus:** TypeScript käännetään JavaScriptiksi ennen suorittamista, ja tyypit ovat olemassa vain käännösvaiheessa. Valmiissa JavaScript-tiedostossa ei ole tyyppimerkintöjä, joten selain ei voi tarkistaa niitä. Tämä tarkoittaa, että TypeScript ei validoi esimerkiksi verkkopalvelimelta tulevaa dataa automaattisesti. Tyypit ovat kehittäjän apuväline, eivät ajonaikainen suojaus.

### Kysymys 9: Milloin käytetään `interface`- ja milloin `type`-määrittelyä?

**Mallivastaus:** `interface` sopii erityisesti objektien ja API-vastausten rakenteen kuvaamiseen, ja sitä voi laajentaa `extends`-avainsanalla. `type` sopii union-tyyppeihin, literaalityyppeihin ja monimutkaisempiin yhdistelmiin, joita `interface` ei voi suoraan ilmaista. Molemmat ovat käyttökelpoisia, ja tärkeintä on olla johdonmukainen. Tässä projektissa käytämme `interface`-määrittelyä API-objekteille ja `type`-määrittelyä esimerkiksi kielikoodeille.

### Kysymys 10: Mitä eroa on `any`- ja `unknown`-tyypeillä?

**Mallivastaus:** `any` kytkee tyyppitarkistuksen pois päältä, joten sillä voi tehdä mitä tahansa ilman varoituksia. `unknown` sen sijaan on turvallinen tuntematon tyyppi: sitä ei voi käyttää suoraan ennen kuin tyyppi on kavennettu esimerkiksi `typeof`-tarkistuksella. Siksi `unknown` on parempi valinta silloin, kun data tulee ulkopuolelta eikä sen rakenteeseen voi vielä luottaa.

### Kysymys 11: Miten tyypitetään API-vastaus, joka sisältää listan kursseja?

**Mallivastaus:** Määritellään ensin yksittäisen kurssin rakenne `CourseManifest`-interfacena. Sen jälkeen listan tyyppi on `CourseManifest[]` eli taulukko kyseisiä olioita. Generinen apufunktio voidaan kutsua muodossa `fetchJson<CourseManifest[]>("/api/courses")`. Näin editori tietää, että vastaus on taulukko, ja jokaisella alkiolla on `course_id`-, `titles`- ja `modules`-kentät.

### Kysymys 12: Miksi `as`-tyyppiväite ei korvaa ajonaikaista validointia?

**Mallivastaus:** `as` kertoo TypeScriptin kääntäjälle, että me uskomme arvon olevan tiettyä tyyppiä. Se ei tarkista mitään suorituksen aikana eikä muuta dataa. Jos palvelin palauttaa odottamattoman rakenteen, sovellus voi kaatua vasta myöhemmin, kun jotain kenttää yritetään käyttää. Siksi ulkopuolelta tuleva data kannattaa validoida ajonaikaisesti esimerkiksi Zod-kirjastolla ennen kuin siihen luotetaan.

---

## 7. Sanasto

| Termi | Selitys |
| :--- | :--- |
| JavaScript | Selaimen ohjelmointikieli, jota myös Node.js suorittaa |
| TypeScript | JavaScriptin laajennus, joka lisää staattiset tyypit |
| Node.js | JavaScriptin suoritusympäristö selaimen ulkopuolella |
| npm | Node.js:n paketinhallinta ja komentorivityökalu |
| `tsconfig.json` | TypeScript-projektin asetustiedosto |
| Transpilaatio | Koodin kääntäminen kielestä toiseen, esimerkiksi TypeScriptistä JavaScriptiksi |
| `Promise` | Olio, joka edustaa tulevaisuudessa valmistuvaa asynkronista operaatiota |
| `async`/`await` | Syntaksi, jolla Promiseja käsitellään synkronisen näköisesti |
| `fetch` | Selaimen HTTP-pyyntöjen tekemiseen tarkoitettu funktio |
| Interface | TypeScriptin rakenne objektin muodon kuvaamiseen |
| Generic | Tyyppiparametri, joka mahdollistaa uudelleenkäytettävät rakenteet |
| Type guard | Funktio tai ehto, joka kaventaa tyyppiä turvallisesti |
| CORS | Selainten käytäntö, joka sallii pyynnöt eri alkuperien välillä |

---

## 8. Seuraava askel

Olemme nyt käyneet läpi JavaScriptin perusteet ja TypeScriptin tyypityksen siltä osin kuin niitä tarvitaan frontendin rakentamisessa. Seuraavassa moduulissa (3.2) siirrymme React-komponentteihin ja tilanhallintaan. Silloin opimme, miten kurssilista, oppituntin lohkot ja edistymispalkki rakennetaan uudelleenkäytettäviksi komponenteiksi.

Ennen seuraavaa moduulia kannattaa varmistaa, että seuraavat asiat ovat hallussa:

1. Osaat lukea ja kirjoittaa JavaScriptin perusrakenteita.
2. Ymmärrät, miten `async`/`await` ja `fetch` toimivat yhdessä.
3. Osaat määritellä TypeScript-tyypin backendin JSON-vastaukselle.
4. Ymmärrät, että tyypit eivät validoi dataa suorituksen aikana.
5. Tiedät, miksi Reactissa käytetään muuttumattomia päivityksiä.
