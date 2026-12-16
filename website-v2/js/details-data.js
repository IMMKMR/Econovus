/* Content for the detail sections on the About and product pages.
   Source: client decks in /data. CORP = Corporate Presentation, Oct 2026; CKD = CKD Operations; IP = IP-Backed Solutions.
   Customer names, team sizes per customer and trial savings are left out. See docs/content-audit.md. */

/* scroll stories: [title, text, image, 'fit' for drawings] */
export const STAGES = {
  design: { // CORP 13
    kicker: '04 / THE DESIGN CENTRE', title: 'Solved on screen, proven in the lab.',
    steps: [
      ['Design thinking and DFMEA', 'Concepts are engineered with the customer, and the ways a pack could fail are worked through first.', 'cad-frame', 'fit'],
      ['Simulation-led validation', 'Finite element analysis across several load cases, including real-world usage patterns.', 'cad-fea', 'fit'],
      ['Container-fill studies', 'Packs are arranged in 3D before they are made, so each container carries more.', 'cad-fill', 'fit'],
      ['In-house testing lab', 'Box compression, drop, vibration, edge-crush, burst and moisture testing.', '/figma/about-validation.png'],
    ],
  },
  ckd: { // CKD 9-17
    kicker: 'What we pack', title: 'A whole vehicle, part by part.',
    steps: [
      ['Body panels', 'Surface-critical panels travel in purpose-built boxes, with part-specific separators to prevent contact damage.', 'op-sides'],
      ['Seats and interiors', 'Covered, held in position and packed for export.', 'op-seats'],
      ['Engines', 'Wrapped against moisture and locked in place with precision wooden blocking, in ISPM-15 compliant crates.', 'op-engine'],
      ['Glass and trim', 'Glass goes in dedicated wooden crates. Trim is separated in cartons.', 'op-glass'],
      ['Body in white', 'Complete bodies are secured on skids and wrapped in protective film.', 'op-biw'],
      ['Complete body assemblies', 'Engineered steel skids and moisture-resistant wrap protect against corrosion and vibration.', 'op-skd'],
      ['Into the container', 'Loaded and lashed to a validated vanning plan.', 'op-skd-van'],
    ],
  },
  solar: {
    kicker: '8-in-1 solar panel pack', title: 'Built to protect glass, cells and inverters.',
    steps: [
      ['8-in-1 vertical solar pack', 'Junglewood pallet, separation plate, internal supports and Rotolock sleeve holder keep eight PV modules upright with zero glass contact.', 'solar8-cad-exploded', 'fit'],
      ['Internal supports & Rotolock', 'Four vertical internal supports and 6 × Ø32 mm Rotolock holes lock the corrugated sleeve firmly without nails.', 'solar8-cad-internal', 'fit'],
      ['Closed & strapped for export', 'Full top cap and pallet strapping seal the 8-in-1 unit for sea and road freight.', 'solar8-cad-closed', 'fit'],
      ['Returnable slotted steel racks', 'Custom returnable racks with cushioned dunnage bars fold and stack for closed-loop solar plant deliveries.', 'cad-solar-rack-loaded', 'fit'],
    ],
  },
  heavy: { // CKD 11, 13, 14, 16
    kicker: 'In use', title: 'Heavy parts, held still.',
    steps: [
      ['Engines', 'Protective wrap keeps moisture out. Precision wooden blocking stops the engine moving.', 'op-engine-2'],
      ['Windshields and glass', 'Packed in dedicated export crates, with every part separated.', 'op-glass'],
      ['Body parts', 'Customised steel racks protect the parts and make full use of the container.', 'op-rack'],
      ['Kits for assembly', 'Wrapped, framed and loaded to plan.', 'op-kits'],
    ],
  },
  expendable: { // CORP 15, 22; IP 5-7, 12, 13
    kicker: 'The range', title: 'Five ways to leave wood, foam and plastic behind.',
    steps: [
      ['Paper pallet', '40% lighter than wood and water-resistant, with a 3-tonne load capacity.', 'pp-stack', 'fit'],
      ['Palletless packaging', 'Up to 93% lower carbon footprint and about 30% lower total cost of ownership. It still moves on a standard pallet jack.', 'pl-jack'],
      ['Roll-formed GI steel pallet', 'A light, corrosion-free replacement for export wood, with 4-way entry.', 'gi-pallet', 'fit'],
      ['Paper dunnage', 'Nail-less, with precise slots cut for each part. Replaces wood and XLPE foam.', 'dun-1'],
      ['Paper IBC', 'A reinforced paper bulk container to replace plastic tanks. Currently at proof of concept.', 'ibc-1'],
    ],
  },
  onsite: { // CKD 3, 16
    kicker: 'One accountable partner', title: 'From your line to the container door.',
    steps: [
      ['Receive and sort', 'Parts and assemblies are received, sorted, stored and kitted.', 'op-shell'],
      ['Pack', 'Trained teams work at the OEM’s own premises, to approved kit quantities.', 'op-seats'],
      ['Protect', 'Each part family gets its own wrap, separators and crate or rack.', 'op-rack'],
      ['Van and stuff', 'Containers are loaded to a validated vanning plan.', 'op-kits'],
      ['Lash and dispatch', 'Export-ready shipments, lashed for the voyage.', 'op-skd-van'],
    ],
  },
};

