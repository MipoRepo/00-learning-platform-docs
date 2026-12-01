# Toteutussuunnitelma – Frontend (Next.js, React, TypeScript & Tailwind CSS)

* **Moduuli:** 3. Frontend (Next.js, React & TypeScript)
* **Liittyy sovelluksen osaan:** Kolmiportainen käyttöliittymä, kurssisisällön renderöinti, edistymisen seuranta, kielivalinta ja vaalea/tumma teema.
* **Edellytys:** Luennot 3.1–3.4 sekä backend v0.2.0 (16 läpäistyä `pytest`-testiä).
* **Tila:** Suunnitelma hyväksytty. Vaiheet F0–F6 on toteutettu ja testattu; frontend on MVP-valmis.

---

## 1. Tavoite

Rakennetaan `00-learning-platform-app`-repositorion `frontend/`-hakemistoon Next.js-sovellus, joka toteuttaa MVP-vaatimusten mukaisen kolmiportaisen käyttöliittymän:

1. **Kurssikirjasto** osoitteessa `/`.
2. **Kurssin etusivu** osoitteessa `/courses/[courseId]`.
3. **Oppituntinäkymä** osoitteessa `/courses/[courseId]/lessons/[lessonId]`.

Sovellus hakee sisällön olemassa olevasta FastAPI-backendistä, näyttää lohkopohjaisen oppituntisisällön, tallentaa suoritusmerkinnät `progress.json`-tiedostoon sekä tukee käyttöliittymän kieltä, kurssin opetuskieltä ja vaalea/tumma-teemaa.

Tämä dokumentti on **suunnitelma**, ei toteutus. Koodaus alkaa vasta, kun suunnitelma on hyväksytty.

---

## 2. Rajaus ja lähtötilanne

### 2.1 Nykytila

| Asia | Tila |
| :--- | :--- |
| Backend | v0.2.0, 7 reittiä, 16 `pytest`-testiä |
| Kurssipaketti | `content-modules/fast-english-b1-c2/`, 1 moduuli ja 1 oppitunti kielillä `fi` ja `en` |
| Frontend-kansio | `frontend/` sisältää Next.js-rungon sekä vaiheet F0–F3 |
| Node.js | v23.9.0 |
| npm | 10.9.2 |
| Python | 3.11.9 |

### 2.2 Backendin nykyiset reitit

| Metodi | Reitti | Käyttötarkoitus |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Palvelimen tilan tarkistus |
| `GET` | `/api/courses` | Kaikkien kurssien listaus |
| `GET` | `/api/courses/{course_id}` | Yhden kurssin metatiedot ja moduulit |
| `GET` | `/api/courses/{course_id}/lessons/{lesson_id}?lang=fi\|en` | Oppitunnin sisältö kieliversiona |
| `GET` | `/api/progress/{course_id}` | Kurssin edistyminen |
| `POST` | `/api/progress/{course_id}/{lesson_id}` | Oppitunnin merkitseminen suoritetuksi |
| `DELETE` | `/api/progress/{course_id}/{lesson_id}` | Suoritusmerkinnän poisto |

### 2.3 Mikä kuuluu tähän vaiheeseen

1. Next.js-projektin runko, TypeScript, Tailwind CSS ja kehitystyökalut.
2. Kolme päätason näkymää ja niiden välinen navigaatio.
3. Lohkojen renderöinti tyypeille `heading`, `paragraph`, `table` ja `callout`.
4. Edistymisen haku, merkintä ja poisto.
5. Käyttöliittymän kieli (`fi` / `en`) ja kurssin opetuskieli (`?lang=fi|en`).
6. Vaalea ja tumma teema muistinvaraisesti.
7. Responsiivinen layout, saavutettavuuden perusteet ja virhetilat.
8. Manuaalinen hyväksyntätestaus testitapauksilla TC-01…TC-07.

### 2.4 Mikä ei kuulu tähän vaiheeseen

1. Kirjautuminen ja käyttäjätilit.
2. Tietokanta; MVP käyttää edelleen paikallisia JSON-tiedostoja.
3. Tekoälyavusteinen sisällöntuotanto.
4. Kuvien ja videoiden lohkot; ne vaativat backendin skeemalaajennuksen.
5. `PATCH /api/progress/{course_id}` -reitti kielivalinnan pysyvään tallennukseen.
6. Playwright-automaatio, CI-putki ja tuotantojulkaisu.
7. Monikäyttöinen edistyminen tai pilvisynkronointi.

---

## 3. Teknologia- ja työkalupäätökset

| Päätös | Valinta | Perustelu |
| :--- | :--- | :--- |
| Kehys | Next.js 16+ App Router | Luennon 3.3 mukainen reititys ja layoutit |
| Kieli | TypeScript `strict`-tilassa | Backendin skeemoja vastaavat tyypit |
| UI-kirjasto | React 19 | Next.js 16:n oletus |
| Tyylit | Tailwind CSS v4 | Luennon 3.4 mukainen `@theme`-malli |
| Tailwind-integraatio | `@tailwindcss/turbopack` | Next.js 16:n Turbopack-pohjainen oletus |
| Paketinhallinta | npm | Valmiiksi asennettu, ei lisäriippuvuuksia |
| Tilanhallinta | React Context + `useState` | Ei ulkoista tilakirjastoa MVP:ssä |
| Lomakkeet | Ei lomakekirjastoa | Käyttöliittymässä vain painikkeita ja valintoja |
| Ikonit | Tekstiemojit tai pienet SVG:t | Vältetään raskas ikonikirjasto |
| Testaus | `tsc`, ESLint, `next build`, manuaaliset TC:t | Playwright myöhemmin |

### 3.1 Lisäriippuvuudet

Tuotantoriippuvuuksia pyritään välttämään. Harkitaan vain kahta pientä apukirjastoa:

1. `clsx` ehdollisten luokkien yhdistämiseen.
2. `tailwind-merge` ristiriitaisten Tailwind-luokkien ratkaisemiseen.

Molemmat ovat pieniä, ilmaisia ja toimivat ilman verkkopalvelua. Jos `cn`-apufunktiota ei tarvita, myös nämä voidaan jättää pois.

### 3.2 Ympäristömuuttujat

    # frontend/.env.local
    NEXT_PUBLIC_API_BASE_URL=http://localhost:8000

Selain käyttää vain `NEXT_PUBLIC_`-etuliitteistä osoitetta. Salaisuuksia ei laiteta tähän tiedostoon. Mukaan lisätään `frontend/.env.local.example`, jossa on sama esimerkki ilman oikeita arvoja.

