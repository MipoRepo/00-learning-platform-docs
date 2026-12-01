# Luento 3.4: CSS & Tailwind CSS

* **Moduuli:** 3. Frontend (Next.js, React & TypeScript)
* **Liittyy sovelluksen osaan:** Käyttöliittymän ulkoasu, kolmiportaisen rakenteen responsiivisuus, oppituntisisällön typografia sekä vaalea ja tumma teema.
* **Edellytys:** Luennot 3.1–3.3. Erityisesti React-komponentit, `useState`, `useEffect`, Next.js:n layoutit ja `"use client"`-direktiivi.

---

## 1. Johdanto: Miksi ulkoasu on tärkeä?

Toimiva sovellus ei riitä. Jos käyttäjä ei löydä painiketta, ei erota suoritettua oppituntia keskeneräisestä tai joutuu squinttaamaan huonolla kontrastilla olevaa tekstiä, käyttökokemus kärsii. **CSS** (*Cascading Style Sheets*) on kieli, jolla kerromme selaimelle, miltä sisältö näyttää.

Kurssimme käyttöliittymässä on kolme haastetta:

1. **Kolmiportainen rakenne:** kurssikirjasto, kurssin etusivu ja oppituntinäkymä tarvitsevat selkeän visuaalisen hierarkian.
2. **Responsiivisuus:** sama sovellus toimii työpöydällä, tabletilla ja puhelimella.
3. **Vaalea ja tumma teema:** pitkät opiskelusessiot sujuvat paremmin, kun käyttäjä voi valita miellyttävän teeman.

Tässä luennossa opimme CSS:n perusteet, Flexboxin ja Gridin, **Tailwind CSS** -kehyksen sekä teemanvaihdon toteutuksen. Tavoite ei ole ulkoa opetella satoja luokkia, vaan ymmärtää periaatteet, joilla ulkoasu rakennetaan johdonmukaisesti.

### Miten ulkoasu rakentuu?

```mermaid
flowchart TD
    "Design tokenit" -->|"värit, spacing, fontit"| "Tailwind-teema"
    "Tailwind-teema" -->|"luokat"| "React-komponentit"
    "React-komponentit" -->|"renderöinti"| "HTML ja CSS"
    "HTML ja CSS" -->|"selain"| "Käyttöliittymä"
    "Käyttäjä" -->|"teeman vaihto"| "ThemeProvider"
    "ThemeProvider" -->|"class dark"| "HTML ja CSS"
```

Hyvä ulkoasu ei synny yksittäisistä hienoista efekteistä, vaan johdonmukaisista säännöistä: samat värit, samat välit ja samat komponenttirakenteet toistuvat kaikkialla.

---

## 2. CSS:n perusteet

### 2.1 Mikä CSS on?

CSS koostuu säännöistä. Jokaisessa säännössä on **valitsin** (*selector*) ja joukko **määrittelyitä** (*declarations*).

    /* Valitsin: h1. Määrittelyt: color ja font-size. */
    h1 {
        color: #0f172a;
        font-size: 2rem;
    }

Valitsin kertoo, mihin elementteihin sääntö kohdistuu. Määrittely kertoo, mitä ominaisuutta muutetaan ja mihin arvoon.

### 2.2 Valitsimet ja kaskadi

Yleisimmät valitsimet:

| Valitsin | Merkitys | Esimerkki |
| :--- | :--- | :--- |
| Elementtivalitsin | Kohdistaa tiettyyn HTML-elementtiin | `p { ... }` |
| Luokkavalitsin | Kohdistaa elementteihin, joilla on luokka | `.course-card { ... }` |
| ID-valitsin | Kohdistaa yhteen yksilöityyn elementtiin | `#main { ... }` |
| Jälkeläisvalitsin | Kohdistaa elementin sisällä oleviin | `.lesson p { ... }` |
| Pseudoluokka | Kohdistaa tilaan | `button:hover { ... }` |

**Kaskadi** (*cascade*) tarkoittaa, että useampi sääntö voi kohdistua samaan elementtiin. Silloin selain ratkaisee, mikä sääntö voittaa. Ratkaisuun vaikuttavat **spesifisyys** (*specificity*), järjestys ja `!important`-määrittely.

Spesifisyyden järjestys on karkeasti:

1. Elementtivalitsin.
2. Luokkavalitsin.
3. ID-valitsin.
4. Inline-tyyli.
5. `!important`.

Käytännössä kannattaa välttää ID-valitsimia tyylittelyssä ja `!important`-määrittelyitä. Tailwindin kanssa spesifisyysongelmat vähenevät, koska tyylit ovat pääosin yksittäisiä luokkia.

### 2.3 Box model

Jokainen HTML-elementti on laatikkomalli (*box model*). Laatikolla on neljä kerrosta:

1. **Content:** varsinainen sisältö, esimerkiksi teksti tai kuva.
2. **Padding:** sisällön ja reunuksen välinen tila.
3. **Border:** reunus.
4. **Margin:** laatikon ulkopuolinen tila.

Oletuksena `width` ja `height` koskevat vain sisältöä. `box-sizing: border-box` muuttaa laskennan niin, että leveys sisältää paddingin ja reunuksen. Tailwindissä tämä on oletuksena käytössä.

    .card {
        box-sizing: border-box;
        width: 100%;
        padding: 1.5rem;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
    }

### 2.4 Display ja peruslayout

`display`-ominaisuus kertoo, miten elementti osallistuu layoutiin.

| Arvo | Merkitys |
| :--- | :--- |
| `block` | Vie koko rivin leveyden, alkaa uudelta riviltä |
| `inline` | Virtaa tekstin seassa, ei hyväksy leveyttä ja korkeutta |
| `inline-block` | Virtaa tekstin seassa mutta hyväksyy mitat |
| `flex` | Ottaa käyttöön Flexbox-layoutin |
| `grid` | Ottaa käyttöön Grid-layoutin |
| `none` | Piilottaa elementin |

### 2.5 Yksiköt

CSS:ssä on useita yksiköitä. Tärkeimmät:

| Yksikkö | Merkitys | Milloin käytetään |
| :--- | :--- | :--- |
| `px` | Kuvapiste | Reunukset, hienosäätö |
| `rem` | Juurifontin koko, yleensä 16 px | Fonttikoot ja välit |
| `em` | Elementin oman fontin koko | Komponentin sisäinen skaalaus |
| `%` | Prosentti vanhemmasta | Leveydet |
| `vh` / `vw` | Näkymän korkeus ja leveys | Koko näkymän korkuiset osiot |
| `dvh` | Dynaaminen näkymän korkeus | Mobiilin selainpalkit huomioiva korkeus |

