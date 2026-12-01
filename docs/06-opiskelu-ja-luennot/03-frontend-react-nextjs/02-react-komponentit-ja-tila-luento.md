# Luento 3.2: React-komponentit & tila

* **Moduuli:** 3. Frontend (Next.js, React & TypeScript)
* **Liittyy sovelluksen osaan:** Kurssilista, kurssin etusivu, oppitunnin lohko-renderöijät (teksti, taulukko, kuva, video), edistymispalkki ja "Merkitse suoritetuksi" -toiminto.
* **Edellytys:** Luento 3.1 (JavaScript & TypeScript). Erityisesti `interface`-tyypit, `map`-metodi, `async`/`await` ja `fetchJson<T>`-apufunktio.

---

## 1. Johdanto: Miksi React?

Edellisessä luennossa opimme kielen perusteet. Voisimme periaatteessa rakentaa koko käyttöliittymän pelkällä JavaScriptillä ja DOM-kutsuilla, mutta se olisi työlästä ja virhealtista. Jokainen muutos vaatisi, että etsimme oikean HTML-elementin, muutamme sen sisältöä ja huolehdimme, ettei mikään muu osa sivusta jää epäsynkroniin.

**React** ratkaisee tämän ongelman **komponenttipohjaisella** ja **deklaratiivisella** mallilla. Sen sijaan että kertoisimme selaimelle askel askeleelta, miten DOMia muutetaan, kerromme *miltä käyttöliittymän pitäisi näyttää* tietyllä datalla. Kun data muuttuu, React päivittää tarvittavat osat automaattisesti.

Reactin keskeiset ajatukset:

1. **Komponentti** on uudelleenkäytettävä pala käyttöliittymää.
2. **Props** ovat komponentin sisään tulevaa dataa.
3. **Tila** (*state*) on komponentin oma muisti, joka voi muuttua.
4. **JSX** on syntaksi, jolla käyttöliittymä kuvataan JavaScriptin seassa.
5. **Renderöinti** on prosessi, jossa React laskee, miltä käyttöliittymän pitäisi näyttää.

Tässä luennossa rakennamme ymmärryksen siitä, miten kurssi- ja oppituntidata muutetaan React-komponenteiksi ja miten käyttäjän toiminnot päivittävät tilaa.

### Miten React sijoittuu kokonaisuuteen?

```mermaid
flowchart TD
    "Next.js sovellus" --> "Sivu (page)"
    "Sivu (page)" --> "Kurssilista"
    "Sivu (page)" --> "Kurssin etusivu"
    "Kurssin etusivu" --> "Moduulilista"
    "Kurssin etusivu" --> "Edistymispalkki"
    "Moduulilista" --> "Oppituntilinkki"
    "Oppituntilinkki" --> "Oppituntinäkymä"
    "Oppituntinäkymä" --> "Lohko-renderöijä"
    "Lohko-renderöijä" --> "Teksti"
    "Lohko-renderöijä" --> "Taulukko"
    "Lohko-renderöijä" --> "Kuva"
    "Lohko-renderöijä" --> "Video"
```

Next.js toimii kehyksenä, joka hoitaa reitityksen ja sivujen rakenteen. React puolestaan hoitaa komponentit ja tilan. Tässä moduulissa keskitymme Reactiin; Next.js:n reititykseen palaamme Moduulissa 3.3.

---

## 2. Komponentti ja JSX

### 2.1 Ensimmäinen komponentti

React-komponentti on funktio, joka palauttaa JSX:ää. Komponentin nimi alkaa aina isolla kirjaimella, jotta React erottaa sen tavallisesta HTML-elementistä.

    function Welcome() {
        return <h1>Tervetuloa oppimisalustalle!</h1>;
    }

Komponenttia käytetään ikään kuin se olisi HTML-elementti.

    function App() {
        return (
            <main>
                <Welcome />
            </main>
        );
    }

`<Welcome />` ei ole HTML-elementti vaan React-komponentti. React kutsuu `Welcome`-funktiota ja sijoittaa sen palauttaman sisällön `main`-elementin sisään.

### 2.2 JSX:n perussäännöt

**JSX** (*JavaScript XML*) näyttää HTML:ltä, mutta siinä on muutama tärkeä ero.

1. Attribuutit kirjoitetaan camelCase-muodossa: `className` eikä `class`, `onClick` eikä `onclick`.
2. Itse sulkeutuvat elementit on suljettava: `<img />`, `<input />`, `<br />`.
3. JavaScript-lausekkeet sijoitetaan aaltosulkeisiin: `{muuttuja}`.
4. Komponentin täytyy palauttaa yksi juurielementti tai fragmentti.
5. Kommentit kirjoitetaan aaltosulkeiden sisään: `{/* kommentti */}`.

    function CourseTitle() {
        const title = "Fast English from B1 to C2";
        const lessonCount = 12;

        return (
            <header className="course-header">
                <h1>{title}</h1>
                <p>{lessonCount} oppituntia</p>
            </header>
        );
    }

Jos haluat palauttaa useita elementtejä ilman ylimääräistä `div`-elementtiä, käytä **fragmenttia**.

    function CourseMeta() {
        return (
            <>
                <span>B1–C2</span>
                <span>36 tuntia</span>
            </>
        );
    }

### 2.3 Ehdollinen renderöinti

JSX:ssä ehtoja voi kirjoittaa tavallisilla JavaScript-lausekkeilla. Yleisin tapa on `&&`-operaattori tai ternäärioperaattori.

    function CompletionBadge({ isCompleted }: { isCompleted: boolean }) {
        return (
            <span>
                {isCompleted ? "Suoritettu" : "Kesken"}
            </span>
        );
    }

    function ErrorMessage({ message }: { message: string | null }) {
        return message ? <p className="error">{message}</p> : null;
    }

    function LessonList({ lessons }: { lessons: string[] }) {
        return (
            <div>
                {lessons.length > 0 && <p>Oppitunteja: {lessons.length}</p>}
            </div>
        );
    }

Huomaa, että `0 && <p>...</p>` renderöi luvun `0`, koska `0` on JavaScriptissä falsy mutta React renderöi sen silti tekstinä. Siksi kannattaa käyttää eksplisiittistä vertailua `lessons.length > 0`.

### 2.4 Listojen renderöinti ja `key`-attribuutti

