# Competitor website analysis — Pronk Multiservice & Nefab

_Reviewed 18 Dec 2026. Sources: pronkmultiservice.com (10 pages), nefab.com (11 pages)._

## At a glance

| | Pronk Multiservice | Nefab | Econovus (website-v2) |
|---|---|---|---|
| Positioning | Packing, lashing, lifting company in India & UAE, "since 1980" | Global packaging + logistics + digital; "We save resources in supply chains" | Engineered packaging; India's first carbon-neutral packaging company |
| Scale shown | ~9 locations (UAE, India, NL, Oman, HK partner) | 6,000+ staff, 38–39 countries, ~100 units, 10.3 BSEK | India-based, export focus |
| Hard numbers | Almost none (4 decades, 3.5–350 t lifting) | 20% cost cut, 31% CO₂ cut on average; 3M t CO₂eq saved | 93%, ~30%, process step counts (animated counters) |
| Certifications | Generic "ISO", VCA, Trakhees badges; **no ISPM-15/UN** | 6 ISTA labs (incl. Chennai), ISPM-15, cleanroom ISO 5/7, ESD | ISPM-15, IIP UN certificate, ISO/ASTM testing |
| Case studies | Only 2018–19 news posts | 6 anonymised 2025 case studies | Not a dedicated section |
| Client proof | 12 big logos (DSV, Siemens, GE, Airbus…), mostly old | No logos, no testimonials | Recognition/press page |
| Sustainability | One 2023 blog post | Full section, GreenCalc LCA tool, 2025 report, PPWR/EUDR | Strong: carbon-neutral story, wood→paper, rental model |
| Lead capture | Quote slide-in, click-to-call, 3 phone numbers on every page | Contact form, newsletter, gated eBook, assessment offer | Contact page, "Request a quote" on solution page |
| Visual style | WordPress, stock port photos, typos, dated (© 2023) | Clean corporate, hero video, mega-menu, no 3D | 3D/scroll storytelling, exploded views, animation |

## Pronk Multiservice — what they've done
- **Services:** Packing (wooden boxes, crating, VCI, vacuum/aluminium barrier, heat shrink, honeycomb, palletising), Lashing (containers, flat racks, yachts, barges, vehicles), Lifting (rental/sale 3.5–350 t, spreaders, crane mats), Trading (packing/lashing/lifting materials).
- **Industries:** Oil & gas, shipping/marine, power & energy, heavy engineering, automotive, pharma, aviation.
- **India footprint:** Faridabad, Bangalore, Chennai (2 plants), Bhiwandi. Head offices Dubai & Abu Dhabi.
- **Strengths:** One-stop pack + lash + lift; long track record; blue-chip logos; quote and call buttons on every page.
- **Weaknesses:** No engineering or testing proof; no ISPM-15/UN claims; no metrics; stale content (last post Jul 2023); typos and keyword-stuffed headings; no brochures or downloads; no 3D or product visuals.

## Nefab — what they've done
- **Solutions:** Packaging by type (inner, outer, trays, pallets), material (fibre, plastic, plywood, wood, metal) and requirement (returnable, expendable, dangerous goods, export, ESD, cleanroom, corrosion, load securing). Branded products: ExPak, RePak, CratePak, Reflex, FiberFlute, EdgePak.
- **Beyond packaging:** Engineering (250+ engineers), ISTA testing labs, Packaging Assessment, contract logistics, packing services, returnable pooling, digital tracking, GreenCalc LCA.
- **Industries:** Telecom, Datacom & Cloud, Semicon, Energy, MedTech, Mining & Construction, LiB & E-mobility, Defense.
- **India:** ~16 sites (Chennai, Pune, Sanand, Manesar, Chakan…) plus Chennai ISTA lab, but **no India landing page**.
- **Strengths:** Quantified value claims; deep, well-organised portfolio; full sustainability section with tools and reports; fresh 2026 news; newsletter and gated content.
- **Weaknesses:** Anonymised case studies, no client logos or testimonials; generic industry copy; stale 2023 sustainability articles; counters render as 0 without JS; /industries is a 404.

