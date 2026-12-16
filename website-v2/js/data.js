/* Shared content for Econovus sub-pages.
   Main source: Econovus Corporate Presentation, Oct 2026 (DECK). Where the deck is silent, the
   previous site (econovus.co.in). Where they disagree the deck wins. See docs/content-audit.md. */

/* Ecometer lives on its own site — paste its address here and every Ecometer link on the site follows. */
export const ECOMETER_URL = '';

export const NAV = [
  { label: 'About us', href: './about.html', key: 'about' },
  { label: 'Solutions', href: './solutions.html', key: 'solutions' },
  {
    label: 'Sustainability', href: './sustainability.html', key: 'sustainability',
    children: [
      { label: 'Sustainability overview', href: './sustainability.html' },
      { label: 'Ecometer', href: '#', ecometer: true },
    ],
  },
  { label: 'Technology', href: './technology.html', key: 'technology' },
  { label: 'Insights', href: './insights.html', key: 'insights' },
];

/* SOLUTIONS — every line below is taken from the previous site (econovus.co.in), audited Dec 2026.
   Source page is noted per product; FAQ = econovus.co.in/solutions (F.A.Q.), TECH = /technology-2,
   SUST = /sustainability. Component lists were removed: the 3D models are illustrative, not
   Econovus' real part breakdowns. */