---

## 4. Arkkitehtuuri ja vastuunjako

```mermaid
flowchart LR
    "Selain" -->|"HTTP"| "Next.js (localhost:3000)"
    "Next.js (localhost:3000)" -->|"Palvelinkomponentit: GET"| "FastAPI (localhost:8000)"
    "Next.js (localhost:3000)" -->|"Asiakaskomponentit: GET/POST/DELETE"| "FastAPI (localhost:8000)"
    "FastAPI (localhost:8000)" -->|"Luku ja kirjoitus"| "content-modules/ ja data/progress.json"
```

### 4.1 Palvelin- ja asiakaskomponenttien työnjako

| Vastuu | Suorituspaikka | Perustelu |
| :--- | :--- | :--- |
| Kurssilista ja kurssin metatiedot | Palvelinkomponentti | Sama kaikille, hyvä ensilataus |
| Oppitunnin sisältö kieliversiona | Palvelinkomponentti | Sama kaikille, `?lang=` luetaan `searchParams`-propsista |
| Edistymisen haku | Asiakaskomponentti | Käyttäjäkohtainen tila ja päivitys |
| Suoritusmerkinnän `POST` / `DELETE` | Asiakaskomponentti | Käyttäjän toiminto ja optimistinen päivitys |
| Käyttöliittymän kieli | Asiakaskonteksti | Tallennetaan `localStorage`-muistiin |
| Teema | Asiakaskonteksti | Tallennetaan `localStorage`-muistiin |
| Kurssin opetuskieli | URL-parametri `?lang=` | Jaettava linkki ja backend-yhteensopivuus |

### 4.2 Datan hakemisen periaate

1. Palvelinkomponentit hakevat sisällön `fetch`-kutsulla ja `cache: "no-store"` -asetuksella.
2. Asiakaskomponentit hakevat edistymisen `useEffect`-hookissa ja päivittävät sen jälkeen paikallista tilaa.
3. Virheellinen HTTP-vastaus käsitellään näkyvänä virhetilana, ei tyhjänä sivuna.
4. Backendin ollessa sammutettu käyttäjä saa selkeän ohjeen käynnistää `uvicorn`.
5. Next.js 16:n Cache Components -tilassa dynaaminen haku kääritään `Suspense`-rajaan, jotta sivun staattinen runko voidaan prerenderöidä ja kurssit striimata perässä.

---

## 5. Hakemistorakenne

    frontend/
      app/
        layout.tsx
        page.tsx
        loading.tsx
        globals.css
        providers.tsx
        not-found.tsx
        error.tsx
        courses/
          [courseId]/
            layout.tsx
            page.tsx
            loading.tsx
            error.tsx
            not-found.tsx
            lessons/
              [lessonId]/
                page.tsx
                loading.tsx
                error.tsx
                not-found.tsx
      components/
        layout/
          AppHeader.tsx
          MobileMenu.tsx
          LanguageToggle.tsx
          ThemeToggle.tsx
          SkipLink.tsx
        courses/
          CourseCard.tsx
          CourseGrid.tsx
          CourseGridSkeleton.tsx
          CourseLibraryIntro.tsx
          CourseLibrarySkeleton.tsx
          CourseHeader.tsx
          CourseLanguageSelector.tsx
          CourseLanguageSync.tsx
          CoursePageSkeleton.tsx
          CourseProgressBadge.tsx
          CourseProgressPanel.tsx
          ContinueButton.tsx
          ModuleList.tsx
        lessons/
          ModuleTabs.tsx
          LessonSidebar.tsx
          LessonHeader.tsx
          LessonPageSkeleton.tsx
          LessonBlocks.tsx
          LessonActions.tsx
        ui/
          Breadcrumbs.tsx
          Button.tsx
          ProgressBar.tsx
          Callout.tsx
          EmptyState.tsx
          ErrorState.tsx
          NotFoundState.tsx
          TranslatedText.tsx
      contexts/
        LanguageProvider.tsx
        ThemeProvider.tsx
      lib/
        api.ts
        types.ts
        i18n.ts
        cn.ts
        progress.ts
        preferences.ts
        theme.ts
        courseLanguage.ts
      public/
      .env.local.example
      next.config.ts
      package.json
      tsconfig.json

### 5.1 Tiedostojen vastuut

| Tiedosto | Vastuu |
| :--- | :--- |
| `app/layout.tsx` | Juurilayout, fontit, teeman alustusskripti ja providerit |
| `app/providers.tsx` | Käärii `LanguageProvider`- ja `ThemeProvider`-kontekstit |
| `app/globals.css` | Tailwindin tuonti, design tokenit ja `dark`-variantti |
| `app/page.tsx` | Kurssikirjasto |
| `app/courses/[courseId]/page.tsx` | Kurssin etusivu |
| `app/courses/[courseId]/lessons/[lessonId]/page.tsx` | Oppituntinäkymä |
| `lib/api.ts` | Kaikki `fetch`-kutsut ja virheiden normalisointi |
| `lib/types.ts` | Backendin skeemoja vastaavat TypeScript-tyypit |
| `lib/i18n.ts` | Käyttöliittymän käännökset ja `t`-apufunktio |
| `lib/progress.ts` | Edistymisen apufunktiot ja seuraavan oppitunnin valinta |
| `lib/cn.ts` | Ehdollisten Tailwind-luokkien yhdistäminen |

---

## 6. Reititys ja URL-rakenne

### 6.1 Päätason reitit

| Reitti | Sivu | Tärkein sisältö |
| :--- | :--- | :--- |
| `/` | Kurssikirjasto | Kurssikortit ja kokonaisedistyminen |
| `/courses/[courseId]` | Kurssin etusivu | Kuvaus, moduulit, edistyminen ja jatkamispainike |
| `/courses/[courseId]/lessons/[lessonId]?lang=fi` | Oppituntinäkymä | Moduulivälilehdet, sivupalkki, lohkot ja suorituspainike |

### 6.2 Päätös: `lessons`-segmentti

Rautalankamallissa opintojakson lukutilan poluksi on merkitty `/courses/[courseId]/[moduleId]/[lessonId]`. Tässä suunnitelmassa päädytään muotoon `/courses/[courseId]/lessons/[lessonId]`.

Perustelut:

1. Reitti vastaa backendin rakennetta `/api/courses/{course_id}/lessons/{lesson_id}`.
2. Moduuli saadaan selville kurssin metatiedoista, joten sitä ei tarvita polussa.
3. Lyhyempi polku on helpompi jakaa ja testata.
4. Luento 3.3 käyttää samaa rakennetta.

Rautalankamallia kannattaa päivittää vastaamaan tätä päätöstä myöhemmin.

### 6.3 Kieliparametri

Kurssin opetuskieli kulkee kyselyparametrina `?lang=fi` tai `?lang=en`.

1. Jos parametria ei ole, käytetään kurssin `default_language`-arvoa.
2. Jos parametri on tuntematon, pudotaan turvallisesti oletuskieleen.
3. Käyttöliittymän kieli ei kulje URL:ssa, vaan React-kontekstissa.

### 6.4 Erityistiedostot

| Tiedosto | Tehtävä |
| :--- | :--- |
| `app/not-found.tsx` | Yleinen 404-sivu |
| `app/error.tsx` | Juuritason virhetila |
| `app/courses/[courseId]/loading.tsx` | Kurssin lataustila |
| `app/courses/[courseId]/error.tsx` | Kurssin virhetila |
| `app/courses/[courseId]/not-found.tsx` | Tuntematon kurssi |
| `app/courses/[courseId]/lessons/[lessonId]/loading.tsx` | Oppitunnin lataustila |

---

## 7. API-sopimus ja tyypit

### 7.1 Tyypit

Tyypit kirjoitetaan käsin `lib/types.ts`-tiedostoon ja ne vastaavat `backend/schemas.py`-tiedoston malleja. Automaattista koodigenerointia ei oteta MVP:hen.

    export type Language = "fi" | "en";

    export type ContentBlock = {
        id: string;
        type: "heading" | "paragraph" | "table" | "callout";
        text?: string;
        level?: number;
        headers?: string[];
        rows?: string[][];
        variant?: "info" | "tip" | "warning";
        title?: string;
    };

    export type LessonReference = {
        lesson_id: string;
        order: number;
        titles: Record<Language, string>;
        files: Record<Language, string>;
        estimated_minutes: number;
    };

    export type ModuleInfo = {
        module_id: string;
        order: number;
        titles: Record<Language, string>;
        lessons: LessonReference[];
    };

    export type CourseManifest = {
        course_id: string;
        available_languages: Language[];
        default_language: Language;
        titles: Record<Language, string>;
        descriptions: Record<Language, string>;
        estimated_hours: number;
        modules: ModuleInfo[];
    };

    export type LessonDetail = {
        lesson_id: string;
        language: Language;
        title: string;
        estimated_minutes: number;
        blocks: ContentBlock[];
    };

    export type CourseProgress = {
        preferred_course_language: Language;
        completed_lessons: string[];
        last_accessed_lesson: string | null;
        completion_percentage: number;
    };

### 7.2 Tuntemattomien lohkojen käsittely

Backendin `ContentBlock.type` on merkkijono, joten tulevaisuudessa voi tulla uusia lohkotyypejä. Frontend ei saa kaatua tuntemattomaan tyyppiin.

1. Tuntematon lohko ohitetaan tuotantoversiossa.
2. Kehitysympäristössä siitä voidaan näyttää pieni huomautus.
3. Uusi lohkotyyppi lisätään sekä backendiin että `types.ts`-tiedostoon.

### 7.3 Virheiden normalisointi

`lib/api.ts` muuntaa kaikki virheet yhdeksi `ApiError`-tyypiksi, jossa on `status` ja `message`. Näin komponentit eivät käsittele `fetch`-virheitä eri tavalla eri puolilla sovellusta.

    export class ApiError extends Error {
        status: number;

        constructor(status: number, message: string) {
            super(message);
            this.status = status;
        }
    }

### 7.4 Edistymisen päivitys

Suoritusmerkintä tehdään optimistisesti:

1. Käyttäjä painaa "Merkitse suoritetuksi".
2. Käyttöliittymä päivittää tilan heti.
3. `POST`-pyyntö lähetetään backendiin.
4. Jos pyyntö epäonnistuu, tila palautetaan ja näytetään virheilmoitus.
5. `DELETE` toimii samalla periaatteella.

---

## 8. Komponenttijako

### 8.1 Layout-komponentit

| Komponentti | Tyyppi | Vastuu |
| :--- | :--- | :--- |
| `AppHeader` | Asiakas | Yläpalkki, logo, navigaatio ja kielivalitsin. Käyttää kielikontekstia, joten komponentti on asiakaskomponentti. |
| `LanguageToggle` | Asiakas | Käyttöliittymän kielen vaihto |
| `ThemeToggle` | Asiakas | Vaalea/tumma-teeman vaihto |
| `MobileMenu` | Asiakas | Mobiilin hampurilaisvalikko |

### 8.2 Kurssikirjaston komponentit

| Komponentti | Tyyppi | Vastuu |
| :--- | :--- | :--- |
| `CourseGrid` | Palvelin | Responsiivinen ruudukko |
| `CourseCard` | Asiakas | Kurssin otsikko, kuvaus, kielet ja linkki. Käyttää kielikontekstia, joten komponentti on asiakaskomponentti. |
| `CourseProgressBadge` | Asiakas | Kurssikortin edistymisprosentti |
| `CourseLibraryIntro` | Asiakas | Kurssikirjaston otsikko ja kuvaus kielikontekstista |

### 8.3 Kurssin etusivun komponentit

| Komponentti | Tyyppi | Vastuu |
| :--- | :--- | :--- |
| `CourseHeader` | Palvelin | Otsikko, kuvaus ja kielimerkinnät |
| `ModuleList` | Palvelin | Moduulit ja niiden oppitunnit |
| `CourseProgressPanel` | Asiakas | Edistymispalkki ja jatkamispainike |
| `ContinueButton` | Asiakas | Siirtyy viimeksi katsottuun tai seuraavaan keskeneräiseen oppituntiin |
| `CourseLanguageSelector` | Asiakas | Kurssin opetuskielen vaihto `?lang=`-parametrilla ja valinnan tallennus |
| `CourseLanguageSync` | Asiakas | Palauttaa tallennetun kurssikielen hydraation jälkeen |

### 8.4 Oppituntinäkymän komponentit

| Komponentti | Tyyppi | Vastuu |
| :--- | :--- | :--- |
| `ModuleTabs` | Asiakas | Moduulien välilehdet ja aktiivisen moduulin valinta |
| `LessonSidebar` | Palvelin | Aktiivisen moduulin oppitunnit ja suoritusmerkit |
| `LessonBlocks` | Palvelin | Lohkojen järjestyksen renderöinti |
| `LessonActions` | Asiakas | Suoritusmerkintä ja edellinen/seuraava-navigaatio |

