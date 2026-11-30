"""Adds a "compare your options" section (and one matching FAQ) to service pages.

Runs AFTER build_pages.py and BEFORE seo_patch.py (which rebuilds the FAQ schema
from the visible FAQ). Idempotent: everything it adds sits between markers and is
replaced on every run.

Why: AI search (Google AI Overviews, ChatGPT) quotes comparison and "which is
better" content. Kept honest: no competitor prices, no claims we can't back.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEC_START, SEC_END = "<!-- compare:start -->", "<!-- compare:end -->"
FAQ_START, FAQ_END = "<!-- compare-faq:start -->", "<!-- compare-faq:end -->"

CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
         'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')

PAGES = {
    "junk-removal": {
        "title": "Junk removal vs. a dumpster vs. doing it yourself",
        "lede": "Three ways to get rid of junk in Northern Virginia. Here is the honest difference.",
        "cards": [
            ("Hiring H&M",
             "We do the lifting, loading, hauling and disposal. One price from your photos, often same or next day, "
             "and nothing sits in your driveway. Best for one item up to a full garage."),
            ("Renting a dumpster",
             "You load it yourself and it sits in your driveway for days. Dumpsters have weight limits and items they "
             "won't take, and if it goes on the street, check with your HOA or county first. Best for long renovations "
             "where debris keeps coming for weeks."),
            ("Doing it yourself",
             "Cheapest if you have a truck, a free afternoon and a strong back. You lift it, load it and drive it to "
             "the dump yourself, so check their hours, rules and fees before you go. Best for a couple of small items."),
        ],
        "faq": ("Is junk removal cheaper than renting a dumpster?",
                "It depends on how much you have and how long the project runs. For a few items up to a garage full, "
                "junk removal is usually the simpler call because you are not paying for days of rental or doing the "
                "loading yourself. For a renovation where debris piles up for weeks, a dumpster can make more sense. "
                "Text us photos and compare our price with a dumpster quote."),
    },
    "cleanouts": {
        "title": "A cleanout crew vs. a dumpster weekend",
        "lede": "Most garage and basement cleanouts go one of two ways. Here is how they compare.",
        "cards": [
            ("Hiring H&M",
             "You point, we carry. We sort out anything you want to keep or donate, load the rest and haul it away, "
             "usually in one visit. Best when you want the space back without losing a weekend."),
            ("Dumpster plus a weekend",
             "You rent the dumpster, then you and whoever you can recruit carry everything out and load it. Watch the "
             "weight limit and the banned-item list. Best for big projects where you have the time and the help."),
            ("Donate or sell first",
             "Worth doing for furniture and tools in good shape. Tell us what you are keeping or donating and we work "
             "around it, then take what is left."),
        ],
        "faq": ("Should I rent a dumpster or hire a cleanout crew?",
                "If you have the time and the help to carry everything out, a dumpster can work. If you want it done "
                "in one visit with no lifting on your end, a crew is easier, and you only pay for what actually goes. "
                "Text us photos of the space for a price to compare."),
    },
}


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def section(p: dict) -> str:
    cards = "\n".join(f"""        <div class="pg-check-card" data-reveal>
          <span class="pg-check-ico">{CHECK}</span>
          <h3>{esc(t)}</h3>
          <p>{esc(d)}</p>
        </div>""" for t, d in p["cards"])
    return f"""{SEC_START}
  <section class="section pg-includes pg-compare">
    <div class="container">
      <header class="section-head" data-reveal>
        <div class="kicker"><span class="kicker-num">VS</span><span class="kicker-label">Compare your options</span></div>
        <h2>{esc(p['title'])}</h2>
        <p class="section-lede">{esc(p['lede'])}</p>
      </header>
      <div class="pg-check-grid">
{cards}
      </div>
    </div>
  </section>
{SEC_END}
"""


def faq_item(q: str, a: str) -> str:
    return (f"{FAQ_START}\n        <details class=\"pg-faq-item\">\n          <summary>{esc(q)}</summary>\n"
            f"          <p>{esc(a)}</p>\n        </details>\n{FAQ_END}\n")


def main() -> None:
    for slug, p in PAGES.items():
        path = ROOT / slug / "index.html"
        doc = path.read_text(encoding="utf-8")
        doc = re.sub(re.escape(SEC_START) + r".*?" + re.escape(SEC_END) + r"\n", "", doc, flags=re.S)
        doc = re.sub(re.escape(FAQ_START) + r".*?" + re.escape(FAQ_END) + r"\n", "", doc, flags=re.S)
        anchor = '  <section class="section pg-faq-section">'
        assert doc.count(anchor) == 1, slug
        doc = doc.replace(anchor, section(p) + anchor, 1)
        # Append the FAQ as the last item inside the visible FAQ list.
        m = re.search(r'(<div class="pg-faq" data-reveal>.*?)(\n      </div>\n    </div>\n  </section>)', doc, re.S)
        assert m, slug
        doc = doc[:m.end(1)] + "\n" + faq_item(*p["faq"]).rstrip("\n") + doc[m.end(1):]
        path.write_text(doc, encoding="utf-8", newline="\n")
        print("compare section:", slug)


if __name__ == "__main__":
    main()