export const SOLUTIONS = [
  {
    // /ckd-skd-cbu-vehicle-packaging/
    id: 'ckd-skd-cbu', tags: ['ckd', 'vehicle', 'expendable'], num: '01', builder: 'ckd', accent: '#91cff7',
    name: 'CKD / SKD / CBU car packaging',
    tagline: 'Palletised car kits engineered for the shipping container.',
    desc: 'Packing solutions for CKD (Complete Knock Down), SKD (Semi Knock Down) and CBU (Complete Built Unit) cars and vehicles: customised palletised racks and export crates that protect A-class body panels, body-in-white shells, doors and powertrains while maximising space and weight limits inside international shipping containers.',
    features: [
      'Customised steel skids, slotted panel racks and export crates for CKD, SKD and CBU car programmes',
      'Maximise space and weight utilisation within 20 ft and 40 ft international shipping containers',
      'From A-class outer body panels and BIW side frames to complete vehicle assemblies',
      'CKD Toolkit: part and operator traceability, BOM validation, case labels and container packing lists',
    ],
    photos: [
      ['cad-ckd-biw-pallet', 'BIW side body panels on custom export pallet'],
      ['cad-ckd-biw-crate', 'Exploded BIW body-side export crate'],
      ['cad-ckd-panels', 'Curved outer body panels in slotted steel rack'],
      ['cad-ckd-arms-exp', 'Stamped chassis arms & integrated sub-boxes (exploded)'],
      ['cad-ckd-kit', 'Multi-part CKD steel frame with wooden dunnage boxes'],
      ['cad-ckd-cab-frame', 'Vertical cab & door frame steel skid'],
      ['op-fender', 'Outer panels, held by slotted dunnage'],
      ['ckd-lashing', 'Vehicle lashing inside export container'],
    ],
    specs: [['Formats', 'CKD · SKD · CBU'], ['Application', 'Cars & passenger vehicles'], ['Shipping', 'International containers'], ['Control', 'CKD Toolkit']],
    industries: ['Automotive & CKD'],
    parts: [],
  },
  {
    // Solar & Renewable Energy Packaging (Final Assembly Drawing — 8-in-1 Solar Panel Pack + DECK 6, 19, 22)
    id: 'solar-packaging', tags: ['solar', 'expendable', 'returnable'], num: '02', builder: 'fam-solar8', count: 36, accent: '#f0b429',
    name: 'Solar packaging',
    tagline: '8-in-1 PV module packs and shock-isolated export systems.',
    desc: 'Engineered export and domestic packaging for photovoltaic solar modules, solar inverters, mounting structures and tracker assemblies — including Econovus’ 8-in-1 vertical solar panel pack with Junglewood pallet, separation plate, internal supports, Rotolock-fastened sleeve holder and top cap.',
    features: [
      '8-in-1 vertical solar panel pack: Junglewood pallet, separation plate, corrugated sleeve, internal supports and top cap',
      '6 × Ø32 mm Rotolock sleeve-holder fasteners for rapid, nail-free packing and zero glass flex',
      'Custom steel and paper-dunnage slotted racks for high-density containerisation of solar panels and inverters',
      'ISPM-15 exempt ESP paper pallets and roll-formed GI steel pallets — zero fumigation delays at export ports',
    ],
    photos: [
      ['solar8-cad-exploded', '8-in-1 solar panel pack — exploded assembly drawing'],
      ['solar8-cad-internal', 'Internal supports & separation plate layout'],
      ['solar8-cad-closed', '8-in-1 solar panel pack — closed for export'],
      ['cad-solar-rack-loaded', 'Vertical slotted panel rack, fully loaded'],
      ['cad-solar-rack-empty', 'Returnable steel panel rack with protective dunnage bars'],
      ['ind-renewable', 'Export packaging for solar & renewable energy'],
    ],
    specs: [['Capacity', '8 PV modules / pack'], ['Fastening', '6 × Ø32 mm Rotolock'], ['Pallet load', 'Up to 3 tonnes'], ['Formats', 'One-way & returnable']],
    industries: ['Solar & renewable energy'],
    parts: [],
  },
  {
    // /expendable-packaging-solution/ ; Consumer Goods (TV, Refrigerators, White Goods) + ESP pallet
    id: 'expendable', tags: ['consumer', 'expendable'], num: '03', builder: 'expendable', accent: '#95b670',
    name: 'Consumer goods & expendable packaging',
    tagline: 'TVs, refrigerators, white goods and EPS-free export cartons.',
    desc: 'Protective, sustainable packaging for consumer electronics and white goods — including LED/OLED TVs, refrigerators, washing machines, air conditioners and home appliances — alongside high-volume expendable export packs. Replaces thermocol (EPS) and wood with engineered AAA paper dunnage, multi-colour flexo cartons and waterproof ESP paper pallets.',
    features: [
      'TV & display packaging: shock-absorbing AAA paper dunnage and corner cradles replacing EPS / thermocol',
      'Refrigerator, washing machine & AC cartons: high-BCT corrugated sleeves, edge protectors and palletless bases',
      'FEFCO cartons, IMC cartons, die-punch boxes and retail display boxes with automatic 4-colour flexo printing',
      'ESP paper pallet: 40% lighter than wood, 3-tonne static load, water-resistant and ISPM-15 exempt',
      'Palletless boxes and roll-formed GI steel pallets for shipments where empties cannot return',
    ],
    photos: [
      ['swap-aaa-dunnage', 'AAA paper dunnage replacing EPS / thermocol'],
      ['swap-honeycomb', 'Paper honeycomb wrap for appliance & TV surfaces'],
      ['swap-aaa-box', 'Palletless AAA corrugated box'],
      ['paper-pallet', 'ESP paper pallet (40% lighter than wood)'],
      ['gi-pallet', 'Roll-formed GI steel pallet'],
      ['gi-photo', 'GI pallets, finished'],
    ],
    specs: [['Applications', 'TV, Refrigerator, Appliances'], ['EPS replacement', '100% paper dunnage'], ['Paper pallet', '40% lighter · 3 t'], ['Export', 'ISPM-15 exempt']],
    industries: ['Consumer goods (TV & Refrigerators)', 'White goods & appliances', 'E-commerce', 'Food & beverages'],
    parts: [],
  },
  {
    // /heavy-duty-export-packaging/ ; AAA board figures: FAQ "What is AAA packaging?"
    id: 'heavy-duty-export', tags: ['heavy', 'expendable'], num: '04', builder: 'heavy', accent: '#3aa0e6',
    name: 'Heavy duty goods export packaging',
    tagline: 'Gearboxes, engines, axles, castings and construction equipment.',
    desc: 'Heavy-duty export packaging for handling, storing and delivering heavy, bulky and high-value industrial goods: engines, gearboxes, heavy axles, excavator buckets, castings, steel drums and capital machinery. Built on 7-layer AAA corrugated board and custom-engineered steel skids for safe stacking and containerisation.',
    features: [
      'Multi-unit AAA corrugated export packs for gearboxes, engines, crankshafts, alloy wheels and axles',
      'Custom structural steel skids for excavator buckets, booms, heavy frames and construction equipment',
      'Built on AAA board — 15 mm, 7-layer heavy-duty corrugated board supporting 2 t static load',
      'One-stop ENPDP engineering: FEA simulation, prototyping, in-house lab and RWUP testing with the customer',
    ],
    photos: [
      ['cad-heavy-gearbox', '6-unit gearbox AAA corrugated export pack (exploded)'],
      ['cad-heavy-gearbox-top', '6-gearbox nest & load-bearing post layout'],
      ['cad-heavy-bucket', 'Heavy excavator bucket on custom blue steel skid'],
      ['cad-heavy-chute', 'Industrial machinery sub-assembly in steel export frame'],
      ['cad-heavy-drums', 'Heavy cylindrical drums & wheel rims on timber skid'],
      ['cad-heavy-casting-exp', 'Exploded multi-tier heavy casting export crate'],
      ['palletless', 'Palletless corrugated pack'],
      ['ckd-construction', 'Construction equipment, loaded'],
    ],
    specs: [['AAA board', '7-layer, 15 mm'], ['AAA board load', '2 t static'], ['Dynamic load', '~1.3 t'], ['Testing', 'In-house + RWUP']],
    industries: ['Heavy duty industrial goods', 'Automotive', 'Construction & capital machinery'],
    parts: [],
  },
  {
    // /un-certified-lithium-ion-battery-packaging/
    id: 'battery', tags: ['dangerous', 'expendable'], num: '05', builder: 'battery', accent: '#a4bb12',
    name: 'UN certified battery packaging',
    tagline: 'UN3480 certified for EV lithium-ion batteries.',
    desc: 'Econovus has achieved UN certification (UN3480, IIP Certificate 4G/Y 399/S/23) for EV lithium-ion battery packaging. It is designed to meet United Nations IMDG-Code requirements for the safe transport of hazardous materials, using sustainable materials and practices to minimise environmental impact.',
    features: [
      'UN certification UN3480 (4G/Y 399/S/23) for EV lithium-ion battery packaging',
      'Designed to UN IMDG-Code requirements for transporting Class 9 hazardous materials',
      'Keeps battery packs and modules insulated, vented and contained during transit and storage',
      'Multi-layer protection: insulation, venting and thermal-runaway containment',
      'Returnable version designed for multiple shipment cycles',
    ],
    photos: [
      ['cad-bat-modules', 'Twin EV battery modules strapped on export pallet'],
      ['cad-bat-exploded', 'Exploded UN3480 multi-layer battery pack in CAD'],
      ['bat-un3480', 'UN3480-marked pack'],
      ['bat-exploded', 'Battery pack, exploded view'],
      ['bat-returnable', 'Returnable battery packaging'],
    ],
    specs: [['Certification', 'UN3480 · 4G/Y 399'], ['Application', 'EV lithium-ion batteries'], ['Protection', 'Insulate, vent, contain'], ['Formats', 'One-way or returnable']],
    industries: ['Electric vehicles'],
    parts: [],
  },
  {
    // /returnable-packaging-solution/ ; savings + BLE: SUST "Rental Model"
    id: 'returnable', tags: ['returnable'], num: '06', builder: 'returnable', accent: '#1d9578',
    name: 'Returnable packaging',
    tagline: 'Folding steel cages, skids and FLCs built for closed loops.',
    desc: 'Returnable packaging reuses engineered steel cages, folding skids and containers without jeopardising the safety of customer components. In the rental model, Econovus manages the whole life cycle (supply-chain mapping, design, supply, handling, warehousing and transport) and the customer pays rent per unit.',
    features: [
      'Rental model: end-to-end life cycle management, rent paid per unit',
      'Tracked end to end by barcode and QR, with a mobile interface and web dashboards',
      'Rackeasy folding steel skid & mesh cages: 1,000 × 1,000 × 1,000 mm, folds to 350 mm, 125 kg',
      'Foldable large containers (FLC), bins, PP boxes and foldable inserts',
      'Heavy-duty metal boxes, custom steel racks and trolleys',
    ],
    photos: [
      ['cad-ret-cage-open', 'Folding steel mesh cage, assembled'],
      ['cad-ret-cage-fold', 'Folding steel mesh cage, collapsed for return freight'],
      ['cad-ret-green-rack', 'Custom steel rack with protective dunnage bars'],
      ['cad-ret-blue-rack', 'Heavy structural returnable steel rack'],
      ['rackeasy', 'Rackeasy folding steel skid'],
      ['ret-flc', 'Foldable large container'],
    ],
    specs: [['Model', 'Rental, per unit'], ['Tracking', 'Barcode and QR'], ['Cost saving', 'Up to 30%'], ['Carbon footprint', 'Up to 100% lower']],
    industries: ['Automotive OEMs and suppliers', 'Solar & industrial'],
    parts: [],
  },
  {
    // /design-engineering-solution/ ; ENPDP + standards: FAQ and TECH
    id: 'design-engineering', tags: ['engineering'], num: '07', builder: 'design', accent: '#c8e030',
    name: 'Design & engineering',
    tagline: 'First time right, through ENPDP.',
    desc: 'Design thinking, co-design, co-innovation, cost optimisation and sustainability are embedded in the Econovus design methodology. The 10-step Econovus New Packaging Development Process (ENPDP) ensures first-time-right packaging and shorter development lead times.',
    features: [
      'Five pillars: regulatory compliance, technical performance, cost effectiveness, optimising resources, sustainability',
      'ENPDP: from customer voice and DFMEA to CAE simulation, prototyping, in-house and RWUP testing, pilot supplies and SOVP',
      'Design to Cost methodology and sustainable material selection',
      'In-house lab: box compression, drop, vibration, edge-crush, burst and moisture testing',
    ],
    photos: [['cad-fea', 'Stress analysis (FEA)'], ['cad-fill', 'Container-fill study'], ['cad-crate', 'Crate design in CAD']],
    specs: [['Process', 'ENPDP, 10 steps'], ['Pillars', '5'], ['Standards', 'ISPM-15, ISO, ASTM'], ['Design team', '24 × 7 support']],
    industries: ['Automotive & CKD', 'Solar & renewable energy', 'Consumer goods (TV & Refrigerators)', 'Heavy duty industrial'],
    parts: [],
  },
  {
    // /onsite-packaging/
    id: 'onsite', tags: ['engineering'], num: '08', builder: 'onsite', accent: '#8ccbb8',
    name: 'Onsite packaging',
    tagline: 'Our specialists, on your floor.',
    desc: 'Econovus’ onsite packing service is provided by a team of highly experienced specialists who know the customer’s requirements. They look for ways to reduce cost and improve the speed and performance of the packaging system.',
    features: [
      'Team of highly experienced packaging specialists',
      'Packing, wrapping, boxing and taping',
      'Container vanning, loading and lashing',
      'BOM validation, dismantling, warehousing and logistics',
      'Ways to reduce cost and improve speed and performance',
    ],
    photos: [['op-discs', 'Round parts, one per cell'], ['ckd-lashing', 'Vehicle lashing'], ['ckd-construction', 'Equipment loaded for export']],
    specs: [['Service', 'Onsite packing'], ['Scope', 'Pack, wrap, box, tape'], ['Loading', 'Container loading, lashing']],
    industries: [],
    parts: [],
  },
];