### 8.5 Yhteiset UI-komponentit

| Komponentti | Vastuu |
| :--- | :--- |
| `Button` | Ensisijainen ja toissijainen painike |
| `ProgressBar` | Edistymispalkki `role="progressbar"`-attribuutilla |
| `Callout` | Info-, vinkki- ja varoituslaatikko |
| `EmptyState` | Tyhjän listan tai puuttuvan sisällön tila |
| `ErrorState` | Virheilmoitus ja uudelleenyrityspainike |
| `NotFoundState` | Kurssin ja oppitunnin 404-näkymä |
| `Breadcrumbs` | Murupolku ja nykyisen sivun `aria-current`-merkintä |

### 8.6 Lohkorenderöijä

`LessonBlocks` käyttää `switch`-rakennetta ja renderöi jokaisen lohkon omalla alikomponentillaan.

| Lohkotyyppi | Renderöinti |
| :--- | :--- |
| `heading` | `h2` tai `h3` lohkon `level`-arvon mukaan |
| `paragraph` | Kappale, jossa säilytetään rivinvaihdot |
| `table` | Semanttinen `table`, joka kääritään vaakavieritettävään säiliöön |
| `callout` | `Callout`-komponentti variantin mukaan |
| tuntematon | Ohitetaan tai näytetään kehitysvihje |

---

## 9. Tila, data ja virheenkäsittely

### 9.1 Tilan jaottelu

| Tila | Sijainti | Säilyvyys |
| :--- | :--- | :--- |
| Käyttöliittymän kieli | `LanguageProvider` | `localStorage`: `ui-language` |
| Teema | `ThemeProvider` | `localStorage`: `theme` |
| Kurssin opetuskieli | URL `?lang=` | Jaettu linkki ja `localStorage`: `course-language:<courseId>` |
| Kurssin edistyminen | Sivun asiakaskomponentti | Backend `progress.json` |
| Aktiivinen moduuli | `ModuleTabs` | Komponentin tila |
| Mobiilivalikon tila | `MobileMenu` | Komponentin tila |

### 9.2 Edistymisen laskenta

Edistymisprosentti tulee aina backendistä. Frontend ei laske sitä itse uudelleen, jotta logiikka pysyy yhdessä paikassa.

1. `GET /api/progress/{course_id}` palauttaa `completed_lessons`-listan ja prosentin.
2. `POST` ja `DELETE` palauttavat päivitetyn `CourseProgress`-olion.
3. Käyttöliittymä korvaa paikallisen tilan backendin vastauksella.

### 9.3 Seuraavan oppitunnin valinta

"Jatka opiskelua" -painike valitsee kohteen seuraavassa järjestyksessä:

1. `last_accessed_lesson`, jos se on olemassa ja löytyy kurssista.
2. Ensimmäinen oppitunti, jota ei ole merkitty suoritetuksi.
3. Kurssin ensimmäinen oppitunti.

Logiikka sijoitetaan `lib/progress.ts`-tiedostoon ja testataan käsin, koska se on helppo tehdä väärin.

### 9.4 Virhetilanteet

| Tilanne | Käyttäytyminen |
| :--- | :--- |
| Backend ei vastaa | `ErrorState`, jossa ohje käynnistää `uvicorn` |
| Kurssia ei löydy | `notFound()` ja 404-sivu |
| Oppituntia ei löydy | `notFound()` ja 404-sivu |
| Kieliversiota ei löydy | Pudotus oletuskieleen ja huomautus |
| `POST` / `DELETE` epäonnistuu | Optimistisen päivityksen peruutus ja virheilmoitus |
| Tyhjä kurssilista | `EmptyState` ja ohje lisätä kurssipaketti |

Next.js 16:n `app/error.tsx` käyttää `retry`-propia `reset`:n sijaan. `retry` yrittää renderöidä virheellisen alipuun uudelleen ja hakee samalla palvelinkomponenttien datan uudestaan. Kurssikirjaston oma `catch`-haara näyttää `ErrorState`-komponentin, jolloin yläpalkki ja sivun rakenne säilyvät.

---

## 10. Kansainvälistyminen (i18n)

### 10.1 Kaksi kielivalintaa

1. **Käyttöliittymän kieli** kääntää painikkeet, otsikot, virheilmoitukset ja navigaation.
2. **Kurssin opetuskieli** valitsee, kumman kieliversion backend palauttaa.

Valinnat pidetään erillään, koska käyttäjä voi haluta suomenkielisen käyttöliittymän ja englanninkielisen kurssin.

### 10.2 Käyttöliittymän käännökset

Käännökset säilytetään yhdessä `lib/i18n.ts`-tiedostossa.

    export const translations = {
        fi: {
            appName: "Oppimisalusta",
            courseLibrary: "Kurssikirjasto",
            openCourse: "Avaa kurssi",
            markCompleted: "Merkitse suoritetuksi",
            markIncomplete: "Poista suoritusmerkintä",
            continueLearning: "Jatka opiskelua",
            loading: "Ladataan...",
        },
        en: {
            appName: "Learning Platform",
            courseLibrary: "Course Library",
            openCourse: "Open course",
            markCompleted: "Mark as completed",
            markIncomplete: "Remove completion",
            continueLearning: "Continue learning",
            loading: "Loading...",
        },
    } as const;

Käännökset ovat pieniä ja staattisia, joten raskasta i18n-kirjastoa ei tarvita.

### 10.3 Kurssin opetuskielen tallennus

MVP:ssä kurssikieli tallennetaan selaimen `localStorage`-muistiin avaimella `course-language:<courseId>`. Backendin `preferred_course_language`-kenttä luetaan, mutta sitä ei vielä päivitetä.

Pysyvä tallennus toteutetaan myöhemmin `PATCH /api/progress/{course_id}` -reitillä. Siihen asti URL-parametri on ensisijainen totuuden lähde.

### 10.4 Hydraation esto

`localStorage`-arvoa ei lueta palvelinrenderöinnissä. Selaimen arvo luetaan `useSyncExternalStore`-hookilla, jolle annetaan erillinen `serverSnapshot`. Palvelimella ja hydraation aikana käytetään turvallista oletusta (`fi` ja `light`), minkä jälkeen React siirtyy selaimen todelliseen arvoon ilman hydraatiovirhettä.