Mobiilissa `100vh` voi olla ongelmallinen, koska selaimen osoitepalkki muuttaa näkymän korkeutta. Siksi nykyaikainen ratkaisu on `min-h-dvh` tai `100dvh`.

### 2.6 Värit ja typografia

Värit voidaan kirjoittaa monella tavalla: nimettyinä (`red`), heksadesimaaleina (`#ff0000`), `rgb()`-funktiolla tai `hsl()`-funktiolla. Nykyaikaisissa projekteissa käytetään usein **design tokeneita** eli nimettyjä muuttujia, kuten `--color-accent`.

Typografiassa tärkeitä ominaisuuksia ovat:

1. `font-family`: fonttiperhe.
2. `font-size`: kirjainkoko.
3. `font-weight`: kirjainten paksuus.
4. `line-height`: riviväli.
5. `letter-spacing`: kirjainten väli.
6. `max-width`: tekstin enimmäisleveys luettavuuden vuoksi.

Pitkän tekstin luettavuuden kultainen sääntö on noin 60–75 merkkiä rivillä. Siksi oppituntisisältö kannattaa rajata esimerkiksi `max-w-3xl`-luokalla.

### 2.7 Responsiivisuus

Responsiivinen suunnittelu tarkoittaa, että ulkoasu mukautuu näytön kokoon. Periaate on **mobile first**: suunnitellaan ensin pieni näyttö ja laajennetaan sitä isommille näytöille.

CSS:ssä tämä tehdään **mediakyselyillä** (*media query*).

    .course-grid {
        display: grid;
        grid-template-columns: 1fr;
        gap: 1rem;
    }

    @media (min-width: 768px) {
        .course-grid {
            grid-template-columns: repeat(2, 1fr);
        }
    }

    @media (min-width: 1024px) {
        .course-grid {
            grid-template-columns: repeat(3, 1fr);
        }
    }

Tailwindissä sama asia ilmaistaan etuliitteillä `md:` ja `lg:`.

### 2.8 CSS-muuttujat

**CSS-muuttujat** (*custom properties*) mahdollistavat arvojen uudelleenkäytön ja teeman vaihtamisen.

    :root {
        --color-background: #ffffff;
        --color-foreground: #0f172a;
        --color-accent: #4f46e5;
    }

    .dark {
        --color-background: #020617;
        --color-foreground: #e2e8f0;
        --color-accent: #818cf8;
    }

    body {
        background-color: var(--color-background);
        color: var(--color-foreground);
    }

Kun `.dark`-luokka lisätään `html`-elementtiin, kaikki muuttujat vaihtuvat kerralla. Tämä on teemanvaihdon perusta.

---

## 3. Flexbox ja Grid

### 3.1 Flexbox

**Flexbox** on yksiulotteinen layout-malli. Se sopii rivien ja sarakkeiden asetteluun, kun halutaan jakaa tilaa elementtien kesken.

    .toolbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
    }

Tärkeimmät ominaisuudet:

| Ominaisuus | Merkitys |
| :--- | :--- |
| `flex-direction` | Rivin suunta: `row` tai `column` |
| `justify-content` | Jakaa tilaa pääakselilla |
| `align-items` | Kohdistaa poikittaisakselilla |
| `gap` | Elementtien välinen tila |
| `flex-wrap` | Sallii rivittyvän |
| `flex-grow` | Kuinka paljon elementti kasvaa |
| `flex-shrink` | Kuinka paljon elementti kutistuu |

Tailwindissä:

    <div className="flex items-center justify-between gap-4">
        <h1>Kurssi</h1>
        <button type="button">Asetukset</button>
    </div>

Flexbox sopii erityisesti yläpalkkiin, painikeriveihin ja kortin sisäiseen asetteluun.

### 3.2 Grid

**Grid** on kaksiulotteinen layout-malli. Se sopii ruudukkoihin, joissa on sekä rivejä että sarakkeita.

    .course-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(16rem, 1fr));
        gap: 1.5rem;
    }

`auto-fit` ja `minmax` tekevät ruudukosta automaattisesti responsiivisen: sarakkeita tulee niin monta kuin tilaan mahtuu.

Tailwindissä:

    <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
        <article>Kurssi 1</article>
        <article>Kurssi 2</article>
        <article>Kurssi 3</article>
    </div>

### 3.3 Milloin Flexbox ja milloin Grid?

Käytä Flexboxia, kun asettelet asioita yhteen suuntaan: riviin tai sarakkeeseen. Käytä Gridiä, kun tarvitset sekä rivejä että sarakkeita tai kun haluat ruudukon, joka mukautuu automaattisesti.

Käytännössä molempia käytetään usein samassa komponentissa: Grid jakaa sivun pääalueet, ja Flexbox hoitaa yksittäisen kortin sisäisen asettelun.

---

## 4. Tailwind CSS

### 4.1 Utility-first-ajattelu

**Tailwind CSS** on **utility-first**-kehys. Sen sijaan että kirjoittaisimme jokaiselle komponentille oman CSS-luokan, yhdistämme valmiita apuluokkia suoraan JSX:ään.

    <article className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <h2 className="text-xl font-semibold text-slate-900">Kurssin nimi</h2>
        <p className="mt-2 text-slate-600">Kurssin kuvaus</p>
    </article>

Jokainen luokka tekee yhden asian: `rounded-xl` pyöristää kulmat, `border` lisää reunuksen, `p-6` lisää paddingin ja `shadow-sm` lisää varjon.

Utility-first-ajattelun edut:

1. Tyylit ovat lähellä komponenttia, joten kokonaisuus on helpompi nähdä.
2. Luokkien nimet eivät ole keksittyjä, joten nimeämisongelmia on vähemmän.
3. Käyttämättömät tyylit poistetaan automaattisesti tuotantoversiosta.
4. Responsiivisuus ja teemat ovat yksinkertaisia variantteja.

Haaste on se, että pitkät luokkaluettelot voivat tehdä JSX:stä vaikealukuista. Siksi komponentit kannattaa pitää pieninä ja toistuvat yhdistelmät kannattaa kapseloida omiksi komponenteikseen.

### 4.2 Asennus Next.js-projektiin

Tailwind CSS:n nykyaikainen versio (v4) asennetaan Next.js-projektiin seuraavasti.

    npm install tailwindcss @tailwindcss/postcss postcss

