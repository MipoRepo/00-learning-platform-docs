# Luento 3.3: Next.js & reititys

* **Moduuli:** 3. Frontend (Next.js, React & TypeScript)
* **Liittyy sovelluksen osaan:** Kolmiportainen sivurakenne (kurssikirjasto, kurssin etusivu, oppituntinäkymä), sivujen välinen navigaatio sekä käyttöliittymän kielen ja kurssin opetuskielen valinta.
* **Edellytys:** Luennot 3.1 (JavaScript & TypeScript) ja 3.2 (React-komponentit & tila). Erityisesti komponentit, propsit, `useState`, `useEffect` ja `fetchJson<T>`.

---

## 1. Johdanto: Miksi Reactin päälle tarvitaan Next.js?

React on kirjasto käyttöliittymän rakentamiseen. Se ei kuitenkaan yksinään kerro, miten sovellus jaetaan sivuihin, miten osoitteet toimivat, miten sivut ladataan palvelimella tai miten tuotantoversio rakennetaan. Nämä asiat hoitaa **Next.js**, joka on Reactin päälle rakennettu **kehys** (*framework*).

Next.js antaa meille neljä tärkeää asiaa:

1. **Tiedostopohjainen reititys** (*file-based routing*): jokainen `app`-kansion tiedosto vastaa jotain osoitetta.
2. **Layoutit**: yhteinen yläpalkki, sivupalkki ja alatunniste voidaan määritellä kerran.
3. **Palvelin- ja asiakaskomponentit**: osa koodista voidaan suorittaa palvelimella, osa selaimessa.
4. **Tuotantovalmis rakennelma**: kääntäminen, optimointi ja julkaisu ovat sisäänrakennettuja.

Meidän sovelluksessamme Next.js mahdollistaa sen, että käyttäjä voi siirtyä suoraan osoitteeseen `http://localhost:3000/courses/fast-english-b1-c2/lessons/01-01` ja nähdä oikean oppitunnin. Ilman reititystä joutuisimme rakentamaan tämän logiikan itse.

### Mitä tässä luennossa opitaan?

1. Next.js:n App Router -hakemistorakenne.
2. Staattiset ja dynaamiset reitit.
3. Layoutit, lataustilat ja virhesivut.
4. `Link`-komponentti ja ohjelmallinen navigaatio.
5. Palvelin- ja asiakaskomponenttien ero.
6. Kolmiportainen sivurakenne meidän projektissamme.
7. Käyttöliittymän kielen ja kurssin opetuskielen ero.
8. Kielivalinnan toteutusvaihtoehdot ja suositus MVP-versioon.

---

## 2. Next.js:n hakemistorakenne

### 2.1 App Router

Next.js:n nykyaikainen reititys perustuu **App Router** -malliin, joka käyttää `app`-hakemistoa. Jokainen kansio ja tiedosto muodostaa osan osoitteesta.

    frontend/
      app/
        layout.tsx
        page.tsx
        globals.css
        courses/
          [courseId]/
            page.tsx
            lessons/
              [lessonId]/
                page.tsx
      public/
      next.config.ts
      package.json
      tsconfig.json

Tärkeimmät tiedostot:

| Tiedosto | Merkitys |
| :--- | :--- |
| `app/layout.tsx` | Koko sovelluksen juurilayout, joka ympäröi kaikki sivut |
| `app/page.tsx` | Etusivu, osoite `/` |
| `app/courses/page.tsx` | Kurssilista, osoite `/courses` |
| `app/courses/[courseId]/page.tsx` | Yksittäinen kurssi, osoite `/courses/fast-english-b1-c2` |
| `app/courses/[courseId]/lessons/[lessonId]/page.tsx` | Yksittäinen oppitunti, osoite `/courses/fast-english-b1-c2/lessons/01-01` |
| `app/loading.tsx` | Lataustila koko reitille |
| `app/error.tsx` | Virhetila koko reitille |
| `app/not-found.tsx` | 404-sivu |

Hakemiston nimi `[courseId]` on **dynaaminen segmentti**. Se tarkoittaa, että sama sivu palvelee kaikkia kursseja. Segmentin arvo tulee sivukomponentin `params`-oliosta.

### 2.2 Ensimmäinen sivu

Etusivu on `app/page.tsx`. Se on oletuksena **palvelinkomponentti** (*Server Component*), joka voi olla `async` ja hakea dataa suoraan.

    export default function HomePage() {
        return (
            <main>
                <h1>Oppimisalusta</h1>
                <p>Valitse kurssi ja aloita opiskelu.</p>
            </main>
        );
    }

Kun käynnistät kehityspalvelimen komennolla `npm run dev`, sivu löytyy osoitteesta `http://localhost:3000`.

### 2.3 Juurilayout

`app/layout.tsx` on pakollinen. Se määrittelee koko sovelluksen perusrakenteen: `html`- ja `body`-elementit, fontit, yhteisen yläpalkin ja mahdollisen sivupalkin.

    import type { ReactNode } from "react";
    import Link from "next/link";
    import "./globals.css";

    export const metadata = {
        title: "Learning Platform",
        description: "Modulaarinen oppimisalusta",
    };

    export default function RootLayout({ children }: { children: ReactNode }) {
        return (
            <html lang="fi">
                <body>
                    <header className="site-header">
                        <Link href="/">Learning Platform</Link>
                    </header>
                    <div className="site-content">{children}</div>
                </body>
            </html>
        );
    }

Layout säilyy paikallaan, kun käyttäjä siirtyy sivulta toiselle. Siksi yläpalkkia ei tarvitse renderöidä uudelleen jokaisella navigaatiolla.

### 2.4 Sisäkkäiset layoutit

Layoutteja voi olla useita. Esimerkiksi kurssisivulla voi olla oma layout, joka lisää kurssin sivupalkin.

    app/
      layout.tsx
      courses/
        [courseId]/
          layout.tsx
          page.tsx
          lessons/
            [lessonId]/
              page.tsx