Listan renderöintiin käytetään `map`-metodia. Jokaisella listan alkiolle täytyy antaa **`key`**-attribuutti, joka auttaa Reactia tunnistamaan, mikä alkio on mikä päivitysten yhteydessä.

    type Lesson = {
        lesson_id: string;
        title: string;
    };

    function LessonList({ lessons }: { lessons: Lesson[] }) {
        return (
            <ul>
                {lessons.map((lesson) => (
                    <li key={lesson.lesson_id}>{lesson.title}</li>
                ))}
            </ul>
        );
    }

`key`-arvon täytyy olla vakaa ja yksilöllinen. Älä käytä taulukon indeksiä, jos lista voi järjestyä uudelleen, koska silloin React voi yhdistää väärän tilan väärään alkioon. Käytä mieluummin tietokannan tai API:n antamaa tunnistetta, kuten `lesson_id`.

### 2.5 Propsit

**Props** ovat komponentin sisään tulevia arvoja. Ne ovat vain luku -tyyppisiä: komponentti ei saa muuttaa niitä.

    type CourseCardProps = {
        courseId: string;
        title: string;
        description: string;
        lessonCount: number;
    };

    function CourseCard({
        courseId,
        title,
        description,
        lessonCount,
    }: CourseCardProps) {
        return (
            <article className="course-card">
                <h2>{title}</h2>
                <p>{description}</p>
                <p>{lessonCount} oppituntia</p>
                <a href={`/courses/${courseId}`}>Avaa kurssi</a>
            </article>
        );
    }

Propsien tyypitys on yksi TypeScriptin tärkeimmistä hyödyistä Reactissa. Jos unohdat antaa pakollisen propsin, kääntäjä varoittaa siitä.

    function App() {
        return (
            <CourseCard
                courseId="fast-english-b1-c2"
                title="Fast English from B1 to C2"
                description="Englannin kielen syventävä kurssi."
                lessonCount={12}
            />
        );
    }

### 2.6 `children`-props

Komponentti voi vastaanottaa myös lapsia. Silloin tyyppi on `React.ReactNode`.

    import type { ReactNode } from "react";

    type PanelProps = {
        title: string;
        children: ReactNode;
    };

    function Panel({ title, children }: PanelProps) {
        return (
            <section className="panel">
                <h2>{title}</h2>
                <div>{children}</div>
            </section>
        );
    }

Käyttö:

    function CoursePage() {
        return (
            <Panel title="Kurssin tiedot">
                <p>Kurssi koostuu neljästä moduulista.</p>
            </Panel>
        );
    }

`children` mahdollistaa joustavan koostamisen: sama `Panel`-komponentti voi ympäröidä mitä tahansa sisältöä.

### 2.7 Tapahtumankäsittelijät

Tapahtumankäsittelijät annetaan propseina, joiden nimet alkavat `on`-etuliitteellä. React käyttää synteettisiä tapahtumia, jotka toimivat samalla tavalla eri selaimissa.

    type CompleteButtonProps = {
        isCompleted: boolean;
        onToggle: () => void;
    };

    function CompleteButton({ isCompleted, onToggle }: CompleteButtonProps) {
        return (
            <button type="button" onClick={onToggle}>
                {isCompleted ? "Poista suoritus" : "Merkitse suoritetuksi"}
            </button>
        );
    }

Tapahtuman käsittelijä voi ottaa vastaan tapahtumaolion, jos sitä tarvitaan.

    function SearchField() {
        function handleChange(event: React.ChangeEvent<HTMLInputElement>) {
            console.log(event.target.value);
        }

        return <input type="text" onChange={handleChange} />;
    }

Käytä aina oikeaa `<button>`-elementtiä äläkä `div`-elementtiä, johon on lisätty `onClick`. Painike on lähtökohtaisesti näppäimistöllä käytettävä ja ruudunlukijalle tunnistettava.

---

## 3. Tila ja `useState`

### 3.1 Mikä on tila?

**Tila** (*state*) on dataa, joka voi muuttua komponentin elinaikana ja jonka muuttuminen saa komponentin renderöitymään uudelleen. Tyypillisiä tiloja meidän sovelluksessamme:

1. Valittu kieli (`fi` tai `en`).
2. Vaalea tai tumma teema.
3. Onko oppitunti suoritettu.
4. Latausindikaattori ja virheilmoitus.
5. Avoinna oleva moduuli kurssin etusivulla.

Reactissa tila luodaan `useState`-hookilla. Hook on funktio, jonka nimi alkaa `use`-etuliitteellä ja jota kutsutaan komponentin sisällä.

    import { useState } from "react";

    function LanguageToggle() {
        const [language, setLanguage] = useState<"fi" | "en">("fi");

        return (
            <button
                type="button"
                onClick={() => setLanguage(language === "fi" ? "en" : "fi")}
            >
                Kieli: {language}
            </button>
        );
    }

`useState` palauttaa taulukon, jossa on kaksi alkiota: nykyinen arvo ja setter-funktio. Destrukturointi antaa niille nimet.

    const [language, setLanguage] = useState<"fi" | "en">("fi");

Ensimmäinen alkio `language` on nykyinen arvo. Toinen alkio `setLanguage` on funktio, jolla arvoa voi muuttaa. Kun setteriä kutsutaan, React renderöi komponentin uudelleen.

### 3.2 Tilaa ei saa muuttaa suoraan

Reactissa tila on käsitettävä muuttumattomana. Älä koskaan muuta tilaa suoraan, vaan käytä aina setter-funktiota.

    // Väärin: React ei huomaa muutosta
    lessons.push("01-03");

    // Oikein: luodaan uusi taulukko ja asetetaan se tilaksi
    setLessons([...lessons, "01-03"]);

Sama koskee objekteja.

    // Väärin
    progress.completed_lessons.push("01-01");

    // Oikein
    setProgress({
        ...progress,
        completed_lessons: [...progress.completed_lessons, "01-01"],
    });

Muuttumattomuus on tärkeää siksi, että React vertaa vanhaa ja uutta tilaa viittauksien perusteella. Jos muutat samaa oliota, React ei välttämättä huomaa, että jotain muuttui.

### 3.3 Setter-funktion updater-muoto

Jos uusi tila riippuu edellisestä tilasta, käytä setter-funktion updater-muotoa.

    // Väärin: voi käyttää vanhentunutta arvoa
    setCount(count + 1);

    // Oikein: käyttää aina tuoreinta arvoa
    setCount((previous) => previous + 1);