Luodaan `postcss.config.mjs`.

    const config = {
        plugins: {
            "@tailwindcss/postcss": {},
        },
    };

    export default config;

Lisätään `app/globals.css`-tiedostoon Tailwindin tuonti.

    @import "tailwindcss";

Lopuksi varmistetaan, että juurilayout tuo tyylitiedoston.

    import "./globals.css";

Tailwind v4 ei tarvitse erillistä `tailwind.config.js`-tiedostoa oletusasetuksilla. Teeman mukautukset tehdään CSS:ssä `@theme`-lohkolla. Jos käytössä on Tailwind v3, asennus ja asetukset poikkeavat hieman: silloin käytetään `tailwind.config.ts`-tiedostoa ja `content`-polkuja. Tässä luennossa keskitymme v4:n malliin.

### 4.3 Perusluokat

Tailwindin luokat jakautuvat aihealueisiin. Alla on meidän projektimme kannalta tärkeimmät.

| Aihe | Esimerkkiluokat |
| :--- | :--- |
| Layout | `flex`, `grid`, `block`, `hidden` |
| Asettelu | `items-center`, `justify-between`, `gap-4` |
| Koko | `w-full`, `max-w-3xl`, `min-h-dvh` |
| Väli | `p-4`, `px-6`, `py-2`, `mt-4`, `space-y-4` |
| Reunus | `border`, `border-slate-200`, `rounded-xl` |
| Tausta | `bg-white`, `bg-slate-50`, `bg-indigo-600` |
| Teksti | `text-sm`, `text-xl`, `font-semibold`, `text-slate-900` |
| Varjo | `shadow-sm`, `shadow-lg` |
| Siirtymä | `transition-colors`, `duration-200` |

Luokkien järjestyksellä ei ole toiminnallista merkitystä, mutta johdonmukainen järjestys helpottaa lukemista. Suosittu järjestys on layout, koko, väli, reunus, tausta, teksti ja efekti.

### 4.4 Responsiiviset variantit

Tailwindin breakpointit ovat mobile first -periaatteella.

| Etuliite | Vähimmäisleveys |
| :--- | :--- |
| `sm:` | 40rem (640 px) |
| `md:` | 48rem (768 px) |
| `lg:` | 64rem (1024 px) |
| `xl:` | 80rem (1280 px) |
| `2xl:` | 96rem (1536 px) |

Esimerkki responsiivisesta ruudukosta:

    <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
        {courses.map((course) => (
            <CourseCard key={course.course_id} course={course} />
        ))}
    </div>

Luokka `grid-cols-1` on oletus pienellä näytöllä. `md:grid-cols-2` ottaa kaksi saraketta käyttöön 768 pikselistä alkaen. `lg:grid-cols-3` ottaa kolme saraketta käyttöön 1024 pikselistä alkaen.

### 4.5 Tila- ja teemavariantit

Tailwindissä on valmiit variantit vuorovaikutustiloille.

    <button
        type="button"
        className="rounded-lg bg-indigo-600 px-4 py-2 text-white transition-colors hover:bg-indigo-700 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-500"
    >
        Merkitse suoritetuksi
    </button>

`hover:` kohdistuu hiiren osoittimeen. `focus-visible:` kohdistuu näppäimistökohdistukseen. `active:` kohdistuu painallukseen. `disabled:` kohdistuu pois päältä olevaan elementtiin.

Teemavariantti `dark:` kohdistuu tummaan teemaan.

    <article className="bg-white text-slate-900 dark:bg-slate-900 dark:text-slate-100">
        ...
    </article>

### 4.6 Mukautettu teema `@theme`-lohkolla

Tailwind v4:ssä omat design tokenit määritellään CSS:ssä.

    @import "tailwindcss";

    @theme {
        --color-brand-50: #eef2ff;
        --color-brand-100: #e0e7ff;
        --color-brand-500: #6366f1;
        --color-brand-600: #4f46e5;
        --color-brand-700: #4338ca;
        --font-sans: "Inter", system-ui, sans-serif;
    }

Tämän jälkeen luokat `bg-brand-600` ja `text-brand-700` ovat käytettävissä.

Teeman voi rakentaa myös semanttisten muuttujien varaan. Silloin komponentit käyttävät nimiä kuten `bg-background` ja `text-foreground`, eivät suoria värisävyjä.

    :root {
        --background: #ffffff;
        --foreground: #0f172a;
        --surface: #f8fafc;
        --border: #e2e8f0;
        --accent: #4f46e5;
    }

    .dark {
        --background: #020617;
        --foreground: #e2e8f0;
        --surface: #0f172a;
        --border: #1e293b;
        --accent: #818cf8;
    }

    @theme inline {
        --color-background: var(--background);
        --color-foreground: var(--foreground);
        --color-surface: var(--surface);
        --color-border: var(--border);
        --color-accent: var(--accent);
    }

Nyt komponentti voi käyttää luokkia `bg-background`, `text-foreground`, `border-border` ja `bg-accent`. Kun teema vaihtuu, värit vaihtuvat automaattisesti ilman, että jokaiseen komponenttiin tarvitsee kirjoittaa `dark:`-varianttia.

### 4.7 Luokkien yhdistäminen ja `cn`-apufunktio

Joskus luokka riippuu tilasta. Silloin voidaan käyttää ehdollista merkkijonoa.

    <div className={isCompleted ? "bg-green-100" : "bg-slate-100"}>
        ...
    </div>

Kun ehtoja on useita, merkkijonojen yhdistäminen vaikeutuu. Siihen voidaan käyttää `clsx`-kirjastoa ja `tailwind-merge`-kirjastoa.

    import clsx from "clsx";
    import { twMerge } from "tailwind-merge";

    function cn(...inputs: Parameters<typeof clsx>) {
        return twMerge(clsx(inputs));
    }

    <div
        className={cn(
            "rounded-lg border p-4",
            isCompleted && "border-green-300 bg-green-50",
            isSaving && "opacity-60"
        )}
    >
        ...
    </div>

`twMerge` ratkaisee ristiriitaiset Tailwind-luokat niin, että viimeisin voittaa. Se on hyödyllinen erityisesti silloin, kun komponentille annetaan omat luokat propsina.

### 4.8 Milloin `@apply`-direktiiviä kannattaa käyttää?

`@apply`-direktiivi kopioi Tailwind-luokkien tyylit omaan CSS-luokkaan.

    .btn-primary {
        @apply rounded-lg bg-indigo-600 px-4 py-2 text-white hover:bg-indigo-700;
    }

