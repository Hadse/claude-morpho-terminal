---
name: evalo-dataflow-design
description: >
  Designguide for å lage en oversiktlig, profesjonell visualisering av
  dataflyten i Evalo (AI-vurderingsverktøy for lærere) til bruk i
  DPA/databehandleravtale-arbeid. Brukes når man skal designe, forbedre
  eller kvalitetssikre dataflytdiagrammer, behandlingsoversikter eller
  annen personvern-dokumentasjon som skal visualiseres for Evalo.
---

# Evalo dataflyt-design

Denne skillen kombinerer to ting:

1. **Designhåndverk i fire nivåer** — en progresjonsmodell for visuell kvalitet,
   inspirert av Juxtopposeds video «4 levels of UI/UX design (and BIG mistakes
   to avoid)» (YouTube, april 2025) og etablerte UI/UX-prinsipper.
2. **DPA-fagkrav** — hva et dataflytdiagram må inneholde for å være nyttig når
   man skriver databehandleravtale (GDPR art. 28) og behandlingsprotokoll
   (art. 30).

Målet er aldri «pent diagram». Målet er at en skoleeier, et personvernombud
eller en jurist forstår Evalos dataflyt på under ett minutt — og at diagrammet
kan limes rett inn i et DPA-vedlegg.

---

## Del 1 — Kontekst: Evalo

Evalo (evaloapp.no) er et norsk AI-verktøy for personalisert vurdering i skolen.
Typisk flyt i produktet:

1. **Lærer laster opp** prøver, vurderingskriterier og elevbesvarelser
   (vanlige filformater).
2. **AI genererer utkast** til tilbakemeldinger og vurdering, basert på
   kriterier og kompetansemål (LK20).
3. **Lærer redigerer og godkjenner** all tilbakemelding i grensesnittet.
4. **Eksport** av godkjent tilbakemelding/vurdering.
5. Data brukes **ikke** til trening av språkmodeller.

Typiske aktører i dataflyten (MÅ verifiseres med Evalo før endelig diagram —
ikke gjett deg til underleverandører):

| Aktør | Sannsynlig rolle (GDPR) |
|---|---|
| Skole / skoleeier (kommune/fylkeskommune) | Behandlingsansvarlig |
| Lærer | Bruker hos behandlingsansvarlig |
| Elev | Registrert |
| Evalo | Databehandler |
| Skyleverandør/hosting | Underdatabehandler |
| LLM-leverandør (API) | Underdatabehandler |

Typiske datakategorier: elevens navn/identifikator, besvarelser (fritekst —
kan inneholde alt eleven skriver, også særlige kategorier), karakterer/
vurderinger, lærerens tilbakemeldinger, kontodata for lærer, tekniske logger.

**Regel:** Alt over som ikke er bekreftet av Hans/Evalo, skal behandles som
hypotese. Still avklaringsspørsmål om: faktiske underdatabehandlere,
serverlokasjon (EU/EØS vs. tredjeland), overføringsgrunnlag (SCC?),
lagringstider/sletting, pseudonymisering før LLM-kall, kryptering.

---

## Del 2 — De fire designnivåene

Progresjonsmodell: gjør deg ferdig med ett nivå før du pynter på neste.
Den vanligste store feilen er å hoppe til nivå 3–4 (farger, ikoner, effekter)
før nivå 1–2 (struktur, hierarki) er på plass.

> Merk: Selve videoen kunne ikke gjennomgås bilde for bilde i dette miljøet;
> nivåinndelingen under er en faglig rekonstruksjon av samme progresjonsidé,
> tilpasset diagrammer/datavisualisering.

### Nivå 1 — Struktur: riktig innhold, riktig sted

Diagrammet er «riktig» før det er «fint».

- **Swimlanes etter juridisk rolle.** Én kolonne/bane per rolle:
  Behandlingsansvarlig (skolen) → Databehandler (Evalo) → Underdatabehandlere.
  Da blir GDPR-ansvaret synlig i selve layouten.