Tämä korostuu silloin, kun useita päivityksiä tehdään nopeasti peräkkäin. React voi niputtaa päivitykset, jolloin suoraan muuttujaan viittaava laskenta voi jäädä vanhentuneeksi.

    function Counter() {
        const [count, setCount] = useState(0);

        function incrementTwice() {
            setCount((previous) => previous + 1);
            setCount((previous) => previous + 1);
        }

        return <button onClick={incrementTwice}>{count}</button>;
    }

### 3.4 Tilan nostaminen ylös

Kun kaksi komponenttia tarvitsee samaa tilaa, tila nostetaan niiden yhteiseen vanhempaan. Tätä kutsutaan nimellä **lifting state up**.

    type LessonActionsProps = {
        isCompleted: boolean;
        onToggle: () => void;
    };

    function LessonActions({ isCompleted, onToggle }: LessonActionsProps) {
        return (
            <button type="button" onClick={onToggle}>
                {isCompleted ? "Poista suoritus" : "Merkitse suoritetuksi"}
            </button>
        );
    }

    function LessonView() {
        const [isCompleted, setIsCompleted] = useState(false);

        return (
            <div>
                <h1>1.1 Sanajärjestys</h1>
                <LessonActions
                    isCompleted={isCompleted}
                    onToggle={() => setIsCompleted((previous) => !previous)}
                />
            </div>
        );
    }

Tässä `LessonView` omistaa tilan ja välittää sen lapselle propsina. Lapsi ei voi muuttaa tilaa suoraan, vaan kutsuu vanhemman antamaa callbackia. Tämä on Reactin **yksisuuntainen datavirta**: data kulkee alas propsien kautta ja tapahtumat ylös callbackien kautta.

### 3.5 Johdettu tila

Jos jokin arvo voidaan laskea olemassa olevasta tilasta, sitä ei kannata tallentaa erilliseen `useState`-muuttujaan. Sellainen arvo on **johdettu tila** (*derived state*).

    // Huono: kaksi totuuden lähdettä
    const [lessons, setLessons] = useState<Lesson[]>([]);
    const [lessonCount, setLessonCount] = useState(0);

    // Parempi: lasketaan renderöinnin yhteydessä
    const [lessons, setLessons] = useState<Lesson[]>([]);
    const lessonCount = lessons.length;

Sama koskee suoritusprosenttia. Backend palauttaa `completion_percentage`-kentän, joten frontend voi näyttää sen suoraan. Jos prosentti laskettaisiin uudelleen myös frontendissä, syntyisi riski, että kaksi lukua ovat eri mieltä.

### 3.6 Lomakkeen kontrolloitu komponentti

**Kontrolloitu komponentti** (*controlled component*) tarkoittaa, että lomakekentän arvo tulee Reactin tilasta ja muutokset viedään takaisin tilaan.

    function SearchBox() {
        const [query, setQuery] = useState("");

        return (
            <input
                type="search"
                value={query}
                onChange={(event) => setQuery(event.target.value)}
                placeholder="Etsi oppituntia..."
            />
        );
    }

Näin tilan ja käyttöliittymän välillä on yksi totuuden lähde. Voit esimerkiksi tyhjentää kentän asettamalla `setQuery("")`.

---

## 4. Sivuvaikutukset ja `useEffect`

### 4.1 Mikä on sivuvaikutus?

**Sivuvaikutus** (*side effect*) on toiminto, joka vaikuttaa komponentin ulkopuolelle. Tyypillisiä sivuvaikutuksia ovat verkkopyyntö, ajastin, selaimen `localStorage` ja DOM-manipulaatio. Reactissa sivuvaikutukset hoidetaan `useEffect`-hookilla.

    import { useEffect, useState } from "react";

    function Clock() {
        const [time, setTime] = useState(new Date().toLocaleTimeString());

        useEffect(() => {
            const timerId = window.setInterval(() => {
                setTime(new Date().toLocaleTimeString());
            }, 1000);

            return () => {
                window.clearInterval(timerId);
            };
        }, []);

        return <p>Kello: {time}</p>;
    }

`useEffect` saa kaksi argumenttia: efekti-funktion ja **dependency arrayn**. Efekti suoritetaan renderöinnin jälkeen. Jos dependency array on tyhjä, efekti suoritetaan vain kerran komponentin ilmestyessä.

### 4.2 Siivousfunktio

Efekti voi palauttaa **siivousfunktion** (*cleanup function*). React kutsuu sitä, kun komponentti poistetaan tai kun efekti suoritetaan uudelleen. Siivous on tärkeä erityisesti verkkopyynnöissä ja ajastimissa.

    useEffect(() => {
        const controller = new AbortController();

        async function load() {
            const response = await fetch("http://localhost:8000/api/courses", {
                signal: controller.signal,
            });

            const data = await response.json();
            setCourses(data);
        }

        load();

        return () => {
            controller.abort();
        };
    }, []);

`AbortController` keskeyttää käynnissä olevan pyynnön, jos komponentti poistetaan ennen kuin vastaus saapuu. Ilman siivousta React voi yrittää päivittää jo poistetun komponentin tilaa.

### 4.3 Dependency array

Dependency array kertoo Reactille, mistä arvoista efekti riippuu. Jos jokin riippuvuus muuttuu, efekti suoritetaan uudelleen.

    useEffect(() => {
        async function loadLesson() {
            const lesson = await fetchJson<LessonDetail>(
                `/api/courses/${courseId}/lessons/${lessonId}?lang=${language}`
            );
            setLesson(lesson);
        }

        loadLesson();
    }, [courseId, lessonId, language]);

Jos dependency array jätetään pois kokonaan, efekti suoritetaan jokaisen renderöinnin jälkeen. Se johtaa helposti loputtomaan silmukkaan, jos efekti päivittää tilaa.

    // Varo: tämä voi aiheuttaa loputtoman silmukan
    useEffect(() => {
        setCount(count + 1);
    });

### 4.4 React StrictMode ja kaksinkertainen suoritus

Kehitysympäristössä React voi suorittaa efektin kahdesti `StrictMode`-tilan vuoksi. Tarkoitus on paljastaa virheelliset sivuvaikutukset. Tuotantoversiossa efekti suoritetaan vain kerran. Jos efekti näyttää toimivan väärin vain kehityksessä, syy on usein puuttuva siivousfunktio tai muu epäpuhdas sivuvaikutus.

### 4.5 Milloin `useEffect`-hookia ei tarvita?

