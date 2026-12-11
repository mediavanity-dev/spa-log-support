"""Build the two hot tub checklists (pages + PDF sources). Every figure is from the CDC pages listed in SOURCES."""
import pathlib
ROOT = pathlib.Path(__file__).parent
BASE = "https://mediavanity-dev.github.io/spa-log-support/"
CHECKED = "10 December 2026"
S = {
 "home": ("CDC: Home Pool and Hot Tub Water Treatment and Testing", "https://www.cdc.gov/healthy-swimming/about/home-pool-and-hot-tub-water-treatment-and-testing.html"),
 "users": ("CDC: What You Can Do to Stay Healthy in Hot Tubs", "https://www.cdc.gov/healthy-swimming/safety/what-you-can-do-to-stay-healthy-in-hot-tubs.html"),
 "leg": ("CDC: About Protecting Yourself from Legionella in Hot Tubs", "https://www.cdc.gov/healthy-swimming/prevention/preventing-legionella-from-hot-tubs.html"),
 "home2": ("CDC: Guidelines for Keeping Your Pool Safe and Healthy (pool chemicals at home)", "https://www.cdc.gov/healthy-swimming/safety/what-you-can-do-to-stay-healthy-in-swimming-pools.html"),
 "use": ("CDC poster: Use Pool Chemicals Safely (PDF)", "https://www.cdc.gov/healthy-swimming/media/pdfs/Pool-Chemical-Safety-USE-poster-p.pdf"),
}
LEVELS = ("Free chlorine at least 3 ppm, or bromine 4–8 ppm, and pH 7.0–7.8 (CDC's levels for hot tubs). "
          "Your hot tub's manual and your product labels come first.")
CHEM = [
 "Read the whole product label before using it, and follow it.",
 "Wear the safety equipment the label calls for, such as goggles and gloves.",
 "Open one container at a time and close it before opening another.",
 "Never mix chemicals: not chlorine products with acid, and not different chemicals with each other.",
 "Only pre-dissolve a chemical if the label says to; then add the chemical to water, never water to the chemical.",
 "Keep chemicals secure and away from children and pets.",
]
SHEETS = {
 "maintenance": dict(
  file="hot-tub-maintenance-checklist", title="Hot tub maintenance checklist (free printable PDF)",
  h1="Hot tub maintenance checklist",
  desc="A printable hot tub maintenance checklist: testing chlorine or bromine and pH, the levels CDC gives for hot tubs, filter and water changes, and safe chemical handling. Free PDF.",
  intro="What to check, and how often, to keep hot tub water in range. The figures come from the US Centers for Disease Control and Prevention (CDC); where your hot tub's manual or a product label says something different, follow them.",
  sections=[
   ("Every time before you get in", [
     "Test the water with fresh test strips or a kit (check the strips' expiry date).",
     LEVELS,
     "Water temperature no higher than 104°F (40°C).",
     "Shower first. No children under 5, and no alcohol before or during use. If you are pregnant, talk to a healthcare provider first.",
     "Out of range? Don't use the tub until it is back in range.",
   ]),
   ("Testing", [
     "Test chlorine or bromine and pH at least twice a day, and more often when several people use the tub.",
     "If a chlorine test reads above 10 ppm, the test can bleach out and read falsely low.",
     "Write down each result and anything you add.",
   ]),
   ("Chemicals", CHEM + ["CDC recommends not using cyanuric acid, or chlorine products that contain it (often sold as dichlor or trichlor), in hot tubs."]),
   ("Filter and water", [
     "Rinse, clean and replace the filter as your manual says.",
     "Replace the water as often as your manual recommends.",
   ]),
  ],
  srcs=["home", "users", "leg", "home2", "use"]),
 "first-fill": dict(
  file="hot-tub-first-fill-checklist", title="Hot tub first fill checklist (free printable PDF)",
  h1="Hot tub first fill checklist",
  desc="A printable checklist for filling a new hot tub or refilling after a drain: manual and labels first, testing, CDC's chlorine or bromine and pH levels, one chemical at a time. Free PDF.",
  intro="For a new hot tub, or refilling after a drain. Your hot tub's manual has the steps for your model; this list makes sure nothing is missed. The water levels and safety points come from the US Centers for Disease Control and Prevention (CDC).",
  sections=[
   ("Before you fill", [
     "Read your hot tub's manual for filling and start-up.",
     "Read the full label of every chemical you will use.",
     "Have fresh test strips or a test kit (check the expiry date), and the safety equipment your labels call for.",
     "Fit a clean filter as the manual shows.",
   ]),
   ("Fill and start", [
     "Fill to the level the manual shows.",
     "Start the pump and heater as the manual describes.",
   ]),
   ("Balance the water", [
     "Test the water.",
     "Add one chemical at a time, exactly as its label says. Never mix chemicals.",
     "If a label says to pre-dissolve, add the chemical to water, never water to the chemical.",
     "Let the water circulate and retest before adding the next one, as your manual and labels say.",
     "Keep chemicals secure and away from children and pets.",
   ]),
   ("Before the first soak", [
     LEVELS,
     "Water temperature no higher than 104°F (40°C).",
     "Out of range? Don't use the tub yet.",
     "Write down the date of the fill, so you know when the water is due for a change.",
   ]),
  ],
  srcs=["home", "users", "leg", "home2", "use"]),
}
BADGE = '<p><a href="https://apps.apple.com/app/id6838828241"><img src="https://toolbox.marketingtools.apple.com/api/v2/badges/download-on-the-app-store/black/en-us" alt="Download on the App Store" height="46" style="height:46px;width:auto"></a></p>'
FOOT = ("General information from public CDC guidance, not professional advice. Your hot tub's manual and your chemical "
        "product labels take precedence. Not affiliated with any hot tub, spa or chemical brand, or with the CDC.")