- **Lesretning én vei.** Venstre→høyre (eller topp→bunn). Aldri piler som
  krysser tilbake uten god grunn; returflyt (f.eks. eksport tilbake til lærer)
  tegnes som tydelig merket retur, ikke spagetti.
- **Ett diagram = ett spørsmål.** «Hvor flyter persondata?» Lag heller et
  diagram til (f.eks. slette-/lagringsflyt) enn å presse alt inn i ett.
- **Nummerer flytene** (1, 2, 3 …) i kronologisk rekkefølge, så teksten i
  DPA-en kan referere til «flyt 4».
- Maks ~7–9 noder per diagram. Flere? Del opp eller grupper.

### Nivå 2 — Hierarki og lesbarhet: øyet skal vite hvor det skal

- **Størrelse = viktighet.** Hovedaktørene (skole, Evalo, LLM-leverandør) er
  store bokser; støttedetaljer er små.
- **Typografisk hierarki, maks 3 nivåer:** aktørnavn (stor/halvfet), rolle-
  etikett («Databehandler» — liten, caps/dempet), forklaringstekst (minst).
  Én fontfamilie er nok (f.eks. Inter eller system-sans).
- **Luft er gratis.** Konsistent spacing (8px-grid: 8/16/24/32). Trange
  diagrammer leses som rot; whitespace grupperer bedre enn rammer.
- **Etiketter på pilene.** Hver pil skal si *hva* som flyter («elevbesvarelse,
  pseudonymisert») — en pil uten etikett er verdiløs i DPA-sammenheng.
- **Alignment.** Alt på grid. Bokser i samme bane har samme bredde.

### Nivå 3 — Farge og konsistens: semantikk, ikke dekorasjon

- **Farge skal bety noe.** Foreslått semantikk:
  - Blå: behandlingsansvarlig-siden (skole/lærer)
  - Grønn: Evalo (databehandler)
  - Oransje/amber: underdatabehandlere
  - Rød/rosa: kun til risiko (tredjelandsoverføring, særlige kategorier)
  - Grå: teknisk støtte (logger, backup)
- **Begrens paletten:** maks 4–5 farger + nøytrale. Dempede toner
  (f.eks. blå #3B82F6, grønn #10B981, amber #F59E0B, rød #EF4444 på
  lys bakgrunn — eller tilsvarende dempet på mørk).
- **Kontrast:** tekst skal holde WCAG AA (4.5:1). Aldri lys grå tekst på hvit.
- **Konsistens i form:** samme node-form = samme type ting. Forslag:
  avrundet rektangel = aktør/system, sylinder = lagring, stiplet ramme =
  tillitsgrense (EU/EØS-grense!), heltrukken pil = persondata,
  stiplet pil = anonymiserte/aggregerte data.
- **Tegn EU/EØS-grensen eksplisitt** som stiplet ramme. Alt som krysser den
  skal merkes med overføringsgrunnlag (f.eks. «SCC + DTIA»).

### Nivå 4 — Finish: detaljene som gir tillit

Først når 1–3 sitter:

- **Tegnforklaring (legend)** nede i hjørnet — former, farger, pilstiler.
- **Tittel og metadata:** «Evalo — dataflyt ved bruk av verktøyet»,
  versjon, dato, «Vedlegg X til databehandleravtale».
- **Enkle, konsistente ikoner** (én stil, f.eks. outline): skole, dokument,
  AI/chip, database, lås for kryptering. Ikoner *i tillegg til* tekst,
  aldri i stedet for.
- **Diskret dybde:** svak skygge eller 1px-ramme på noder — velg én av delene,
  ikke begge. Ingen gradienter, glow eller 3D.
- **Annotasjoner for sikkerhet:** små «🔒 TLS 1.2+» / «kryptert at rest» ved
  relevante piler/lagre, og lagringstid («slettes etter X dager») ved lagre.