/* Priority industries aligned with Solutions focus: CKD Car, Solar, Consumer Goods (TV & Refrigerators), Heavy Duty */
export const INDUSTRIES = [
  { name: 'CKD & Automotive (Car)', note: 'CKD / SKD / CBU car kits, BIW panels, engines and axles', img: './client/cad-ckd-biw-pallet.webp' },
  { name: 'Solar & renewable energy', note: 'Export & domestic packaging for solar PV modules and inverters', img: './client/ind-renewable.webp' },
  { name: 'Consumer goods (TV & Refrigerators)', note: 'EPS-free AAA paper dunnage and cartons for TVs, refrigerators and appliances', img: './client/swap-aaa-dunnage.webp' },
  { name: 'Heavy duty industrial goods', note: 'Gearboxes, engines, construction equipment and heavy machinery', img: './client/cad-heavy-gearbox.webp' },
  { name: 'EV & Li-ion batteries', note: 'UN3480-certified cells, modules and battery packs', img: './client/cad-bat-modules.webp' },
  { name: 'Steel, defence & telecom', note: 'Adjustable returnable steel-blank pallets and specification-led crates', img: './client/ind-steel.webp' },
];

/* ENPDP — DECK 14 */
export const ENPDP = [
  ['Customer voice and requirements', 'CAD data, drawings, parts, failure history and destination norms.'],
  ['Design thinking, DFMEA and co-design', 'Product safety, destination regulations and lowest cost of ownership.'],
  ['Concept, specification and cost', 'Parts per box and per container; cost per box and per part.'],
  ['Detail design', 'Optimal, sustainable box and container design.'],
  ['CAE simulation', 'Stress analysis for load distribution and stackability.'],
  ['Prototype and mock-up', 'Trials with the end user, with feedback captured on the shop floor.'],
  ['In-house testing', 'Material control, box compression and drop tests to international and customer standards.'],
  ['Real-world usage testing', 'RWUP trials, with customer feedback built into the design.'],
  ['Pilot supplies', 'Initial PPAP quantity; process consistency and volume readiness.'],
  ['Start of volume production', 'Three consecutive supplies monitored before handover.'],
];