Kurssin layout voi näyttää kurssin nimen ja moduulivalikon.

    import type { ReactNode } from "react";

    export default function CourseLayout({ children }: { children: ReactNode }) {
        return (
            <div className="course-layout">
                <aside className="course-sidebar">
                    <p>Kurssin navigaatio</p>
                </aside>
                <section className="course-content">{children}</section>
            </div>
        );
    }

Sisäkkäiset layoutit perivät ulomman layoutin. Juurilayout antaa `html`- ja `body`-rakenteen, ja kurssilayout antaa kurssikohtaisen asettelun.

### 2.5 `layout.tsx` ja `template.tsx` ero

`layout.tsx` säilyttää tilansa navigaation aikana eikä renderöidy uudelleen. `template.tsx` puolestaan luo jokaisella navigaatiolla uuden ilmentymän, jolloin komponentin tila nollautuu.

Käytä layoutia silloin, kun osan pitää pysyä paikallaan. Käytä templatea silloin, kun haluat esimerkiksi käynnistää animaation tai nollata lomakkeen joka kerta, kun sivu avataan.

### 2.6 Erityistiedostot

Next.js tunnistaa tietyt tiedostonimet automaattisesti.

| Tiedosto | Milloin se näytetään? |
| :--- | :--- |
| `loading.tsx` | Kun sivun dataa ladataan |
| `error.tsx` | Kun sivun renderöinnissä tapahtuu virhe |
| `not-found.tsx` | Kun kutsutaan `notFound()`-funktiota tai reittiä ei ole |
| `global-error.tsx` | Kun virhe tapahtuu juurilayoutissa |

Nämä tiedostot parantavat käyttökokemusta, koska käyttäjä näkee selkeän tilan eikä tyhjää sivua.

---

## 3. Reititys

### 3.1 Staattiset reitit

Staattinen reitti syntyy, kun kansio ja tiedosto nimetään kiinteästi.

    app/page.tsx                          -> /
    app/courses/page.tsx                  -> /courses
    app/about/page.tsx                    -> /about

Staattinen reitti sopii sivuille, joiden osoite ei riipu datasta.

### 3.2 Dynaamiset reitit

Dynaaminen reitti syntyy hakasulkeista.

    app/courses/[courseId]/page.tsx       -> /courses/:courseId
    app/courses/[courseId]/lessons/[lessonId]/page.tsx
                                          -> /courses/:courseId/lessons/:lessonId

Sivukomponentti saa segmenttien arvot `params`-propsina. Next.js 15:ssä ja uudemmissa `params` on **Promise**, joka täytyy odottaa.

    type CoursePageProps = {
        params: Promise<{ courseId: string }>;
    };

    export default async function CoursePage({ params }: CoursePageProps) {
        const { courseId } = await params;

        return (
            <main>
                <h1>Kurssi: {courseId}</h1>
            </main>
        );
    }

Vanhemmissa Next.js-versioissa `params` oli tavallinen objekti. Jos luet vanhoja esimerkkejä, tarkista aina käytössä oleva versio. Meidän projektissamme käytämme uutta `Promise`-mallia.

### 3.3 `searchParams` ja kyselyparametrit

Kyselyparametrit eli osoitteen `?`-osan arvot tulevat `searchParams`-propsina. Myös se on Next.js 15:ssä Promise.

    type LessonPageProps = {
        params: Promise<{ courseId: string; lessonId: string }>;
        searchParams: Promise<{ lang?: string }>;
    };

    export default async function LessonPage({
        params,
        searchParams,
    }: LessonPageProps) {
        const { courseId, lessonId } = await params;
        const { lang } = await searchParams;

        return (
            <main>
                <h1>{lessonId}</h1>
                <p>Kieli: {lang ?? "fi"}</p>
            </main>
        );
    }

Kyselyparametri sopii hyvin valinnaiseen tietoon, kuten kielivalintaan. Polkuparametri puolestaan yksilöi resurssin.

### 3.4 Route groups

Sulkeissa oleva kansion nimi on **route group**. Se ei näy osoitteessa, mutta sen avulla voidaan ryhmitellä sivuja ja layoutteja.

    app/
      (auth)/
        login/page.tsx          -> /login
        register/page.tsx       -> /register
      (learning)/
        courses/page.tsx        -> /courses

Route group sopii esimerkiksi tilanteeseen, jossa kirjautumissivuilla on eri layout kuin opiskelusivuilla.

### 3.5 Catch-all-reitit

Kolmella pisteellä merkityt kansiot ottavat vastaan useita segmenttejä.

    app/docs/[...slug]/page.tsx     -> /docs/a, /docs/a/b, /docs/a/b/c
    app/docs/[[...slug]]/page.tsx   -> myös /docs

Näitä tarvitaan harvemmin. Meidän kolmiportainen rakenteemme tulee toimeen tavallisilla dynaamisilla segmenteillä.

### 3.6 `notFound()` ja 404-sivu

Jos kurssia tai oppituntia ei löydy, sivu kannattaa ohjata 404-tilaan. Next.js:ssä se tehdään `notFound()`-funktiolla.

    import { notFound } from "next/navigation";

    export default async function CoursePage({ params }: CoursePageProps) {
        const { courseId } = await params;
        const response = await fetch(
            `http://localhost:8000/api/courses/${courseId}`,
            { cache: "no-store" }
        );

        if (!response.ok) {
            notFound();
        }

        const course = await response.json();

        return <h1>{course.titles.fi}</h1>;
    }

`notFound()` pysäyttää renderöinnin ja näyttää lähimmän `not-found.tsx`-tiedoston sisällön.

### 3.7 Uudelleenohjaus

Palvelinkomponentissa voidaan käyttää `redirect()`-funktiota.

    import { redirect } from "next/navigation";

    export default async function OldCoursePage() {
        redirect("/courses/fast-english-b1-c2");
    }

