---
name: design
description: >
  Designkunnskap for å lage oversiktlige, profesjonelle visualiseringer,
  diagrammer og grensesnitt. Brukes når man skal designe, forbedre eller
  kvalitetssikre dataflytdiagrammer, infografikk, presentasjonsmateriell
  eller UI — alt som skal kommunisere visuelt.
---

# Design

Progresjonsmodell og prinsipper for visuell kvalitet, inspirert av
Juxtopposeds video «4 levels of UI/UX design (and BIG mistakes to avoid)»
(YouTube, april 2025) og etablerte UI/UX-prinsipper.

Målet er aldri «pent». Målet er at mottakeren forstår budskapet raskt —
god design er usynlig; den fjerner friksjon mellom innhold og leser.

---

## De fire designnivåene

Gjør deg ferdig med ett nivå før du pynter på neste. Den vanligste store
feilen er å hoppe til nivå 3–4 (farger, ikoner, effekter) før nivå 1–2
(struktur, hierarki) er på plass.

### Nivå 1 — Struktur: riktig innhold, riktig sted

Designet er «riktig» før det er «fint».

- **Innholdet først.** Avklar hva som skal kommuniseres, til hvem, og hva
  mottakeren skal kunne svare på etterpå. Design uten avklart innhold er
  dekorasjon.
- **Ett bilde = ett spørsmål.** Lag heller to visualiseringer enn å presse
  alt inn i én. Maks ~7–9 hovedelementer per bilde; flere → del opp eller
  grupper.
- **Lesretning én vei.** Venstre→høyre eller topp→bunn. Flyt som krysser
  tilbake skal være tydelig merket retur, ikke spagetti.
- **Logisk gruppering.** Ting som hører sammen plasseres sammen
  (nærhetsprinsippet). Bruk soner/baner (swimlanes) når elementer har
  ulike roller eller eiere.
- **Nummerér sekvenser** (1, 2, 3 …) når rekkefølge betyr noe, så tekst
  utenfor bildet kan referere presist.

### Nivå 2 — Hierarki og lesbarhet: øyet skal vite hvor det skal

- **Størrelse = viktighet.** Hovedelementene er store; støttedetaljer er
  små. Hvis alt er like stort, er ingenting viktig.
- **Typografisk hierarki, maks 3 nivåer:** tittel/navn (stor/halvfet),
  etikett (liten, caps/dempet), forklaringstekst (minst). Én fontfamilie
  er nok (f.eks. Inter eller system-sans), maks 2 vekter.
- **Luft er gratis.** Konsistent spacing på 8px-grid (8/16/24/32). Trange
  flater leses som rot; whitespace grupperer bedre enn rammer og streker.
- **Etiketter på alt som betyr noe.** En pil eller et ikon uten tekst er
  en gåte, ikke kommunikasjon.
- **Alignment.** Alt på grid. Elementer i samme rad/kolonne har samme
  bredde og kant. Øyet registrerer 1px skjevhet som slurv.

### Nivå 3 — Farge og konsistens: semantikk, ikke dekorasjon

- **Farge skal bety noe.** Hver farge koder én ting (en rolle, en kategori,
  en tilstand) — og koder den konsekvent gjennom hele leveransen. Rødt
  reserveres til risiko/feil.
- **Begrens paletten:** maks 4–5 farger + nøytrale. Dempede toner fremfor
  mettede (f.eks. blå #3B82F6, grønn #10B981, amber #F59E0B, rød #EF4444
  på lys bakgrunn — eller tilsvarende dempet på mørk).
- **Kontrast:** tekst skal holde WCAG AA (4.5:1). Aldri lys grå tekst på
  hvit bakgrunn. Test: fungerer det i sort-hvitt-utskrift?
- **Konsistens i form:** samme form = samme type ting, overalt. Definér et
  lite formspråk (f.eks. avrundet rektangel = aktør/system, sylinder =
  lagring, stiplet ramme = grense/sone, heltrukken vs. stiplet linje =
  to ulike relasjonstyper) og hold deg til det.

### Nivå 4 — Finish: detaljene som gir tillit

Først når 1–3 sitter:

- **Tegnforklaring (legend)** når former, farger eller linjestiler koder
  betydning — plassert diskret i et hjørne.
- **Tittel og metadata:** hva bildet viser, versjon, dato.
- **Enkle, konsistente ikoner** i én stil (f.eks. outline). Ikoner
  *i tillegg til* tekst, aldri i stedet for.
- **Diskret dybde:** svak skygge *eller* 1px-ramme — velg én av delene,
  ikke begge. Ingen gradienter, glow eller 3D.
- **Mikrodetaljer:** konsistente hjørneradier, lik pilspiss-stil, lik
  linjetykkelse. Detaljene legges ikke merke til enkeltvis — men summen
  avgjør om det ser profesjonelt ut.

---

## Store feil å unngå

1. **Pynt før struktur** — fine farger på et uleselig design gjør det
   verre, fordi det *ser* ferdig ut.
2. **Farge uten betydning** — regnbue der fargene ikke koder noe.
3. **Alle elementer like store** — ingen hierarki, leseren vet ikke hvor
   de skal begynne.
4. **Manglende etiketter** — relasjoner og symboler uten tekst.
5. **Ett monsterbilde** — alt i samme visualisering. Del opp.
6. **Lav kontrast / for liten tekst** — leveransen skal tåle utskrift i
   sort-hvitt og 100 % zoom i PDF.
7. **For mange fonter og stiler** — én font, maks 3 størrelser, maks
   2 vekter.
8. **Inkonsistente former** — hvis noe er sylinder ett sted, er det
   sylinder overalt.
9. **Rammer og streker som krykke** — bruk whitespace og alignment til å
   gruppere før du tegner bokser rundt alt.
10. **Trendjag** — glassmorphism, gradienter og effekter eldes dårlig og
    hører ikke hjemme i profesjonelle dokumenter. Tidløst > trendy.

---

## Arbeidsflyt

1. **Avklar innhold og mottaker** før du tegner noe som helst.
2. **Raskt utkast** med fokus på nivå 1 (f.eks. Mermaid for diagrammer,
   lo-fi-skisse for UI) — itererer på *hva* som vises, ikke hvordan.
3. **Endelig leveranse håndbygd** (SVG/HTML) med full kontroll på nivå 2–4:
   grid, typografi, semantiske farger, legend. Genererte utkast er for
   iterasjon; sluttproduktet fortjener presis layout.
4. **Kvalitetssjekk** mot feillisten over, punkt for punkt. Test i
   sort-hvitt og på liten skjerm.
5. **Lever skalerbart:** SVG som primærformat, PNG ved behov.
