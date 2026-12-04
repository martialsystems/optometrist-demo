#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Checks forms/new-patient-intake-form.pdf and writes a filled copy to render.

    python3 scripts/check_intake_pdf.py [filled-output.pdf]
Needs pypdf. Render the blank and filled files with pdftoppm to look at them.
"""
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject

sys.path.insert(0, str(Path(__file__).resolve().parent))
import intake_spec as S  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "forms" / "new-patient-intake-form.pdf"
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/intake-filled.pdf")

r = PdfReader(str(PDF))
fields = r.get_fields()
bad = 0


def ok(cond, msg):
    global bad
    print(("ok   " if cond else "FAIL ") + msg)
    bad += 0 if cond else 1


widgets = []
for pi, page in enumerate(r.pages):
    for a in page.get("/Annots", []):
        a = a.get_object()
        if a.get("/Subtype") == "/Widget":
            name = a.get("/T") or a["/Parent"].get_object().get("/T")
            widgets.append((pi, name, a))

ok(len(r.pages) == 3, f"3 pages ({len(r.pages)})")
ok(all(abs(float(p.mediabox.width) - 612) < 1 and abs(float(p.mediabox.height) - 792) < 1 for p in r.pages), "Letter size")
ok(not any("ssn" in n.lower() or "social" in n.lower() for n in fields), "no Social Security field")
ok(all(p.get("/Tabs") == "/R" for p in r.pages), "row tab order set on every page")
ok(all(w[2].get("/TU") or w[2]["/Parent"].get_object().get("/TU") for w in widgets), "every widget has a tooltip")
ok(all(int(w[2].get("/F", 0)) & 4 for w in widgets), "every widget prints")
types = {}
for n, f in fields.items():
    ft = f.get("/FT")
    ff = int(f.get("/Ff", 0))
    kind = "radio group" if ft == "/Btn" and ff & 32768 else "checkbox" if ft == "/Btn" else "text"
    types[kind] = types.get(kind, 0) + 1
print("fields:", len(fields), types, "widgets:", len(widgets))
for key, _ in S.COMFORT:
    ok(key in fields and fields[key].get("/Ff") and int(fields[key]["/Ff"]) & 32768, f"radio group {key}")
n_radio_widgets = sum(1 for w in widgets if "/Parent" in w[2])
ok(n_radio_widgets == 5 * len(S.COMFORT) + 3, f"radio widgets ({n_radio_widgets})")

# tab order: widgets on a page, read in annotation order, must also read top-to-bottom, left-to-right
for pi in range(3):
    seq = [(float(a["/Rect"][3]), float(a["/Rect"][0]), n) for p, n, a in widgets if p == pi]
    prev_top = 1e9
    prev_x = -1
    good = True
    for top, x, n in seq:
        if top < prev_top - 6:  # moved down a row
            prev_top, prev_x = top, x
        elif abs(top - prev_top) <= 6 or top > prev_top:
            if x < prev_x - 1 and abs(top - prev_top) <= 6:
                good = False
                print("   out of order:", n)
            prev_x = max(prev_x, x)
            if top > prev_top + 6:
                good = False
                print("   jumps up:", n)
    ok(good, f"page {pi + 1} tab order reads top to bottom, left to right ({len(seq)} widgets)")

# fill a test copy
w = PdfWriter(clone_from=r)
text = {
    "patient_name": "Jordan A. Rivera", "patient_dob": "04/17/1986", "patient_phone": "(555) 010-0142",
    "guardian_name": "", "patient_email": "jordan.rivera@example.com", "address_street": "742 Maple Court, Apt 3B",
    "address_city": "Hollis Creek", "address_state": "IN", "address_zip": "46000",
    "emergency_name": "Sam Rivera", "emergency_relation": "Spouse", "emergency_phone": "(555) 010-0177",
    "med_carrier": "Example Health Plan", "med_member_id": "XJ4408812", "med_insured_name": "Jordan A. Rivera",
    "med_insured_dob": "04/17/1986", "vis_carrier": "Sample Vision Co.", "vis_member_id": "VV-2231907",
    "vis_insured_name": "Jordan A. Rivera", "vis_insured_dob": "04/17/1986",
    "visit_reason": "Headaches by late afternoon at my desk, and my distance\nvision seems a little blurry at night. Due for a new glasses prescription.",
    "last_exam": "March 2024", "heard_about": "A neighbor",
    "contact_brand": "", "glasses_age": "3 years", "allergies": "Penicillin",
    "medications": "Levothyroxine 50 mcg daily\nArtificial tears as needed\nVitamin D",
    "conditions_other": "Mild seasonal allergies in spring", "eye_history_other": "Scratched cornea, right eye, about 2015",
    "signature": "Jordan A. Rivera", "signature_date": "12/04/2026", "signer_printed": "Jordan A. Rivera", "signer_relation": "Self",
}
checks = ["consent_text", "consent_email", "wear_glasses", "cond_thyroid", "cond_migraine", "cond_asthma", "sx_far_blur", "sx_float",
          "dx_dry", "dx_refractive", "fam_glaucoma_father", "fam_amd_mother", "fam_cataracts_father", "fam_cataracts_sibling"]
radios = {"tobacco": "never", "cf_headache": "4", "cf_neck": "3", "cf_screen": "5", "cf_tired": "4", "cf_dry": "2", "cf_light": "1", "cf_dizzy": "1"}
# condition checkboxes are named by the spec keys, without a cond_ prefix
real = set(fields)
checks = [c if c in real else c.replace("cond_", "") for c in checks]
for pg in w.pages:
    vals = {}
    for a in pg.get("/Annots", []):
        a = a.get_object()
        n = a.get("/T") or a["/Parent"].get_object().get("/T")
        if n in text:
            vals[n] = text[n]
        elif n in checks:
            on = [k for k in a["/AP"]["/N"].keys() if k != "/Off"][0]
            vals[n] = on
        elif n in radios:
            vals[n] = "/" + radios[n]
    w.update_page_form_field_values(pg, vals, auto_regenerate=False)
missing = [c for c in checks if c not in real]
ok(not missing, f"test checkboxes exist {missing}")
w.write(str(out))
print("filled copy:", out)
sys.exit(1 if bad else 0)
