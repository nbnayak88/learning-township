"""Publish a shared BootCamp seat comparison on the 84 module entry pages."""

import argparse
import re
from html import escape
from pathlib import Path


STREAMS = ("hr", "fi", "crm", "proc", "scm", "btm", "lit")
TIERS = (("Silver", 2), ("Gold", 5), ("Diamond", 20))
MARKER = "<!-- bootcamp-seats:begin -->"


def section(page, section_id):
    match = re.search(r'<section [^>]*id="' + section_id + r'"[^>]*>.*?</section>', page, re.S)
    if not match:
        raise ValueError(f"Missing shared section: {section_id}")
    return match.group()


def tier_links(hr_page, module):
    links = []
    for tier, total in TIERS:
        key = tier.lower()
        if module.startswith("hr"):
            pattern = rf'data-seat="{key}-{module.upper()}-1A" href="([^"]+)"'
            label = f"Review {tier} Checkout"
        else:
            pattern = rf'<a class="{key}" href="([^"]+)"'
            label = f"View {tier} Membership"
        match = re.search(pattern, hr_page)
        if not match:
            raise ValueError(f"No verified {tier} link for {module}")
        link = escape(match[1], quote=True)
        links.append(
            f'<a class="tier-{key}" href="{link}">'
            f'<strong>{label}</strong><span>{total} labs</span></a>'
        )
    return "\n".join(links)


def render_module(page, module, hr_page, comparison, faq):
    page = re.sub(re.escape(MARKER) + r".*?<!-- bootcamp-seats:end -->\n?", "", page, flags=re.S)
    entry = re.search(r'<main\b[^>]*>(?:\s*<div class="wrap">)?', page, re.I)
    if not entry:
        raise ValueError(f"Missing main content on {module}")
    guidance = (
        "Choose a seat category to review checkout."
        if module.startswith("hr")
        else "Compare the seat tiers and review the corresponding academy membership."
    )
    if module.startswith("hr"):
        guidance += (
            f' <a href="../hr12-bootcamps/?module={module.upper()}#seat-map">'
            "Open the Numbered Seat Map</a>."
        )
    block = f"""
{MARKER}
<link rel="stylesheet" href="../assets/bootcamp-seats.css">
<section id="seat-map" class="module-bootcamp" aria-labelledby="module-bootcamp-title">
  <h2 id="module-bootcamp-title">{module.upper()} BootCamp Seats</h2>
  <p>{guidance}</p>
  <nav class="bootcamp-tier-links" aria-label="BootCamp seat tiers">
{tier_links(hr_page, module)}
  </nav>
{comparison}
{faq}
</section>
<!-- bootcamp-seats:end -->
"""
    return page[:entry.end()] + block + page[entry.end():].lstrip("\n")


def apply(site):
    hr_page = (site / "hr12-bootcamps/index.html").read_text(encoding="utf-8")
    comparison = section(hr_page, "seat-comparison")
    faq = section(hr_page, "seat-faq")
    module_faq = re.sub(
        r"<details><summary>How do I book, and what do the seat numbers mean\?</summary>.*?</details>",
        "",
        faq,
        flags=re.S,
    )
    if module_faq == faq:
        raise ValueError("The shared FAQ is missing the HR seat-number question")
    updates = {}
    for stream in STREAMS:
        for number in range(1, 13):
            module = f"{stream}{number:02d}"
            path = site / module / "index.html"
            page = path.read_text(encoding="utf-8")
            updates[path] = render_module(page, module, hr_page, comparison, module_faq)
    for path, updated in updates.items():
        path.write_text(updated, encoding="utf-8")
    print(f"Applied BootCamp seats, comparison, and FAQ to {len(updates)} module pages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    apply(parser.parse_args().site)