Tämä voi olla hyödyllistä esimerkiksi kolmannen osapuolen kirjaston tyylittelyssä tai silloin, kun sama tyyli toistuu monessa paikassa eikä komponenttia voi jakaa. Pääsääntöisesti kannattaa kuitenkin suosia suoria luokkia JSX:ssä ja komponenttien jakamista. Liiallinen `@apply` palauttaa meidät takaisin tilanteeseen, jossa tyylit ovat kaukana käyttöpaikastaan.

---

## 5. Light/Dark Mode

### 5.1 Teemanvaihdon strategiat

Teemanvaihtoon on kolme yleistä tapaa.

1. **Järjestelmän asetus:** käytetään `prefers-color-scheme`-mediakyselyä. Käyttäjä ei voi vaihtaa teemaa sovelluksessa.
2. **Luokka tai data-attribuutti:** `html`-elementtiin lisätään `.dark`-luokka tai `data-theme="dark"`. Käyttäjä voi vaihtaa teemaa.
3. **Molemmat:** oletuksena järjestelmän asetus, mutta käyttäjä voi valita vaalean tai tumman ja valinta muistetaan.

Meidän sovelluksessamme käytetään kolmatta tapaa. Käyttäjä voi valita vaalean tai tumman teeman, ja valinta tallennetaan `localStorage`-muistiin. Jos valintaa ei ole, käytetään järjestelmän asetusta.

### 5.2 Tailwindin `dark`-variantti

Tailwindissä `dark:`-variantti toimii oletuksena `prefers-color-scheme`-asetuksen mukaan. Jos haluamme luokkapohjaisen teeman, se täytyy määritellä erikseen.

Tailwind v4:ssä luokkapohjainen dark-variantti määritellään CSS:ssä.

    @import "tailwindcss";

    @custom-variant dark (&:where(.dark, .dark *));

Tämän jälkeen `dark:`-luokat aktivoituvat, kun `html`-elementissä on `dark`-luokka.

    <html lang="fi" class="dark">

Tailwind v3:ssa vastaava asetus oli `darkMode: "class"` tiedostossa `tailwind.config.ts`.

### 5.3 ThemeProvider

Teeman tila jaetaan koko sovellukselle React-kontekstilla. Tässä on yksinkertainen toteutus.

    "use client";

    import { createContext, useContext, useEffect, useState } from "react";
    import type { ReactNode } from "react";

    type Theme = "light" | "dark";

    type ThemeContextValue = {
        theme: Theme;
        toggleTheme: () => void;
    };

    const ThemeContext = createContext<ThemeContextValue | null>(null);

    function getInitialTheme(): Theme {
        const stored = window.localStorage.getItem("theme");
        if (stored === "light" || stored === "dark") {
            return stored;
        }

        return window.matchMedia("(prefers-color-scheme: dark)").matches
            ? "dark"
            : "light";
    }

    export function ThemeProvider({ children }: { children: ReactNode }) {
        const [theme, setTheme] = useState<Theme>("light");

        useEffect(() => {
            setTheme(getInitialTheme());
        }, []);

        useEffect(() => {
            document.documentElement.classList.toggle("dark", theme === "dark");
            document.documentElement.style.colorScheme = theme;
            window.localStorage.setItem("theme", theme);
        }, [theme]);

        function toggleTheme() {
            setTheme((previous) => (previous === "light" ? "dark" : "light"));
        }

        return (
            <ThemeContext.Provider value={{ theme, toggleTheme }}>
                {children}
            </ThemeContext.Provider>
        );
    }

    export function useTheme(): ThemeContextValue {
        const context = useContext(ThemeContext);

        if (!context) {
            throw new Error("useTheme täytyy kutsua ThemeProviderin sisällä.");
        }

        return context;
    }

Provider kääritään juurilayoutin sisään samalla tavalla kuin kielikonteksti.

    <Providers>
        <ThemeProvider>{children}</ThemeProvider>
    </Providers>

### 5.4 Väärän teeman välähdys (*FOUC*)

Jos teema luetaan vasta Reactin latauduttua, sivu voi välähtää ensin vaaleana ja vaihtua sitten tummaksi. Tätä kutsutaan nimellä **FOUC** (*Flash of Unstyled Content*) tai tarkemmin väärän teeman välähdykseksi.

Ratkaisu on lukea tallennettu teema mahdollisimman aikaisin, ennen kuin sivu renderöidään. Next.js:ssä tämä voidaan tehdä pienellä inline-skriptillä `head`-osassa tai käyttämällä `next-themes`-kirjastoa, joka hoitaa asian puolestamme.

    <script
        dangerouslySetInnerHTML={{
            __html: `
                try {
                    const stored = localStorage.getItem("theme");
                    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
                    if (stored === "dark" || (!stored && prefersDark)) {
                        document.documentElement.classList.add("dark");
                    }
                } catch (error) {}
            `,
        }}
    />

Kun skripti on suoritettu ennen näkyvää sisältöä, käyttäjä ei näe välähdystä. `next-themes` on tuotantokäytössä suositeltava vaihtoehto, koska se käsittelee myös hydration- ja SSR-erikoistapaukset.

### 5.5 ThemeToggle-komponentti

    "use client";

    import { useTheme } from "./ThemeProvider";

    export function ThemeToggle() {
        const { theme, toggleTheme } = useTheme();
        const isDark = theme === "dark";

        return (
            <button
                type="button"
                onClick={toggleTheme}
                aria-label={isDark ? "Vaihda vaaleaan teemaan" : "Vaihda tummaan teemaan"}
                className="rounded-lg p-2 text-slate-600 transition-colors hover:bg-slate-100 dark:text-slate-300 dark:hover:bg-slate-800"
            >
                {isDark ? "☀️" : "🌙"}
            </button>
        );
    }

Pelkkä emoji ei ole riittävä kuvaus ruudunlukijalle, joten `aria-label` on tärkeä. Visuaalinen kuvake ja tekstuaalinen kuvaus täydentävät toisiaan.

### 5.6 Semanttiset värit ja kontrasti

Teeman värit kannattaa määritellä semanttisina muuttujina, ei suorina sävyinä. Silloin komponentti pyytää `background`-väriä, ja teema päättää, mikä sävy sillä hetkellä on.

    :root {
        --background: #ffffff;
        --foreground: #0f172a;
        --muted: #475569;
        --surface: #f8fafc;
        --border: #e2e8f0;
        --accent: #4f46e5;
        --accent-foreground: #ffffff;
    }

    .dark {
        --background: #020617;
        --foreground: #e2e8f0;
        --muted: #94a3b8;
        --surface: #0f172a;
        --border: #1e293b;
        --accent: #818cf8;
        --accent-foreground: #020617;
    }

