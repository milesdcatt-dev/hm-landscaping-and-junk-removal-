"""Swap the real Google review cards + count into every page (Nov 27, 2026; refreshed Dec 12 to 25 reviews).
Text is copied word for word from the H&M Google Business Profile."""
import html, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
COUNT = 25
REVIEW_LINK = "https://g.page/r/CSIRGG7fG2JkEBE/review"
R = {
 "laura": ("Laura Thompson", "I hired H & M for leaf cleanup, weeding and mulching, and power washing my stone patio. They did a great job. I have a lot of native plants which look like weeds to most landscapers. Miles walked through my yard to ensure they removed the right plants. I plan to use these hard-working college students in the future and you should too!"),
 "veljko": ("Veljko Gojkovic", "We had new furniture arriving the next day, so we needed to get our old couches removed. I had never hired a junk removal company before, so I contacted a few places and ended up speaking with Miles at H&M Junk Removal.\n\nI explained what we needed, including that we are on the third floor with no elevator. We quickly agreed on a price and scheduled the removal for the next morning.\n\nMiles and his team showed up on time, carried the couches downstairs, and hauled them away. I paid exactly what we agreed on."),
 "susan": ("susan rojas", "I had a great experience with H&M Junkland service! They arrived right on time, were incredibly fast and efficient, and had no problem carrying my sofa down from the second floor to their truck. They were both very nice, polite, and professional throughout the entire process. Everything went smoothly, and I truly appreciate their hard work. I highly recommend their service!"),
 "carlos": ("Carlos Mendez", "I highly recommend Miles for completing hauling and moving tasks. Miles and team were very courteous, efficient and safe while removing and hauling items from my home. Miles is reasonably priced and definitely worth it.\nAs such, I highly recommend Miles for anyone needing help with their hauling needs."),
 "jenny": ("Jenny Marsh", "Great work power washing my house! Professional and super efficient- highly recommend H&M"),
 "liza": ("Liza Paqueo", "These gentlemen are polite, hardworking and excellent. My backyard patio was transformed. It had looked like a junkyard, but now it is immaculate."),
 "patricia": ("Patricia Kirkendall", "I enjoyed having the young men do a job for us. They arrived on time and promptly moved a recliner to the upstairs bedroom.\nPrice was reasonable too!"),
 "michael": ("Michael R", "I couldn't be happier the work. Miles and his team are very professional, meticulous, and hardworking. I will definitely use them again."),
 "skerdi": ("Skerdi Kostreci", "Hard working and very polite young boys. Very impressed! Will definitely hire them again."),
 "donna": ("Donna McKenna", "Great, responsible, and responsive. Reasonable pricing and very professional"),
 "donald": ("Donald Payne", "Great service, nobody better."),
 "goopert": ("Goopert", "Very professional and efficient!"),
 "evan": ("Evan K", "Solid work!"),
 "aleksandar": ("Aleksandar", "I can’t say enough good things about Miles and his crew. I had 38 bags of leaves that I needed cleared from my lawn before the heavy wind and rain expected on Thanksgiving. My regular waste company has a 10-bag limit and wanted to charge me an additional $17 for every extra bag. Needless to say, I wasn’t impressed.\n\nAfter texting back and forth with Miles for a couple of days, I realized on Wednesday that I really needed to get those leaves out of there before the storm. Miles and his crew had just finished a holiday lights installation, but they still made time to come to my house at 8:30 p.m. on the night before Thanksgiving. They loaded the bags, hauled everything away, and charged me a very reasonable price.\n\nAnyone who lives in Northern Virginia knows how expensive just about everything has become, so I was genuinely surprised by how fair their price was.\n\nThese guys understand what good customer service is all about out. They’re responsive, accommodating, hardworking, and clearly understand that people need reliable services without being taken advantage of.\n\nThese guys get it! They understand what good service means, and that’s hard to find these days. I highly recommend this company."),
 "deborah": ("Deborah Croft", "H&M Junk Removal Landscaping was prompt, receptive, affordable and courteous. I will definitely hire them again!"),
 "jan": ("Jan Burket", "I asked H&M to clear the back yard of my townhouse from weeds and leaves, and perhaps powerwash the patio. I took a pic, they gave me an estimate, and were here within the week. Everything is beautiful. Here’s the before and after. Thanks, great job, H&M"),
 "poonam": ("Poonam Ramakrishna", "Miles and his team members did a great job in clearing our backyard flower and vegetable beds. They were very thorough and pulled out all the weeds from the roots, tilled the soil and put in the weed blocker sheets.\nWould certainly recommend them for any yard work."),
 "brandon": ("Brandon G", "I only had two things I needed taken away, and they were able to take care of it after a long day of work (at 11:00pm!). I really appreciated the communication and quick work to help me out. Would highly recommend."),
}
PAGES = {
 "index.html": ["aleksandar","laura","veljko","susan","carlos","jenny","liza","patricia","michael","skerdi","donna","jan","poonam","brandon","deborah","donald","goopert","evan"],
 "junk-removal/index.html": ["veljko","brandon","susan","carlos"],
 "furniture-removal/index.html": ["veljko","susan","brandon","patricia"],
 "cleanouts/index.html": ["carlos","veljko","deborah"],
 "yard-cleanup/index.html": ["aleksandar","laura","jan","poonam"],
 "mulching/index.html": ["laura","poonam","liza"],
 "power-washing/index.html": ["jenny","jan","laura"],
 "student-run-junk-removal/index.html": ["laura","skerdi","patricia"],
 "hot-tub-removal/index.html": ["carlos","veljko","donna"],
 "shed-removal/index.html": ["carlos","veljko","donna"],
 "deck-removal/index.html": ["carlos","veljko","donna"],
 "construction-debris-removal/index.html": ["carlos","veljko","donna"],
 "snow-removal/index.html": ["michael","skerdi","donna"],
 "junk-removal-herndon-va/index.html": ["veljko","laura","carlos"],
 "junk-removal-reston-va/index.html": ["veljko","laura","carlos"],
 "junk-removal-fairfax-va/index.html": ["veljko","laura","carlos"],
 "junk-removal-chantilly-va/index.html": ["veljko","laura","carlos"],
 "junk-removal-centreville-va/index.html": ["veljko","laura","carlos"],
 "junk-removal-sterling-va/index.html": ["veljko","laura","carlos"],
 "junk-removal-ashburn-va/index.html": ["veljko","laura","carlos"],
}
G_ICON = None
def card(name, text):
    body = "<br>".join(html.escape(l, quote=False) for l in text.split("\n"))
    return f"""        <figure class="rv-card" data-reveal>
          <div class="rv-stars" aria-label="5 out of 5 stars">★★★★★</div>
          <blockquote class="rv-quote">{body}</blockquote>
          <figcaption class="rv-who"><span class="rv-av" aria-hidden="true">{html.escape(name[0].upper())}</span><strong>{html.escape(name)}</strong><span>{G_ICON} Google review</span></figcaption>
        </figure>"""
for rel, keys in PAGES.items():
    p = ROOT / rel; s = p.read_text(encoding="utf-8")
    if G_ICON is None:
        G_ICON = re.search(r'<svg viewBox="0 0 24 24" width="14".*?</svg>', s[s.find('rv-card'):], re.S).group(0)
    a = s.find('<div class="rv-grid'); b = s.find('<div class="rv-actions"', a)
    grid_open = '<div class="rv-grid rv-grid--wall">' if rel == "index.html" else '<div class="rv-grid">'
    new_grid = grid_open + "\n" + "\n".join(card(*R[k]) for k in keys) + "\n      </div>\n      "
    s = s[:a] + new_grid + s[b:]
    s, n1 = re.subn(r"5\.0 on Google from \d+ reviews", f"5.0 on Google from {COUNT} reviews", s)
    s, n2 = re.subn(r'(<a class="btn btn-outline" href=")[^"]*(" target="_blank" rel="noopener">Leave us a review</a>)', rf"\g<1>{REVIEW_LINK}\2", s)
    p.write_text(s, encoding="utf-8", newline="\n")
    print(rel, len(keys), n1, n2)