Ratkaisu valittiin, koska React 19:n lint-sääntö `react-hooks/set-state-in-effect` kieltää `setState`-kutsut suoraan efektin rungossa. `useSyncExternalStore` on Reactin suosittelema tapa lukea selaimen ulkoista tilaa.

---

## 11. Teema ja design system

### 11.1 Design tokenit

Värit määritellään semanttisina CSS-muuttujina `app/globals.css`-tiedostossa.

| Rooli | Vaalea | Tumma |
| :--- | :--- | :--- |
| `--background` | `#ffffff` | `#020617` |
| `--foreground` | `#0f172a` | `#e2e8f0` |
| `--muted` | `#475569` | `#94a3b8` |
| `--surface` | `#f8fafc` | `#0f172a` |
| `--border` | `#e2e8f0` | `#1e293b` |
| `--accent` | `#4f46e5` | `#818cf8` |

### 11.2 Tailwind v4 -asetukset

1. `@import "tailwindcss";`
2. `@custom-variant dark (&:where(.dark, .dark *));`
3. `@theme inline` semanttisille väreille.
4. Typography-plugin vain, jos `prose`-luokkia päätetään käyttää.

### 11.3 Teeman vaihto

1. `ThemeProvider` lukee tallennetun teeman tai järjestelmän asetuksen `useSyncExternalStore`-hookilla.
2. `html`-elementtiin lisätään tai poistetaan `dark`-luokka.
3. Valinta tallennetaan `localStorage`-muistiin ja muutos lähetetään omalla selaintapahtumalla.
4. Pieni inline-skripti `head`-osassa estää väärän teeman välähdyksen.
5. Teemakuvakkeet vaihtuvat CSS:n `dark:`-variantilla, jotta ensimmäinen renderöinti ei riipu Reactin teematilasta.

### 11.4 Responsiivisuus

| Leveys | Layout |
| :--- | :--- |
| Alle 768 px | Yksi palsta, hampurilaisvalikko, sivupalkki piilossa |
| 768–1023 px | Kaksi palstaa kurssikorteissa, sivupalkki edelleen piilossa |
| 1024 px ja yli | Kiinteä sivupalkki ja kolme palstaa kurssikirjastossa |

Testausleveydet: 375 px, 768 px, 1024 px ja 1440 px.

---

## 12. Saavutettavuus ja suorituskyky

### 12.1 Saavutettavuus

1. Jokaisella sivulla on täsmälleen yksi `h1`-otsikko.
2. Navigaatio käyttää `nav`-elementtiä ja `aria-label`-attribuuttia.
3. Aktiivinen linkki merkitään `aria-current="page"`-attribuutilla.
4. Painikkeilla on näkyvä `focus-visible`-kohdistus.
5. Teemanvaihto ja kielivalinta eivät nojaa pelkkään väriin.
6. Kuvilla on `alt`-teksti, kun kuvatuki joskus lisätään.
7. Kontrastisuhde on vähintään 4.5:1 tavalliselle tekstille.
8. Sivu toimii 200 prosentin zoomauksella ilman vaakavieritystä.

### 12.2 Suorituskyky

1. Palvelinkomponentit pitävät selaimen JavaScript-määrän pienenä.
2. Asiakaskomponentit rajataan yksittäisiin toiminnallisiin osiin.
3. Sisältö haetaan `cache: "no-store"` -asetuksella MVP:ssä, jotta muutokset näkyvät heti.
4. Välimuistia voidaan myöhemmin lisätä kurssien metatiedoille.
5. Fontit ladataan `next/font`-toiminnolla, jos mukautettu fontti otetaan käyttöön.
6. Kuville varataan mitat, jotta layout ei hyppää latauksen aikana.

---

## 13. Toteutusvaiheet ja hyväksymiskriteerit

Jokainen vaihe viedään loppuun ja testataan ennen seuraavaa. Vaiheita ei yhdistetä ilman erillistä päätöstä.

### F0 – Projektin runko ja työkalut

Tehtävät:

1. Luo Next.js-projekti `frontend/`-hakemistoon TypeScriptillä ja App Routerilla.
2. Asenna Tailwind CSS v4 Next.js 16:n Turbopack-integraatiolla (`@tailwindcss/turbopack`).
3. Määritä `strict`-tila, ESLint ja npm-skriptit `dev`, `build`, `lint` ja `typecheck`.
4. Lisää `.env.local.example` ja `lib/types.ts` alustava runko.
5. Varmista, että backendin `GET /api/health` vastaa.

Hyväksymiskriteerit:

1. `npm run dev` käynnistää sovelluksen osoitteessa `http://localhost:3000`.
2. `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi.
3. Etusivu renderöityy ilman konsolivirheitä.

### F1 – Design system, layout, teema ja i18n-runko

Tehtävät:

1. Toteuta värimuuttujat, `dark`-variantti ja typografia.
2. Toteuta `ThemeProvider`, `ThemeToggle` ja FOUC:n esto.
3. Toteuta `LanguageProvider`, `LanguageToggle` ja käännösten perusrakenne.
4. Toteuta `AppHeader`, `MobileMenu`, `Button`, `ProgressBar` ja `Callout`.
5. Toteuta juurilayout ja providerien kääriminen.
6. Toteuta `SkipLink` ja `main-content`-ankkuri näppäimistökäyttäjille.
7. Lue selaimen asetukset `lib/preferences.ts`-tiedoston `useSyncExternalStore`-hookeilla.

Hyväksymiskriteerit:

1. Teema vaihtuu ja säilyy sivun päivityksen jälkeen.
2. Sivulla ei näy väärän teeman välähdystä.
3. Käyttöliittymän kieli vaihtuu ilman sivun uudelleenlatausta.
4. Näppäimistökohdistus näkyy kaikissa painikkeissa.
5. Yläpalkki toimii 375 pikselin leveydellä.

### F2 – Kurssikirjasto

Tehtävät:

1. Hae kurssit palvelinkomponentissa `GET /api/courses`-reitistä.
2. Toteuta `CourseGrid` ja `CourseCard`.
3. Toteuta `CourseProgressBadge` asiakaskomponenttina.
4. Toteuta tyhjä tila ja virhetila.
5. Toteuta linkit kurssin etusivulle.
6. Kääri dynaaminen haku `Suspense`-rajaan ja näytä latauksen aikana kevyt skeleton.
7. Toteuta juuren `error.tsx` Next.js 16:n `retry`-propilla.

Hyväksymiskriteerit:

1. TC-01: kurssit näkyvät kortteina ilman koodimuutoksia.
2. Kortti näyttää otsikon, kuvauksen, kielet ja edistymisen.
3. Ruudukko on 1-, 2- tai 3-sarakkeinen näytön leveyden mukaan.
4. Backendin ollessa sammutettu käyttäjä näkee selkeän virheilmoituksen.

### F3 – Kurssin etusivu ja edistyminen

Tehtävät:

1. Hae kurssi palvelinkomponentissa `GET /api/courses/{course_id}`-reitistä.
2. Toteuta `CourseHeader` ja `ModuleList`.
3. Toteuta `CourseProgressPanel` ja `ProgressBar`.
4. Toteuta `ContinueButton` ja seuraavan oppitunnin valinta.
5. Toteuta 404-tila tuntemattomalle kurssille.

Hyväksymiskriteerit:

1. TC-02: kurssin etusivu näyttää yhteenvedon ja kaikki moduulit.
2. Edistymisprosentti ja suoritetut oppitunnit näkyvät oikein.
3. "Jatka opiskelua" valitsee oikean oppitunnin.
4. Tuntematon kurssi johtaa 404-sivulle.

F3:n toteutusratkaisut:

- Kurssin metatiedot haetaan palvelinkomponentissa ja dynaaminen haku on `Suspense`-rajan sisällä, jotta sivun runko voidaan prerenderöidä.
- Kurssin opetuskieli ratkaistaan `?lang=`-parametrista. Tuntematon tai puuttuva kieli pudottaa `course.default_language`-kieleen.
- `CourseHeader` ja `ModuleList` pysyvät palvelinkomponentteina. Käyttöliittymän pienet tekstit renderöidään `TranslatedText`-asiakaskomponentilla, jotta kielikonteksti toimii ilman koko komponentin muuttamista asiakaskomponentiksi.
- `CourseProgressPanel` ja `ContinueButton` ovat asiakaskomponentteja, koska edistyminen on käyttäjäkohtaista ja päivittyy ilman sivun uudelleenlatausta.
- Seuraavan oppitunnin järjestys on `last_accessed_lesson`, ensimmäinen kesken oleva oppitunti ja lopuksi kurssin ensimmäinen oppitunti.
- `notFound()` kutsutaan vasta datan haun jälkeen ja `try/catch`-lohkon ulkopuolella. Striimauksen alettua Next.js pitää HTTP-tilana `200`, renderöi 404-näkymän vastaukseen ja lisää `noindex`-metatagin. Ennen striimausta vastaava tilanne palauttaisi HTTP `404`-koodin.
- Tuntematon kurssi varmistettiin selaimen DOMista: `Kurssia ei löytynyt` ja paluulinkki renderöityvät. Pelkkä HTML-lähde ei sisällä 404-tekstiä, koska React toimittaa rajan sisällön RSC-virrassa.
- `last_accessed_lesson` päivittyy toistaiseksi vain `POST`-pyynnössä, ei oppituntia katsottaessa. Tämä on kirjattu avoimeksi päätökseksi O2.

### F4 – Oppituntinäkymä ja lohkot

Tehtävät:

1. Hae oppitunti palvelinkomponentissa `?lang=`-parametrilla.
2. Toteuta `ModuleTabs`, `LessonSidebar` ja `LessonBlocks`.
3. Toteuta lohkot: `heading`, `paragraph`, `table` ja `callout`.
4. Toteuta `LessonActions` suoritusmerkinnällä ja edellinen/seuraava-navigaatiolla.
5. Toteuta lataus- ja virhetilat.
6. Toteuta tuntemattoman lohkon turvallinen käsittely.

Hyväksymiskriteerit:

1. TC-03: moduulivälilehdet ja sivupalkki toimivat.
2. TC-04: kaikki nykyiset lohkotyypit renderöityvät oikeassa järjestyksessä.
3. TC-05: suoritusmerkintä päivittyy ja säilyy sivun päivityksen jälkeen.
4. Edellinen/seuraava-painikkeet toimivat kurssin rajoilla oikein.
5. Mobiilissa sivupalkki avautuu valikkona.

F4:n toteutusratkaisut:

- Oppitunti haetaan palvelinkomponentissa `GET /api/courses/{course_id}/lessons/{lesson_id}?lang=fi|en` -reitistä ja dynaaminen haku on `Suspense`-rajan sisällä.
- Jos valitulla kielellä ei ole oppituntitiedostoa, haku yrittää automaattisesti kurssin `default_language`-kieltä ja näyttää asiasta `Callout`-varoituksen. Myös sivupalkin ja navigaation linkit vaihtuvat silloin oletuskieleen.
- `ContentBlock.type` on laajennettu merkkijonoksi, koska backendin skeema käyttää `str`-tyyppiä. Tuntemattomat lohkot ohitetaan tuotannossa ja näytetään kehityksessä pienenä huomautuksena.
- `ModuleTabs` renderöi moduulit välilehtinä. Aktiivinen välilehti osoittaa nykyiseen oppituntiin ja muut välilehdet moduulin ensimmäiseen oppituntiin. Aktiivisuus merkitään `aria-current="page"`-attribuutilla.
- `LessonSidebar` on palvelinkomponentti. Edistyminen haetaan palvelimella, joten suoritusmerkit ovat oikein jo ensimmäisessä renderöinnissä. Mobiilissa sama sivupalkki avautuu `<details>`-elementistä.
- `LessonActions` on asiakaskomponentti. Suoritusmerkintä päivitetään optimistisesti, virheessä tila palautetaan ja onnistumisen jälkeen kutsutaan `router.refresh()`, jotta sivupalkki päivittyy.
- Edellinen/seuraava-navigaatio lasketaan kurssin kokonaisjärjestyksessä, joten se ylittää moduulirajat. Kurssin rajoilla puuttuva suunta näytetään ei-aktiivisena painikkeena.
- Edistymisen hakuvirhe ei estä oppitunnin lukemista: silloin käytetään tyhjää edistymistä ja sivupalkki näyttää nollatilaa.
- Tuntematon oppitunti ja tuntematon kurssi oppitunti-URLissa renderöivät lähimmän `not-found`-rajan (`Oppituntia ei löytynyt`) ja `noindex`-metatagin. Striimauksen alettua HTTP-tila on `200`, kuten F3:ssa.
- `O5` ratkaistiin omilla lohkotyyleillä: `prose`-luokkia ei otettu käyttöön, jotta jokainen lohkotyyppi pysyy itsenäisesti hallittavana.
- F4:n testit: `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi; backendin 16 `pytest`-testiä pysyvät vihreinä; FI/EN-sisältö, taulukko, callout, 404-DOM, backendin sammumisen virhetila, kieliversion puuttumisen varoitus ja suoritusmerkinnän `POST`/`DELETE` testattiin. `progress.json` palautettiin alkuperäiseen tilaan ja sen SHA-256 säilyi.