`useEffect`-hookia ei tarvita johdetun datan laskemiseen. Jos arvo voidaan laskea renderöinnin aikana, se kannattaa laskea suoraan.

    // Turha efekti
    const [fullTitle, setFullTitle] = useState("");
    useEffect(() => {
        setFullTitle(`${course.title} – ${lesson.title}`);
    }, [course, lesson]);

    // Parempi: lasketaan suoraan
    const fullTitle = `${course.title} – ${lesson.title}`;

Myöskään tapahtumankäsittelijöitä ei tarvitse kääriä `useEffect`-hookiin. Ne ovat suoria käyttäjän toimintoja.

---

## 5. Datan hakeminen ja tilan hallinta

### 5.1 Latauksen kolme tilaa

Verkkopyynnöllä on aina vähintään kolme mahdollista tilaa: lataus kesken, onnistuminen ja virhe. Hyvä komponentti näyttää käyttäjälle, missä tilassa ollaan.

    type LoadState = "loading" | "success" | "error";

    function CourseList() {
        const [courses, setCourses] = useState<CourseManifest[]>([]);
        const [state, setState] = useState<LoadState>("loading");
        const [errorMessage, setErrorMessage] = useState("");

        useEffect(() => {
            const controller = new AbortController();

            async function load() {
                try {
                    setState("loading");
                    const response = await fetch(
                        "http://localhost:8000/api/courses",
                        { signal: controller.signal }
                    );

                    if (!response.ok) {
                        throw new Error(`Palvelin vastasi: ${response.status}`);
                    }

                    const data = (await response.json()) as CourseManifest[];
                    setCourses(data);
                    setState("success");
                } catch (error) {
                    if (error instanceof DOMException && error.name === "AbortError") {
                        return;
                    }
                    setErrorMessage("Kurssien lataaminen epäonnistui.");
                    setState("error");
                }
            }

            load();

            return () => controller.abort();
        }, []);

        if (state === "loading") {
            return <p>Ladataan kursseja...</p>;
        }

        if (state === "error") {
            return <p className="error">{errorMessage}</p>;
        }

        return (
            <ul>
                {courses.map((course) => (
                    <li key={course.course_id}>{course.titles.fi}</li>
                ))}
            </ul>
        );
    }

Tämä on jo melko pitkä komponentti. Seuraavaksi erotamme datan haun omaksi **custom hookiksi**.

### 5.2 Custom hook

**Custom hook** on funktio, jonka nimi alkaa `use`-etuliitteellä ja joka käyttää muita hookeja. Sen avulla monimutkainen logiikka voidaan paketoida uudelleenkäytettäväksi.

    function useCourses() {
        const [courses, setCourses] = useState<CourseManifest[]>([]);
        const [state, setState] = useState<LoadState>("loading");
        const [errorMessage, setErrorMessage] = useState("");

        useEffect(() => {
            const controller = new AbortController();

            async function load() {
                try {
                    setState("loading");
                    const response = await fetch(
                        "http://localhost:8000/api/courses",
                        { signal: controller.signal }
                    );

                    if (!response.ok) {
                        throw new Error(`Palvelin vastasi: ${response.status}`);
                    }

                    const data = (await response.json()) as CourseManifest[];
                    setCourses(data);
                    setState("success");
                } catch (error) {
                    if (error instanceof DOMException && error.name === "AbortError") {
                        return;
                    }
                    setErrorMessage("Kurssien lataaminen epäonnistui.");
                    setState("error");
                }
            }

            load();

            return () => controller.abort();
        }, []);

        return { courses, state, errorMessage };
    }

Komponentti voi nyt keskittyä esittämiseen.

    function CourseList() {
        const { courses, state, errorMessage } = useCourses();

        if (state === "loading") {
            return <p>Ladataan kursseja...</p>;
        }

        if (state === "error") {
            return <p className="error">{errorMessage}</p>;
        }

        return (
            <ul>
                {courses.map((course) => (
                    <li key={course.course_id}>{course.titles.fi}</li>
                ))}
            </ul>
        );
    }

Custom hookit ovat hyvä tapa pitää komponentit pieninä. Samaa hookia voidaan käyttää useassa paikassa, ja sen testaaminen on helpompaa kuin koko sivun testaaminen.

### 5.3 Kilpajuoksu ja vanhentuneet vastaukset

Jos käyttäjä vaihtaa kieltä nopeasti, edellinen pyyntö voi valmistua myöhemmin kuin uusi. Silloin vanha vastaus voi ylikirjoittaa uuden. Tämän estämiseen voidaan käyttää `AbortController`-oliota tai vertaamalla pyynnön tunnistetta.

    useEffect(() => {
        const controller = new AbortController();

        async function load() {
            try {
                const response = await fetch(
                    `http://localhost:8000/api/courses/fast-english-b1-c2/lessons/01-01?lang=${language}`,
                    { signal: controller.signal }
                );
                const data = (await response.json()) as LessonDetail;
                setLesson(data);
            } catch (error) {
                if (error instanceof DOMException && error.name === "AbortError") {
                    return;
                }
                setErrorMessage("Oppitunnin lataaminen epäonnistui.");
            }
        }

        load();

        return () => controller.abort();
    }, [language]);

Kun `language` muuttuu, React suorittaa siivousfunktion ja keskeyttää edellisen pyynnön ennen uuden aloittamista. Näin vanhentunut vastaus ei pääse päivittämään tilaa.

### 5.4 Edistymisen päivittäminen

Kun käyttäjä merkitsee oppitunnin suoritetuksi, frontend lähettää POST-pyynnön ja päivittää tilan vastauksen perusteella.

    function useLessonProgress(courseId: string, lessonId: string) {
        const [progress, setProgress] = useState<CourseProgress | null>(null);
        const [isSaving, setIsSaving] = useState(false);

        async function markCompleted() {
            try {
                setIsSaving(true);
                const response = await fetch(
                    `http://localhost:8000/api/progress/${courseId}/${lessonId}`,
                    { method: "POST" }
                );

                if (!response.ok) {
                    throw new Error(`Merkintä epäonnistui: ${response.status}`);
                }

                const data = (await response.json()) as CourseProgress;
                setProgress(data);
            } catch (error) {
                console.error(error);
            } finally {
                setIsSaving(false);
            }
        }

        return { progress, isSaving, markCompleted };
    }

Tässä `isSaving` estää sen, että käyttäjä painaa painiketta useita kertoja nopeasti. Voit käyttää sitä painikkeen `disabled`-attribuutissa.

    <button
        type="button"
        onClick={markCompleted}
        disabled={isSaving}
    >
        {isSaving ? "Tallennetaan..." : "Merkitse suoritetuksi"}
    </button>

