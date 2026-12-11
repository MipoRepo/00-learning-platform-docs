# 00-learning-platform-docs

Tämä repositorio sisältää universaalin oppimisalustan (`00-learning-platform-app`) ohjelmistotuotantodokumentaation, vaatimusmäärittelyn, arkkitehtuurikuvaukset sekä projektin tehtävälistan (*Docs-as-Code*).

## Sivuston rakenne ja julkaisu

Sivusto on **staattista HTML:ää** `docs/`-kansiossa (muunnettu aiemmasta Markdownista skriptillä `muunna_html_sivusto.py`; ulkoasu vastaa admin hallinta -osion tyyliä). Erillistä build-vaihetta ei tarvita: GitHub Pages julkaisee `docs/`-kansion sellaisenaan työnkululla `.github/workflows/pages.yml` aina, kun `docs/` muuttuu `main`-haarassa.

## Paikallinen esikatselu

Tarvitset vain Pythonin (tai minkä tahansa staattisen palvelimen):

```bash
py -3 -m http.server 8001 --directory docs
```

Avaa selaimessa osoite `http://localhost:8001/` (etusivu) tai suoraan hallintaosio `http://localhost:8001/08-admin-hallinta/`.

## Sivujen muokkaaminen

- Muokkaa HTML-sivuja suoraan `docs/`-kansiossa (tai muuta sisältöä vastaavaan HTML-tiedostoon ja päivitä linkit).
- Jos sisältöä palautetaan Markdownista, käytä `muunna_html_sivusto.py` -skriptiä (vaatii `requirements.txt`:n paketit: `markdown`, `pymdownx-extras`).
- Julkaise committaamalla ja pushaamalla `main`-haaraan; GitHub Actions julkaisee sivuston automaattisesti.