export const PRESS = [
  { src: 'Autocar Professional', title: 'India\'s first automotive packaging company to achieve carbon neutrality', type: 'Feature' },
  { src: 'Financial Express', title: 'Interview with Ramesh Prasad on cutting carbon footprint by 93%', type: 'Interview' },
  { src: 'Industry Outlook', title: 'Top 10 Eco-Friendly Packaging Startups, 2022', type: 'Ranking' },
  { src: 'ET NOW', title: 'Incredible Journeys — Brands and Leaders of 2022', type: 'Video' },
  { src: 'Economic Times', title: 'Pack it, ship it', type: 'Article' },
  { src: 'Printweek', title: 'Printweek India, May 2021', type: 'Magazine' },
  { src: 'Autocar Professional', title: '"We are in talks with OEMs for tech-based returnable packaging"', type: 'Interview' },
  { src: 'Autocar Professional', title: 'Econovus and the art of sustainable packaging', type: 'Feature' },
];

export const ACCOLADES = [ // DECK 27
  { year: '2026', title: 'Top 10, UAE–India CEPA Startup Series 2.0', body: 'Selected among the top ten winners.', img: 'award-cepa' },
  { year: '2025', title: 'National winner, Tata Innoverse', body: 'Tata Group’s open-innovation platform: national winner among 1,000+ innovators.' },
  { year: '2025', title: 'JSW × Times of India Earth Care Award', body: 'Emerging Business for Climate Action.', img: 'award-jsw' },
  { year: '2020', title: 'All-India winner, ASSOCHAM', body: 'With NITI Aayog and the Government of India.', img: 'award-assocham' },
  { year: '2020', title: 'Jury Award', body: 'Festival of Future.' },
  { year: '2019', title: 'Launchpad Startup winner', body: 'In the company’s first year.' },
];

