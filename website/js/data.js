/* Shared content for Econovus sub-pages.
   Sourced from the previous site (econovus.co.in) — figures marked "indicative" are
   marketing claims from that site and should be validated before launch. */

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
    // /un-certified-lithium-ion-battery-packaging/
    id: 'battery', tags: ['dangerous', 'expendable'], num: '01', builder: 'battery', accent: '#a4bb12',
    name: 'UN certified battery packaging',
    tagline: 'UN3480 certified for EV lithium-ion batteries.',
    desc: 'Econovus has achieved UN certification (UN3480) for EV lithium-ion battery packaging. It is designed to meet United Nations requirements for the safe transport of hazardous materials, using sustainable materials and practices to minimise environmental impact.',
    features: [
      'UN certification UN3480 for EV lithium-ion battery packaging',
      'Designed to UN packaging requirements for transporting hazardous materials',
      'Keeps batteries safe and secure during transportation and storage',
      'Sustainable materials and practices to minimise environmental impact',
    ],
    specs: [['Certification', 'UN3480'], ['Application', 'EV lithium-ion batteries'], ['Goods', 'Dangerous goods']],
    industries: ['Electric vehicles'],
    parts: [],
  },
  {
    // /heavy-duty-export-packaging/ ; AAA board figures: FAQ "What is AAA packaging?"
    id: 'heavy-duty-export', tags: ['expendable'], num: '02', builder: 'heavy', accent: '#3aa0e6',
    name: 'Heavy duty export packaging',
    tagline: 'Engines, gearboxes, axles and heavy castings.',
    desc: 'Heavy-duty packaging for handling, storing and delivering heavy, bulky and larger-sized items: engines, gearboxes, heavy axles, vehicle bodies, heavy castings and other industrial machinery. Weight, stackability and safe loading and unloading are taken care of through design and material choice.',
    features: [
      'One-stop solution: concept, design and analysis, manufacturing and in-house testing',
      'RWUP (Real World Usage Pattern) testing along with the customer',
      'Applications include alloy wheels, crankshafts, engines, engine blocks, fenders, windshields, seats, bumpers and axles',
      'Built on AAA board, the heavy-duty 7-layer corrugated board Econovus uses to replace wooden packaging',
    ],
    specs: [['AAA board', '7-layer, 15 mm'], ['AAA board load', '2 t static'], ['Dynamic load', '~1.3 t'], ['Testing', 'In-house + RWUP']],
    industries: ['Automotive', 'Industrial machinery'],
    parts: [],
  },
  {
    // /returnable-packaging-solution/ ; savings + BLE: SUST "Rental Model"
    id: 'returnable', tags: ['returnable'], num: '03', builder: 'returnable', accent: '#1d9578',
    name: 'Returnable packaging',
    tagline: 'Reused without risking the parts inside.',
    desc: 'Returnable packaging reuses packaging material without jeopardising the safety of customer components. In the rental model, Econovus manages the whole life cycle (supply-chain mapping, design, supply, handling, warehousing and transport) and the customer pays rent per unit.',
    features: [
      'Rental model: end-to-end life cycle management, rent paid per unit',
      'ILS (Intelligent Logistics System) asset tracking, powered by BLE technology',
      'PP boxes and foldable inserts; foldable large containers (FLC)',
      'Plastic crates, foldable bins and auto-parts heavy-duty trolleys',
    ],
    specs: [['Model', 'Rental, per unit'], ['Tracking', 'ILS, BLE-powered'], ['Cost saving', 'Up to 30%'], ['Carbon footprint', 'Up to 100% lower']],
    industries: ['Automotive OEMs and suppliers'],
    parts: [],
  },
  {
    // /design-engineering-solution/ ; ENPDP + standards: FAQ and TECH
    id: 'design-engineering', tags: ['engineering'], num: '04', builder: 'design', accent: '#c8e030',
    name: 'Design & engineering',
    tagline: 'First time right, through ENPDP.',
    desc: 'Design thinking, co-design, co-innovation, cost optimisation and sustainability are embedded in the Econovus design methodology. The 10-step Econovus New Packaging Development Process (ENPDP) ensures first-time-right packaging and shorter development lead times.',
    features: [
      'Five pillars: regulatory compliance, technical performance, cost effectiveness, optimising resources, sustainability',
      'ENPDP: from customer voice and DFMEA to CAE simulation, prototyping, in-house and RWUP testing, pilot supplies and SOVP',
      'Design to Cost methodology and sustainable material selection',
      'Design registration for the Econovus paper pallet',
    ],
    specs: [['Process', 'ENPDP, 10 steps'], ['Pillars', '5'], ['Standards', 'ISPM-15, ISO, ASTM'], ['Design team', '24 × 7 support']],
    industries: ['Heavy duty industrial', 'Automotive exports & spares', 'Consumer goods'],
    parts: [],
  },
  {
    // /expendable-packaging-solution/ ; ESP pallet + pallet-less: FAQ
    id: 'expendable', tags: ['expendable'], num: '05', builder: 'expendable', accent: '#95b670',
    name: 'Expendable packaging',
    tagline: 'For shipments where empties can’t come back.',
    desc: 'Distance can make returning empty reusable packaging a nuisance, and for exports it may not be allowed. Econovus supplies expendable packaging for those cases, including the ESP paper pallet and pallet-less boxes.',
    features: [
      'FEFCO cartons, IMC cartons, die-punch boxes and display boxes, with multi-colour printing',
      'ESP paper pallet: 40% lighter and 30% cheaper than a wooden pallet',
      'ESP pallets are 100% waterproof and exempt from ISPM-15, so no fumigation is required',
      'Pallet-less boxes: corrugated blocks glued to the box replace the pallet',
    ],
    specs: [['ESP pallet weight', '40% less than wood'], ['ESP pallet cost', '30% less than wood'], ['Water', '100% waterproof'], ['Export', 'ISPM-15 exempt']],
    industries: ['E-commerce', 'White goods', 'Toys', 'Food & beverages'],
    parts: [],
  },
  {
    // /ckd-skd-cbu-vehicle-packaging/
    id: 'ckd-skd-cbu', tags: ['vehicle', 'expendable'], num: '06', builder: 'ckd', accent: '#91cff7',
    name: 'CKD / SKD / CBU vehicle packaging',
    tagline: 'Palletised systems built for the shipping container.',
    desc: 'Packing solutions for CKD (Complete Knock Down), SKD (Semi Knock Down) and CBU (Complete Built Unit) vehicles: customised palletised systems that make the most of space and weight limits within international shipping containers for export shipments.',
    features: [
      'Customised palletised systems for CKD, SKD and CBU',
      'Maximise space and weight constraints within international shipping containers',
      'Pallets connect with container modules',
      'Applications include axles, cabins and container loading',
    ],
    specs: [['Formats', 'CKD · SKD · CBU'], ['System', 'Customised, palletised'], ['Shipping', 'International containers']],
    industries: ['Automotive'],
    parts: [],
  },
  {
    // /onsite-packaging/
    id: 'onsite', tags: ['engineering'], num: '07', builder: 'onsite', accent: '#8ccbb8',
    name: 'Onsite packaging',
    tagline: 'Our specialists, on your floor.',
    desc: 'Econovus’ onsite packing service is provided by a team of highly experienced specialists who know the customer’s requirements. They look for ways to reduce cost and improve the speed and performance of the packaging system.',
    features: [
      'Team of highly experienced packaging specialists',
      'Packing, wrapping, boxing and taping',
      'Container loading and lashing',
      'Ways to reduce cost and improve speed and performance',
    ],
    specs: [['Service', 'Onsite packing'], ['Scope', 'Pack, wrap, box, tape'], ['Loading', 'Container loading, lashing']],
    industries: [],
    parts: [],
  },
];

