# Tools for website-v2

- `gen-v2.mjs`: rebuilds `home-v2.html` from `index.html` plus `chapters.html` and `chapters2.html`. Run it from this folder after editing `index.html`: `node gen-v2.mjs`.
- `films.py`, `films_about.py`: render the home and About banner films from the site's pictures (Python, OpenCV, ffmpeg). `films.py` also renders `intro-forest.mp4`, which the site no longer uses.
- `canopy.py`: renders the moving forest canopy, `public/videos/nature.mp4`.
- `fulltest.mjs`: opens every page, scrolls it, and reports errors and broken links. Needs `puppeteer-core` and the dev server on port 5175.
- `nums.py`: lists the section numbers on each page.

3D product frames are rendered by the scripts in `/blender_packaging`.

The six automotive part families (torque converter, doors, engine, body, axle, motorcycle) come from
`/blender_packaging/families.py`. The parts are our own illustrative models, not a customer's product. To render them again:

    blender -b -P families.py -- --key all --count 36 --res 960 --samples 128 --light --out renders_light
    python convert_families.py