Kontrasti kannattaa tarkistaa sekä vaaleassa että tummassa teemassa. WCAG-ohjeen mukaan tavallisen tekstin kontrastisuhde taustaan tulisi olla vähintään 4.5:1 ja suuren tekstin vähintään 3:1. Pelkkä tumma harmaa vaalealla taustalla ei aina riitä.

### 5.7 Teeman tallennus

Teema voidaan tallentaa `localStorage`-muistiin, kuten yllä tehtiin. Vaihtoehtoisesti se voidaan tallentaa evästeeseen, jolloin palvelin voi lukea sen ja renderöidä oikean teeman jo ensimmäisellä kerralla. Evästepohjainen ratkaisu vaatii enemmän työtä, mutta poistaa välähdyksen kokonaan ilman inline-skriptiä.

MVP-versiossa `localStorage` ja inline-skripti ovat riittävä ratkaisu. Jos teema halutaan synkronoida laitteiden välillä, se voidaan myöhemmin tallentaa backendin `preferences`-rakenteeseen.

---

## 6. Projektin design system

### 6.1 Värit

Käytämme kolmea roolia: tausta, pinta ja korostus. Jokaisella on vaalea ja tumma arvo.

| Rooli | Vaalea | Tumma | Käyttö |
| :--- | :--- | :--- | :--- |
| Background | `#ffffff` | `#020617` | Koko sivun tausta |
| Foreground | `#0f172a` | `#e2e8f0` | Ensisijainen teksti |
| Muted | `#475569` | `#94a3b8` | Toissijainen teksti |
| Surface | `#f8fafc` | `#0f172a` | Kortit ja paneelit |
| Border | `#e2e8f0` | `#1e293b` | Reunukset |
| Accent | `#4f46e5` | `#818cf8` | Painikkeet ja linkit |

Korostusväriä käytetään säästeliäästi. Jos kaikki on korostettua, mikään ei erotu.

### 6.2 Typografia

Käytämme yhtä fonttiperhettä ja selkeää kokoskaalaa.

| Käyttö | Tailwind-luokka | Koko |
| :--- | :--- | :--- |
| Sivun otsikko | `text-3xl font-bold` | 30 px |
| Osion otsikko | `text-2xl font-semibold` | 24 px |
| Kortin otsikko | `text-xl font-semibold` | 20 px |
| Leipäteksti | `text-base leading-relaxed` | 16 px |
| Pieni teksti | `text-sm text-muted` | 14 px |

Oppituntisisällössä riviväli kannattaa pitää väljänä (`leading-relaxed`), koska pitkä teksti rasittaa silmiä helpommin kuin lyhyt.

### 6.3 Spacing

Käytämme 4 pikselin perusyksikköä. Tailwindin `p-4` on 16 pikseliä, `p-6` on 24 pikseliä ja `gap-8` on 32 pikseliä. Johdonmukainen spacing tekee ulkoasusta rauhallisen.

| Käyttö | Luokka |
| :--- | :--- |
| Pieni väli | `gap-2`, `p-2` |
| Normaali väli | `gap-4`, `p-4` |
| Kortin sisäväli | `p-6` |
| Osioiden väli | `space-y-8` |
| Sivun reunus | `px-4 sm:px-6 lg:px-8` |

### 6.4 Komponenttien ulkoasu

Toistuvat komponentit kannattaa suunnitella kerran ja käyttää uudelleen.

**Kurssikortti:** valkoinen pinta, pyöristetyt kulmat, kevyt varjo ja selkeä otsikko.

    <article className="rounded-xl border border-border bg-surface p-6 shadow-sm transition-shadow hover:shadow-md">
        <h2 className="text-xl font-semibold text-foreground">{title}</h2>
        <p className="mt-2 text-sm text-muted">{description}</p>
    </article>

**Ensisijainen painike:** korostusväri, valkoinen teksti ja selkeä kohdistus.

    <button
        type="button"
        className="rounded-lg bg-accent px-4 py-2 font-medium text-accent-foreground transition-colors hover:opacity-90 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-accent"
    >
        Aloita kurssi
    </button>

**Toissijainen painike:** läpinäkyvä tausta ja reunus.

    <button
        type="button"
        className="rounded-lg border border-border bg-transparent px-4 py-2 font-medium text-foreground transition-colors hover:bg-surface"
    >
        Peruuta
    </button>

### 6.5 Kolmiportainen responsiivinen layout

Työpöydällä kurssin sivupalkki on vasemmalla ja sisältö oikealla. Mobiilissa sivupalkki muuttuu avattavaksi valikoksi.

    <div className="mx-auto flex min-h-dvh w-full max-w-7xl flex-col lg:flex-row">
        <aside className="hidden w-72 shrink-0 border-r border-border lg:block">
            <CourseSidebar />
        </aside>
        <main className="min-w-0 flex-1 px-4 py-6 sm:px-6 lg:px-8">
            {children}
        </main>
    </div>

Mobiilissa sivupalkki piilotetaan `hidden`-luokalla ja näytetään `lg:block`-luokalla vasta isommilla näytöillä. Mobiilin valikko voidaan toteuttaa erillisenä komponenttina, joka avautuu painikkeesta.

    <button
        type="button"
        className="rounded-lg p-2 lg:hidden"
        aria-label="Avaa valikko"
    >
        ☰
    </button>

### 6.6 Oppituntisisällön typografia

Oppitunnin sisältö on pitkää tekstiä, taulukoita ja vinkkilaatikoita. Sille kannattaa antaa oma typografia-alue.

    <div className="prose prose-slate max-w-3xl dark:prose-invert">
        <LessonBlocks blocks={lesson.blocks} />
    </div>

`prose`-luokat tulevat Tailwindin typography-pluginista. Ne antavat otsikoille, kappaleille, listoille ja taulukoille järkevät oletustyylit ilman, että jokaista elementtiä täytyy tyylitellä erikseen.

Tailwind v4:ssä plugin otetaan käyttöön CSS:ssä.

    @plugin "@tailwindcss/typography";

Taulukot kannattaa kääriä vaakavieritettävään säiliöön, jotta ne eivät riko layoutia pienellä näytöllä.

    <div className="overflow-x-auto">
        <table className="w-full border-collapse text-left text-sm">
            ...
        </table>
    </div>

---

## 7. Esimerkkejä komponenteista