## Where Econovus can win
1. **Already ahead:** Visual storytelling (3D, exploded views, scroll stories) — neither competitor has this. Carbon-neutral claim is sharper than either.
2. **Add numbers like Nefab:** headline outcome stats (cost %, CO₂ %, weight saved, shipments protected).
3. **Real case studies with named clients**, results and photos — both competitors are weak here.
4. **Show compliance up front:** ISPM-15, UN certificate, ISO/ASTM/ISTA testing — Pronk has none of this.
5. **Lead capture everywhere:** persistent "Get a quote" + WhatsApp/call button (Pronk), plus a packaging assessment / downloadable brochure (Nefab).
6. **Industry pages** (Battery/LiB & EV, Solar, Heavy engineering, Consumer goods) with specific pain points — Nefab's are generic.
7. **Sustainability tool:** a simple CO₂/cost savings calculator to rival GreenCalc.
8. **Fix counter fallback:** our `data-count` stats show "0" until JS runs — same flaw as Nefab; render the real number in HTML.

---

# Deep dive: Nefab industries, packaging and GreenCalc

## GreenCalc vs Econovus Ecometer
| | Nefab GreenCalc | Econovus Ecometer |
|---|---|---|
| What it is | LCA **service** run by Nefab consultants. No self-serve calculator on the page | Separate external site; carbon tracking across Scope 1/2/3 |
| Engine / method | Built with PRé Sustainability; SimaPro + Ecoinvent; ISO 14040/44; ReCiPe 2016 midpoint | Cradle-to-gate / cradle-to-grave, Scope 1-3 (method not stated on site) |
| Inputs | Current packaging + logistics flows (collected by Nefab) | Not shown on website |
| Outputs | GWP, water, energy, CO2eq and total-cost comparison report | "Find out your own number" |
| Process | 4 steps: gather data, new design, comparison report, implement | Not shown |
| Proof | Permobil: -460 t CO2 in 2022; Metso. Case studies: -5% to -74% CO2 | "Carbon neutral since 2024" |
| CTA | "Start counting... Contact us" | "Open the Ecometer" |

**Gap in our site:** `ECOMETER_URL` in `website-v2/js/data.js` is empty, so every "Open the Ecometer" button (home, sustainability, nav, footer) goes to `#`. The tool is also not explained on the site: no inputs, outputs, method or sample result.

## Nefab industries (9) and what they sell
- **LiB & E-mobility:** EV battery standard range (80% of sizes, Green/Yellow/Red status, ADR/IMDG/IATA), UN 4G/Y30 cell trays, returnables for modules, CKD/SKD crating. 35 UN-approved sites.
- **Energy:** CratePak/ExPak S for turbines, transformers, switchgear; installation management. Case: -25% pack time.
- **Telecom:** plastic-free fibre packs, molded pulp, ISTA testing.
- **Datacom & Cloud:** RackPak (racks to 2,500 kg), FiberFlute, Reflex, NEBS tested.
- **Semiconductors:** ESD trays, ISO 5-7 cleanroom, C2C Cube returnable. Case: -17% air-freight cost, -9% CO2.
- **MedTech:** ExPak XL, flight cases, high-value asset monitoring.
- **Defense:** 1,000+ UN-certified packs, STANAG/MIL-STD, FEA.
- **Mining & Construction:** steel returnable racks, custom plywood. Case: -74% CO2 claimed.
- **Other:** heavy machinery, aerospace.

## Nefab packaging architecture
Organised three ways: **by type** (inner, outer, trays, pallets), **by material** (fibre, plastic, plywood, wood, metal) and **by requirement** (returnable, expendable, dangerous goods, ESD, cleanroom, export, load securing...). Each industry page ties back to named products and one case study with percentages.

## What to copy / beat
1. **Make the Ecometer real and self-serve:** the inputs are packaging material, weight, transport mode and distance, one-way vs returnable. Outputs: CO2e and cost saved vs wood/foam/plastic. Nefab hides GreenCalc behind a consultant, so a live calculator would beat it.
2. **State the method** (cradle-to-gate/grave, Scope 1-3, emission-factor source) next to the tool, as Nefab does with ISO 14040/44.
3. **Case studies with percentages** (cost, CO2, weight, pack time) per industry. Nefab's are anonymised; ours can name clients.
4. **Industry pages with "pain point -> pack -> standard -> result -> CTA".** We have CKD, Solar, Consumer goods, Heavy duty, EV/Li-ion, Steel/defence/telecom; none of them has that structure yet.
5. **Browse packaging by material and by requirement** (UN, ESD, returnable, export), not just by solution.
6. **Gaps vs Nefab:** no ESD/cleanroom, no installation or asset-tracking service, no standard-range stock product, no ISTA-type test lab claim.
