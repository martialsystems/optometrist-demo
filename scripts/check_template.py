#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
"""Design checks for the Hollis Creek Eye Care demo.

A quick first pass only. The real checks are the site-template tools
(layout_check, link_check, empty_band_check) and full-size screenshots.
These cover:
one content container, split headers top-aligned, hero text at AA,
same-page clicks that do not reload, and links that land on a heading
whose text matches the link.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


def lin(c: int) -> float:
    x = c / 255
    return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4


def contrast(a: str, b: str) -> float:
    def lum(h: str) -> float:
        h = h.lstrip("#")
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
        return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)

    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str]] = []
        self.headings: dict[str, str] = {}
        self.wrap_depth = 0
        self.nested_wrap = False
        self.forms = 0
        self._stack: list[tuple[str, bool, bool]] = []
        self._buf: list[str] = []
        self._link: list[str] | None = None
        self._href = ""
        self._skip_link = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        ad = {k: (v or "") for k, v in attrs}
        classes = set(ad.get("class", "").split())
        if tag == "form":
            self.forms += 1
        if "container" in classes:
            if self.wrap_depth:
                self.nested_wrap = True
            self.wrap_depth += 1
        heading = tag in {"h1", "h2", "h3", "h4", "h5", "h6"}
        capture = heading or self._link is not None
        if tag not in VOID:
            self._stack.append((tag, "container" in classes, capture))
        if heading:
            self._buf = []
            if ad.get("id"):
                self.headings[ad["id"]] = ""
                self._pending_id = ad["id"]
            else:
                self._pending_id = ""
        # Brand/home logo links are exempt, matching the shared link_check.mjs rule.
        if tag == "a" and "href" in ad and "skip" not in classes and "brand" not in classes and "brand-link" not in classes:
            self._link = []
            self._aria = ad.get("aria-label", "")
            self._href = ad["href"]
            self._skip_link = False
        if tag == "a" and "skip" in classes:
            self._skip_link = True

    def handle_endtag(self, tag: str) -> None:
        if not self._stack:
            return
        start, is_wrap, _capture = self._stack.pop()
        if is_wrap:
            self.wrap_depth = max(0, self.wrap_depth - 1)
        if start in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            text = " ".join("".join(self._buf).split())
            if getattr(self, "_pending_id", ""):
                self.headings[self._pending_id] = text
            self._buf = []
        if start == "a" and self._link is not None:
            text = getattr(self, "_aria", "") or " ".join("".join(self._link).split())
            if text and not self._skip_link:
                self.links.append((self._href, text))
            self._link = None
            self._href = ""

    def handle_data(self, data: str) -> None:
        if self._stack and self._stack[-1][0] in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._buf.append(data)
        if self._link is not None:
            self._link.append(data)


def load(path: Path) -> Page:
    page = Page()
    page.feed(path.read_text(encoding="utf-8"))
    return page


def main() -> int:
    errors: list[str] = []
    css = (ROOT / "style.css").read_text(encoding="utf-8")
    if "align-items:first baseline" not in css:
        errors.append("split headers are not baseline-aligned (align-items:first baseline missing)")
    if ".hero h1{color:#fff" in css:
        # Photo hero: white type over the --scrim-strong #081626. layout_check samples real pixels.
        ratio = contrast("#ffffff", "#081626")
    elif ".hero h1{color:#14261c;background:#fff}" in css:
        ratio = contrast("#14261c", "#ffffff")
    else:
        errors.append("hero h1 is not locked to a checked color")
        ratio = 0.0
    if ratio < 4.5:
        errors.append(f"hero text contrast {ratio:.2f} is below AA 4.5")
    import re
    for m in re.finditer(r"(?<!\()max-width:([^;}]+)", css):
        value = m.group(1).strip()
        if value not in {"var(--max)", "var(--measure)", "var(--space-8)", "40rem", "42rem", "100%", "none"}:
            errors.append(f"unexpected max-width: {value}")

    pages = {p.name: load(p) for p in sorted(ROOT.glob("*.html"))}
    for name, page in pages.items():
        if page.nested_wrap:
            errors.append(f"{name}: nested .container")
        raw = (ROOT / name).read_text(encoding="utf-8")
        if page.forms and name != "health-history.html":
            errors.append(f"{name}: has a form element")
        if name == "health-history.html":
            # the one demo form: it must not be able to submit anywhere
            tags = re.findall(r"<form\b[^>]*>", raw)
            if len(tags) != 1 or 'action="javascript:void(0)"' not in tags[0] or "method=" in tags[0]:
                errors.append(f"{name}: the demo form must use action=javascript:void(0) and no method")
            if re.search(r"fetch\(|XMLHttpRequest|sendBeacon", (ROOT / "site.js").read_text(encoding="utf-8")):
                errors.append("site.js: network call in the demo form script")
        html = (ROOT / name).read_text(encoding="utf-8").lower()
        for banned in ("wagner", "samuel", "mansueto", "dyer", "richard road", "864-1430", "logo-practice", "staff-", "img/brands/"):
            if banned in html:
                errors.append(f"{name}: contains {banned}")
        if "demo-bar" not in html or "fictional" not in html:
            errors.append(f"{name}: missing demo label")
        for href, text in page.links:
            if href.startswith(("tel:", "mailto:", "https://", "http://")):
                continue
            path, _, anchor = href.partition("#")
            target_name = name if path in ("",) else path
            if target_name in ("./", "./index.html") or (name == "index.html" and path in ("index.html",)):
                target_name = "index.html" if path.endswith("index.html") or path in ("", "./") else path
            if path in ("", "./") or (name == "index.html" and path in ("index.html", "./index.html")):
                target_name = name if path in ("", "./") else "index.html"
            if not path or path in ("./",):
                target_name = name
            elif path in ("index.html", "./index.html") or path.endswith("/index.html"):
                target_name = "index.html"
            else:
                target_name = path.split("/")[-1]
            if path.startswith("forms/") and path.endswith(".pdf") and (ROOT / path).is_file():
                continue
            if target_name not in pages and not target_name.endswith(".html"):
                errors.append(f"{name}: odd href {href}")
                continue
            if not anchor:
                errors.append(f"{name}: {href!r} ({text}) reloads or has no heading")
                continue
            target = pages.get(target_name)
            if target is None:
                errors.append(f"{name}: missing target file for {href}")
                continue
            heading = target.headings.get(anchor)
            if heading is None:
                errors.append(f"{name}: {href} ({text}) does not land on a heading")
            elif heading != text:
                errors.append(f"{name}: {href} label {text!r} != heading {heading!r}")
    if errors:
        print("\n".join(errors))
        return 1
    print(f"ok {len(pages)} pages, hero contrast {ratio:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
