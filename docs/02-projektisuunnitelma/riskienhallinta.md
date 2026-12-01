# Riskienhallinta (*Risk Management*)

Tunnistamalla keskeisimmät oppimis-, toteutus- ja kustannusriskit etukäteen varmistamme, että projekti etenee hallitusti maaliin eikä keskeydy turhautumiseen tai yllättäviin kuluihin.

---

## Riskimatriisi ja torjuntakeinot

| Tunniste | Riski | Todennäköisyys | Vaikutus | Ennaltaehkäisy ja korjaava toimenpide |
| :--- | :--- | :--- | :--- | :--- |
| **RISK-01** | **Liian nopea eteneminen suhteessa oppimiseen** *(Pääriski)* | Korkea | Kriittinen | Tiukka kaksivaiheinen prosessi: uutta koodia ei tuoteta ennen kuin teoria on selitetty (`*-luento.md`), keskusteltu läpi ja opiskelija on antanut `jatka`-kuittauksen. |
| **RISK-02** | **Koodin kopioiminen ilman ymmärrystä** | Keskitaso | Korkea | Jokainen koodilohko avataan rivi riviltä (*miksi näin tehdään*), ja opiskelija kuittaa sen ymmärretyksi (`valmis`) ennen seuraavaa askelta. |
| **RISK-03** | **Projektin paisuminen liian monimutkaiseksi alussa (*Scope Creep*)** | Korkea | Korkea | Pidetään Versio 1.0 (MVP) tiukasti paikallisena ja yksinkertaisena. Pilvi-SaaS, mobiili ja interaktiiviset lisäosat tuodaan vasta myöhemmissä versioissa. |
| **RISK-04** | **Kehityspalvelinten tai ympäristön rikkoutuminen komennoilla** | Matala | Keskitaso | Ei käytetä tiedostoja ylikirjoittavia bash-komentoja kesken työskentelyn, vaan koodi ja dokumentit annetaan siisteinä kopioitavina koodilohkoina. |
| **RISK-05** | **Opiskeluväsymys tai aikapula** | Keskitaso | Keskitaso | Noudatetaan 45 minuutin tavoitesessioita. Kaikki luennot tallennetaan `*-luento.md`-tiedostoiksi, jotta tauon jälkeen on helppo palata asiaan. |
| **RISK-06** | **Yllättävät kustannukset, maksulliset lisenssit tai pilvitilan kulut** | Keskitaso | Korkea | Suositaan avoimen lähdekoodin (*Open Source*) työkaluja ja ilmaisia kehitysympäristöjä. Paikallisessa vaiheessa kulut ovat **0 €**. Myöhemmässä pilvivaiheessa (v3.0) hyödynnetään ilmaisia *Free Tier* -palveluita (esim. GitHub Pages, Vercel, Cloudflare Pages, Supabase) ja pidetään maksulliset tekoäly-API:t täysin vapaaehtoisina (*opt-in*). |