/* Corporate deck, slides 1 and 17. Marks come from the deck. ISO does not allow its logo to be used, so those three
   have our own seals. */
export const CERTS = [
  { name: 'ISO 9001:2015', what: 'Quality management', iso: '9001', icon: 'M9 16.5l4.5 4.5L23 11.5' },
  { name: 'ISO 14001:2015', what: 'Environmental management', iso: '14001', icon: 'M7 25C7 13 14 7 26 7c0 12-6 18-15 17M7 25c3-6 7-10 12-12' },
  { name: 'ISO 45001:2018', what: 'Health and safety', iso: '45001', icon: 'M5 23h22M8 23v-3a8 8 0 0116 0v3M13.5 12.5V8.5h5v4' },
  { name: 'FSC-CoC', what: 'Responsible forestry, chain of custody', img: 'cert-fsc' },
  { name: 'GC-Mark', what: 'Global Conformance', img: 'cert-gc' },
  { name: 'ZED Gold', what: 'Zero defect, zero effect', img: 'cert-zed', full: true },
  { name: 'Carbon neutral', what: 'Certified company', img: 'cert-neutral', full: true },
];

export const CONTACT = {
  locations: [['Pune, Maharashtra', 'Chakan MIDC (head office)'], ['Chennai, Tamil Nadu', 'Tiruvallur'], ['Bengaluru, Karnataka', 'KIADB Phase 2, Devanahalli'], ['Nashik, Maharashtra', '']], // DECK 28
  company: 'Econovus Packaging Private Limited',
  address: 'PAP K 24 & 25, Khalumbare, Embassy Main Road, MIDC Phase II, Chakan, Pune, Maharashtra 410501, India',
  phones: ['+91 787 575 8496', '+91 895 654 1201'],
  emails: { md: 'md@econovus.co.in', sales: 'sales@econovus.co.in', crm: 'crm@econovus.co.in' },
  social: [
    ['LinkedIn', 'https://in.linkedin.com/company/econovusindia'],
    ['Instagram', 'https://www.instagram.com/econovusindia'],
    ['YouTube', 'https://www.youtube.com/channel/UC-ftwXxiIhxDmpCjzqn4oEw'],
    ['Facebook', 'https://www.facebook.com/EconovusIndia'],
  ],
};

