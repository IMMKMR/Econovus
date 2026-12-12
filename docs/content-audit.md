# Content sources, website-v2

## Update, December 2026: client decks

The client supplied six PowerPoint files (`/data`). **Econovus_Corporate_Presentation_Oct 2026 rev1** is now the main
source for `website-v2`. Where it disagrees with the old website, the deck wins. The older audit below still explains
facts the deck does not cover.

### Corrected because the deck disagrees with the old site

| Was | Now | Source |
|---|---|---|
| Paper pallet 30% cheaper than wood | About 20% lower cost | IP deck, slides 3 and 5 (about 30% applies to palletless packs) |
| Paper pallet "100% waterproof" | Water-resistant | Corporate deck, slide 15 |
| Returnables tracked by BLE | Barcode and QR | Corporate deck, slides 25 and 26 (BLE is a 2026 roadmap item) |
| "Every pack: no timber" | "Our palletless packs" | Econovus also makes wooden crates and skids (slide 10) |
| 15% cost savings, 500+ projects, 1 Ton+, 1000+ products | Removed | Not in any deck |
| Leadership of 2025 (incl. James Jesuel, Tushar Shinde) | Five leaders | Corporate deck, slide 3 |

### Intellectual property wording

The slides say "Patent granted". The paper pallet certificate in the IP deck is a **Certificate of Registration of
Design** (No. 350011-001, Designs Act 2000), not a patent. The site says "Registered design". The battery bunker and
steel-blank pallet documents are patent application receipts, so the site says "Patent filed". No certificate was
supplied for palletless packaging or the GI pallet: the site says "IP granted" until it is.

### Detail sections added to About and the product pages

Text is in `website-v2/js/details-data.js`, with the slide number beside each block.

| Where | Section | Source |
|---|---|---|
| About | The challenge | Corporate deck, slide 4 |
| About | The design centre | Corporate, 13 |
| About | Already live on the floor (only items marked "Live") | Corporate, 26 |
| About | On the customer's floor | CKD deck, 2, 6, 11, 12, 16 |
| About | The story so far | Corporate, 11, 17, 27; design certificate 350011-001 |
| Solutions, Heavy duty | Automotive part families | Corporate, 19 |
| Battery | Risks and answers, returnable version | Corporate, 24 |
| Heavy duty | Heavy parts, held still | CKD, 11, 13, 14, 16 |
| Returnable | Rackeasy specification, tracking | Corporate, 23, 25 |
| Design & engineering | Six questions, customer inputs | Corporate, 12, 14, 21 |
| Expendable | Five alternatives, GI pallet, paper dunnage | Corporate, 15, 22; IP deck, 5-7, 12, 13 |
| CKD / SKD / CBU | Part-by-part story, 11-step process | CKD, 9-17; Corporate, 21 |
| Onsite | Line-to-container story, figures, CKD Toolkit | CKD, 2-4, 6, 16 |

The CKD and IP decks are marked "Private & Confidential". Their photos and process facts are used without naming the
customer. The client must approve these photos before launch, because some show customer parts and plants.

### Later additions

- **Certification marks:** FSC, GC-Mark, ZED Gold and Carbon Neutral are from the corporate deck, slides 1 and 17. The three
  ISO seals are our own drawings, because ISO does not allow its logo to be used.
- **Home banner film:** Econovus' own YouTube video OMMg3VZRp44 (JSW and Times of India, Earth Care Awards), 24 to 41 seconds.
- **Six questions:** the questions are from slide 12; the answers shown on hover are from slides 7, 12, 13, 17 and 21.
- **3D part families:** the six families are from slide 19. The models are illustrative, not a customer's parts.

### Product packs from the old site

Added from the product pages of econovus.co.in: nine heavy duty packs, six design categories, the five design pillars, the
expendable range, four kinds of returnable packaging, and "What is UN3480?". The 3D packs follow the old animations.

- The old text calls UN3480 a certification. It is the UN number for lithium-ion batteries shipped on their own, so the
  wording was corrected.
- **The UN certificate on the old site was valid only until 26 October 2024.** It is not shown. The client must confirm the
  current certificate, because the site says "UN certified" in many places.

### Left off the site on purpose