Asiakaskomponentissa vastaava tehdään `useRouter`-hookilla.

    "use client";

    import { useRouter } from "next/navigation";

    export function BackButton() {
        const router = useRouter();

        return (
            <button type="button" onClick={() => router.back()}>
                Takaisin
            </button>
        );
    }

---

## 4. Navigaatio

### 4.1 `Link`-komponentti

Next.js:n `Link`-komponentti mahdollistaa nopean asiakaspuolen navigaation. Se esilataa (*prefetch*) näkyviin tulevia sivuja ja välttää koko sivun uudelleenlatauksen.

    import Link from "next/link";

    export function CourseCard({ courseId, title }: { courseId: string; title: string }) {
        return (
            <article>
                <h2>{title}</h2>
                <Link href={`/courses/${courseId}`}>Avaa kurssi</Link>
            </article>
        );
    }

Tavallinen `<a>`-elementti lataa koko sivun uudelleen. `Link` sen sijaan päivittää vain tarvittavan osan. Sisäisessä navigaatiossa käytetään siis aina `Link`-komponenttia.

### 4.2 Aktiivisen linkin korostaminen

`usePathname`-hook kertoo nykyisen polun. Sen avulla voidaan korostaa aktiivinen valikko.

    "use client";

    import Link from "next/link";
    import { usePathname } from "next/navigation";

    const links = [
        { href: "/", label: "Kurssit" },
        { href: "/progress", label: "Edistyminen" },
    ];

    export function MainNav() {
        const pathname = usePathname();

        return (
            <nav>
                {links.map((link) => (
                    <Link
                        key={link.href}
                        href={link.href}
                        aria-current={pathname === link.href ? "page" : undefined}
                    >
                        {link.label}
                    </Link>
                ))}
            </nav>
        );
    }

`aria-current="page"` kertoo ruudunlukijalle, mikä linkki on aktiivinen. Pelkkä väri ei riitä.

### 4.3 Ohjelmallinen navigaatio

Lomakkeen lähettämisen jälkeen voidaan siirtyä toiselle sivulle `useRouter`-hookilla.

    "use client";

    import { useRouter } from "next/navigation";
    import { useState } from "react";

    export function SearchForm() {
        const router = useRouter();
        const [query, setQuery] = useState("");

        function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
            event.preventDefault();
            router.push(`/search?q=${encodeURIComponent(query)}`);
        }

        return (
            <form onSubmit={handleSubmit}>
                <input
                    value={query}
                    onChange={(event) => setQuery(event.target.value)}
                />
                <button type="submit">Etsi</button>
            </form>
        );
    }

`encodeURIComponent` varmistaa, että käyttäjän syöte ei riko URL-osoitetta.

### 4.4 Linkit ja saavutettavuus

Jokaisella linkillä täytyy olla ymmärrettävä teksti. Pelkkä "Lue lisää" ei kerro ruudunlukijalle, mihin linkki johtaa. Jos linkin visuaalinen teksti on lyhyt, `aria-label` voi tarkentaa sitä.

    <Link href={`/courses/${courseId}`} aria-label={`Avaa kurssi ${title}`}>
        Avaa
    </Link>

---

## 5. Palvelin- ja asiakaskomponentit

### 5.1 Kaksi suoritusympäristöä

Next.js:n App Routerissa komponentit ovat oletuksena **palvelinkomponentteja** (*Server Components*). Ne suoritetaan palvelimella, eivätkä ne lähetä JavaScriptiä selaimeen. Palvelinkomponentti voi olla `async` ja hakea dataa suoraan.

**Asiakaskomponentti** (*Client Component*) merkitään tiedoston alussa direktiivillä `"use client"`. Se suoritetaan selaimessa ja voi käyttää Reactin hookeja sekä selaimen API-rajapintoja.

    "use client";

    import { useState } from "react";

    export function Counter() {
        const [count, setCount] = useState(0);

        return (
            <button type="button" onClick={() => setCount((previous) => previous + 1)}>
                {count}
            </button>
        );
    }

### 5.2 Milloin tarvitaan `"use client"`?

Asiakaskomponentti tarvitaan, jos komponentti käyttää jotain seuraavista:

1. Reactin hookeja, kuten `useState`, `useEffect` tai `useReducer`.
2. Tapahtumankäsittelijöitä, kuten `onClick` tai `onChange`.
3. Selaimen API-rajapintoja, kuten `window`, `document` tai `localStorage`.
4. Next.js:n asiakaspuolen hookeja, kuten `useRouter`, `usePathname` tai `useSearchParams`.

Pelkkä datan näyttäminen ei vaadi asiakaskomponenttia. Staattinen sisältö ja palvelimella haettu data kannattaa pitää palvelinkomponenteissa.

### 5.3 Asiakaskomponentin raja

Kun tiedostoon kirjoitetaan `"use client"`, kaikki sen tuomat komponentit kuuluvat asiakaspuolelle. Siksi direktiivi kannattaa sijoittaa mahdollisimman alas: vain se komponentti, joka oikeasti tarvitsee selainta.

    // app/courses/[courseId]/page.tsx (palvelinkomponentti)
    import { CourseProgressPanel } from "./CourseProgressPanel";

    export default async function CoursePage({ params }: CoursePageProps) {
        const { courseId } = await params;

        return (
            <main>
                <h1>Kurssi</h1>
                <CourseProgressPanel courseId={courseId} />
            </main>
        );
    }

    // app/courses/[courseId]/CourseProgressPanel.tsx (asiakaskomponentti)
    "use client";

    export function CourseProgressPanel({ courseId }: { courseId: string }) {
        // tässä voi käyttää useState- ja useEffect-hookeja
        return <p>Kurssi: {courseId}</p>;
    }

Näin suurin osa sivusta pysyy palvelinkomponenttina ja vain vuorovaikutteinen osa siirtyy selaimeen.

### 5.4 Propsien sarjoitettavuus