export const SOCIAL_ICONS = {
  LinkedIn: "<svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" aria-hidden=\"true\"><path fill=\"currentColor\" d=\"M5.2 3.6a2.1 2.1 0 1 1-4.2 0 2.1 2.1 0 0 1 4.2 0zM1.2 8h3.8v13H1.2V8zm6.4 0h3.7v1.8h.1c.5-1 1.8-2 3.7-2 3.9 0 4.7 2.6 4.7 6V21h-3.9v-6.4c0-1.5 0-3.5-2.1-3.5s-2.4 1.6-2.4 3.4V21H7.6V8z\"/></svg>",
  Instagram: "<svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" aria-hidden=\"true\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\"><rect x=\"3\" y=\"3\" width=\"18\" height=\"18\" rx=\"5\"/><circle cx=\"12\" cy=\"12\" r=\"4.1\"/><circle cx=\"17.4\" cy=\"6.6\" r=\"1.1\" fill=\"currentColor\" stroke=\"none\"/></svg>",
  YouTube: "<svg viewBox=\"0 0 24 24\" width=\"19\" height=\"19\" aria-hidden=\"true\"><path fill=\"currentColor\" d=\"M22.6 7.2a2.9 2.9 0 0 0-2-2C18.8 4.7 12 4.7 12 4.7s-6.8 0-8.6.5a2.9 2.9 0 0 0-2 2A30 30 0 0 0 .9 12a30 30 0 0 0 .5 4.8 2.9 2.9 0 0 0 2 2c1.8.5 8.6.5 8.6.5s6.8 0 8.6-.5a2.9 2.9 0 0 0 2-2 30 30 0 0 0 .5-4.8 30 30 0 0 0-.5-4.8zM9.8 15V9l5.6 3-5.6 3z\"/></svg>",
  Facebook: "<svg viewBox=\"0 0 24 24\" width=\"18\" height=\"18\" aria-hidden=\"true\"><path fill=\"currentColor\" d=\"M13.6 21.5v-8.2h2.8l.4-3.3h-3.2V7.9c0-.9.3-1.6 1.6-1.6h1.7V3.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3V10H7.4v3.3h2.8v8.2h3.4z\"/></svg>",
};

export const CAREER_AREAS = [
  ['Design & engineering', 'CAD, simulation and packaging design for global programmes.'],
  ['Manufacturing', 'Precision production, quality and validation at our Pune plant.'],
  ['Sales & sustainability', 'Help industry decarbonise its supply chain.'],
  ['Supply chain & operations', 'Material sourcing, logistics and onsite packaging teams.'],
];

/* ═══════ Client deck, Oct 2026 ═══════ */
export const STATS = [ // DECK 2
  ['35+', 'OEM and Tier-1 clients'],
  ['10+', 'export destination countries'],
  ['5', 'operating plants in India'],
  ['150+', 'professionals and design engineers'],
];

/* DECK 8, "Trusted by". The "in discussion" names are left out on purpose.
   Confirm each brand allows its logo to be shown before the site goes live. */
export const CLIENTS = [
  ['Škoda Volkswagen', 'skoda-vw'], ['Stellantis', 'stellantis'], ['FCA', 'fca'], ['General Motors', 'gm'], ['Tesla', 'tesla'], ['Hyundai', 'hyundai'], ['Mahindra', 'mahindra'],
  ['Tata AutoComp', 'tata-autocomp'], ['Larsen & Toubro', 'lt'], ['Cummins', 'cummins'], ['Kubota', 'kubota'], ['Dana', 'dana'], ['AAM', 'aam'], ['Hyundai WIA', 'hyundai-wia'],
  ['Maxion Wheels', 'maxion'], ['Motherson', 'motherson'], ['Reliance Jio', 'jio'], ['Steel1', 'steel1'], ['VM', 'vm'], ['autoGen', 'autogen'], ['atomberg', 'atomberg'],
];