### F5 – Kielivalinta, teema ja viimeistely

Tehtävät:

1. Toteuta `CourseLanguageSelector` ja `?lang=`-parametrin päivitys.
2. Tallenna kurssikieli `localStorage`-muistiin.
3. Viimeistele käännökset kaikille näkymille.
4. Toteuta murupolku ja paluulinkit.
5. Toteuta `not-found`, `error` ja `loading` -tiedostot kaikille reiteille.
6. Tarkista kontrasti ja näppäimistökäyttö molemmissa teemoissa.

Hyväksymiskriteerit:

1. TC-06: käyttöliittymän kieli ja kurssin opetuskieli vaihtuvat.
2. TC-07: teema vaihtuu ja säilyy.
3. Tuntematon `?lang=` pudottaa oletuskieleen.
4. Kaikilla näkymillä on selkeä otsikko ja paluupolku.
5. Konsolissa ei ole hydraatiovaroituksia.

Toteutuksen ratkaisut:

- `CourseLanguageSelector` sijoitettiin `components/courses/`-hakemistoon, koska sama valitsin näytetään sekä kurssin etusivulla että oppituntinäkymässä. Suunnitelman tiedostopuu päivitettiin vastaamaan toteutusta.
- URL-parametri `?lang=` on ensisijainen totuuden lähde. Valitsin päivittää URL:n `router.replace`-kutsulla ilman sivun vierityksen nollausta ja tallentaa valinnan avaimella `course-language:<courseId>`.
- `CourseLanguageSync` palauttaa tallennetun kielen vasta hydraation jälkeen ja vain silloin, kun URL:ssa ei ole `?lang=`-parametria. Kelvollinen `?lang=` tallennetaan muistiin, mutta tuntematon tai kurssilta puuttuva kieli jätetään oletuskieleen eikä ylikirjoita aiempaa valintaa.
- Oletuskielisen sisällön hetkellinen välähdys hyväksytään, koska palvelin ei voi lukea `localStorage`-muistia. Jos käyttäjä ehtii klikata toista kieltä ennen siirtymää, uusi valinta voittaa tallennetun.
- Kielivalitsin piilotetaan, jos kurssilla on vain yksi kieliversio.
- Murupolku on asiakaskomponentti, koska sen otsikko ja kotilinkki tarvitsevat käyttöliittymän kielikontekstin. Viimeinen taso merkitään `aria-current="page"`-attribuutilla ja kotilinkki osoittaa kurssikirjastoon.
- Moduuliosiot saivat ankkurit `id="module-<moduleId>"` ja `scroll-mt-24`-luokan, jotta murupolun moduulilinkki ei jää kiinteän yläpalkin alle.
- Juureen lisättiin `app/loading.tsx` sekä uudelleenkäytettävät `CourseGridSkeleton`- ja `CourseLibrarySkeleton`-komponentit. Kurssin ja oppitunnin `loading`-, `error`- ja `not-found`-tiedostot viimeisteltiin.
- F5:n testit: `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi. Edge/CDP-ajossa 12 tarkistusta meni läpi: kielivalinta ja URL, `localStorage`, tallennetun kielen palautus, käyttöliittymän ja kurssin kielen erillisyys, tuntematon `?lang=`, murupolku ja ankkurit, teeman pysyvyys, kontrastit, näppäimistöfokus, 404-näkymät sekä konsolin puhtaus. Backendin sammuttua kurssisivu näytti virhetilan ja uudelleenyrityspainikkeen. `progress.json` säilyi muuttumattomana.

### F6 – Laadunvarmistus ja dokumentointi

Tehtävät:

1. Aja `lint`, `typecheck` ja `build`.
2. Käy läpi TC-01…TC-07 manuaalisesti.
3. Aja Lighthouse saavutettavuuden ja suorituskyvyn tarkistukseen.
4. Testaa 375, 768, 1024 ja 1440 pikselin leveydet.
5. Päivitä `README.md` käynnistysohjeilla.
6. Commitoi muutokset app-repositorioon.

Hyväksymiskriteerit:

1. Kaikki komennot menevät läpi.
2. Kaikki seitsemän manuaalista testitapausta ovat 🟢.
3. Konsolissa ei ole virheitä eikä varoituksia.
4. README:ssä on toimivat käynnistysohjeet.
5. Työpuu on siisti ja committi on tehty.

Tulokset (1.12.2026):

1. `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi.
2. Edge/CDP-ajossa 9/9 tarkistusta meni läpi: TC-01…TC-07, näyttöleveydet 375 / 768 / 1024 / 1440 pikseliä sekä konsolin puhtaus.
3. Lighthouse: kurssikirjasto 97 / 100 / 100 / 100 ja oppituntisivu 98 / 100 / 100 / 100 (suorituskyky / saavutettavuus / hyvät käytännöt / SEO).
4. Lighthouse-havainnot korjattiin: `app/icon.svg`-favicon, kielipainikkeiden saavutettava nimi vastaa näkyvää tekstiä, kurssikortin ylimääräinen `aria-label` poistettiin ja oppituntisisältö sai `lang`-attribuutin.
5. `README.md` ja `frontend/README.md` sisältävät käynnistys-, testaus- ja vianetsintäohjeet.
6. `data/progress.json` palautettiin testiajon jälkeen ja sen SHA-256 säilyi arvossa `C727E61B…`.
7. Muutokset commitoitiin ja pushattiin `main`-haaraan (commit `a3c44e6`).

---

## 14. Testaussuunnitelma

### 14.1 Testitapausten kartoitus

| Testitapaus | Vaihe | Testaustapa |
| :--- | :--- | :--- |
| TC-01 Kurssikirjaston lataus | F2 | Manuaalinen |
| TC-02 Kurssin etusivun yhteenveto | F3 | Manuaalinen |
| TC-03 Moduuli- ja sivupalkkinavigaatio | F4 | Manuaalinen |
| TC-04 Lohkopohjaisen sisällön esitys | F4 | Manuaalinen |
| TC-05 Suorituksen kuittaus ja pysyvyys | F4 | Manuaalinen |
| TC-06 Kielivalinta | F5 | Manuaalinen |
| TC-07 Vaalea ja tumma tila | F5 | Manuaalinen |