Palvelinkomponentista asiakaskomponenttiin voidaan välittää vain **sarjoitettavia** (*serializable*) arvoja: merkkijonoja, numeroita, taulukoita ja tavallisia objekteja. Funktioita ei voi välittää suoraan.

    // Toimii: merkkijono ja taulukko
    <CourseProgressPanel courseId={courseId} completedLessons={["01-01"]} />

    // Ei toimi: funktio palvelinkomponentista asiakaskomponenttiin
    <CourseProgressPanel onComplete={() => {}} />

Jos tarvitaan callback, se määritellään asiakaskomponentin sisällä tai erillisessä asiakaspuolen tiedostossa.

### 5.5 Palvelinkomponentin `async`

Palvelinkomponentti voi olla `async`, jolloin se voi odottaa verkkopyyntöä ennen renderöintiä.

    export default async function CoursesPage() {
        const response = await fetch("http://localhost:8000/api/courses", {
            cache: "no-store",
        });
        const courses = await response.json();

        return (
            <ul>
                {courses.map((course: { course_id: string; titles: { fi: string } }) => (
                    <li key={course.course_id}>{course.titles.fi}</li>
                ))}
            </ul>
        );
    }

Tämä on kätevää, mutta meidän projektissamme on yksi erityispiirre: backend pyörii eri portissa ja käyttäjän edistyminen muuttuu jatkuvasti. Siksi osa datasta haetaan asiakaspuolella.

---

## 6. Datan hakeminen Next.js:ssä

### 6.1 Palvelin- vai asiakaspuoli?

Molemmilla tavoilla on etunsa.

| Tapa | Edut | Haitat |
| :--- | :--- | :--- |
| Palvelinkomponentti | Nopea ensilataus, ei ylimääräistä JavaScriptiä, hyvä SEO | Ei voi käyttää käyttäjän selaimen tilaa suoraan |
| Asiakaskomponentti | Reagoi käyttäjän toimintoihin, voi käyttää `localStorage`- ja selain-API:ta | Vaatii JavaScriptiä, lataus näkyy käyttäjälle |

Meidän MVP-ratkaisumme:

1. Kurssien ja oppituntien **sisältö** voidaan hakea palvelinpuolella, koska se on kaikille sama.
2. **Edistyminen** ja **kielivalinta** haetaan asiakaspuolella, koska ne riippuvat käyttäjästä.
3. Yksinkertaisin ensimmäinen versio voi hakea kaiken asiakaspuolella, jolloin logiikka on yhdessä paikassa. Optimointi tehdään myöhemmin.

### 6.2 Välimuisti

Next.js 15:ssä `fetch` ei ole oletuksena välimuistissa. Voit pyytää välimuistia erikseen.

    // Ei välimuistia: haetaan aina tuore data
    const response = await fetch("http://localhost:8000/api/courses", {
        cache: "no-store",
    });

    // Välimuisti 60 sekunniksi
    const cachedResponse = await fetch("http://localhost:8000/api/courses", {
        next: { revalidate: 60 },
    });

Kurssien sisältö muuttuu harvoin, joten välimuisti voi olla järkevä. Edistyminen sen sijaan muuttuu joka pyynnöllä, joten se kannattaa hakea ilman välimuistia.

### 6.3 Ympäristömuuttujat

Backendin osoite kannattaa laittaa ympäristömuuttujaan. Next.js:ssä `NEXT_PUBLIC_`-etuliitteellä alkavat muuttujat ovat selaimen nähtävissä.

    # .env.local
    NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
    API_BASE_URL=http://localhost:8000

`NEXT_PUBLIC_API_BASE_URL` sopii asiakaspuolen `fetch`-kutsuille. `API_BASE_URL` ilman etuliitettä on vain palvelimen käytössä. Älä koskaan laita salaisuuksia `NEXT_PUBLIC_`-muuttujaan, koska ne päätyvät selaimeen.

    const API_BASE_URL =
        process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

### 6.4 Lataus- ja virhetilat reitittimessä

Next.js näyttää `loading.tsx`-tiedoston automaattisesti, kun sivun dataa ladataan. `error.tsx` puolestaan näyttää virheen.

    // app/courses/[courseId]/loading.tsx
    export default function Loading() {
        return <p>Ladataan kurssia...</p>;
    }

    // app/courses/[courseId]/error.tsx
    "use client";

    export default function Error({
        error,
        reset,
    }: {
        error: Error;
        reset: () => void;
    }) {
        return (
            <div>
                <h2>Jotain meni pieleen</h2>
                <p>{error.message}</p>
                <button type="button" onClick={reset}>
                    Yritä uudelleen
                </button>
            </div>
        );
    }

`error.tsx` on asiakaskomponentti, koska se tarvitsee `reset`-funktion ja painikkeen tapahtumankäsittelijän.

---

## 7. Kolmiportainen sivurakenne

### 7.1 Kolme tasoa

Sovelluksemme sivurakenne koostuu kolmesta tasosta.

1. **Kurssikirjasto:** `/` näyttää kaikki kurssit kortteina.
2. **Kurssin etusivu:** `/courses/[courseId]` näyttää kurssin kuvauksen, moduulit ja edistymisen.
3. **Oppituntinäkymä:** `/courses/[courseId]/lessons/[lessonId]` näyttää yksittäisen oppitunnin lohkot ja suorituspainikkeen.

```mermaid
flowchart TD
    "Kurssikirjasto /" -->|"Klikkaa kurssikorttia"| "Kurssin etusivu /courses/[courseId]"
    "Kurssin etusivu /courses/[courseId]" -->|"Klikkaa oppituntia"| "Oppituntinäkymä /courses/[courseId]/lessons/[lessonId]"
    "Oppituntinäkymä /courses/[courseId]/lessons/[lessonId]" -->|"Edellinen / seuraava"| "Oppituntinäkymä"
    "Oppituntinäkymä /courses/[courseId]/lessons/[lessonId]" -->|"Takaisin kurssille"| "Kurssin etusivu /courses/[courseId]"
    "Kurssin etusivu /courses/[courseId]" -->|"Takaisin kirjastoon"| "Kurssikirjasto /"
```