---

## 6. Lohko-renderöijä: miten oppitunnin sisältö esitetään?

### 6.1 Backendin lohkorakenne

Backend palauttaa oppitunnin `blocks`-taulukkona. Jokaisella lohkolla on `id`, `type` ja tyypistä riippuvat kentät. Luennon 3.1 tyyppi näyttää tältä:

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

Nykyinen backend tukee lohkoja `heading`, `paragraph`, `table` ja `callout`. Kuva- ja videolohkot lisätään, kun sisältöön tuodaan mediaa. Renderöijä kannattaa suunnitella niin, että uuden lohkotyypin lisääminen on helppoa.

### 6.2 Päärenderöijä

Päärenderöijä käy läpi lohkot ja valitsee jokaiselle oman komponentin.

    function LessonBlocks({ blocks }: { blocks: ContentBlock[] }) {
        return (
            <div className="lesson-blocks">
                {blocks.map((block) => (
                    <BlockRenderer key={block.id} block={block} />
                ))}
            </div>
        );
    }

    function BlockRenderer({ block }: { block: ContentBlock }) {
        switch (block.type) {
            case "heading":
                return <HeadingBlock block={block} />;
            case "paragraph":
                return <ParagraphBlock block={block} />;
            case "table":
                return <TableBlock block={block} />;
            case "callout":
                return <CalloutBlock block={block} />;
            case "image":
                return <ImageBlock block={block} />;
            case "video":
                return <VideoBlock block={block} />;
            default:
                return null;
        }
    }

`switch`-rakenne on selkeä, koska jokainen lohkotyyppi käsitellään omassa haarassaan. Tuntematon tyyppi palauttaa `null`, jolloin sovellus ei kaadu, vaikka backendissä olisi uusi lohkotyyppi, jota frontend ei vielä tunne.

### 6.3 Otsikko- ja kappalelohkot

    function HeadingBlock({ block }: { block: ContentBlock }) {
        if (!block.text) {
            return null;
        }

        if (block.level === 3) {
            return <h3>{block.text}</h3>;
        }

        return <h2>{block.text}</h2>;
    }

    function ParagraphBlock({ block }: { block: ContentBlock }) {
        if (!block.text) {
            return null;
        }

        return <p>{block.text}</p>;
    }

Otsikkotaso kannattaa rajata tunnettuihin arvoihin. Jos backendistä tulee `level: 7`, se ei ole kelvollinen HTML-otsikko. Tässä vaiheessa yksinkertainen `h2`/`h3`-jako riittää.

