# Reference site notes and what this demo changes

Reviewed 2 December 2026. The reference is a live optometry site the studio was asked to look through, including its gallery. This demo is not a rebuild of that office and not a pitch to them. Names, staff, photos, reviews, address, phone, hours, insurance roster, and copy from that site are not used here. Hollis Creek Eye Care is fictional in the same sense as Fenwick Falls Family Medicine.

The shared site-template directory named in the task was not readable in this environment. The checks that were named (one container, split headers top-aligned, hero text at AA, same-page clicks that do not reload, links landing on a matching heading) are implemented in `scripts/check_template.py`.

## What the reference does well

- The services are easy to name: comprehensive exams, same-day eye emergencies, glasses and contacts, eye conditions, children's exams, and myopia management.
- New patients are invited in plain language, with the phone number and the office address repeated near the hours.
- There is a staff page, an insurance page, a short FAQ (also on the homepage, with question-and-answer structured data), a blog with three posts, a frame gallery, and a reviews page.
- There is a contact page, an appointment-request page, and a header link to the new-patient paperwork.
- A privacy policy and a privacy-choices control are present, including a note about a browser global-privacy-control signal.
- An accessibility page exists, and pages have one `h1` and a `main` element.
- Local business structured data is attempted, including hours and social profiles.
- Instagram is linked, and reviews are shown on the homepage as well as on their own page.

## What is weak or broken

### Speed

The homepage HTML was 339,149 bytes. It contained 137 `img` tags and 25 external scripts (jQuery, jQuery Migrate, Gravity Forms, CleanTalk, Popup Maker, WP Rocket, an image carousel, and a lightbox). The same script set is on text pages. A logo carousel of roughly two dozen brand marks, each with a hover duplicate, is in the markup of pages that are not about those brands, including the privacy policy and the FAQ (those pages still had well over 100 `img` tags). The gallery page was about 295 KB with 122 `img` tags. Unique image alt text on the gallery collapsed to a handful of labels; frame photos repeated "Eyeglasses Image".

### Information architecture

Page titles are stuffed with nearby town names and often do not describe the page. The gallery's title is about emergency care and frames in other towns, not the gallery. The gallery is not in the main menu; the homepage has a "view gallery" button and the page is otherwise easy to miss.

Service-area style pages and location keywords in titles read as doorway pages. This demo keeps one fictional town and does not build a city-page set.

### Hours do not match themselves

The hours printed in the footer are not the hours in the schema.org `openingHoursSpecification` on the contact page. Compared with the visible list, the structured data shifts Tuesday's close, Wednesday's open, Thursday's close, and Friday's close. Sunday is encoded as opening and closing at `00:00`, which readers and Google can treat as open all day rather than closed. The appointment form's time list starts at 8:00 even on days the visible hours open at 8:30, and the time label is capitalized "TIme".

### Footer

The footer is the odd part of the page.

- The copyright line credits the vendor "NUVEW" next to the legal links.
- "Follow us" is the words facebook, google, and instagram. The google link is a maps URL, not a profile someone follows.
- The footer logo's alt text is "Footer Logo".
- A privacy-choices control is inserted beside the privacy link by a script.
- A single paragraph says that providing contact information is "explicit consent" to be contacted by SMS, then adds message rates, frequency, and "Reply STOP". That sentence is the only SMS language on the site. It is not a signup.

A homepage heading also runs two words together ("CareAt"), which is a small content bug in the same neighborhood as a footer that was not edited by a person recently.

### New-patient paperwork

The header links to a combined health-history PDF (the live file is under `/wp-content/uploads/2025/10/`; an older copy of the same filename sat under `2024/11`). It is a file the patient is expected to print or fill outside the site. The appointment page is a separate short form (name, phone, email, date, time, message) posted through Gravity Forms. Fields on those forms set `autocomplete="password"`, which is the wrong hint for a name or a phone number.

### Reviews, insurance, accessibility

Reviews are a short carousel. At least one quote is cut off on the page. They are presented as real comments. This demo does not repeat them and does not embed a Google widget.

The insurance page is mostly logo images, several of them duplicated, with weak alt text (filenames and "img-responsive"), plus a short note about an individual vision plan and payment marks (card brands, HSA, FSA, cash, check). The useful idea, "which plans and how you can pay", is kept as text.

The accessibility page says the site was updated for WCAG 2.0 and for text-only browsers. The same templates ship repetitive alt text, a logo carousel, and a popup that auto-opens after five seconds (Popup Maker). The claim and the page do not match. This demo describes what it actually does and does not claim a conformance level.

### Text program

There is no text program on the site that a visitor can find.

Searched on 2 December 2026: homepage, gallery, contact, appointment request, insurance, blog, FAQ, reviews, accessibility, privacy, services, profiles, and the HTML sitemap. The string "sms" appears once per page, inside the footer sentence described above. There is no "text us", no keyword, no short code, no checkbox, and no vendor widget for reminders. The homepage yes/no question is "Would you like to send a message to [the doctor]?", and answering yes reveals name, email, phone, and message. That is a contact form, not an SMS opt-in.