def sheet(d):
    out = [f'<section class="sheet">\n<h2>{d["h1"]}</h2>']
    for h, items in d["sections"]:
        out.append(f"<h3>{h}</h3>\n<ul class=\"check\">\n" + "\n".join(f"<li>{i}</li>" for i in items) + "\n</ul>")
    out.append(f'<p class="small">From mediavanity-dev.github.io/spa-log-support · Levels from CDC public guidance, checked {CHECKED}. {FOOT}</p>\n</section>')
    return "\n".join(out)

for key, d in SHEETS.items():
    other = [x for x in SHEETS.values() if x is not d][0]
    srcs = "\n".join(f'<li><a href="{S[k][1]}">{S[k][0]}</a></li>' for k in d["srcs"])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="apple-itunes-app" content="app-id=6838828241">
<title>{d["title"]}</title>
<meta name="description" content="{d["desc"]}">
<link rel="canonical" href="{BASE}{d["file"]}.html">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
<div class="noprint">
<p class="eyebrow">Spa Log · hot tub maintenance</p>
<h1>{d["h1"]}</h1>
<p>{d["intro"]}</p>
<p><a class="btn" href="{d["file"]}.pdf">Download the PDF</a><button class="btn" onclick="window.print()">Print this page</button></p>
</div>
{sheet(d)}
<div class="noprint">
<h2>Where this comes from</h2>
<ul>
{srcs}
</ul>
<p class="date">Checked against these CDC pages on {CHECKED}.</p>
<p>Also: <a href="{other["file"]}.html">{other["h1"]}</a>.</p>
<div class="box">
<p><b>Hot Tub Maintenance: Spa Log</b> keeps this on your iPhone: every test and what you added, each reading against
reference ranges, a warning not to use the tub when sanitizer is out of range, and reminders for the filter and water
changes. No account; everything stays on your iPhone. It has no built-in doses and never recommends products.</p>
{BADGE}
</div>
<p class="foot">{FOOT}<br><a href="index.html">Support</a> · <a href="privacy.html">Privacy</a></p>
</div>
</main>
</body>
</html>
'''
    (ROOT / f'{d["file"]}.html').write_text(page, encoding="utf-8")
    (ROOT / f'_pdf-{d["file"]}.html').write_text(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{d["h1"]}</title><link rel="stylesheet" href="style.css"></head><body><main>{sheet(d)}</main></body></html>', encoding="utf-8")
print("ok")