export const ONSITE_FIGURES = [ // CKD 2, 6
  ['60,000+', 'sq ft of onsite packing at customer premises'],
  ['110+', 'trained packaging professionals'],
  ['3', 'operating bases: Pune, Chennai and Bengaluru'],
];

export const FAMILIES = [ // CORP 19
  // each key is a 3D sequence in public/sequences/fam-<key>-light, made by blender_packaging/families.py
  ['torque', 'Torque converters'], ['door', 'Door panels'], ['engine', 'Engines'],
  ['body', 'Vehicle bodies'], ['axle', 'Axles'], ['bike', 'Two-wheelers'],
];

export const BATTERY_RISKS = [ // CORP 24
  ['Safety', 'Batteries are prone to thermal runaway, fire and explosion.', 'Engineered containment that mitigates the risk of thermal runaway.'],
  ['Regulation', 'UN 38.3 certification and rigorous testing are mandatory.', 'UN-certified designs in compliant, robust materials.'],
  ['Market access', 'The EU, North America and Asia-Pacific require UN certification. Without it, shipments are rejected.', 'Multi-layer protection: insulation, venting and containment.'],
];

export const RACKEASY = [ // CORP 23
  ['Assembled', '1,000 × 1,000 × 1,000 mm'], ['Folded', '1,000 × 1,000 × 350 mm'], ['Net weight', '125 kg'],
  ['Stacking', 'G+1 assembled, G+5 folded'], ['20 ft container', '30 assembled, 60 folded'],
];
export const TRACKING = ['Barcode and QR tracking', 'Mobile interface for field agents', 'Web application with role-based access', 'Inventory management and asset tracking', 'Dashboards, reports and search']; // CORP 25

/* [question, how Econovus answers it, picture]. Questions: CORP 12; answers: CORP 7, 12, 13, 17, 21 */
export const QUESTIONS = [
  ['Is it protective?', 'Simulated under load, then compression, drop and vibration tested in-house.', 'ask-fea'],
  ['Is it cost-effective?', 'Designed to cost in 3D, for up to 30% lower cost.', 'cad-fill'],
  ['Does it optimise materials and energy?', 'The right paper-strength blend, with more volume in less space.', 'dun-1'],
  ['Is it produced and delivered responsibly?', 'Made by a certified carbon-neutral company, with FSC chain of custody.', 'plant-1'],
  ['Are all materials safe and recyclable?', 'Sustainably sourced materials, recyclable at end of life.', 'pp-stack'],
  ['Does it communicate clearly?', 'Part labels, case labels and a packing list for the container.', 'pl-jack'],
];
export const INPUTS = ['Vehicle or product BOM', 'Part CAD data', 'Part dimensions and weight', 'Current problems and failure history', 'Destination-country and unloading norms', 'Volumes']; // CORP 14, 21