This demo does not add a text program. Copying the footer sentence would repeat a consent claim that is not a signup. On the eCFR text of 47 CFR 64.1200 read the same day: telemarketing calls that use an autodialer or a prerecorded voice need prior express written consent (64.1200(a)(2)), and paragraph (a)(9) says "call" in that exemption includes an SMS text. A healthcare-provider exemption in 64.1200(a)(9)(iv) covers appointment and exam reminders only when every listed condition is met, including that the number came from the patient, the message names the provider, it is not telemarketing or billing, it offers a STOP reply, and opt-outs are honored immediately. The footer sentence does not meet that list, and it was not turned into a program here.

## What this demo keeps, as fiction

Services (exams, emergency care, glasses and contacts, eye conditions, children's exams, myopia management), a team page, insurance and payment notes, a gallery, a blog with three original posts, sample reviews clearly marked as samples, contact details, a routine appointment request, a digital new-patient history, a sample notice of privacy practices, and an accessibility note. The footer has a normal address, hours, patient links, and a sample Instagram URL (`https://www.instagram.com/holliscreekeyecare.demo/`). That URL is not the reference office's account. "Google reviews" is an on-site page of fictional samples, not a live Google embed.

## Digital history and the law that was checked

This is not legal advice. Sources read on 2 December 2026:

- 45 CFR 164.520, as shown on the eCFR that day (notice of privacy practices: required header, treatment/payment/operations examples, authorization, individual rights, duties, complaints, contact, effective date, and posting on a website that describes services). Direct-treatment providers give the notice no later than the first visit and, except in an emergency, make a good-faith effort to get a written acknowledgment (164.520(c)(2)).
- 45 CFR 164.502(b) (minimum necessary) and 164.506 (treatment, payment, and health care operations).
- 45 CFR 164.502(e) and 164.504(e) (business associate agreements when a vendor creates, receives, maintains, or transmits protected health information for the practice).
- 45 CFR 164.312(a), 164.312(c)(1), and 164.312(e)(1) (access control, integrity, and transmission security). Encryption in the transmission-security standard is an addressable specification, not a single mandated product. HHS FAQ 2006 (last reviewed 26 July 2013) says e-PHI may cross an open network only when it is adequately protected.
- 45 CFR 160.103 is the definition of protected health information the notice and security rules rely on. A name plus health-history answers is that kind of information when a covered provider holds it.
- HIPAA Privacy Rule final rule published at 91 FR 74848 on 19 November 2026. The Federal Register page gives an effective date of 19 January 2027 and a compliance date of 19 July 2027. The sample notice follows the notice section in effect on 2 December 2026. It is not an implementation of the not-yet-effective text. The full 121 pages were not line-checked for every future sentence.
- 47 CFR 64.1200 was consulted only far enough to decide not to copy the footer SMS sentence. No text program was built.

A covered optometry practice that bills electronically is the kind of provider the Privacy and Security Rules describe. A public static host that receives history answers would be the wrong system: no access control, no business associate agreement, and no place to keep an acknowledgment. Design choices, not extra legal requirements: clearing the fields in the browser, turning autocomplete off on the history fields, omitting a free-text symptom box on the scheduling page, and skipping analytics entirely. The rule does not say "use this exact field list" or "never use a PDF". The PDF was replaced because it is a poor patient experience, not because paper is unlawful.

The history UI is not a `form` and has no action, so a browser cannot POST it if JavaScript fails. The finish button clears the fields and does not copy them into the page, `localStorage`, or a request. The scheduling page works the same way. The sample notice is labeled as a sample for a fictional practice. It includes the required header sentence so the pattern is visible. It is not a notice a real patient can rely on.

Part 2 (substance-use-disorder records) is not treated as applying, because this fictional office does not create or receive those records. A real office that does would need the extra notice language. Indiana-specific medical-record statutes were not reviewed. The FTC Health Breach Notification Rule (16 CFR Part 318) was not applied: this demo collects nothing, and a practice that is already a HIPAA covered provider is not the usual target of that rule. That scope was not re-litigated here.

## Speed of this demo

Pages are static HTML, one CSS file, and one small script. System fonts. Images are AVIF and WebP at the sizes the layout uses, with width and height set. The homepage HTML is 13,969 bytes. There is no third-party script.

Lighthouse 13.6.0, mobile, simulated throttling, run locally against the built files on 2 December 2026. Performance, accessibility, best practices, and SEO were 100 on each measured page: home, health history, gallery, services, blog, exam note, contact, appointment, team, insurance, reviews, privacy, and accessibility. Homepage lab data from that run: first contentful paint 0.8 s, largest contentful paint 1.1 s, total blocking time 0 ms, cumulative layout shift 0, speed index 0.8 s. These are not a run against the public GitHub Pages URL.
