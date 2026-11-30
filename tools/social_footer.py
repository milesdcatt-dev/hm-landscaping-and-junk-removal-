"""Swap the plain-text social links in the footer for round icon buttons.

Patches every built page and tools/build_pages.py (so a rebuild keeps them),
and bumps the CSS version so browsers pick up the new styles. Idempotent.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"_deploy", "_backups", "_preview", "preview-redesign", "public", "_source_assets", "node_modules", ".netlify"}
OLD_CSS, NEW_CSS = "20261127-rv1", "20261130-soc"

OLD = ('<li><a href="https://www.facebook.com/profile.php?id=61579645078338" target="_blank" rel="noopener">Facebook</a> · '
       '<a href="https://www.instagram.com/hmjunkland/" target="_blank" rel="noopener">Instagram</a> · '
       '<a href="https://www.tiktok.com/@hm.junk.removal1" target="_blank" rel="noopener">TikTok</a> · '
       '<a href="https://nextdoor.com/pages/hm-junk-removal-and-landscaping-herndon-va/" target="_blank" rel="noopener">Nextdoor</a></li>')

ICONS = {
    "fb": '<path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.9v3h2.6V21h3z"/>',
    "ig": ('<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="2"/>'
           '<circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/>'
           '<circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/>'),
    "tt": '<path fill="currentColor" d="M16.6 3c.3 2.2 1.6 3.6 3.9 3.8v3c-1.4.1-2.6-.3-3.9-1.1v5.7c0 3.6-2.7 6.1-6 6.1-3.4 0-6-2.6-5.7-6.1.3-3.1 3-5.4 6.4-5v3.1c-1.6-.3-3.2.6-3.4 2.1-.2 1.6 1 2.9 2.6 2.9 1.5 0 2.6-1.1 2.6-2.9V3h3.5z"/>',
    "nd": '<path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M3.5 11 12 4.5l8.5 6.5v8.5a1 1 0 0 1-1 1h-4.8v-6H9.3v6H4.5a1 1 0 0 1-1-1z"/>',
}
LINKS = [
    ("fb", "Facebook", "https://www.facebook.com/profile.php?id=61579645078338"),
    ("ig", "Instagram", "https://www.instagram.com/hmjunkland/"),
    ("tt", "TikTok", "https://www.tiktok.com/@hm.junk.removal1"),
    ("nd", "Nextdoor", "https://nextdoor.com/pages/hm-junk-removal-and-landscaping-herndon-va/"),
]
NEW = ('<li class="footer-social-row"><span class="footer-social-label">Follow our jobs</span>'
       '<span class="footer-social">'
       + "".join(f'<a class="social-btn social-{k}" href="{u}" target="_blank" rel="noopener" aria-label="H&amp;M on {n}" title="{n}">'
                 f'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{ICONS[k]}</svg></a>'
                 for k, n, u in LINKS)
       + '</span></li>')


def main() -> None:
    files = [p for p in ROOT.rglob("index.html") if not (set(p.relative_to(ROOT).parts) & SKIP)]
    files += [ROOT / "404.html", ROOT / "tools" / "build_pages.py"]
    n = 0
    for p in files:
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8")
        t = s.replace(OLD, NEW).replace(OLD_CSS, NEW_CSS)
        if t != s:
            p.write_text(t, encoding="utf-8", newline="\n")
            n += 1
    print("patched", n, "files")


if __name__ == "__main__":
    main()
