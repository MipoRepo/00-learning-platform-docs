"""Muuntaa docs/-kansion Markdown-sivut staattiseksi HTML:ksi.

Ulkoasu seuraa admin hallinta -osion tyyliä (vaalea korttipohja, sininen
korostus, ylävalikko ja vasen sivupaneeli). Syntynyt sivusto on tavallista
staattista HTML:ää, joka voidaan julkaista GitHub Pagesiin sellaisenaan
(GitHub Actions -työnkulku .github/workflows/pages.yml).

Käyttö: py -3 muunna_html_sivusto.py [--poista-md]
Ilman lippua .md-tiedostot jäävät paikoilleen; --poista-md poistaa ne
generoinnin jälkeen.
"""
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).parent
DOCS = ROOT / "docs"

# Navigaatio: (osion otsikko, [(sivun otsikko, polku docs-kansiosta .md:nä), ...])
NAV = [
    (None, [("Etusivu", "index.md"), ("Tehtävälista (TODO)", "todo.md")]),
    ("1. Vaatimusmäärittely", [
        ("Yleiskatsaus", "01-vaatimusmaarittely/index.md"),
        ("Toiminnalliset vaatimukset", "01-vaatimusmaarittely/toiminnalliset-vaatimukset.md"),
        ("Ei-toiminnalliset vaatimukset", "01-vaatimusmaarittely/ei-toiminnalliset-vaatimukset.md"),
        ("Käyttäjätarinat (User Stories)", "01-vaatimusmaarittely/kayttajatarinat.md"),
    ]),
    ("2. Projektisuunnitelma", [
        ("Yleiskatsaus", "02-projektisuunnitelma/index.md"),
        ("Vaiheet ja aikataulu", "02-projektisuunnitelma/vaiheet-ja-aikataulu.md"),
        ("Riskienhallinta", "02-projektisuunnitelma/riskienhallinta.md"),
        ("Hinnoittelumalli", "02-projektisuunnitelma/hinnoittelumalli.md"),
        ("Liiketoimintasuunnitelma", "02-projektisuunnitelma/liiketoimintasuunnitelma.md"),
    ]),
    ("3. Arkkitehtuuri", [
        ("Yleiskatsaus", "03-arkkitehtuuri/index.md"),
        ("Teknologiavalinnat", "03-arkkitehtuuri/teknologiavalinnat.md"),
        ("Tietomalli", "03-arkkitehtuuri/tietomalli.md"),
        ("Sisällön luonti", "03-arkkitehtuuri/sisallon-luonti.md"),
    ]),
    ("4. Käyttöliittymä ja UX", [
        ("Yleiskatsaus", "04-kayttoliittyma-ux/index.md"),
        ("Wireframes", "04-kayttoliittyma-ux/rautalankamallit.md"),
    ]),
    ("5. Testaus ja julkaisu", [
        ("Yleiskatsaus", "05-testaus-ja-julkaisu/index.md"),
        ("Testitapaukset", "05-testaus-ja-julkaisu/testitapaukset.md"),
        ("Julkaisuohje ja rollback", "05-testaus-ja-julkaisu/julkaisu.md"),
        ("Pilvijulkaisun manuaali", "05-testaus-ja-julkaisu/pilvijulkaisun-manuaali.md"),
    ]),
    ("6. Toteutus", [
        ("Yleiskatsaus", "06-opiskelu-ja-luennot/index.md"),
        ("1.0 Perusteet ja työkalut", "06-opiskelu-ja-luennot/01-perusteet-ja-tyokalut/00-esittely.md"),
        ("1.1 Git, GitHub & Terminaali", "06-opiskelu-ja-luennot/01-perusteet-ja-tyokalut/01-git-ja-terminali-luento.md"),
        ("1.2 JSON & REST API", "06-opiskelu-ja-luennot/01-perusteet-ja-tyokalut/02-json-ja-rest-api-luento.md"),
        ("2.1 Python-ympäristö, FastAPI & Pydantic", "06-opiskelu-ja-luennot/02-backend-ja-api/01-python-fastapi-ja-puuttuva-luento.md"),
    ]),
    ("7. Käyttö ja asennus", [
        ("Yleiskatsaus", "07-kaytto-ja-asennus/index.md"),
        ("Asennus", "07-kaytto-ja-asennus/asennus.md"),
        ("Käyttö", "07-kaytto-ja-asennus/kaytto.md"),
        ("Azure-asennus", "07-kaytto-ja-asennus/azure-asennus.md"),
    ]),
    ("8. Admin hallinta", [
        ("Kokonaiskuva", "08-admin-hallinta/index.md"),
        ("Backend", "08-admin-hallinta/backend.md"),
        ("Asiakkuudet", "08-admin-hallinta/asiakkuudet.md"),
        ("Kehitys ja julkaisut", "08-admin-hallinta/kehitys.md"),
        ("Infra ja ajo", "08-admin-hallinta/infra.md"),
        ("Admin-paneeli (web)", "08-admin-hallinta/backend-demo.md"),
    ]),
]