### 7.1 Kurssikortti

    type CourseCardProps = {
        title: string;
        description: string;
        lessonCount: number;
        href: string;
    };

    export function CourseCard({
        title,
        description,
        lessonCount,
        href,
    }: CourseCardProps) {
        return (
            <article className="flex h-full flex-col rounded-xl border border-border bg-surface p-6 shadow-sm transition-shadow hover:shadow-md">
                <h2 className="text-xl font-semibold text-foreground">{title}</h2>
                <p className="mt-2 flex-1 text-sm leading-relaxed text-muted">
                    {description}
                </p>
                <div className="mt-4 flex items-center justify-between text-sm text-muted">
                    <span>{lessonCount} oppituntia</span>
                    <a
                        href={href}
                        className="font-medium text-accent hover:underline"
                    >
                        Avaa kurssi
                    </a>
                </div>
            </article>
        );
    }

`flex h-full flex-col` varmistaa, että kortit venyvät samaan korkeuteen ruudukossa. `flex-1` työntää alaosan linkin kortin pohjaan.

### 7.2 Edistymispalkki

    type ProgressBarProps = {
        percentage: number;
    };

    export function ProgressBar({ percentage }: ProgressBarProps) {
        const safePercentage = Math.min(100, Math.max(0, percentage));

        return (
            <div
                className="h-2 w-full overflow-hidden rounded-full bg-slate-200 dark:bg-slate-800"
                role="progressbar"
                aria-valuenow={safePercentage}
                aria-valuemin={0}
                aria-valuemax={100}
            >
                <div
                    className="h-full rounded-full bg-accent transition-[width] duration-300"
                    style={{ width: `${safePercentage}%` }}
                />
            </div>
        );
    }

Leveys annetaan inline-tyylinä, koska se riippuu dynaamisesta prosentista. Tailwindin staattiset luokat eivät pysty ilmaisemaan mielivaltaista prosenttia ilman laajaa luokkasarjaa.

### 7.3 Vinkkilaatikko

    type CalloutProps = {
        variant?: "info" | "tip" | "warning";
        title?: string;
        children: React.ReactNode;
    };

    const calloutStyles = {
        info: "border-blue-200 bg-blue-50 text-blue-950 dark:border-blue-900 dark:bg-blue-950 dark:text-blue-100",
        tip: "border-green-200 bg-green-50 text-green-950 dark:border-green-900 dark:bg-green-950 dark:text-green-100",
        warning: "border-amber-200 bg-amber-50 text-amber-950 dark:border-amber-900 dark:bg-amber-950 dark:text-amber-100",
    };

    export function Callout({ variant = "info", title, children }: CalloutProps) {
        return (
            <aside className={`rounded-lg border p-4 ${calloutStyles[variant]}`}>
                {title && <strong className="block font-semibold">{title}</strong>}
                <div className="mt-1 text-sm leading-relaxed">{children}</div>
            </aside>
        );
    }

Varianttien tyylit on koottu yhteen objektiin, jotta uuden variantin lisääminen on helppoa. Tässäkin tapauksessa `cn`-apufunktio voisi olla hyödyllinen.

### 7.4 Painike

    type ButtonProps = {
        variant?: "primary" | "secondary";
        children: React.ReactNode;
        onClick?: () => void;
    };

    export function Button({ variant = "primary", children, onClick }: ButtonProps) {
        const base =
            "rounded-lg px-4 py-2 font-medium transition-colors focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2";

        const variants = {
            primary: "bg-accent text-accent-foreground hover:opacity-90 focus-visible:outline-accent",
            secondary: "border border-border bg-transparent text-foreground hover:bg-surface focus-visible:outline-accent",
        };

        return (
            <button type="button" onClick={onClick} className={`${base} ${variants[variant]}`}>
                {children}
            </button>
        );
    }

### 7.5 Sivupalkki

    export function CourseSidebar({ modules }: { modules: ModuleInfo[] }) {
        return (
            <nav className="space-y-6 p-4" aria-label="Kurssin navigaatio">
                {modules.map((module) => (
                    <section key={module.module_id}>
                        <h2 className="text-sm font-semibold uppercase tracking-wide text-muted">
                            {module.titles.fi}
                        </h2>
                        <ul className="mt-2 space-y-1">
                            {module.lessons.map((lesson) => (
                                <li key={lesson.lesson_id}>
                                    <a
                                        href={`/lessons/${lesson.lesson_id}`}
                                        className="block rounded-md px-3 py-2 text-sm text-foreground transition-colors hover:bg-surface"
                                    >
                                        {lesson.titles.fi}
                                    </a>
                                </li>
                            ))}
                        </ul>
                    </section>
                ))}
            </nav>
        );
    }

Sivupalkissa kannattaa korostaa aktiivinen oppitunti esimerkiksi `aria-current="page"`-attribuutilla ja taustavärillä. Pelkkä väri ei riitä kertomaan tilaa.

---

## 8. Yleisimmät virheet

### 8.1 Liian monta korostusväriä

Jos jokainen painike, linkki ja otsikko on eri värinen, käyttäjä ei tiedä, mihin katse kannattaa kohdistaa. Käytä yhtä korostusväriä ja sen sävyjä.

### 8.2 Kontrastin laiminlyönti

Vaaleanharmaa teksti valkoisella taustalla näyttää tyylikkäältä suunnittelijan näytöllä mutta voi olla lukukelvoton heikommalla näytöllä. Tarkista kontrasti molemmissa teemoissa.

### 8.3 Kohdistuksen poistaminen

`outline: none` ilman korvaavaa tyyliä tekee näppäimistökäytöstä mahdotonta. Käytä `focus-visible`-tyylejä, jotka näkyvät selkeästi.

### 8.4 Mobiilin unohtaminen

Suunnittele ensin pieni näyttö ja laajenna sitten. Testaa vähintään 375 pikselin leveydellä, 768 pikselin tabletilla ja 1280 pikselin työpöydällä.

### 8.5 Kuvien mittojen puuttuminen

Jos kuvalla ei ole leveyttä ja korkeutta, sivu voi hypähtää, kun kuva latautuu. Käytä `width`- ja `height`-attribuutteja tai `aspect-ratio`-luokkaa.

### 8.6 `h-screen` mobiilissa

`h-screen` voi aiheuttaa ongelmia mobiiliselaimen osoitepalkin vuoksi. Käytä `min-h-dvh`-luokkaa.

### 8.7 Liiallinen `@apply`

Jos suurin osa tyyleistä on `@apply`-luokissa, olet käytännössä kirjoittanut oman CSS-kehyksen. Suosi suoria luokkia ja komponenttien jakamista.