### 7.2 Hakemistorakenne

    app/
      layout.tsx
      page.tsx
      globals.css
      courses/
        [courseId]/
          layout.tsx
          page.tsx
          loading.tsx
          error.tsx
          lessons/
            [lessonId]/
              page.tsx
              not-found.tsx

`app/page.tsx` on kurssikirjasto. `app/courses/[courseId]/page.tsx` on kurssin etusivu. `app/courses/[courseId]/lessons/[lessonId]/page.tsx` on oppituntinäkymä.

### 7.3 Kurssin etusivun komponentit

Kurssin etusivu kokoaa yhteen kurssin otsikon, kuvauksen, moduulit ja edistymisen.

    import { notFound } from "next/navigation";
    import { CourseHeader } from "./CourseHeader";
    import { ModuleList } from "./ModuleList";
    import { CourseProgressPanel } from "./CourseProgressPanel";

    export default async function CoursePage({ params }: CoursePageProps) {
        const { courseId } = await params;
        const response = await fetch(
            `http://localhost:8000/api/courses/${courseId}`,
            { cache: "no-store" }
        );

        if (!response.ok) {
            notFound();
        }

        const course = await response.json();

        return (
            <main>
                <CourseHeader course={course} />
                <CourseProgressPanel courseId={courseId} />
                <ModuleList modules={course.modules} />
            </main>
        );
    }

`CourseHeader` ja `ModuleList` voivat olla palvelinkomponentteja, koska ne vain näyttävät dataa. `CourseProgressPanel` on asiakaskomponentti, koska se hakee ja päivittää edistymistä.

### 7.4 Oppituntinäkymän komponentit

Oppituntinäkymä hakee oppitunnin kieliversion ja näyttää lohkot.

    import { notFound } from "next/navigation";
    import { LessonBlocks } from "@/components/LessonBlocks";
    import { LessonActions } from "./LessonActions";
    import { CourseLanguageSelector } from "./CourseLanguageSelector";

    export default async function LessonPage({ params, searchParams }: LessonPageProps) {
        const { courseId, lessonId } = await params;
        const { lang } = await searchParams;
        const selectedLanguage = lang === "en" ? "en" : "fi";

        const response = await fetch(
            `http://localhost:8000/api/courses/${courseId}/lessons/${lessonId}?lang=${selectedLanguage}`,
            { cache: "no-store" }
        );

        if (!response.ok) {
            notFound();
        }

        const lesson = await response.json();

        return (
            <main>
                <CourseLanguageSelector selectedLanguage={selectedLanguage} />
                <h1>{lesson.title}</h1>
                <LessonBlocks blocks={lesson.blocks} />
                <LessonActions courseId={courseId} lessonId={lessonId} />
            </main>
        );
    }

Tässä `LessonBlocks` voi olla palvelinkomponentti, koska se vain renderöi lohkot. `LessonActions` ja `CourseLanguageSelector` ovat asiakaskomponentteja, koska ne käsittelevät käyttäjän toimintoja.

### 7.5 Murupolku

Kolmiportaisessa rakenteessa käyttäjän on helppo eksyä. **Murupolku** (*breadcrumb*) kertoo, missä ollaan.

    Kursikirjasto / Fast English / 1.1 Sanajärjestys

Murupolku kannattaa rakentaa samoista tiedoista kuin sivun otsikko. Se ei ole erillinen totuuden lähde, vaan johdettu navigaatioapu.

---

## 8. Kielivalinta ja i18n

### 8.1 Kaksi eri kielivalintaa

Meidän sovelluksessamme on kaksi toisistaan riippumatonta kielivalintaa.

1. **Käyttöliittymän kieli:** painikkeet, valikot ja virheilmoitukset ovat suomeksi tai englanniksi.
2. **Kurssin opetuskieli:** oppitunnin selitys ja sisältö ovat suomeksi tai englanniksi.

Käyttäjä voi haluta suomenkielisen käyttöliittymän mutta englanninkielisen kurssin. Siksi valinnat täytyy pitää erillään. Backend tallentaa kurssikohtaisen valinnan kenttään `preferred_course_language`, ja käyttöliittymän kielelle on omat asetukset.

### 8.2 Vaihtoehdot

| Tapa | Edut | Haitat |
| :--- | :--- | :--- |
| Kyselyparametri `?lang=fi` | Yksinkertainen, näkyy URL:ssa, helppo välittää backendille | Jokainen linkki täytyy rakentaa kieliparametrilla |
| Reittisegmentti `/fi/courses/...` | Selkeä, SEO-ystävällinen, jaettava linkki | Monimutkaistaa kaikkia reittejä ja vaatii middlewarea |
| Eväste (*cookie*) | Palvelin voi lukea kielen suoraan | Vaatii palvelinpuolen käsittelyä ja evästeiden hallintaa |
| `localStorage` | Yksinkertainen asiakaspuolella | Ei näy palvelimelle, aiheuttaa helposti hydraatio-ongelman |

### 8.3 Suositus MVP-versioon

MVP-versiossa suosittelen seuraavaa yhdistelmää:

1. **Käyttöliittymän kieli** pidetään Reactin kontekstissa ja tallennetaan `localStorage`-muistiin.
2. **Kurssin opetuskieli** pidetään kurssikohtaisena tilana ja välitetään backendille `?lang=fi|en`-parametrina.
3. **URL-osoitteet** pidetään kolmiportaisina ilman kielietuliitetta, jotta rakenne pysyy yksinkertaisena.
4. **Myöhemmin**, jos SEO tai jaettavat kielilinkit nousevat tärkeiksi, siirrytään reittipohjaiseen i18n-ratkaisuun `app/[lang]/...`.