### 6.4 Taulukkolohko

    function TableBlock({ block }: { block: ContentBlock }) {
        if (!block.headers || !block.rows) {
            return null;
        }

        return (
            <div className="table-wrapper">
                <table>
                    <thead>
                        <tr>
                            {block.headers.map((header) => (
                                <th key={header}>{header}</th>
                            ))}
                        </tr>
                    </thead>
                    <tbody>
                        {block.rows.map((row, rowIndex) => (
                            <tr key={rowIndex}>
                                {row.map((cell, cellIndex) => (
                                    <td key={cellIndex}>{cell}</td>
                                ))}
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        );
    }

Taulukon soluilla ei ole yksilöllisiä tunnisteita, joten indeksien käyttäminen `key`-arvona on tässä hyväksyttävää, koska taulukon rakenne ei muutu dynaamisesti. Jos taulukkoon lisätään rivejä tai sarakkeita reaaliajassa, kannattaa siirtyä vakaisiin tunnisteisiin.

### 6.5 Vinkkilaatikkolohko

    function CalloutBlock({ block }: { block: ContentBlock }) {
        if (!block.text) {
            return null;
        }

        const variant = block.variant ?? "info";

        return (
            <aside className={`callout callout-${variant}`}>
                {block.title && <strong>{block.title}</strong>}
                <p>{block.text}</p>
            </aside>
        );
    }

`variant`-arvo kannattaa validoida, jos se tulee suoraan backendistä. Muuten CSS-luokka voi sisältää odottamattomia merkkejä. Tässä vaiheessa oletamme, että backend tuottaa vain tunnettuja arvoja, kuten `tip`, `warning` ja `info`.

### 6.6 Kuva- ja videolohkot

Kuvalohko tarvitsee `src`- ja `alt`-kentät. `alt`-teksti on pakollinen saavutettavuuden vuoksi: ruudunlukija lukee sen, jos kuva ei lataudu tai käyttäjä ei näe sitä.

    function ImageBlock({ block }: { block: ContentBlock }) {
        const src = block.text;

        if (!src) {
            return null;
        }

        return (
            <figure>
                <img src={src} alt={block.title ?? "Oppitunnin kuva"} />
                {block.title && <figcaption>{block.title}</figcaption>}
            </figure>
        );
    }

Videolohko käyttää selaimen omaa `<video>`-elementtiä. `controls`-attribuutti näyttää käyttäjälle toistopainikkeet.

    function VideoBlock({ block }: { block: ContentBlock }) {
        const src = block.text;

        if (!src) {
            return null;
        }

        return (
            <video controls preload="metadata">
                <source src={src} />
                Selaimesi ei tue videon toistamista.
            </video>
        );
    }

Next.js:ssä kuville on oma `next/image`-komponentti, joka optimoi kuvat ja lataa ne oikeassa koossa. Palaamme siihen Moduulissa 3.3. Tässä vaiheessa tavallinen `img`-elementti on opetuksellisesti selkeämpi.

### 6.7 Miksi lohko-renderöijä kannattaa erottaa?

Jos kaikki lohkotyypit kirjoitettaisiin yhteen suureen komponenttiin, koodi paisuisi nopeasti. Erilliset komponentit tekevät seuraavista asioista helpompia:

1. Uuden lohkotyypin lisääminen.
2. Yksittäisen lohkon testaaminen.
3. Lohkon ulkoasun muuttaminen koskematta muihin lohkoihin.
4. Virheellisen datan käsitteleminen lohkon sisällä.

Tämä on **yhden vastuun periaate** (*Single Responsibility Principle*): jokainen komponentti vastaa yhdestä asiasta.

---

## 7. Kurssin etusivu ja edistyminen

### 7.1 Kurssikortti

Kurssilista voidaan rakentaa `CourseCard`-komponenteista. Jokainen kortti saa omat propsinsa ja tietää vain omat tietonsa.

    function CourseGrid({ courses }: { courses: CourseManifest[] }) {
        return (
            <div className="course-grid">
                {courses.map((course) => (
                    <CourseCard
                        key={course.course_id}
                        courseId={course.course_id}
                        title={course.titles.fi}
                        description={course.descriptions.fi}
                        lessonCount={course.modules.reduce(
                            (total, module) => total + module.lessons.length,
                            0
                        )}
                    />
                ))}
            </div>
        );
    }

Tässä `reduce` laskee kurssin oppituntien kokonaismäärän moduuleista. Se on johdettu arvo, jota ei tarvitse tallentaa tilaan.

### 7.2 Moduulilista ja oppituntilinkit

    function ModuleList({ modules }: { modules: ModuleInfo[] }) {
        return (
            <div className="module-list">
                {modules.map((module) => (
                    <section key={module.module_id}>
                        <h2>{module.titles.fi}</h2>
                        <ul>
                            {module.lessons.map((lesson) => (
                                <li key={lesson.lesson_id}>
                                    <a href={`/lessons/${lesson.lesson_id}`}>
                                        {lesson.titles.fi}
                                    </a>
                                </li>
                            ))}
                        </ul>
                    </section>
                ))}
            </div>
        );
    }

Next.js:ssä sisäinen navigaatio kannattaa tehdä `Link`-komponentilla, joka mahdollistaa nopean asiakaspuolen navigaation. Palaamme siihen Moduulissa 3.3.

### 7.3 Edistymispalkki

Edistymispalkki on hyvä esimerkki puhtaasta esityskomponentista. Se ei omista tilaa, vaan saa prosentin propsina.

    type ProgressBarProps = {
        percentage: number;
    };

    function ProgressBar({ percentage }: ProgressBarProps) {
        const safePercentage = Math.min(100, Math.max(0, percentage));

        return (
            <div
                className="progress-bar"
                role="progressbar"
                aria-valuenow={safePercentage}
                aria-valuemin={0}
                aria-valuemax={100}
            >
                <div
                    className="progress-bar__fill"
                    style={{ width: `${safePercentage}%` }}
                />
            </div>
        );
    }

`Math.min` ja `Math.max` rajaavat arvon välille 0–100. Vaikka backend lupaa oikean prosentin, puolustava ohjelmointi estää visuaaliset ylilyönnit.

### 7.4 Suoritettujen oppituntien näyttäminen

Kun tiedämme suoritetut oppitunnit, voimme merkitä ne listassa.

    function LessonRow({
        lesson,
        isCompleted,
    }: {
        lesson: LessonReference;
        isCompleted: boolean;
    }) {
        return (
            <li className={isCompleted ? "lesson-row lesson-row--completed" : "lesson-row"}>
                <span aria-hidden="true">{isCompleted ? "✓" : "○"}</span>
                <span>{lesson.titles.fi}</span>
                <span>{lesson.estimated_minutes} min</span>
            </li>
        );
    }

Pelkkä väri tai symboli ei riitä kertomaan tilaa. Siksi mukana on myös tekstuaalinen tieto tai `aria`-attribuutti. Saavutettavuus kannattaa pitää mielessä alusta asti, ei vasta lopuksi.

---

## 8. Komponenttien suunnitteluperiaatteet

### 8.1 Yksi vastuu

Jokaisen komponentin tulisi vastata yhdestä loogisesta asiasta. `CourseCard` esittää kurssikortin. `ProgressBar` esittää edistymispalkin. `LessonBlocks` renderöi lohkot. Jos komponentti alkaa tehdä liian montaa asiaa, se kannattaa pilkkoa.

### 8.2 Esitys- ja säiliökomponentit

**Esityskomponentti** (*presentational component*) saa datan propsina ja näyttää sen. **Säiliökomponentti** (*container component*) hakee datan ja välittää sen esityskomponentille.

    // Esityskomponentti
    function CourseTitle({ title }: { title: string }) {
        return <h1>{title}</h1>;
    }

    // Säiliökomponentti
    function CourseTitleContainer({ courseId }: { courseId: string }) {
        const [title, setTitle] = useState("");

        useEffect(() => {
            async function load() {
                const course = await fetchJson<CourseManifest>(
                    `/api/courses/${courseId}`
                );
                setTitle(course.titles.fi);
            }

            load();
        }, [courseId]);

        return <CourseTitle title={title} />;
    }

Tämä jako helpottaa testaamista: esityskomponentille riittää antaa propsit, eikä verkkopyyntöjä tarvita.

### 8.3 Data alas, tapahtumat ylös

Reactin datavirta on yksisuuntainen. Vanhempi välittää dataa lapselle propsina. Lapsi ilmoittaa tapahtumista callbackilla. Näin tila pysyy hallittuna ja ennustettavana.

    function Parent() {
        const [selectedLesson, setSelectedLesson] = useState<string | null>(null);

        return (
            <LessonPicker
                selectedLesson={selectedLesson}
                onSelect={setSelectedLesson}
            />
        );
    }

    function LessonPicker({
        selectedLesson,
        onSelect,
    }: {
        selectedLesson: string | null;
        onSelect: (lessonId: string) => void;
    }) {
        return (
            <button type="button" onClick={() => onSelect("01-01")}>
                {selectedLesson ?? "Valitse oppitunti"}
            </button>
        );
    }

### 8.4 Koostaminen perinnän sijaan

Reactissa ei käytetä luokkien perintää käyttöliittymän rakentamiseen. Sen sijaan komponentteja koostetaan: pieniä komponentteja yhdistetään suuremmiksi.

    function LessonPage() {
        return (
            <Layout>
                <LessonHeader />
                <LessonBlocks blocks={[]} />
                <LessonFooter />
            </Layout>
        );
    }

`Layout` voi ympäröidä minkä tahansa sisällön. Se ei tiedä, mitä lapsia sillä on. Tämä tekee siitä joustavan.

### 8.5 Milloin optimoida?

React on nopea, eikä pieniä komponentteja tarvitse optimoida etukäteen. `React.memo`, `useMemo` ja `useCallback` ovat työkaluja, joita käytetään vasta kun on mitattu suorituskykyongelma. Ennenaikainen optimointi tekee koodista vaikealukuisempaa ilman takeita hyödystä.

---

## 9. Saavutettavuuden perusteet

Käyttöliittymän täytyy toimia myös näppäimistöllä ja ruudunlukijalla. Seuraavat periaatteet ovat suoraan sovellettavissa meidän komponentteihimme.

1. Käytä oikeita HTML-elementtejä: `<button>`, `<a>`, `<table>`, `<h1>`–`<h6>`.
2. Anna jokaiselle kuvalle mielekäs `alt`-teksti.
3. Käytä `aria-label`-attribuuttia, jos painikkeessa on vain kuvake.
4. Varmista, että kontrasti riittää sekä vaaleassa että tummassa teemassa.
5. Älä poista näkyvää kohdistusta (*focus outline*) ilman korvaavaa tyyliä.
6. Testaa näppäimistöllä: `Tab`, `Shift+Tab`, `Enter` ja välilyönti.

Esimerkki kuvakepainikkeesta:

    <button type="button" aria-label="Avaa asetukset">
        <SettingsIcon aria-hidden="true" />
    </button>

---

## 10. Yleisimmät virheet

### 10.1 Tilan mutatointi

Väärin:

    lessons.push(newLesson);
    setLessons(lessons);

Oikein:

    setLessons((previous) => [...previous, newLesson]);

### 10.2 Puuttuva `key`

Väärin:

    {lessons.map((lesson) => <li>{lesson.title}</li>)}

Oikein:

    {lessons.map((lesson) => <li key={lesson.lesson_id}>{lesson.title}</li>)}

### 10.3 Indeksin käyttäminen `key`-arvona

Indeksiä voi käyttää vain, jos lista on täysin staattinen. Jos alkioita lisätään, poistetaan tai järjestetään uudelleen, indeksi voi yhdistää väärän tilan väärään alkioon.

### 10.4 Loputon `useEffect`-silmukka

Jos efekti päivittää tilaa ja dependency array sisältää päivitettävän tilan, efekti voi suorittua loputtomasti. Tarkista aina, mitkä arvot efekti todella tarvitsee.

### 10.5 Vanhentunut tila setterissä

Jos uusi tila riippuu edellisestä, käytä updater-funktiota.

    setCount((previous) => previous + 1);

### 10.6 Johdetun tilan tallentaminen

Älä tallenna erikseen sellaista arvoa, joka voidaan laskea olemassa olevasta datasta. Se lisää synkronointivirheiden riskiä.

### 10.7 Verkkopyynnön siivouksen unohtaminen

Käytä `AbortController`-oliota ja palauta siivousfunktio `useEffect`-hookista. Muuten komponentti voi yrittää päivittää tilaansa sen jälkeen, kun se on jo poistettu.

---

## 11. Yhteenveto tärkeimmistä käsitteistä

| Käsite | Merkitys | Esimerkki projektissa |
| :--- | :--- | :--- |
| Komponentti | Uudelleenkäytettävä käyttöliittymän pala | `CourseCard`, `LessonBlocks` |
| JSX | Syntaksi käyttöliittymän kuvaamiseen | `<h1>{title}</h1>` |
| Props | Komponentin sisään tuleva data | `courseId`, `isCompleted` |
| Tila | Komponentin oma muuttuva data | `language`, `isSaving` |
| `useState` | Tilan luominen ja päivittäminen | `const [language, setLanguage] = useState("fi")` |
| `useEffect` | Sivuvaikutusten suorittaminen | Kurssien hakeminen backendista |
| Custom hook | Uudelleenkäytettävä hook-logiikka | `useCourses`, `useLessonProgress` |
| `key` | Listan alkion yksilöiminen | `key={lesson.lesson_id}` |
| Lifting state up | Tilan nostaminen yhteiseen vanhempaan | Kieli ja teema |
| Johdettu tila | Tila, joka lasketaan muusta datasta | Oppituntien määrä |

---

## 12. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Mikä on React-komponentti?

**Mallivastaus:** React-komponentti on funktio, joka palauttaa JSX:ää eli kuvauksen käyttöliittymän osasta. Komponentin nimi alkaa isolla kirjaimella, ja sitä käytetään ikään kuin se olisi HTML-elementti. Komponentti voi vastaanottaa propsina dataa ja ylläpitää omaa tilaansa. Komponentit voidaan koostaa suuremmiksi kokonaisuuksiksi, mikä tekee käyttöliittymästä uudelleenkäytettävän ja helposti ylläpidettävän.

### Kysymys 2: Mitä JSX tarkoittaa ja miksi `class`-attribuutin tilalla käytetään `className`-attribuuttia?

**Mallivastaus:** JSX on JavaScriptin laajennus, joka näyttää HTML:ltä mutta käännetään JavaScript-funktiokutsuiksi. `class` on JavaScriptin varattu sana, joten React käyttää sen sijaan `className`-attribuuttia. Vastaavasti tapahtumankäsittelijät kirjoitetaan camelCase-muodossa, kuten `onClick`. JSX:ssä JavaScript-lausekkeet sijoitetaan aaltosulkeisiin, ja komponentin täytyy palauttaa yksi juurielementti tai fragmentti.

### Kysymys 3: Miksi listan alkioilla täytyy olla `key`-attribuutti?

**Mallivastaus:** `key` auttaa Reactia tunnistamaan, mikä listan alkio on mikä päivitysten yhteydessä. Ilman `key`-attribuuttia React voi yhdistää väärän tilan väärään alkioon, kun lista muuttuu. `key`-arvon täytyy olla vakaa ja yksilöllinen, esimerkiksi `lesson_id`. Taulukon indeksiä ei kannata käyttää, jos lista voi järjestyä uudelleen.

### Kysymys 4: Mitä propsit ovat ja voiko niitä muuttaa?

**Mallivastaus:** Propsit ovat komponentin sisään tulevia arvoja, jotka välitetään komponentille sen käyttöpaikassa. Ne ovat vain luku -tyyppisiä, eli komponentti ei saa muuttaa niitä. Jos komponentin täytyy muuttaa dataa, sen täytyy kutsua vanhemman antamaa callback-funktiota tai päivittää omaa tilaansa. Tämä yksisuuntainen datavirta tekee sovelluksen tilasta ennustettavaa.

### Kysymys 5: Mitä `useState` tekee?

**Mallivastaus:** `useState` luo komponentille tilan ja palauttaa taulukon, jossa on nykyinen arvo ja setter-funktio. Kun setteriä kutsutaan uudella arvolla, React renderöi komponentin uudelleen ja päivittää käyttöliittymän. `useState`-hookia kutsutaan aina komponentin ylimmällä tasolla, ei ehtolauseiden tai silmukoiden sisällä.

### Kysymys 6: Miksi tilaa ei saa muuttaa suoraan?

**Mallivastaus:** React vertaa vanhaa ja uutta tilaa viittauksien perusteella. Jos muutat samaa taulukkoa tai oliota suoraan, viittaus pysyy samana eikä React välttämättä huomaa muutosta. Siksi tilasta pitää luoda uusi kopio esimerkiksi spread-operaattorilla ja asettaa se setterillä. Muuttumattomuus tekee myös muutosten seuraamisesta ja testaamisesta helpompaa.

### Kysymys 7: Mitä eroa on `setCount(count + 1)`- ja `setCount((previous) => previous + 1)` -kutsuilla?

**Mallivastaus:** `setCount(count + 1)` käyttää renderöinnin aikana nähtyä `count`-arvoa, joka voi olla vanhentunut, jos päivityksiä tehdään useita peräkkäin. `setCount((previous) => previous + 1)` käyttää aina tuoreinta edellistä arvoa, koska React antaa sen updater-funktiolle. Siksi updater-muoto on turvallisempi silloin, kun uusi tila riippuu edellisestä tilasta.

### Kysymys 8: Milloin `useEffect` suoritetaan ja mitä dependency array tekee?

**Mallivastaus:** `useEffect` suoritetaan renderöinnin jälkeen. Dependency array kertoo, mistä arvoista efekti riippuu. Jos jokin riippuvuus muuttuu, efekti suoritetaan uudelleen. Tyhjä dependency array tarkoittaa, että efekti suoritetaan vain kerran komponentin ilmestyessä. Jos dependency array jätetään pois, efekti suoritetaan jokaisen renderöinnin jälkeen, mikä voi johtaa loputtomaan silmukkaan.

### Kysymys 9: Miksi `useEffect`-siivousfunktio on tärkeä fetch-pyynnössä?

**Mallivastaus:** Siivousfunktio suoritetaan, kun komponentti poistetaan tai efekti suoritetaan uudelleen. Fetch-pyynnössä siivousfunktio voi keskeyttää käynnissä olevan pyynnön `AbortController`-olion avulla. Ilman siivousta vanhentunut vastaus voi saapua sen jälkeen, kun komponentti on jo poistettu tai käyttäjä on vaihtanut toiseen oppituntiin. Siivous estää turhat tilapäivitykset ja kilpajuoksutilanteet.

### Kysymys 10: Mitä tarkoittaa "lifting state up"?

**Mallivastaus:** Se tarkoittaa, että jaettu tila siirretään lähimpään yhteiseen vanhempaan komponenttiin. Vanhempi omistaa tilan ja välittää sen lapsille propsina. Lapset ilmoittavat muutoksista callback-funktioilla. Näin vältetään tilan monistaminen useaan paikkaan ja pidetään datavirta yksisuuntaisena.

### Kysymys 11: Miksi johdettua tilaa ei kannata tallentaa omaan `useState`-muuttujaan?

**Mallivastaus:** Johdettu tila voidaan laskea olemassa olevasta datasta renderöinnin aikana. Jos se tallennetaan erikseen, syntyy kaksi totuuden lähdettä, jotka voivat mennä epäsynkroniin. Esimerkiksi oppituntien määrä voidaan laskea `lessons.length`-lausekkeella, eikä sitä tarvitse päivittää erikseen jokaisen lisäyksen ja poiston yhteydessä.

### Kysymys 12: Miten lohko-renderöijä kannattaa rakentaa, jotta uusia lohkotyyppejä on helppo lisätä?

**Mallivastaus:** Lohko-renderöijä kannattaa jakaa pieneen pääkomponenttiin ja lohkokohtaisiin komponentteihin. Pääkomponentti käy läpi `blocks`-taulukon ja valitsee `switch`-rakenteella oikean komponentin. Jokainen lohkokomponentti vastaa yhdestä lohkotyypistä ja käsittelee oman datansa puuttumisen turvallisesti. Uuden lohkotyypin lisääminen vaatii silloin vain uuden `case`-haaran ja uuden komponentin, eikä koko renderöijää tarvitse kirjoittaa uudelleen.

---

## 13. Sanasto

| Termi | Selitys |
| :--- | :--- |
| React | JavaScript-kirjasto käyttöliittymien rakentamiseen komponenteista |
| Komponentti | Uudelleenkäytettävä käyttöliittymän osa |
| JSX | Syntaksi, jolla käyttöliittymä kuvataan JavaScriptin seassa |
| Props | Komponentin sisään tuleva data |
| Tila (*state*) | Komponentin oma muuttuva data |
| Hook | Reactin funktio, jolla komponentti saa lisäominaisuuksia |
| `useState` | Hook tilan luomiseen |
| `useEffect` | Hook sivuvaikutusten suorittamiseen |
| Custom hook | Itse kirjoitettu hook, joka alkaa `use`-etuliitteellä |
| Renderöinti | Prosessi, jossa React laskee käyttöliittymän uuden tilan |
| `key` | Listan alkion yksilöivä attribuutti |
| Lifting state up | Tilan siirtäminen yhteiseen vanhempaan |
| Johdettu tila | Muusta datasta laskettava arvo |
| Kontrolloitu komponentti | Lomakekenttä, jonka arvo tulee Reactin tilasta |
| Saavutettavuus (*accessibility*) | Käyttöliittymän toimivuus myös apuvälineillä |

---

## 14. Seuraava askel

Olemme nyt käyneet läpi Reactin komponentit, propsit, tilan, sivuvaikutukset ja lohko-renderöijän. Seuraavassa moduulissa (3.3) siirrymme Next.js:ään: miten sivut ja reitit rakennetaan, miten `Link`-komponentti toimii ja miten kielivalinta kannattaa toteuttaa.

Ennen seuraavaa moduulia kannattaa varmistaa, että seuraavat asiat ovat hallussa:

1. Osaat kirjoittaa funktiokomponentin ja käyttää propsia.
2. Ymmärrät, miten `useState` ja `useEffect` toimivat.
3. Osaat renderöidä listan `map`-metodilla ja antaa jokaiselle alkiolle `key`-attribuutin.
4. Osaat jakaa lohko-renderöijän pienempiin komponentteihin.
5. Ymmärrät, miksi tilaa ei saa muuttaa suoraan ja miksi johdettua tilaa ei tallenneta erikseen.