export const GI_SPEC = [['Material', 'GI / GA roll-formed steel'], ['Use', 'Export and domestic, all industries'], ['Size', 'Customised'], ['Entry', '4-way']]; // CORP 22
export const GI_PLUS = ['Better loading and stacking', 'Lower total cost of ownership', 'Corrosion-resistant galvanised steel', 'Substantially lower carbon footprint', 'Easy disposal with good resale value', 'Lower maintenance cost', 'More efficient material handling', 'No ISPM-15 certification required', 'Extended service life', 'Standardised specifications'];

export const CKD_FLOW = ['Kit BOM creation', 'Material receiving', 'Pick label creation', 'Customer approval', 'Part label creation', 'Primary packing', 'Secondary packing', 'Case labels and packing list', 'Vanning', 'Loading', 'Container packing list']; // CORP 21
/* the picture that comes up on each step, same order */
export const CKD_FLOW_PICS = ['flow-bom', 'op-sides', 'pl-jack', '/figma/about-validation.png', 'flow-label', 'op-hoses', 'op-fender', 'op-engine-2', 'ckd-vanning', 'op-skd-van', 'ckd-lashing'];
/* [what you get, how, picture]: CORP 21; explanations CKD 4, 16 */
export const CKD_GET = [
  ['No partial shipments or missing parts', 'Every kit is checked against the approved BOM.', 'op-seats'],
  ['Part and operator traceability', 'A history for each part, from receipt to container.', 'flow-label'],
  ['Daily, weekly and monthly MIS', 'Standard operational reports, whenever you need them.', 'flow-bom'],
  ['Efficient CKD planning', 'Live visibility of where every process stands.', 'op-shell'],
  ['Container loading time recorded', 'Each container is loaded to a validated vanning plan.', 'op-skd-van'],
];
export const TOOLKIT = [ // CKD 4
  ['BOM validation', 'Every kit checked against the approved BOM'], ['Barcode scanning', 'Error-proof part identification'],
  ['Traceability', 'Part-level history from receipt to container'], ['Reporting', 'Standard operational reports on demand'], ['Real-time monitoring', 'Live visibility of process status'],
];

/* About page */
export const CHALLENGE = [ // CORP 4
  ['High carbon, poor use of space', 'Heavy, bulky packs waste container space and push up packaging and freight costs.'],
  ['Timber is a liability', 'Wood needs ISPM-15 treatment and is prone to pests and moisture.'],
  ['Damage and rejections', 'Few suppliers offer precision-engineered packaging at scale, so parts arrive damaged or are rejected.'],
  ['No standardisation', 'Inconsistent specifications raise the risk of breaking destination-country rules.'],
];
export const MILESTONES = [ // CORP 11, 17, 27; design certificate 350011-001
  ['2019', 'Founded in Pune', 'Launchpad Startup winner in the first year.'],
  ['2021', 'Paper pallet registered', 'Certificate of registration of design, September 2021.'],
  ['2024', 'Carbon neutral', 'Certified, and carbon neutral since.'],
  ['2025', 'National winner, Tata Innoverse', 'Also the JSW × Times of India Earth Care Award.'],
  ['2026', 'Bengaluru plant', '40,000 sq ft, new in September. Top 10 in the UAE–India CEPA Startup Series.'],
  ['2027', 'Chakan, Pune', 'An 8-acre integrated plant, planned for April.'],
];
export const LIVE = [ // CORP 26, only items marked Live
  ['Data and cloud', 'SAP HANA'],
  ['Smart packaging', '3D box and container optimisation, digital packaging design, first-time-right development'],
  ['Automation', 'Auto-feed slotting and printing, automatic 4-colour printing'],
  ['Mass customisation', 'Custom solutions across every customer'],
];