export const INDUSTRIES = [
  { name: 'Automotive', note: 'CKD / SKD / CBU, engines, axles, gearboxes', img: './assets/images/industry-automotive.png' },
  { name: 'Defence & aerospace', note: 'Rugged, certified, traceable', img: './assets/images/industry-defence.png' },
  { name: 'Renewable energy', note: 'Wind, solar and storage components', img: './assets/images/industry-renewable.png' },
  { name: 'Li-ion & e-mobility', note: 'UN-certified battery cells, modules and packs', img: './assets/images/packaging-solutions.png' },
  { name: 'Electronics & electricals', note: 'Anti-static, moisture-aware cradles', img: './assets/images/hero-packaging.png' },
  { name: 'Machinery & capital goods', note: 'Irregular, high-value, export-grade', img: './assets/images/factory-aerial.png' },
];

/* ENPDP — the 10 steps exactly as listed in the previous site's FAQ (econovus.co.in/solutions). */
export const ENPDP = [
  ['Understanding customer voice', ''],
  ['Design thinking', 'DFMEA · co-design · co-innovation'],
  ['Technical specification', 'Concept · indicative cost'],
  ['Detail design', ''],
  ['Software simulation', 'CAE analysis'],
  ['Prototyping', 'Mock-up'],
  ['In-house testing', ''],
  ['RWUP testing', 'Real World Usage Pattern'],
  ['Pilot supplies', ''],
  ['SOVP', 'First time right (FTR) packaging'],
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

export const ACCOLADES = [
  { year: '2019', title: 'All India winner', body: 'ASSOCHAM Launchpad Startup — Government of India "All India Startup" competition.' },
  { year: '2019', title: 'Most Innovative Industrial Packaging Startup', body: 'Recognised in India within months of founding.' },
  { year: '2020', title: 'Jury Award', body: 'Festival of the Future 2020.' },
  { year: '2020', title: 'Emerging Company Award', body: 'Recognising rapid growth in sustainable industrial packaging.' },
];

export const CERTS = ['GC Mark · DQS CFS', 'TÜV', 'NITI Aayog', 'ASSOCHAM', 'MACIA', 'Dun & Bradstreet', 'Indian Achievers'];

export const CONTACT = {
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