Four decks are marked "Private & Confidential". Not published: revenue, client savings, funding and investors, Tata Power
terms and figures, companies "in discussion", named OEM programmes and team sizes, yearly emissions by scope, spare plant
capacity, certificates and test reports, functional managers, paper IBC trial results and the paper cushion idea.

### To confirm with the client

1. IP wording above, and certificates for palletless and GI pallets.
2. Permission from each brand to show its logo.
3. Plant count: the deck says five, shows four, and adds Bengaluru in September 2026.
4. Whether the April 2027 Chakan start date may be public.
5. ASSOCHAM win: 2020 in the deck, 2019 on the old site.

---

# Content audit — product data (December 2026)

Every product fact on the new site was checked against the previous site, econovus.co.in.
Anything without a source there was removed. The product data lives in `website/js/data.js`
(`SOLUTIONS`, `ENPDP`), with the source page noted above each product.

Source pages used:

- Product pages: `/un-certified-lithium-ion-battery-packaging/`, `/heavy-duty-export-packaging/`,
  `/returnable-packaging-solution/`, `/design-engineering-solution/`, `/expendable-packaging-solution/`,
  `/ckd-skd-cbu-vehicle-packaging/`, `/onsite-packaging/`
- FAQ on `/solutions/` (AAA board specification, ESP pallet, pallet-less box, ISPM-15, ENPDP, rental model)
- `/technology-2/` (design team 24×7, ISPM-15 / ISO / ASTM, container optimisation, paper pallet design registration)
- `/sustainability/` (rental model: up to 30% cost saving, up to 100% lower carbon footprint, ILS powered by BLE)

## Removed everywhere

- **Component lists for all seven products.** They were the names of the pieces in our 3D models,
  not Econovus' real part breakdowns. The 3D models are illustrative.

## Removed per product

| Product | Removed (no source) |
|---|---|
| UN certified battery | "Class 9", "AAA corrugated + PE foam", "ESP paper pallet" as its pallet, "Recyclable", "anti-static, moisture-resistant options", industries "Energy storage, Electronics" |
| Heavy duty export | "Defence", "cradles and bracing designed around the part geometry", "survives sea freight without a single plank of wood" |
| Returnable | "Buy or rent" (site describes rental only), "hundreds of trips", "custom dunnage", "Tier-1 suppliers, Machinery" |
| Design & engineering | "CAD-led", "Any industry / New programmes / Cost-down projects" |
| Expendable | "Exports, Consumer durables, Industrial goods", "Fully recyclable after a single trip" |
| CKD / SKD / CBU | "20 / 40 ft containers", "Reduced damage and faster line-side unpacking", "Two-wheelers, Commercial vehicles" |
| Onsite | "Trained crews and supervisors", "material supply and inventory management", "just-in-time", "data and continuous improvement reports", all industries |

## Kept — and where it comes from

- **AAA board** (7-layer, 15 mm, 2000+ GSM, 32 kg/cm² bursting, 21 kN/m ECT, 7–10% moisture,
  2 t static, ~1.3 t dynamic): FAQ "What is AAA packaging?". On the heavy-duty product these are
  labelled as AAA board figures, because the site gives them for the board, not for a specific pack.
- **ESP paper pallet** (40% lighter, 30% cheaper than wood, 100% waterproof, ISPM-15 exempt): FAQ.
- **Rental model** (up to 30% cost saving, up to 100% lower carbon footprint, ILS powered by BLE): `/sustainability/`.
- **UN3480**: battery page.
- **ENPDP**: now the exact 10 steps from the FAQ. The earlier list on the Technology page was not the client's and was replaced.

## Still needs client approval (copy, not facts)

These lines are our writing, not quotes. They make no factual claims beyond the sources above.

- Product taglines (for example "Our specialists, on your floor.").
- Homepage chapter headlines and the fold-step labels ("Folded, not felled.", "Die-cut blank" …).
- "Every cubic metre, accounted for." and its paragraph (based on the Technology page's container-optimisation line).
- The AAA board paragraph "Liner, flute, liner — seven times over …".
- Industry names and one-line notes in the Industries section (`INDUSTRIES` in `data.js`). The old site
  shows its industries only as images, so these were not checked.
- Sustainability page descriptions of the four material swaps (the swap pairs themselves are from `/sustainability/`).