Tämä on tietoinen kompromissi: MVP:ssä yksinkertaisuus voittaa, mutta ratkaisu on suunniteltu niin, että kielietuliitteeseen siirtyminen on myöhemmin mahdollista.

### 8.4 Kielikonteksti

Käyttöliittymän kieli voidaan jakaa koko sovellukselle React-kontekstilla.

    "use client";

    import { createContext, useContext, useEffect, useState } from "react";
    import type { ReactNode } from "react";

    type UiLanguage = "fi" | "en";

    type LanguageContextValue = {
        language: UiLanguage;
        setLanguage: (language: UiLanguage) => void;
    };

    const LanguageContext = createContext<LanguageContextValue | null>(null);

    export function LanguageProvider({ children }: { children: ReactNode }) {
        const [language, setLanguage] = useState<UiLanguage>("fi");

        useEffect(() => {
            const stored = window.localStorage.getItem("ui-language");
            if (stored === "fi" || stored === "en") {
                setLanguage(stored);
            }
        }, []);

        useEffect(() => {
            window.localStorage.setItem("ui-language", language);
            document.documentElement.lang = language;
        }, [language]);

        return (
            <LanguageContext.Provider value={{ language, setLanguage }}>
                {children}
            </LanguageContext.Provider>
        );
    }

    export function useLanguage(): LanguageContextValue {
        const context = useContext(LanguageContext);

        if (!context) {
            throw new Error("useLanguage täytyy kutsua LanguageProviderin sisällä.");
        }

        return context;
    }

Provider kääritään juurilayoutin sisään asiakaskomponenttina.

    // app/providers.tsx
    "use client";

    import type { ReactNode } from "react";
    import { LanguageProvider } from "./LanguageProvider";

    export function Providers({ children }: { children: ReactNode }) {
        return <LanguageProvider>{children}</LanguageProvider>;
    }

    // app/layout.tsx
    import { Providers } from "./providers";

    export default function RootLayout({ children }: { children: ReactNode }) {
        return (
            <html lang="fi">
                <body>
                    <Providers>{children}</Providers>
                </body>
            </html>
        );
    }

### 8.5 Hydraatio ja `localStorage`

Next.js renderöi sivun ensin palvelimella. Jos selaimessa luetaan `localStorage` heti renderöinnin aikana, palvelimen ja selaimen tulos voi erota. Tätä kutsutaan **hydraatiovirheeksi** (*hydration mismatch*).

Siksi `localStorage`-arvo luetaan vasta `useEffect`-hookissa, joka suoritetaan selaimessa ensimmäisen renderöinnin jälkeen. Alkuarvo on aina turvallinen oletus, esimerkiksi `"fi"`. Vasta efektin jälkeen kieli vaihtuu, jos käyttäjällä oli aiempi valinta.

### 8.6 Kielivalitsin

Kielivalitsin on pieni asiakaskomponentti, joka käyttää kontekstia.

    "use client";

    import { useLanguage } from "./LanguageProvider";

    export function LanguageToggle() {
        const { language, setLanguage } = useLanguage();

        return (
            <button
                type="button"
                onClick={() => setLanguage(language === "fi" ? "en" : "fi")}
                aria-label="Vaihda käyttöliittymän kieltä"
            >
                {language === "fi" ? "FI" : "EN"}
            </button>
        );
    }

Kurssin opetuskielen valitsin on erillinen komponentti, joka päivittää `?lang=`-parametrin ja tarvittaessa tallentaa valinnan backendiin tulevaisuudessa.

    "use client";

    import { usePathname, useRouter } from "next/navigation";

    export function CourseLanguageSelector({
        selectedLanguage,
    }: {
        selectedLanguage: "fi" | "en";
    }) {
        const router = useRouter();
        const pathname = usePathname();

        function changeLanguage(language: "fi" | "en") {
            router.push(`${pathname}?lang=${language}`);
        }

        return (
            <div>
                <button
                    type="button"
                    onClick={() => changeLanguage("fi")}
                    aria-pressed={selectedLanguage === "fi"}
                >
                    Suomi
                </button>
                <button
                    type="button"
                    onClick={() => changeLanguage("en")}
                    aria-pressed={selectedLanguage === "en"}
                >
                    English
                </button>
            </div>
        );
    }

`aria-pressed` kertoo, kumpi kieli on valittuna. Se on saavutettavuuden kannalta parempi kuin pelkkä väri.

### 8.7 Kielivalinnan tallentaminen backendiin

Backend palauttaa tällä hetkellä `preferred_course_language`-kentän, mutta sitä ei vielä voi päivittää erillisellä pyynnöllä. Kun kielivalinnan tallennus toteutetaan, se voidaan tehdä esimerkiksi `PATCH /api/progress/{course_id}` -pyynnöllä.

    async function savePreferredLanguage(courseId: string, language: "fi" | "en") {
        const response = await fetch(
            `http://localhost:8000/api/progress/${courseId}`,
            {
                method: "PATCH",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ preferred_course_language: language }),
            }
        );

        if (!response.ok) {
            throw new Error(`Kielen tallennus epäonnistui: ${response.status}`);
        }

        return await response.json();
    }

Tämä on seuraava backend-laajennus. Siihen asti kurssikieli voidaan säilyttää selaimen muistissa ja välittää `?lang=`-parametrina.

---

## 9. Suorituskyky ja hyvät käytännöt

### 9.1 Pidä asiakaskomponentit pieninä

Mitä vähemmän JavaScriptiä selaimelle lähetetään, sitä nopeampi sivu on. Siksi `"use client"` kannattaa sijoittaa vain niihin komponentteihin, jotka tarvitsevat selainta.

### 9.2 Käytä `Link`-komponenttia

Sisäiset linkit tehdään `Link`-komponentilla. Se mahdollistaa esilatauksen ja välttää koko sivun uudelleenlatauksen.

### 9.3 Älä hae samaa dataa kahdesti

