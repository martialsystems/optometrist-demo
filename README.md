# Hollis Creek Eye Care

Fictional optometry demo for [Martial Web Studios](https://martialwebstudios.com/). Hollis Creek, the clinicians, the address, the phone numbers, and the reviews are made up. This is not a real practice and not a copy of any real office's site.

Static HTML and CSS. System fonts. Photographs were generated for the demo. Frame drawings are original SVG. No patient photos.

- `python3 build.py` rewrites the HTML from the page source in that script.
- `python3 scripts/check_template.py` checks one content width, top-aligned split headers, hero text contrast, in-page links, and heading targets.
- `eyeforge/` is the GraphForge app layer (engine `martialsystems/graphforge`, `engine_pin.json`, product law, sanity script). It does not ship inside the pages.

The new-patient questions are a layout. They are not inside a form that can submit, and the page does not send or store what someone types. See `docs/REVIEW.md` for the notes on the reference site and the legal sources used for that pattern.

Copyright (c) 2026 Martial Systems LLC. All rights reserved. See `LICENSE`.
