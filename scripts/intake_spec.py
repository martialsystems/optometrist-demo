# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""One list of questions for the new-patient intake form.

Both the fillable PDF (scripts/build_intake_pdf.py) and the online demo form
(build.py) read this file, so the two options always ask the same things.
Topics only; the wording is original to this demo.
"""

SCALE_LABELS = ("Never", "Rarely", "Sometimes", "Often", "Always")

CONDITIONS = [
    ("diabetes", "Diabetes"), ("high_bp", "High blood pressure"), ("high_chol", "High cholesterol"),
    ("heart", "Heart disease"), ("thyroid", "Thyroid disease"), ("arthritis", "Arthritis or autoimmune condition"),
    ("migraine", "Migraines"), ("asthma", "Asthma or seasonal allergies"), ("sleep_apnea", "Sleep apnea"),
    ("cancer", "Cancer"), ("neuro", "Stroke or neurological condition"), ("pregnant", "Pregnant or nursing"),
]

SYMPTOMS = [
    ("sx_far_blur", "Blurry far away"), ("sx_near_blur", "Blurry up close"), ("sx_double", "Double vision"),
    ("sx_pain", "Eye pain"), ("sx_red", "Red eyes"), ("sx_itch", "Itching or burning"),
    ("sx_water", "Watery eyes"), ("sx_float", "Floaters or flashes"), ("sx_halo", "Glare or halos at night"),
]

DIAGNOSES = [
    ("dx_dry", "Dry eye"), ("dx_glaucoma", "Glaucoma"), ("dx_cataract", "Cataract"),
    ("dx_amd", "Macular degeneration"), ("dx_retina", "Retinal tear or detachment"), ("dx_amblyopia", "Lazy eye"),
    ("dx_turn", "Eye that turns"), ("dx_kcn", "Keratoconus"), ("dx_injury", "Eye injury"),
    ("dx_refractive", "Laser vision surgery"), ("dx_cat_surg", "Cataract surgery"), ("dx_other_surg", "Other eye surgery"),
]

FAMILY = [
    ("amd", "Macular degeneration"), ("glaucoma", "Glaucoma"), ("keratoconus", "Keratoconus"), ("cataracts", "Cataracts"),
]
FAMILY_WHO = [("father", "Father"), ("mother", "Mother"), ("sibling", "Sibling")]

COMFORT = [
    ("cf_headache", "Headaches after reading or screen work"),
    ("cf_neck", "Neck or shoulder strain when focusing"),
    ("cf_screen", "Discomfort during screen use"),
    ("cf_tired", "Tired or heavy-feeling eyes"),
    ("cf_dry", "Dry or gritty eyes"),
    ("cf_light", "Sensitivity to bright light"),
    ("cf_dizzy", "Dizziness or a floating feeling with close work"),
]