export const LEADERS = [ // DECK 3
  { id: 'ramesh', name: 'Ramesh Prasad', role: 'Founder, Managing Director & CEO', note: 'Automotive supply-chain and logistics leader with 25+ years at global OEMs.', url: 'https://in.linkedin.com/in/econovus' },
  { id: 'sunil', name: 'Sunil Gupta', role: 'Executive Director & CMO', note: 'Seasoned leader of India’s packaging industry.' },
  { id: 'dipali', name: 'Dipali Prasad', role: 'Director, Finance, Purchase & HR', note: 'Two decades in demanding automotive supply chains.', url: 'https://www.linkedin.com/in/dipali-prasad-b2911a20' },
  { id: 'pradhan', name: 'S. Pradhan', role: 'Director & COO, Operations & Commercial', note: '20+ years in heavy-duty, triple-wall export packaging.', url: 'https://www.linkedin.com/in/swapneswar-pradhan-3372971a1' },
  { id: 'shailendra', name: 'Shailendra Parkar', role: 'Director & CTO, Design Centre, CKD & Rental', note: '30+ years solving industrial packaging challenges.' },
];

export const PLANTS = [ // DECK 10, 11 (spare-capacity figures left out: commercial)
  { img: 'plant-1', name: 'Plant 1, Pune (HQ)', size: '1.2 acres', does: 'Head office, design centre, testing lab, corrugation and heavy-duty box conversion.' },
  { img: 'plant-2', name: 'Plant 2, Pune', size: '1.0 acre', does: 'Export skids, pinewood and plywood pallets.' },
  { img: 'plant-3', name: 'Plant 3, Pune', size: '20,000 sq ft', does: 'Export and domestic skids, steel and roll-formed steel pallets.' },
  { img: 'plant-4', name: 'Plant 4, Chennai', size: '30,000 sq ft', does: 'Heavy-duty export packaging, wood conversion and raw-material testing.' },
];

export const REACH = [ // DECK 9
  ['Europe', 'Germany, United Kingdom, France, Italy, Netherlands, Slovakia'],
  ['North America', 'United States, Canada, Mexico'],
  ['South America', 'Brazil'],
  ['Asia', 'Vietnam, Nepal'],
  ['Africa', 'Select markets'],
];

export const SWAPS = [ // DECK 18
  ['Wooden box', 'swap-wood', 'Palletless AAA box', 'swap-aaa-box'],
  ['EPS / thermocol', 'swap-eps', 'AAA paper dunnage', 'swap-aaa-dunnage'],
  ['XLPE dunnage', 'swap-xlpe', 'AAA paper dunnage', 'swap-paper-strip'],
  ['Bubble roll', 'swap-bubble', 'Paper honeycomb wrap', 'swap-honeycomb'],
  ['EPE foam', 'swap-epe', 'Green Wrap', 'swap-greenwrap'],
];

export const PLATFORMS = [ // DECK 7, 21
  { name: 'CKD Toolkit', line: 'Every kit under digital control.', points: ['Kit BOM creation and part labels', 'Part and operator traceability', 'Container packing lists and MIS reports'] },
  { name: 'Battery Bunker', line: 'Live monitoring for lithium-ion batteries.', points: ['Contains and mitigates thermal-runaway events', 'Live Li-ion monitoring', 'Patent filed'] },
  { name: 'Ecometer', line: 'Carbon tracking across Scope 1, 2 and 3.', points: ['Raw material to recycling', 'Supports life-cycle assessment', 'Carbon neutral since 2024'], ecometer: true },
];

/* DECK 15. Status wording follows the certificates in the IP deck, not the slide text: the paper pallet
   holds a Certificate of Registration of DESIGN (No. 350011-001), which is not a patent. Palletless and
   GI pallet certificates were not supplied, so they read "IP granted". */
export const INNOVATIONS = [
  { img: 'paper-pallet', name: 'Paper pallets', status: 'Registered design', text: '40% lighter than wood, water-resistant, 3-tonne load capacity. FSC-sourced.' },
  { img: 'palletless', name: 'Palletless packaging', status: 'IP granted', text: 'Lightweight and cost-effective; suited to air freight, exports and spare parts.' },
  { img: 'gi-pallet', name: 'Roll-formed GI pallet', status: 'IP granted', text: 'A wood replacement: light, corrosion- and fungus-free, with 4-way entry.' },
  { img: 'inn-bunker', name: 'Thermal-runaway battery box', status: 'Patent filed', text: 'Contains and mitigates thermal-runaway events in lithium-ion batteries.' },
  { img: 'inn-steel', name: 'Steel-blank returnable pallet', status: 'Patent filed', text: 'Modular, adjustable system for heavy steel blanks, built for high reuse.' },
  { img: 'inn-dunnage', name: 'Paper dunnage', status: 'In use', text: 'A paper-based alternative to wooden dunnage.' },
];