# Toteutus-osion loput sivut (pitkä lista) lisätään tähän järjestyksessä.
TOTEUTUS_EXTRA = [
    ("2.1b Toteutussuunnitelma (Backend v0.1.0)", "06-opiskelu-ja-luennot/02-backend-ja-api/02-toteutussuunnitelma-v01.md"),
    ("2.2 REST-päätepisteet, tiedostonkäsittely & pytest", "06-opiskelu-ja-luennot/02-backend-ja-api/03-rest-paatepisteet-ja-pytest-luento.md"),
    ("2.2b Toteutussuunnitelma (Moduuli 2.2)", "06-opiskelu-ja-luennot/02-backend-ja-api/03-toteutussuunnitelma-m22.md"),
    ("3.0 Frontend (Next.js, React & TypeScript)", "06-opiskelu-ja-luennot/03-frontend-react-nextjs/00-esittely.md"),
    ("3.1 JavaScript & TypeScript", "06-opiskelu-ja-luennot/03-frontend-react-nextjs/01-javascript-ja-typescript-luento.md"),
    ("3.2 React-komponentit & tila", "06-opiskelu-ja-luennot/03-frontend-react-nextjs/02-react-komponentit-ja-tila-luento.md"),
    ("3.3 Next.js & reititys", "06-opiskelu-ja-luennot/03-frontend-react-nextjs/03-nextjs-reititys-luento.md"),
    ("3.4 CSS & Tailwind CSS", "06-opiskelu-ja-luennot/03-frontend-react-nextjs/04-css-ja-tailwind-luento.md"),
    ("3.5 Toteutussuunnitelma (Frontend)", "06-opiskelu-ja-luennot/03-frontend-react-nextjs/05-toteutussuunnitelma-frontend.md"),
    ("4.0 DevOps, testiautomaatio ja AI", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/00-esittely.md"),
    ("4.1 AI-skeemat & agentit", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/01-ai-skeemat-ja-agentit-luento.md"),
    ("4.2 API-testaus: Postman", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/02-postman-api-testaus-luento.md"),
    ("4.3 E2E-testaus: Playwright", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/03-playwright-e2e-testaus-luento.md"),
    ("4.3b Toteutussuunnitelma (F7)", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/04-toteutussuunnitelma-f7.md"),
    ("4.4 Robot Framework & avainsanapohjainen testaus", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/04-robot-framework-luento.md"),
    ("4.5 GitHub Actions & GitLab CI/CD", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/05-cicd-putket-luento.md"),
    ("4.5b Toteutussuunnitelma (F8)", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/06-toteutussuunnitelma-f8.md"),
    ("4.5c Toteutussuunnitelma (F9)", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/07-toteutussuunnitelma-f9.md"),
    ("4.6 Kielet ja sivuston kääntäminen", "06-opiskelu-ja-luennot/04-devops-ja-ai-agentit/08-kielet-ja-sivuston-kaannokset.md"),
    ("5.0 Kurssin- ja kokeenluonti: toiminnallisuudet paikallisessa demoympäristössä", "06-opiskelu-ja-luennot/05-kaytannon-toteutus-ja-ai/00-esittely.md"),
    ("5.1 Kurssin- ja kokeenluonnin teknologiat", "06-opiskelu-ja-luennot/05-kaytannon-toteutus-ja-ai/01-teknologiat-ja-toteutus.md"),
    ("5.2 Kurssin- ja kokeenluonnin toteutus", "06-opiskelu-ja-luennot/05-kaytannon-toteutus-ja-ai/02-manuaalinen-toteutus.md"),
]
for i, (title, path) in enumerate(NAV):
    if title == "6. Toteutus":
        NAV[i] = (title, path + [("2.0 Backend ja REST API", "06-opiskelu-ja-luennot/02-backend-ja-api/00-esittely.md"), ("2.1 Python-ympäristö, FastAPI & Pydantic", "06-opiskelu-ja-luennot/02-backend-ja-api/01-python-fastapi-ja-pydantic-luento.md")] + TOTEUTUS_EXTRA)
        NAV[i][1].pop(4)  # poista yllä oleva virheellinen väliaikainen rivi (korvataan oikealla yllä)
        break

CSS = """
  :root{--bg:#f4f6fb;--card:#ffffff;--ink:#17233b;--muted:#64748b;--line:#e2e8f0;--primary:#2563eb;--primary-soft:#dbeafe;--radius:14px}
  *{box-sizing:border-box}
  body{margin:0;font-family:"Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink)}
  header{position:sticky;top:0;z-index:10;background:var(--card);border-bottom:1px solid var(--line)}
  .topbar{width:96%;max-width:none;margin:0 auto;padding:10px 18px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
  .topbar img{height:42px;width:auto}
  nav.sections{display:flex;gap:4px;flex-wrap:wrap}
  nav.sections a{color:var(--muted);text-decoration:none;font-size:13.5px;font-weight:600;padding:7px 11px;border-radius:8px}
  nav.sections a:hover{color:var(--ink);background:var(--bg)}
  nav.sections a.active{color:var(--primary);background:var(--primary-soft)}
  .layout{width:100%;margin:0 auto;padding:22px 10px 40px 14px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:18px;align-items:start}
  aside.side{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:14px;position:sticky;top:86px;max-height:calc(100vh - 110px);overflow-y:auto;scrollbar-width:thin}
  .side-group{margin-top:2px}
  .side-parent{display:flex;align-items:center;gap:0}
  .side-parent>a{flex:1;font-weight:700}
  .side-toggle{flex:none;background:none;border:0;color:var(--muted);cursor:pointer;padding:4px 5px;font-size:11px;line-height:1;border-radius:6px}
  .side-toggle:hover{background:var(--bg);color:var(--ink)}
  .side-chevron{display:inline-block;transition:transform .15s ease}
  .side-group.open .side-chevron{transform:rotate(90deg)}
  .side-sub{margin-left:12px;padding-left:8px;border-left:1px solid var(--line)}
  .js .side-group:not(.open) .side-sub{display:none}
  aside.side h3{margin:2px 4px 8px;font-size:12px;letter-spacing:.07em;text-transform:uppercase;color:var(--muted)}
  aside.side a{display:block;color:var(--ink);text-decoration:none;font-size:13.5px;padding:7px 10px;border-radius:8px;line-height:1.4}
  aside.side a:hover{background:var(--bg)}
  aside.side a.active{background:var(--primary-soft);color:var(--primary);font-weight:700}
  article.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:30px 36px;box-shadow:0 1px 3px rgba(15,23,42,.06)}
  article.card h1{font-size:29px;margin:0 0 14px}
  article.card h2{font-size:21px;margin:28px 0 10px;border-bottom:1px solid var(--line);padding-bottom:6px}
  article.card h3{font-size:16.5px;margin:20px 0 6px}
  article.card p,article.card li{line-height:1.65}
  article.card a{color:var(--primary)}
  article.card img{max-width:100%;height:auto;border-radius:10px}
  article.card table{border-collapse:collapse;width:100%;font-size:14px;margin:12px 0}
  article.card th,article.card td{border:1px solid var(--line);padding:8px 11px;text-align:left;vertical-align:top}
  article.card th{background:var(--primary-soft)}
  article.card code{background:var(--primary-soft);padding:1px 6px;border-radius:6px;font-size:13px}
  article.card pre{background:#0f172a;color:#e2e8f0;border-radius:12px;padding:16px;overflow-x:auto}
  article.card pre code{background:transparent;padding:0;color:inherit}
  article.card blockquote{border-left:4px solid var(--primary);background:var(--primary-soft);margin:14px 0;padding:10px 16px;border-radius:0 10px 10px 0}
  .admonition{border-radius:12px;padding:12px 16px;margin:14px 0;border:1px solid var(--line);background:var(--bg)}
  .admonition p{margin:4px 0}
  .admonition-title{font-weight:700;margin:0 0 4px}
  .admonition.note{border-color:#93c5fd;background:#eff6ff}
  .admonition.warning,.admonition.caution,.admonition.attention{border-color:#fdba74;background:#fff7ed}
  .admonition.tip,.admonition.success{border-color:#86efac;background:#f0fdf4}
  .admonition.danger,.admonition.error{border-color:#fca5a5;background:#fef2f2}
  .prevnext{display:flex;justify-content:space-between;gap:12px;margin-top:18px}
  .prevnext a{flex:1;text-decoration:none}
  .prevnext .next{text-align:right}
  footer{width:94%;margin:0 auto;padding:0 18px 34px;color:var(--muted);font-size:13px}
  @media (max-width:860px){.layout{grid-template-columns:1fr} aside.side{position:static;max-height:none;overflow-y:visible} article.card{padding:22px 18px}}
"""

MERMAID_JS = """
<script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
<script>if (window.mermaid) { mermaid.initialize({ startOnLoad: true }); }</script>
"""

SIDE_GROUPS_JS = """
<script>
(function(){document.documentElement.classList.add('js');var KEY='knowvera-side-groups';var saved={};try{saved=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}document.querySelectorAll('.side-group').forEach(function(g){var id=g.getAttribute('data-group');var open=g.classList.contains('open')||saved[id]===true;if(g.querySelector('a.active'))open=true;g.classList.toggle('open',open);function setOpen(v){g.classList.toggle('open',v);var b=g.querySelector('.side-toggle');if(b)b.setAttribute('aria-expanded',v?'true':'false');saved[id]=v;try{localStorage.setItem(KEY,JSON.stringify(saved))}catch(e){}}var btn=g.querySelector('.side-toggle');if(btn){btn.setAttribute('aria-expanded',open?'true':'false');btn.addEventListener('click',function(){setOpen(!g.classList.contains('open'))});}var link=g.querySelector('.side-parent>a');if(link)link.addEventListener('click',function(e){if(!g.classList.contains('open')){e.preventDefault();setOpen(true);}});});})();
</script>
"""


def html_path(md_rel: str) -> str:
    return md_rel[:-3] + ".html" if md_rel.endswith(".md") else md_rel


def section_of(md_rel: str):
    for title, pages in NAV:
        for label, path in pages:
            if path == md_rel:
                return title, pages
    return None, [(t, p) for _, pages in NAV for t, p in pages]


def flat_pages():
    return [(label, path) for _, pages in NAV for label, path in pages]


def convert(md_text: str) -> str:
    body = markdown.markdown(
        md_text,
        extensions=[
            "tables",
            "admonition",
            "attr_list",
            "md_in_html",
            "pymdownx.superfences",
            "pymdownx.details",
            "pymdownx.tasklist",
            "pymdownx.tabbed",
        ],
        extension_configs={"pymdownx.tabbed": {"alternate_style": True}},
    )
    # Sisäiset .md-linkit HTML-muotoon
    body = re.sub(r'href="([^"#]+)\.md(#[^"]*)?"', r'href="\1.html\2"', body)
    # Mermaid-koodilohkot piirrettäväksi (CDN-skripti sivun lopussa)
    body = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>',
                  r'<pre class="mermaid">\1</pre>', body, flags=re.S)
    return body


def page_title(md_text: str, fallback: str) -> str:
    match = re.search(r"^#\s+(.+)$", md_text, flags=re.M)
    title = match.group(1).strip().strip("*") if match else fallback
    return re.sub(r"[*_`]", "", title)


def render_page(md_rel: str, md_text: str) -> str:
    depth = len(Path(md_rel).parts) - 1
    prefix = "../" * depth
    section_title, section_pages = section_of(md_rel)
    title = page_title(md_text, md_rel)

    tabs = []
    for sec_title, sec_pages in NAV:
        label = sec_title if sec_title else "Etusivu"
        href = prefix + html_path(sec_pages[0][1])
        active = ' class="active"' if sec_title == section_title else ""
        tabs.append(f'      <a href="{href}"{active}>{label}</a>')
    tabs_html = "\n".join(tabs)

    def _side_link(label, path):
        active = ' class="active"' if path == md_rel else ""
        return f'      <a href="{prefix + html_path(path)}"{active}>{label}</a>'

    if section_title == "6. Toteutus":
        # Ryhmittele moduuleittain: Yleiskatsaus erillään, moduulit 01-05 kokoontaittuvina ryhminä X.0-ylätasolla.
        side_parts = []
        groups = []
        for label, path in section_pages:
            parts = path.split("/")
            if parts[-1] == "index.md":
                side_parts.append(_side_link(label, path))
                continue
            folder = parts[1] if len(parts) > 1 else ""
            if not groups or groups[-1][0] != folder:
                groups.append((folder, []))
            groups[-1][1].append((label, path))
        for folder, items in groups:
            parent = next((it for it in items if it[1].endswith("00-esittely.md")), None)
            if parent is None:
                for label, path in items:
                    side_parts.append(_side_link(label, path))
                continue
            is_open = any(path == md_rel for _lb, path in items)
            open_cls = " open" if is_open else ""
            expanded = "true" if is_open else "false"
            side_parts.append(f'      <div class="side-group{open_cls}" data-group="{folder}">')
            p_active = ' class="active"' if parent[1] == md_rel else ""
            side_parts.append(
                f'        <div class="side-parent"><button type="button" class="side-toggle" aria-expanded="{expanded}" aria-label="{parent[0]}"><span class="side-chevron" aria-hidden="true">▸</span></button>'
                f'<a href="{prefix + html_path(parent[1])}"{p_active}>{parent[0]}</a></div>'
            )
            side_parts.append('        <div class="side-sub">')
            for label, path in items:
                if path == parent[1]:
                    continue
                active = ' class="active"' if path == md_rel else ""
                side_parts.append(f'          <a href="{prefix + html_path(path)}"{active}>{label}</a>')
            side_parts.append('        </div>')
            side_parts.append('      </div>')
        side_html = "\n".join(side_parts)
    else:
        side_links = []
        for label, path in section_pages:
            side_links.append(_side_link(label, path))
        side_html = "\n".join(side_links)
    side_title = section_title or "Sivusto"

    flat = flat_pages()
    paths = [p for _, p in flat]
    idx = paths.index(md_rel) if md_rel in paths else -1
    prev_link = ""
    next_link = ""
    if 0 <= idx < len(flat):
        if idx > 0:
            prev_link = f'<a href="{prefix + html_path(flat[idx - 1][1])}">← {flat[idx - 1][0]}</a>'
        if idx < len(flat) - 1:
            next_link = f'<a class="next" href="{prefix + html_path(flat[idx + 1][1])}">{flat[idx + 1][0]} →</a>'

    body = convert(md_text)
    mermaid_js = MERMAID_JS if 'class="mermaid"' in body else ""
    side_js = SIDE_GROUPS_JS if section_title == "6. Toteutus" else ""
    return f"""<!doctype html>
<html lang="fi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Knowvera</title>
<style>{CSS}</style>
</head>
<body>
<header>
  <div class="topbar">
    <a href="{prefix}index.html"><img src="{prefix}assets/images/logo.png" alt="Knowvera"></a>
    <nav class="sections" aria-label="Sivuston osiot">
{tabs_html}
    </nav>
  </div>
</header>
<div class="layout">
  <aside class="side" aria-label="Osion sivut">
    <h3>{side_title}</h3>
{side_html}
  </aside>
  <article class="card">
{body}
    <div class="prevnext">
      <span>{prev_link}</span>
      <span>{next_link}</span>
    </div>
  </article>
</div>
<footer>
  <p>Knowvera — oppimisalustan dokumentaatio. © 2026 Mikko Pohjola.</p>
</footer>
{mermaid_js}{side_js}</body>
</html>
"""


def main() -> None:
    remove_md = "--poista-md" in sys.argv
    md_files = sorted(DOCS.rglob("*.md"))
    known = {p for _, pages in NAV for _, p in pages}
    for md_path in md_files:
        rel = md_path.relative_to(DOCS).as_posix()
        if rel not in known:
            print("HUOMIO: sivu ei ole navigaatiossa:", rel)
    count = 0
    for md_path in md_files:
        rel = md_path.relative_to(DOCS).as_posix()
        text = md_path.read_text(encoding="utf-8")
        out = DOCS / html_path(rel)
        out.write_text(render_page(rel, text), encoding="utf-8")
        count += 1
        if remove_md:
            md_path.unlink()
    print(f"Generoitu {count} HTML-sivua.")
    if remove_md:
        print("Markdown-lähteet poistettu.")


if __name__ == "__main__":
    main()