Jos palvelinkomponentti on jo hakenut kurssin tiedot, niitä ei kannata hakea uudelleen asiakaskomponentissa. Välitä data propsina. Jos data muuttuu käyttäjän toimesta, päivitä vain se osa, joka tarvitsee päivitystä.

### 9.4 Käytä `loading.tsx`- ja `error.tsx`-tiedostoja

Käyttäjä ei saa jäädä katsomaan tyhjää sivua. Lataustila ja virhetila ovat osa hyvää käyttökokemusta, eivät ylimääräinen koriste.

### 9.5 Vältä `useEffect`-hookia palvelindatalle

Jos data on sama kaikille käyttäjille, hae se palvelinkomponentissa. `useEffect`-haku asiakaspuolella lisää turhaa JavaScriptiä ja näyttää latausvälähdyksen.

---

## 10. Yhteenveto tärkeimmistä käsitteistä

| Käsite | Merkitys | Esimerkki projektissa |
| :--- | :--- | :--- |
| App Router | Next.js:n tiedostopohjainen reititys | `app/courses/[courseId]/page.tsx` |
| `layout.tsx` | Yhteinen rakenne, joka säilyy navigaatiossa | Yläpalkki ja sivupalkki |
| `page.tsx` | Yksittäisen reitin sisältö | Kurssin etusivu |
| Dynaaminen segmentti | Reitin muuttuva osa | `[courseId]`, `[lessonId]` |
| `params` | Dynaamisen segmentin arvot | `{ courseId: "fast-english-b1-c2" }` |
| `searchParams` | Kyselyparametrien arvot | `?lang=fi` |
| `Link` | Asiakaspuolen navigaatiolinkki | Kurssikortin linkki |
| `useRouter` | Ohjelmallinen navigaatio | Lomakkeen lähetyksen jälkeen |
| Server Component | Palvelimella suoritettava komponentti | Kurssin tietojen haku |
| Client Component | Selaimessa suoritettava komponentti | Kielivalitsin ja suorituspainike |
| `"use client"` | Merkitsee tiedoston asiakaskomponentiksi | `useState`-komponentit |
| `notFound()` | Siirtää sivun 404-tilaan | Olematon kurssi |
| `loading.tsx` | Automaattinen lataustila | Kurssin lataaminen |
| `error.tsx` | Automaattinen virhetila | Verkkopyynnön epäonnistuminen |
| i18n | Kansainvälistäminen | Käyttöliittymän ja kurssin kieli |

---

## 11. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Miksi Next.js valitaan Reactin päälle?

**Mallivastaus:** React on kirjasto käyttöliittymän rakentamiseen, mutta se ei yksinään tarjoa reititystä, layoutteja, palvelinrenderöintiä eikä tuotantovalmista rakennetta. Next.js antaa nämä valmiina. Se mahdollistaa tiedostopohjaisen reitityksen, yhteiset layoutit, palvelin- ja asiakaskomponentit sekä optimoidun tuotantoversion. Näin voimme keskittyä oppimisalustan ominaisuuksiin eikä infrastruktuurin rakentamiseen.

### Kysymys 2: Miten tiedostopohjainen reititys toimii App Routerissa?

**Mallivastaus:** `app`-hakemiston kansiot ja tiedostot muodostavat osoitteen. `app/page.tsx` vastaa juurta `/`, `app/courses/page.tsx` vastaa osoitetta `/courses` ja `app/courses/[courseId]/page.tsx` vastaa dynaamista osoitetta `/courses/:courseId`. Hakasulkeissa oleva nimi on dynaaminen segmentti, jonka arvo tulee sivukomponentin `params`-propsista.

### Kysymys 3: Mikä ero on `layout.tsx`- ja `template.tsx`-tiedostoilla?

**Mallivastaus:** `layout.tsx` säilyttää tilansa ja pysyy paikallaan navigaation aikana, joten se sopii yläpalkille, sivupalkille ja muulle yhteiselle rakenteelle. `template.tsx` luo jokaisella navigaatiolla uuden ilmentymän, jolloin komponentin tila nollautuu. Templatea voidaan käyttää esimerkiksi silloin, kun halutaan käynnistää animaatio tai nollata lomake joka kerta.

### Kysymys 4: Miten dynaaminen reitti `[courseId]` toimii?

**Mallivastaus:** Hakasulkeissa oleva kansion nimi kertoo Next.js:lle, että kyseinen reitin osa on muuttuva. Kun käyttäjä avaa osoitteen `/courses/fast-english-b1-c2`, `courseId`-parametrin arvoksi tulee `"fast-english-b1-c2"`. Sivukomponentti saa arvon `params`-propsista ja voi käyttää sitä esimerkiksi backend-pyynnön rakentamiseen.

### Kysymys 5: Miksi `params` on Next.js 15:ssä Promise?

**Mallivastaus:** Next.js 15 muutti `params`- ja `searchParams`-propsit asynkronisiksi, jotta reititystä ja renderöintiä voidaan optimoida paremmin. Siksi sivukomponentissa täytyy kirjoittaa `const { courseId } = await params;`. Vanhemmissa versioissa sama arvo oli tavallinen objekti. Muutos kannattaa huomioida, kun luetaan vanhoja esimerkkejä.

### Kysymys 6: Milloin komponentti tarvitsee `"use client"`-direktiivin?

**Mallivastaus:** Komponentti tarvitsee `"use client"`-direktiivin, jos se käyttää Reactin hookeja, tapahtumankäsittelijöitä, selaimen API-rajapintoja tai Next.js:n asiakaspuolen hookeja. Pelkkä datan näyttäminen ei vaadi direktiiviä. Direktiivi kannattaa sijoittaa mahdollisimman alas, jotta mahdollisimman suuri osa sovelluksesta pysyy palvelinkomponentteina.

### Kysymys 7: Mitä eroa on palvelin- ja asiakaskomponentilla?

