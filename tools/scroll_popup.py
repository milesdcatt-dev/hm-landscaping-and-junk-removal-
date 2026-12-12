"""Dec 12 2026: scroll-triggered "text a pic" popup + owner Instagram link.

- Appends popup CSS to styles.css and popup JS to script.js (idempotent, marker based).
- On every page: bumps CSS/JS versions, adds "Miles (owner)" Instagram link to the
  footer social row, and adds the founder (with his IG) to the LocalBusiness schema.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"_deploy", "_backups", "_preview", "preview-redesign", "public", "_source_assets", "node_modules", ".netlify"}
CSS_V, JS_V = "20261212-pop", "20261212-pop"
OWNER_IG = "https://www.instagram.com/milesdickey38/"
MARK = "/* == value popup (Dec 12) == */"

CSS = MARK + """
.vpop{position:fixed;right:20px;bottom:20px;z-index:90;width:min(360px,calc(100vw - 24px));
  background:linear-gradient(160deg,#1F4D33 0%,#0d2818 100%);color:#fff;border-radius:22px;
  padding:20px 20px 18px;box-shadow:0 18px 50px rgba(13,40,24,.45),0 0 0 1px rgba(255,255,255,.08),0 0 40px rgba(244,122,32,.25);
  transform:translateY(24px) scale(.96);opacity:0;pointer-events:none;
  transition:transform .45s cubic-bezier(.2,.9,.25,1.15),opacity .35s ease}
.vpop.is-open{transform:none;opacity:1;pointer-events:auto}
.vpop-x{position:absolute;top:10px;right:10px;width:32px;height:32px;border-radius:50%;border:0;
  background:rgba(255,255,255,.1);color:#fff;font-size:18px;line-height:32px;cursor:pointer}
.vpop-x:hover{background:rgba(255,255,255,.2)}
.vpop-stars{color:#FFC24B;font-size:13px;letter-spacing:1px;margin-bottom:6px}
.vpop-stars span{color:#cfe1d3;letter-spacing:0;margin-left:6px}
.vpop h3{margin:0 34px 6px 0;font-size:20px;line-height:1.2;color:#fff}
.vpop p{margin:0 0 14px;font-size:14.5px;line-height:1.45;color:#cfe1d3}
.vpop-btns{display:flex;gap:10px}
.vpop-btns a{flex:1;display:flex;align-items:center;justify-content:center;gap:7px;padding:13px 10px;
  border-radius:999px;font-weight:700;font-size:15px;text-decoration:none;transition:transform .2s,box-shadow .2s}
.vpop-text{background:var(--orange,#F47A20);color:#fff;box-shadow:0 6px 22px rgba(244,122,32,.55)}
.vpop-call{background:rgba(255,255,255,.12);color:#fff;border:1px solid rgba(255,255,255,.2)}
.vpop-btns a:hover{transform:translateY(-2px)}
.vpop-text:hover{box-shadow:0 8px 30px rgba(244,122,32,.75)}
@media (max-width:860px){.vpop{left:12px;right:12px;bottom:84px;width:auto}}
@media (prefers-reduced-motion:reduce){.vpop{transition:opacity .2s}}
.footer-owner-ig{display:inline-block;margin-left:10px;font-size:13px;opacity:.85;color:inherit}
.footer-owner-ig:hover{color:var(--orange,#F47A20);opacity:1}
"""

JS = "\n" + MARK + """
(function () {
  var p = location.pathname;
  if (/^\\/(quote|thanks|privacy|terms)\\/?/.test(p)) return;
  try { if (Date.now() - (+localStorage.getItem('hm_vpop') || 0) < 3 * 864e5) return; } catch (e) {}
  var shown = false, start = Date.now();
  var el = document.createElement('div');
  el.className = 'vpop'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Get a free quote');
  el.innerHTML =
    '<button class="vpop-x" aria-label="Close">&times;</button>' +
    '<div class="vpop-stars">\\u2605\\u2605\\u2605\\u2605\\u2605<span>5.0 on Google</span></div>' +
    '<h3>Want a price on yours?</h3>' +
    '<p>Text us a pic of the junk or the yard. Miles texts back a real price, usually same day.</p>' +
    '<div class="vpop-btns">' +
    '<a class="vpop-text" href="sms:+12029997885?&body=Hi%20H%26M%2C%20I%27d%20like%20a%20free%20quote.%20Here%27s%20a%20pic%3A">Text a pic</a>' +
    '<a class="vpop-call" href="tel:2029997885">Call</a></div>';
  function close() {
    el.classList.remove('is-open');
    try { localStorage.setItem('hm_vpop', Date.now()); } catch (e) {}
  }
  function open() {
    if (shown) return; shown = true;
    document.body.appendChild(el);
    requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.add('is-open'); }); });
    if (typeof window.gtag === 'function') window.gtag('event', 'value_popup_shown');
  }
  el.querySelector('.vpop-x').addEventListener('click', close);
  el.addEventListener('click', function (e) { if (e.target.closest('.vpop-btns a')) close(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && shown) close(); });
  // Already reached out? Never nag.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"],a[href^="sms:"]');
    if (a && !el.contains(a)) { shown = true; try { localStorage.setItem('hm_vpop', Date.now()); } catch (x) {} }
  });
  function check() {
    if (shown) return;
    var h = document.documentElement.scrollHeight - innerHeight;
    var pct = h > 0 ? scrollY / h : 0;
    var rv = document.querySelector('.rv-grid');
    var pastReviews = rv && rv.getBoundingClientRect().top < innerHeight * 0.35;
    var secs = (Date.now() - start) / 1000;
    // Only after they got some value: read the reviews, or 55% down, or 45s + 30% down.
    if (secs > 8 && (pastReviews || pct > 0.55 || (secs > 45 && pct > 0.3))) open();
  }
  addEventListener('scroll', check, { passive: true });
  setInterval(check, 5000);
})();
"""

SCHEMA_OLD = '"sameAs": ['
SCHEMA_NEW = ('"founder": {"@type": "Person", "name": "Miles Dickey", "sameAs": ["' + OWNER_IG + '"]},\n    "sameAs": [')
FOOT_OLD = '</svg></a></span></li>'
FOOT_NEW = ('</svg></a></span><a class="footer-owner-ig" href="' + OWNER_IG +
            '" target="_blank" rel="noopener">Miles (owner) on Instagram</a></li>')


def main() -> None:
    css = ROOT / "styles.css"; s = css.read_text(encoding="utf-8")
    if MARK not in s:
        css.write_text(s.rstrip() + "\n\n" + CSS, encoding="utf-8", newline="\n")
    js = ROOT / "script.js"; s = js.read_text(encoding="utf-8")
    if MARK not in s:
        js.write_text(s.rstrip() + "\n" + JS, encoding="utf-8", newline="\n")
    n = 0
    for p in ROOT.rglob("*.html"):
        if set(p.relative_to(ROOT).parts) & SKIP:
            continue
        s = p.read_text(encoding="utf-8"); t = s
        import re
        t = re.sub(r"styles\.css\?v=[\w-]+", "styles.css?v=" + CSS_V, t)
        t = re.sub(r"script\.js\?v=[\w-]+", "script.js?v=" + JS_V, t)
        if "footer-owner-ig" not in t and 'aria-label="H&amp;M on Nextdoor"' in t:
            i = t.find('aria-label="H&amp;M on Nextdoor"'); j = t.find(FOOT_OLD, i)
            if j > 0:
                t = t[:j] + FOOT_NEW + t[j + len(FOOT_OLD):]
        if '"founder"' not in t and '"@type": "LocalBusiness"' in t or ('"founder"' not in t and '"HomeAndConstructionBusiness"' in t):
            t = t.replace(SCHEMA_OLD, SCHEMA_NEW, 1)
        if t != s:
            p.write_text(t, encoding="utf-8", newline="\n"); n += 1
    print("patched", n, "pages")


if __name__ == "__main__":
    main()