### 8.8 Teeman välähdys

Jos teema luetaan vasta Reactin latauduttua, sivu voi välähtää väärän värisenä. Käytä inline-skriptiä tai `next-themes`-kirjastoa.

---

## 9. Ulkoasun testaaminen

Ulkoasun toimivuutta kannattaa testata järjestelmällisesti.

1. **Selaimen device toolbar:** testaa 375 px, 768 px, 1024 px ja 1440 px leveydet.
2. **Teemanvaihto:** käy läpi kaikki kolme päänäkymää vaaleassa ja tummassa teemassa.
3. **Kontrasti:** tarkista teksti ja painikkeet kontrastityökalulla.
4. **Näppäimistö:** navigoi koko sivu `Tab`-näppäimellä ja varmista, että kohdistus näkyy.
5. **Zoomaus:** suurenna sivu 200 prosenttiin ja varmista, ettei sisältö leikkaudu.
6. **Lighthouse:** aja saavutettavuus- ja suorituskykytarkastus.
7. **Tulostus:** jos oppitunteja halutaan tulostaa, tarkista tulostusnäkymä erikseen.

---

## 10. Yhteenveto tärkeimmistä käsitteistä

| Käsite | Merkitys | Esimerkki projektissa |
| :--- | :--- | :--- |
| CSS | Kieli, jolla määritellään ulkoasu | Värit, välit, typografia |
| Box model | Elementin sisältö, padding, reunus ja margin | Korttien sisäväli |
| Flexbox | Yksiulotteinen layout | Yläpalkki ja painikerivit |
| Grid | Kaksiulotteinen layout | Kurssikorttien ruudukko |
| Media query | Näytön koon mukaan vaihtuva tyyli | Mobiili, tabletti, työpöytä |
| CSS-muuttuja | Uudelleenkäytettävä arvo | `--color-accent` |
| Tailwind CSS | Utility-first-kehys | `rounded-xl p-6 shadow-sm` |
| Responsiivinen variantti | Breakpoint-etuliite | `md:grid-cols-2` |
| `dark:`-variantti | Tummassa teemassa aktivoituva tyyli | `dark:bg-slate-900` |
| Design token | Nimetty suunnitteluarvo | `--color-background` |
| FOUC | Väärän teeman välähdys | Estetään inline-skriptillä |
| Kontrasti | Tekstin ja taustan ero | WCAG 4.5:1 |

---

## 11. Kertauskysymykset ja mallivastaukset

### Kysymys 1: Mikä on CSS:n tehtävä ja miten se liittyy HTML:ään?

**Mallivastaus:** HTML määrittelee sisällön rakenteen ja merkityksen, kun taas CSS määrittelee, miltä sisältö näyttää. CSS kohdistuu valitsimilla HTML-elementteihin ja antaa niille tyylejä, kuten värejä, fontteja, välejä ja asetteluja. Ilman CSS:ää sivu olisi pelkkä tyylitön tekstivirta. Ilman HTML:ää CSS:llä ei olisi mitään kohdistettavaa.

### Kysymys 2: Mitä box model tarkoittaa?

**Mallivastaus:** Box model kuvaa, miten jokainen HTML-elementti muodostuu neljästä kerroksesta: sisältö, padding, reunus ja margin. Sisältö on varsinainen teksti tai kuva, padding on sisällön ja reunuksen välinen tila, reunus on näkyvä viiva ja margin on elementin ulkopuolinen tila. `box-sizing: border-box` helpottaa laskentaa, koska silloin leveys sisältää paddingin ja reunuksen.

### Kysymys 3: Milloin kannattaa käyttää Flexboxia ja milloin Gridiä?

**Mallivastaus:** Flexbox sopii yksiulotteiseen asetteluun eli rivin tai sarakkeen sisällä tapahtuvaan jakamiseen. Sitä käytetään esimerkiksi yläpalkissa, painikeriveissä ja kortin sisäisessä asettelussa. Grid sopii kaksiulotteiseen asetteluun, jossa on sekä rivejä että sarakkeita, kuten kurssikorttien ruudukkoon. Usein molempia käytetään samassa näkymässä eri tasoilla.

### Kysymys 4: Mitä mobile first -periaate tarkoittaa?

**Mallivastaus:** Mobile first tarkoittaa, että ulkoasu suunnitellaan ensin pienelle näytölle ja laajennetaan sitten isommille näytöille. Tällöin varmistetaan, että tärkein sisältö toimii jo kapealla näytöllä, eikä mobiiliversiota jätetä jälkikäteen tehtäväksi. Tailwindissä tämä näkyy siten, että perusluokat ovat pienelle näytölle ja `md:`- ja `lg:`-etuliitteet lisäävät ominaisuuksia isommille näytöille.

### Kysymys 5: Mikä on Tailwind CSS:n utility-first-ajatus?

**Mallivastaus:** Utility-first tarkoittaa, että tyylit rakennetaan pienistä, yhden asian tekevistä apuluokista suoraan JSX:ään. Esimerkiksi `rounded-xl`, `p-6` ja `shadow-sm` tekevät kukin yhden asian. Luokkia yhdistelemällä syntyy komponentin ulkoasu. Etuna on, että tyylit ovat lähellä käyttöpaikkaa ja käyttämättömät tyylit poistuvat tuotantoversiosta. Haasteena on pitkien luokkaluetteloiden hallinta, jota helpottaa komponenttien jakaminen.

### Kysymys 6: Miten Tailwindin responsiiviset variantit toimivat?

**Mallivastaus:** Responsiiviset variantit ovat etuliitteitä, kuten `sm:`, `md:`, `lg:`, `xl:` ja `2xl:`. Ne aktivoivat luokan, kun näytön leveys ylittää kyseisen breakpointin. Koska Tailwind on mobile first, perusluokka toimii pienellä näytöllä ja etuliitteellinen luokka ottaa ominaisuuden käyttöön isommalla näytöllä. Esimerkiksi `grid-cols-1 md:grid-cols-2 lg:grid-cols-3` tuottaa yhden, kahden tai kolmen sarakkeen ruudukon näytön koon mukaan.

### Kysymys 7: Miten `dark:`-variantti toimii ja mitä se vaatii?