**Mallivastaus:** Palvelinkomponentti suoritetaan palvelimella, se voi olla `async` ja hakea dataa suoraan, eikä se lähetä JavaScriptiä selaimeen. Asiakaskomponentti suoritetaan selaimessa, ja se voi käyttää tilaa, efektejä ja selaimen API-rajapintoja. Palvelinkomponentti sopii sisällön näyttämiseen ja datan hakemiseen, asiakaskomponentti vuorovaikutteisiin osiin.

### Kysymys 8: Miten `Link` eroaa tavallisesta `<a>`-elementistä?

**Mallivastaus:** `Link`-komponentti mahdollistaa asiakaspuolen navigaation, esilataa linkin kohdesivua ja välttää koko sivun uudelleenlatauksen. Tavallinen `<a>`-elementti lataa koko sivun uudelleen, mikä on hitaampaa ja nollaa sovelluksen tilan. Sisäisessä navigaatiossa käytetään siksi `Link`-komponenttia. Ulkoisiin linkkeihin tavallinen `<a>` on edelleen oikea valinta.

### Kysymys 9: Miten kolmiportainen sivurakenne toteutetaan?

**Mallivastaus:** Rakenne toteutetaan kolmella reitillä. Kurssikirjasto on `app/page.tsx` eli `/`. Kurssin etusivu on `app/courses/[courseId]/page.tsx` eli `/courses/:courseId`. Oppituntinäkymä on `app/courses/[courseId]/lessons/[lessonId]/page.tsx` eli `/courses/:courseId/lessons/:lessonId`. Yhteinen yläpalkki ja sivupalkki voidaan toteuttaa layoutteina, ja dynaamiset segmentit välittävät kurssin ja oppitunnin tunnisteet sivukomponenteille.

### Kysymys 10: Miten käyttöliittymän kieli ja kurssin opetuskieli eroavat toisistaan?

**Mallivastaus:** Käyttöliittymän kieli kääntää painikkeet, valikot ja virheilmoitukset. Kurssin opetuskieli valitsee, millä kielellä oppitunnin sisältö näytetään. Ne ovat erillisiä valintoja, koska käyttäjä voi haluta suomenkielisen käyttöliittymän mutta englanninkielisen kurssin. Backend tallentaa kurssikohtaisen valinnan kenttään `preferred_course_language`, ja käyttöliittymän kielelle on omat asetukset.

### Kysymys 11: Miksi `localStorage`-arvoa ei saa lukea suoraan renderöinnin aikana?

**Mallivastaus:** Next.js renderöi sivun ensin palvelimella, jossa `localStorage` ei ole käytettävissä. Jos selaimessa luetaan `localStorage` suoraan renderöinnin aikana, palvelimen ja selaimen tuottama sisältö voi erota, jolloin syntyy hydraatiovirhe. Siksi arvo luetaan vasta `useEffect`-hookissa ensimmäisen renderöinnin jälkeen. Alkuarvona käytetään turvallista oletusta.

### Kysymys 12: Miten `loading.tsx` ja `error.tsx` parantavat käyttökokemusta?

**Mallivastaus:** `loading.tsx` näyttää lataustilan silloin, kun sivun dataa vielä haetaan, jolloin käyttäjä ei jää katsomaan tyhjää sivua. `error.tsx` puolestaan näyttää selkeän virheilmoituksen ja tarjoaa `reset`-funktion avulla mahdollisuuden yrittää uudelleen. Molemmat ovat osa hyvää käyttökokemusta ja vähentävät käyttäjän epävarmuutta siitä, mitä sovelluksessa tapahtuu.

---

## 12. Sanasto

| Termi | Selitys |
| :--- | :--- |
| Next.js | Reactin päälle rakennettu kehys, joka tarjoaa reitityksen ja tuotantovalmiin rakenteen |
| App Router | Next.js:n tiedostopohjainen reititysjärjestelmä |
| Reitti (*route*) | Osoite, jolla sivu avataan |
| Dynaaminen segmentti | Reitin muuttuva osa, merkitään hakasulkeilla |
| Layout | Yhteinen rakenne, joka säilyy navigaatiossa |
| Template | Rakenne, joka luodaan uudelleen jokaisella navigaatiolla |
| Server Component | Palvelimella suoritettava React-komponentti |
| Client Component | Selaimessa suoritettava React-komponentti |
| Hydraatio | Prosessi, jossa palvelimella renderöity sivu otetaan käyttöön selaimessa |
| Hydraatiovirhe | Palvelimen ja selaimen renderöinnin eroavuus |
| i18n | Kansainvälistäminen (*internationalization*) |
| Locale | Kieli- ja alueasetus, esimerkiksi `fi` tai `en` |
| Middleware | Pyyntöjen välissä suoritettava funktio, esimerkiksi kielen tunnistus |
| Prefetch | Linkin kohdesivun esilataus ennen klikkausta |

---

## 13. Seuraava askel

Olemme nyt käyneet läpi Next.js:n reitityksen, layoutit, palvelin- ja asiakaskomponentit sekä kielivalinnan suunnittelun. Seuraavassa moduulissa (3.4) siirrymme CSS:ään ja Tailwind CSS:ään: miten ulkoasu rakennetaan, miten vaalea ja tumma teema toteutetaan ja miten responsiivisuus hoidetaan.

Ennen seuraavaa moduulia kannattaa varmistaa, että seuraavat asiat ovat hallussa:

1. Osaat selittää, miten `app`-hakemiston rakenne muodostaa osoitteet.
2. Osaat kirjoittaa dynaamisen reitin ja lukea `params`-arvon.
3. Ymmärrät, milloin komponentti tarvitsee `"use client"`-direktiivin.
4. Osaat käyttää `Link`-komponenttia ja `useRouter`-hookia.
5. Ymmärrät käyttöliittymän kielen ja kurssin opetuskielen eron.
6. Tiedät, miksi `localStorage`-arvo luetaan vasta `useEffect`-hookissa.
