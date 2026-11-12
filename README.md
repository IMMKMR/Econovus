# Econovus Project

Engineered Packaging Solutions — Corporate Website & Brand Presentation.

## Directory Structure

```text
├── 3d/                 # Raw 3D GLB models and assets
├── docs/               # Brand guidelines & project briefs
│   ├── Econovus Brand Guideline Book.pdf
│   └── Econovus _ Brief.md
├── reports/            # Website Analysis & Strategy Report (presentation HTML, PDF, screenshots)
│   ├── Econovus_Website_Analysis_Report.html
│   ├── Econovus_Website_Analysis_Report.pdf
│   ├── [report screenshot assets]
│   └── scripts/        # Node.js scripts used to generate/update the report
├── SVG/                # Source vector branding and high-res logos
├── website/            # Active production web application (Vite, Three.js, GSAP)
│   ├── assets/         # Optimized images & brand logos
│   ├── css/            # Style sheets & animations
│   ├── js/             # Three.js 3D diorama & interactive logic
│   └── public/         # Static models and textures
└── website-backup/     # Historical backup prior to interactive 3D upgrade
```

## Quick Start (Website)

```bash
cd website
npm install
npm run dev
```

To build for production:

```bash
npm run build
```