**Mallivastaus:** `dark:`-variantti aktivoi luokan, kun tumma teema on käytössä. Oletuksena Tailwind voi käyttää järjestelmän `prefers-color-scheme`-asetusta. Jos halutaan käyttäjän valitsema luokkapohjainen teema, `dark:`-variantti täytyy määritellä luokkaan perustuvaksi. Tailwind v4:ssä se tehdään `@custom-variant`-direktiivillä ja lisäämällä `dark`-luokka `html`-elementtiin. Tailwind v3:ssa vastaava asetus oli `darkMode: "class"`.

### Kysymys 8: Miksi teeman välähdys syntyy ja miten se estetään?

**Mallivastaus:** Teeman välähdys syntyy, kun sivu renderöidään ensin oletusteemalla ja vasta Reactin latauduttua luetaan tallennettu teema. Käyttäjä näkee hetken väärän värisen sivun. Välähdys estetään lukemalla teema mahdollisimman aikaisin ennen näkyvää renderöintiä. Käytännössä se tehdään pienellä inline-skriptillä `head`-osassa tai käyttämällä `next-themes`-kirjastoa, joka hoitaa ajoituksen ja hydration-erikoistapaukset.

### Kysymys 9: Miksi semanttiset värimuuttujat ovat hyödyllisiä?

**Mallivastaus:** Semanttiset värimuuttujat kuvaavat käyttötarkoitusta, eivät tiettyä sävyä. Esimerkiksi `--background`, `--foreground` ja `--accent` kertovat, mihin väriä käytetään. Kun teema vaihtuu, muuttujien arvot vaihtuvat ja kaikki komponentit päivittyvät automaattisesti. Jos komponenteissa olisi suoria sävyjä, kuten `bg-white`, tumman teeman tuki vaatisi jokaisen komponentin muuttamista erikseen.

### Kysymys 10: Miten varmistat, että ulkoasu on saavutettava?

**Mallivastaus:** Käytän oikeita HTML-elementtejä, varmistan riittävän kontrastin molemmissa teemoissa, säilytän näkyvän kohdistuksen näppäimistökäytössä ja annan kuville mielekkäät `alt`-tekstit. Testaan sivun näppäimistöllä, zoomauksella ja ruudunlukijalla sekä ajan kontrasti- ja saavutettavuustarkastukset. Pelkkä ulkoasun katsominen ei riitä, koska saavutettavuusongelmat eivät aina näy visuaalisesti.

### Kysymys 11: Milloin `@apply`-direktiiviä kannattaa käyttää?

**Mallivastaus:** `@apply` kannattaa käyttää silloin, kun sama tyylikokonaisuus toistuu monessa paikassa eikä sitä voi kapseloida komponenttiin, tai kun tyylitellään kolmannen osapuolen kirjaston tuottamaa rakennetta. Pääsääntöisesti kannattaa suosia suoria Tailwind-luokkia JSX:ssä ja jakaa toistuvat rakenteet omiksi komponenteikseen. Liiallinen `@apply` etäännyttää tyylit käyttöpaikastaan ja tekee muutosten seuraamisesta vaikeampaa.

### Kysymys 12: Miten kolmiportainen layout toteutetaan responsiivisesti?

**Mallivastaus:** Työpöydällä käytetään kahta palstaa: kiinteä sivupalkki ja joustava sisältöalue. Sivupalkki piilotetaan pienillä näytöillä ja näytetään `lg:block`-luokalla vasta 1024 pikselistä alkaen. Mobiilissa sivupalkin tilalla on avattava valikko. Pääsäiliö käyttää `flex-col`-luokkaa pienellä näytöllä ja `lg:flex-row`-luokkaa isommalla, jolloin rakenne mukautuu ilman erillisiä sivupohjia.

---

## 12. Sanasto

| Termi | Selitys |
| :--- | :--- |
| CSS | Kieli, jolla määritellään verkkosivun ulkoasu |
| Kaskadi | Sääntöjen järjestys ja painoarvo, joka ratkaisee voittavan tyylin |
| Spesifisyys | Valitsimen painoarvo kaskadissa |
| Box model | Elementin sisältö, padding, reunus ja margin |
| Flexbox | Yksiulotteinen layout-malli |
| Grid | Kaksiulotteinen layout-malli |
| Media query | Näytön koon mukaan aktivoituva tyylisääntö |
| CSS-muuttuja | Uudelleenkäytettävä arvo, joka voidaan määritellä uudelleen |
| Tailwind CSS | Utility-first-tyylikehys |
| Utility class | Yhden asian tekevä tyyliluokka |
| Breakpoint | Näytön leveyden raja-arvo, jossa ulkoasu muuttuu |
| Design token | Nimetty suunnitteluarvo, kuten väri tai väli |
| Teema | Värien ja tyylien kokonaisuus, esimerkiksi vaalea tai tumma |
| FOUC | Väärän teeman tai tyylin hetkellinen välähdys |
| Kontrasti | Tekstin ja taustan välinen ero |
| WCAG | Verkkosisällön saavutettavuusohjeet |

---

## 13. Seuraava askel

Olemme nyt käyneet läpi CSS:n perusteet, Flexboxin ja Gridin, Tailwind CSS:n sekä vaalean ja tumman teeman toteutuksen. Moduulin 3 neljä luentoa muodostavat yhdessä frontendin teoreettisen perustan: JavaScript ja TypeScript, React-komponentit ja tila, Next.js:n reititys sekä ulkoasu.

Seuraavaksi laaditaan **frontendin toteutussuunnitelma**, jossa päätetään konkreettisesti:

1. Frontend-projektin hakemistorakenne ja riippuvuudet.
2. Käytettävä Tailwind-versio ja teeman toteutustapa.
3. Kielivalinnan lopullinen ratkaisu ja mahdollinen `PATCH /api/progress/{course_id}` -laajennus.
4. Kolmiportaisen sivurakenteen komponenttijako.
5. Ensimmäisen toteutusvaiheen rajaus ja hyväksymiskriteerit.

Vasta hyväksytyn suunnitelman jälkeen siirrytään varsinaiseen koodaukseen.

Ennen seuraavaa vaihetta kannattaa varmistaa, että seuraavat asiat ovat hallussa:

1. Ymmärrät box modelin ja CSS:n kaskadin perusajatuksen.
2. Osaat valita Flexboxin ja Gridin välillä tilanteen mukaan.
3. Osaat kirjoittaa responsiivisia Tailwind-luokkia mobile first -periaatteella.
4. Ymmärrät, miten `dark:`-variantti ja `ThemeProvider` toimivat yhdessä.
5. Tiedät, miksi semanttiset värimuuttujat helpottavat teemanvaihtoa.
6. Osaat tarkistaa ulkoasun saavutettavuuden perusasiat.