---

## Del 3 — Store feil å unngå

1. **Pynt før struktur** — fine farger på et uleselig diagram gjør det verre,
   fordi det *ser* ferdig ut.
2. **Farge uten betydning** — regnbuediagram der fargene ikke koder noe.
3. **Alle bokser like store** — ingen hierarki, leseren vet ikke hvor de skal
   begynne.
4. **Piler uten etiketter** — i DPA-sammenheng er pil-etiketten selve poenget.
5. **Ett monsterdiagram** — alt fra DNS til sletting i samme bilde. Del opp.
6. **Lav kontrast / for liten tekst** — diagrammet skal tåle utskrift i s/h
   og PDF-zoom 100 %.
7. **For mange fonter og stiler** — én font, maks 3 størrelser, maks 2 vekter.
8. **Inkonsistente former** — hvis en database er sylinder ett sted, er den
   sylinder overalt.
9. **Å gjette fakta** — et vakkert diagram med feil underdatabehandler er
   juridisk verre enn ingen diagram. Verifiser før du leverer.
10. **Trendjag** — glassmorphism og gradienter hører ikke hjemme i et
    juridisk vedlegg. Tidløst > trendy.

---

## Del 4 — DPA-sjekkliste for innhold

Diagrammet (eller diagramsettet) skal kunne svare på alt dette:

- [ ] Hvem er behandlingsansvarlig, databehandler, underdatabehandler(e)?
- [ ] Hvilke kategorier registrerte? (elever, lærere)
- [ ] Hvilke datakategorier flyter hvor? (besvarelser, navn, karakterer …)
- [ ] Er noe pseudonymisert/anonymisert før det sendes videre — og hvor skjer det?
- [ ] Hvor lagres data (land/region), og krysses EU/EØS-grensen?
- [ ] Overføringsgrunnlag for ev. tredjelandsoverføring (SCC, adekvansbeslutning)?
- [ ] Kryptering i transitt og i ro?
- [ ] Lagringstid og sletting for hvert lager?
- [ ] Hvor godkjenner mennesket (læreren) AI-utkastet? (viktig for AI-forordning/tillit)
- [ ] Eksplisitt: «data brukes ikke til modelltrening»?

---

## Del 5 — Arbeidsflyt

1. **Avklar fakta** med brukeren (underdatabehandlere, regioner, lagringstider).
   Bruk hypotese-tabellen i Del 1 som spørsmålsliste.
2. **Nivå 1-utkast i Mermaid** (raskt å iterere på innhold/struktur):

   ```mermaid
   flowchart LR
     subgraph skole["Skole (behandlingsansvarlig)"]
       laerer["Lærer"]
     end
     subgraph evalo["Evalo (databehandler)"]
       app["Evalo-app"]
       db[("Database<br/>EU/EØS")]
     end
     subgraph under["Underdatabehandlere"]
       llm["LLM-API"]
     end
     laerer -- "1. Besvarelser + kriterier (TLS)" --> app
     app -- "2. Lagring, kryptert" --> db
     app -- "3. Pseudonymisert tekst" --> llm
     llm -- "4. Utkast til tilbakemelding" --> app
     app -- "5. Lærer redigerer og godkjenner" --> laerer
   ```

3. **Endelig leveranse som håndbygd SVG eller HTML** med full kontroll på
   nivå 2–4 (grid, typografi, semantiske farger, legend, EU/EØS-grense).
   Mermaid er for utkast; sluttproduktet fortjener presis layout.
4. **Kvalitetssjekk:** gå gjennom Del 3 (feil) og Del 4 (innhold) punkt for
   punkt før levering. Test: gjør diagrammet seg forstått i sort-hvitt?
5. Lever som SVG (skalerbar, til PDF-vedlegg) + ev. PNG for e-post/slides.