F4:n aikana TC-03…TC-05 testattiin manuaalisesti: moduulivälilehdet ja sivupalkki navigoivat oikein, kaikki neljä lohkotyyppiä renderöityivät sekä suoritusmerkintä tallentui ja säilyi sivun päivityksen jälkeen.

F5:n aikana TC-06 ja TC-07 testattiin manuaalisesti Edge/CDP-ajolla: kurssikieli vaihtui URL-parametrilla ja säilyi `localStorage`-muistissa, käyttöliittymän kieli vaihtui erikseen, tuntematon `?lang=` pudotti oletuskieleen, murupolku ja ankkurit toimivat sekä teema vaihtui ja säilyi latauksen yli.

### 14.2 Tekniset tarkastukset

1. `npm run lint` ei anna virheitä.
2. `npm run typecheck` ei anna virheitä.
3. `npm run build` tuottaa tuotantoversion.
4. Selain ei näytä hydraatio- tai verkkovirheitä.
5. `progress.json` säilyy ehjänä ja päivittyy oikein.
6. Backendin 16 `pytest`-testiä pysyvät vihreinä.

### 14.3 Myöhempi automaatio

Playwright-testit lisätään myöhemmässä vaiheessa. Ne kattavat vähintään:

1. Kurssikirjaston latautumisen.
2. Kurssin avaamisen.
3. Oppitunnin avaamisen ja suoritusmerkinnän.
4. Kielivalinnan vaihtamisen.
5. Teeman vaihtamisen ja säilymisen.

---

## 15. Riskit ja niiden hallinta

| Riski | Vaikutus | Hallinta |
| :--- | :--- | :--- |
| Backend ei ole käynnissä | Sivut näyttävät virhetilan | Selkeä ohje ja `health`-tarkistus |
| CORS-esto | Selain ei saa dataa | Backend sallii `localhost:3000` |
| Hydraatiovirhe | Konsoliin tulee varoituksia | `localStorage` luetaan vasta `useEffect`-hookissa |
| Skeema ja tyypit eroavat | Väärät kenttänimet | Yksi `types.ts`, joka peilaa `schemas.py`-tiedostoa |
| Vain yksi oppitunti | Navigaatio voi rikkoutua | Älä kovakoodaa määriä; testaa yhden oppitunnin tapaus |
| Tuntematon lohkotyyppi | Renderöinti kaatuu | Turvallinen fallback |
| Kuvien ja videoiden puuttuva tuki | TC-04 jää osittaiseksi | Kirjataan avoimeksi päätökseksi ja rajataan MVP:n ulkopuolelle |
| Pitkä sisältö rikkoo layoutin | Huono luettavuus | `max-w-3xl`, `overflow-x-auto` taulukoille |
| Laajuuden kasvu | Aikataulu venyy | Pidetään kirjautuminen, tietokanta ja AI poissa MVP:stä |

---

## 16. Definition of Done

Frontend-vaihe on valmis, kun kaikki seuraavat ehdot täyttyvät.

1. Kolme päätason näkymää toimivat `localhost`-osoitteissa.
2. TC-01…TC-07 on testattu manuaalisesti ja merkitty läpäistyiksi.
3. `npm run lint`, `npm run typecheck` ja `npm run build` menevät läpi.
4. Teema ja käyttöliittymän kieli säilyvät sivun päivityksen jälkeen.
5. Kurssin opetuskieli vaihtuu `?lang=`-parametrilla.
6. Suoritusmerkintä tallentuu `progress.json`-tiedostoon ja säilyy päivityksen jälkeen.
7. Layout toimii 375, 768, 1024 ja 1440 pikselin leveyksillä.
8. Näppäimistökäyttö ja kontrasti on tarkistettu molemmissa teemoissa.
9. Konsolissa ei ole virheitä eikä hydraatiovaroituksia.
10. `README.md` sisältää käynnistysohjeet.
11. Muutokset on commitoitu app-repositorioon.
12. Backendin 16 `pytest`-testiä ovat edelleen vihreinä.

---

## 17. Avoimet päätökset

Nämä asiat on tunnistettu, mutta ne eivät estä frontendin aloittamista.

| Tunnus | Kysymys | Ehdotus |
| :--- | :--- | :--- |
| O1 | Tallennetaanko kurssikieli pysyvästi backendiin? | `PATCH /api/progress/{course_id}` myöhemmin, ei MVP:hen |
| O2 | Milloin `last_accessed_lesson` päivittyy ja nollataanko se `DELETE`-pyynnössä? | F3:ssa kenttä päivittyy vain `POST`-pyynnössä. Ratkaistaan backendin yhteydessä: päivitetäänkö myös oppituntia katsottaessa ja nollataanko `DELETE`-pyynnössä. |
| O3 | Milloin kuvat ja videot lisätään lohkoihin? | Backend v0.3.0: `src`, `alt`, `caption`, `url` |
| O4 | Päivitetäänkö rautalankamallin polku vastaamaan `lessons`-segmenttiä? | Päivitetään dokumentaatiovaiheessa |
| O5 | Käytetäänkö `prose`-typografiaa vai omia lohkotyylejä? | Ratkaistu F4:ssä: käytetään omia lohkotyylejä, jotta lohkot pysyvät itsenäisesti hallittavina. |
| O6 | Pitäisikö edistyminen sitoa käyttäjään? | Vasta kirjautumisen yhteydessä, ei MVP:hen |

---

## 18. Seuraava askel

Vaiheet F0–F6 on toteutettu ja testattu, ja frontend on MVP-valmis. Sovellus pyörii paikallisesti osoitteessa `http://localhost:3000` ja käyttää backendin v0.2.0:aa.

Seuraavat askeleet ovat jatkokehitystä, eivät MVP:n ehtoja:

1. `last_accessed_lesson`-kentän elinkaari: päivitetäänkö se oppituntia katsottaessa ja nollataanko se `DELETE`-pyynnössä.
2. Kurssikielen tallentaminen backendiin nykyisen `localStorage`-ratkaisun rinnalle.
3. Kuva- ja videolohkot backend v0.3.0:ssa.
4. E2E-testien automatisointi Playwrightilla ja CI-putki GitHub Actionsissa.
5. Julkaisu pilviympäristöön (esim. Vercel + Render) free tierillä.
