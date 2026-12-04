# Hollis Creek Eye Care

Fictional optometry demo for [Martial Web Studios](https://martialwebstudios.com/). Hollis Creek, the clinicians, the address, the phone numbers, and the reviews are made up. This is not a real practice and not a copy of any real office's site.

Static HTML and CSS. System fonts. The photographs are real photos from Wikimedia Commons, used under Creative Commons licenses and cropped and resized; they were not taken at this practice. Clinicians and staff are shown as initials, not faces. No AI images and no patient photos.

- `python3 build.py` rewrites the HTML from the page source in that script.
- `python3 scripts/check_template.py` checks one content width, top-aligned split headers, hero text contrast, in-page links, and heading targets.
- `chat-widget.js` and `chat-config.json` are the Martial Web Studios demo chat. On this site it always runs in demo mode (`data-demo="true"`): canned replies from the config, no call to `/api/chat`, and the callback card does not send, store, or email anything. It does not give medical advice. Eye emergencies are told to call 911. With JavaScript off, the chat button is not there.

- `eyeforge/` is the GraphForge app layer (engine `martialsystems/graphforge`, `engine_pin.json`, product law, sanity script). It does not ship inside the pages.

The New patient forms page offers two options: an online demo form and a fillable PDF (`forms/new-patient-intake-form.pdf`). The online form does not submit anywhere: no network request, and nothing typed is kept. Both read their questions from `scripts/intake_spec.py`. `python3 scripts/build_intake_pdf.py` rebuilds the PDF (needs `reportlab` and `pypdf`), and `python3 scripts/check_intake_pdf.py` checks it and writes a filled test copy. The form does not ask for a Social Security number. See `docs/REVIEW.md` for the notes on the reference site and the legal sources used for that pattern.

## Photo credits

| Photo | Author | License |
|---|---|---|
| Frame wall (home page and Gallery) | [Shixart1985](https://commons.wikimedia.org/wiki/File:A_wide_range_of_eyeglasses_in_different_shapes.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Frames on the display rail | [Shixart1985](https://commons.wikimedia.org/wiki/File:Stylish_eyeglasses_displayed_prominently_in_a_shop_during_daylight_hours.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Trays of frames | [Shixart1985](https://commons.wikimedia.org/wiki/File:Selection_of_stylish_eyeglasses_displayed_in_organized_trays_for_customers_in_an_optical_store_during_daylight_hours.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Frames on a wooden surface (blog) | [Shixart1985](https://commons.wikimedia.org/wiki/File:Stylish_eyeglasses_collection_displayed_on_a_wooden_surface_in_a_well-lit_space_showcasing_various_designs_and_colors.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Phoropter (Services and blog) | [Issa not](https://commons.wikimedia.org/wiki/File:The_Optometry_Clinic_at_The_Ohio_State_University_-_Phoropter.jpg) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| Exam room | [Issa not](https://commons.wikimedia.org/wiki/File:The_Optometry_Clinic_at_The_Ohio_State_University_-_Slit_lamp_and_chairs.jpg) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| Waiting room | [Harrison Keely](https://commons.wikimedia.org/wiki/File:A_waiting_room_at_a_medical_healthcare_clinic,_doctor%27s_office,_hospital.jpg) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0) |
| Orange reading glasses (blog) | [Shixart1985](https://commons.wikimedia.org/wiki/File:Orange_reading_glasses_displayed_on_a_wooden_table_surrounded_by_vintage_items_in_a_cozy_setting.jpg) | [CC BY 2.0](https://creativecommons.org/licenses/by/2.0) |
| Soft contact lens | [Albarubescens](https://commons.wikimedia.org/wiki/File:Corrective_soft_contact_lenses,_with_high_oxigen_permeability.jpg) | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) |
| Close-up of an iris (FAQ) | [Kamil Saitov](https://commons.wikimedia.org/wiki/File:Human_eye_iris_5.jpg) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

All photos are cropped and resized. The licenses for these photos are separate from the code license below.

Copyright (c) 2026 Martial Systems LLC. All rights reserved. See `LICENSE`.