/* ═══════ from the product pages of econovus.co.in (Dec 2026) ═══════ */
/* 3D packs: [sequence key, name]. Sequences: public/sequences/fam-<key>-light */
export const HEAVY_PACKS = [ // /heavy-duty-export-packaging/
  ['wheels', 'Alloy wheels'], ['crank', 'Crankshafts'], ['engine', 'Engines'], ['block', 'Engine blocks'], ['fender', 'Fenders'],
  ['windshield', 'Windshields'], ['seat', 'Seats'], ['bumper', 'Bumpers'], ['axle', 'Axles'],
];
export const DESIGN_PACKS = [ // /design-engineering-solution/
  ['engine', 'Heavy duty industry'], ['fender', 'Automotive exports and spares'], ['skid', 'Metal skids and trolleys'],
  ['sleeve', 'Consumer goods and flexo'], ['creative', 'Packaging creatives and mono cartons'], ['food', 'Ready-to-pack food'],
];
export const SOLAR_PACKS = [
  ['solar8', '8-in-1 solar panel export pack'],
];
export const EXPENDABLE_PACKS = [ // /expendable-packaging-solution/ — White goods & consumer goods first
  ['tv', 'LED / OLED TVs'], ['fridge', 'Refrigerators'], ['washer', 'Washing machines'], ['ac', 'Split air conditioners'],
  ['fefco', 'FEFCO cartons'], ['imc', 'IMC cartons'], ['ecom', 'E-commerce'], ['beverage', 'Beverages'],
  ['sleeve', 'Consumer goods and flexo'], ['creative', 'Printed and display cartons'], ['food', 'Ready-to-pack food'], ['torque', 'Palletless boxes'],
];
export const PILLARS = [ // the five pillars; explanations from CORP 12
  ['Regulatory compliance', 'Globally compliant designs, certified palletless and UN-certified EV solutions.'],
  ['Technical performance', 'Protective packs, proven by simulation and in-house testing.'],
  ['Cost effectiveness', 'Lower freight and material costs, with more volume in less space.'],
  ['Optimising resources', 'Material efficiency, fewer export rejections and durable, returnable options.'],
  ['Sustainability', 'Sustainably sourced materials, the right paper-strength blend, recyclable at end of life.'],
];
export const RETURNABLES = [ // /returnable-packaging-solution/
  ['ret-ppbox', 'PP boxes and foldable inserts', 'Flexible, durable and cost-saving. Easily customised to the product and best for light parts.'],
  ['ret-sleeve', 'Foldable large containers', 'Collapse when empty, which cuts inbound and outbound freight and storage costs.'],
  ['ret-crates', 'Plastic crates and foldable bins', 'Light, strong and easy to clean, in standard sizes, with solid or perforated walls.'],
  ['ret-metal', 'Heavy-duty trolleys for auto parts', 'Designed so parts never touch, and to carry as many as possible. Suited to daily supplier-to-OEM runs.'],
];
/* scroll scene on the battery page, after Econovus' UN3480 film: [title, text, scene position 0-1 where it begins] */
export const EV_STORY = [
  ['', '', 0],                                          // the page's own title and text stand here
  ['The battery comes out', 'It sits under the floor, between the wheels. Shipped on its own, it is Class 9 dangerous goods, with the UN number 3480.', .1],
  ['What needs protecting', 'Cells, cooling and high-voltage connections, all in one pack.', .4],
  ['Packed the Econovus way', 'Foam supports hold it still. A framed timber crate closes around it.', .62],
  ['Ready to travel', 'Marked and packed to the UN’s requirements for hazardous materials.', .92],
];
export const UN3480 = [
  ['What is UN3480?', 'It is the number the United Nations gives to lithium-ion batteries shipped on their own. They are classed as dangerous goods because they can ignite or explode if they are not handled properly.'],
  ['What it takes', 'Batteries have to pass a series of UN safety tests before they can travel by air, sea or land, and the packaging has to be tested and certified too.'],
  ['What Econovus has', 'UN-certified packaging for EV lithium-ion batteries, made with sustainable materials, that keeps batteries safe in transport and in storage.'],
];
