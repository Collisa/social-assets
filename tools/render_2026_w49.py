"""Week 49 (2026): C2 MediFootz TextMeet, W5 API-koppeling, T2 contrast, A7 home repo, W4 overname.
Run next to render_example.py, profile_kit.py and stories_example.py (they are loaded via exec)."""
import asyncio
from pathlib import Path

ROOT = Path(__file__).parent
# CSS, page(), logo(), FOOT, OUT, kit_page(), icon()
exec((ROOT / "profile_kit.py").read_text().split("\nasync def main")[0])
# STORY_CSS, SLOT, story()
exec((ROOT / "stories_example.py").read_text().split("stories = {")[0])

from playwright.async_api import async_playwright

W49 = """
.flow { display:flex; align-items:center; gap:22px; margin-top:60px; }
.sys { flex:1; background:#fff; border:2px solid var(--line); border-radius:26px; padding:34px 26px; text-align:center; }
.sys small { display:block; font-family:Fira; font-weight:500; font-size:24px; color:var(--teal); margin-bottom:10px; }
.sys strong { font-size:38px; letter-spacing:-0.03em; font-weight:700; }
.link { flex:none; display:flex; flex-direction:column; align-items:center; gap:10px; }
.link b { width:96px; height:96px; border-radius:20px; background:var(--cyan); display:grid; place-items:center; font-size:46px; }
.link.manual b { background:#fff; border:3px dashed #b5b5b5; }
.link span { font-family:Fira; font-weight:500; font-size:24px; color:var(--teal); }
.steps { display:flex; flex-direction:column; gap:22px; margin-top:52px; }
.step { display:flex; align-items:center; gap:28px; background:#fff; border:2px solid var(--line); border-radius:24px; padding:26px 34px; }
.step.last { border-color:var(--cyan); border-width:3px; }
.step b { flex:none; width:58px; height:58px; border-radius:12px; background:var(--cyan); display:grid; place-items:center; font-size:30px; font-weight:700; }
.step span { font-size:36px; font-weight:600; letter-spacing:-0.02em; line-height:1.2; }
.step small { display:block; font-family:Fira; font-size:24px; color:var(--teal); font-weight:500; letter-spacing:0; margin-bottom:4px; }
.note { margin-top:40px; display:flex; gap:22px; align-items:flex-start; font-size:30px; line-height:1.35; color:var(--body); }
.note svg { flex:none; margin-top:2px; }
.prices { display:flex; gap:26px; margin-top:56px; }
.price { flex:1; background:#fff; border:2px solid var(--line); border-radius:26px; padding:34px 34px; }
.price small { display:block; font-family:Fira; font-weight:500; font-size:25px; color:var(--teal); margin-bottom:12px; }
.price strong { display:block; font-size:30px; color:var(--body); font-weight:500; }
.price em { display:block; font-style:normal; font-size:58px; font-weight:700; letter-spacing:-0.04em; margin-top:4px; }
.hub { margin-top:56px; display:flex; flex-direction:column; align-items:center; }
.hub .core { background:var(--cyan); border-radius:26px; padding:30px 44px; text-align:center; }
.hub .core small { display:block; font-family:Fira; font-weight:500; font-size:25px; margin-bottom:6px; }
.hub .core strong { font-size:38px; letter-spacing:-0.03em; }
.hub .lines { width:76%; height:70px; border:3px solid var(--ink); border-bottom:0; border-radius:20px 20px 0 0; margin-top:34px; position:relative; }
.hub .lines::before { content:''; position:absolute; left:50%; top:-37px; width:3px; height:104px; background:var(--ink); }
.hub .projects { display:flex; gap:22px; width:100%; }
.hub .projects div { flex:1; background:#fff; border:2px solid var(--line); border-radius:22px; padding:24px 10px; text-align:center;
  font-family:Fira; font-weight:500; font-size:26px; color:var(--teal); }
.rule { background:#fff; border:2px solid var(--line); border-radius:26px; padding:36px 40px; margin-top:28px; display:flex; gap:34px; align-items:center; }
.rule .r { flex:none; font-family:Fira; font-weight:500; font-size:56px; width:190px; }
.rule p { font-size:34px; line-height:1.3; font-weight:600; letter-spacing:-0.02em; }
.rule p small { display:block; font-size:28px; color:var(--body); font-weight:400; letter-spacing:0; margin-top:6px; }
"""


def p49(w, h, inner):
    return kit_page(w, h, inner).replace("</style>", W49 + "</style>")


def s49(inner):
    return story(inner).replace("</style>", W49 + "</style>")


S = 1200
IGW, IGH = 1080, 1350

# ---------- C2 MediFootz TextMeet ----------
def tm_steps(s2="Automatische herinnering per mail en sms"):
    return f"""<div class='steps'>
<div class='step'><b>1</b><span><small>planning</small>De afspraak staat in de kalender</span></div>
<div class='step'><b>2</b><span><small>automatisch</small>{s2}</span></div>
<div class='step last'><b>3</b><span><small>resultaat</small>De klant komt opdagen</span></div></div>"""

li_tm = p49(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; case: medifootz textmeet</div>
<h1 style='font-size:96px'>Eén herinnering.<br><mark>Geen lege plekken.</mark></h1>
{tm_steps()}</div>
{FOOT.format(left='Interne planningskalender<br>voor MediFootz', pill='collisa.be')}</div>""")

ig_tm = p49(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; case: medifootz textmeet</div>
<h1 style='font-size:92px'>Eén herinnering.<br><mark>Geen lege<br>plekken.</mark></h1>
{tm_steps('Automatische herinnering<br>per mail en sms')}</div>
{FOOT.format(left='Planningskalender<br>voor MediFootz', pill='collisa.be')}</div>""")

story_tm = s49(f"""{logo()}<div class='main'><div class='kicker'>&gt; case: medifootz textmeet</div>
<h1 style='font-size:104px'>Eén<br>herinnering.<br><mark>Geen lege<br>plekken.</mark></h1>
<p class='sub' style='margin-top:44px'>Een planningskalender die zelf herinneringen stuurt, per mail en sms.</p></div>""")

# ---------- W5 Wat is een API-koppeling? (carousel 3) ----------
CW, CH = 1080, 1350

def api_flow(manual=False):
    mid = (f"<div class='link manual'><b>{icon('keyboard', 46)}</b><span>overtypen</span></div>" if manual
           else "<div class='link'><b>⇄</b><span>koppeling</span></div>")
    return f"""<div class='flow'>
<div class='sys'><small>systeem 1</small><strong>Webshop</strong></div>{mid}
<div class='sys'><small>systeem 2</small><strong>Winkel&shy;software</strong></div></div>"""

api_slides = [
    p49(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; uitleg in gewone taal</div>
<h1 style='font-size:112px'>Wat is een<br><mark>API-koppeling?</mark></h1>
<p class='sub'>Twee systemen die automatisch met elkaar praten. Zonder dat iemand iets moet overtypen.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p49(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; zonder koppeling</div>
<h1 style='font-size:104px'>Jij bent<br><mark>de koppeling.</mark></h1>
{api_flow(manual=True)}
<p class='sub'>Gegevens kopiëren en overtypen, met de hand. Dubbel werk, en een tikfout is snel gemaakt.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p49(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; met koppeling</div>
<h1 style='font-size:104px'>De systemen<br><mark>praten zelf.</mark></h1>
{api_flow()}
<p class='sub'>Zoals BatSync: WooCommerce en CycleSoftware, gekoppeld voor fietswinkels.</p></div>
{FOOT.format(left='Als het technisch kan,<br>bouw ik het.', pill='collisa.be')}</div>"""),
]

story_api = s49(f"""{logo()}<div class='main'><div class='kicker'>&gt; tip: in gewone taal</div>
<h1 style='font-size:100px'>Wat is een<br><mark>API-koppeling?</mark></h1>
<p class='sub' style='margin-top:44px'>Twee systemen die automatisch met elkaar praten. Niemand moet nog iets overtypen.</p></div>""")

# ---------- T2 Contrast (carousel 3) ----------
contrast_slides = [
    p49(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; toegankelijkheid</div>
<h1 style='font-size:112px'>Contrast:<br>waarom <mark>4,5:1</mark><br>en <mark>3:1?</mark></h1>
<p class='sub'>Wat ik leerde bij het toetsen van kia-ora.be aan WCAG 2.1 AA.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p49(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; de twee drempels</div>
<h1 style='font-size:92px'>Hoe groter het<br>verschil, hoe<br><mark>beter leesbaar.</mark></h1>
<div class='rule'><div class='r'>4,5:1</div><p>Gewone tekst<small>De minimale verhouding tussen tekst en achtergrond.</small></p></div>
<div class='rule'><div class='r'>3:1</div><p>Grote tekst, knoppen en randen van velden<small>Alles wat je moet zien om de site te gebruiken.</small></p></div></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p49(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; voorbeeld: kia-ora.be</div>
<h1 style='font-size:104px'>Van 1,58:1<br>naar <mark>3,32:1.</mark></h1>
<div class='card' style='margin-top:52px'><div class='label'>Voor: te lichte rand</div>
<div class='swatch'><div class='field' style='border:3px solid #cdcdcd'>Voornaam</div><div class='ratio' style='color:#b42318'>1,58:1</div></div></div>
<div class='card fix' style='margin-top:28px'><div class='label'>Na: donkerdere rand</div>
<div class='swatch'><div class='field' style='border:3px solid #8d8d8d'>Voornaam</div><div class='ratio' style='color:#0b6e75'>3,32:1</div></div></div></div>
{FOOT.format(left='Meten in plaats van gokken.', pill='collisa.be')}</div>"""),
]

story_contrast = s49(f"""{logo()}<div class='main'><div class='kicker'>&gt; tip: toegankelijkheid</div>
<h1 style='font-size:100px'>Zie je de<br>rand van<br><mark>dat veld?</mark></h1>
<div class='swatch' style='margin-top:48px'><div class='field' style='border:3px solid #cdcdcd'>Voornaam</div><div class='ratio' style='color:#b42318'>1,58:1</div></div>
<div class='swatch'><div class='field' style='border:3px solid #8d8d8d'>Voornaam</div><div class='ratio' style='color:#0b6e75'>3,32:1</div></div></div>""")

# ---------- A7 Home repo ----------
def hub():
    return """<div class='hub'><div class='core'><small>home repo</small><strong>Mijn afspraken en instructies</strong></div>
<div class='lines'></div>
<div class='projects'><div>project</div><div>project</div><div>project</div></div></div>"""

li_home = p49(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; ai in mijn werk</div>
<h1 style='font-size:104px'>Eén set afspraken.<br><mark>Elk project.</mark></h1>
{hub()}</div>
{FOOT.format(left='AI bouwt mee,<br>de regels komen van mij', pill='collisa.be')}</div>""")

ig_home = p49(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; ai in mijn werk</div>
<h1 style='font-size:96px'>Eén set<br>afspraken.<br><mark>Elk project.</mark></h1>
{hub()}</div>
{FOOT.format(left='AI bouwt mee,<br>de regels komen van mij', pill='collisa.be')}</div>""")

story_home = s49(f"""{logo()}<div class='main'><div class='kicker'>&gt; ai in mijn werk</div>
<h1 style='font-size:104px'>Eén set<br>afspraken.<br><mark>Elk project.</mark></h1>
<p class='sub' style='margin-top:44px'>Zo volgt AI in al mijn projecten dezelfde regels.</p></div>""")

# ---------- W4 Overname van een bestaande site ----------
prices = """<div class='prices'>
<div class='price'><small>overnamecheck</small><strong>Website</strong><em>vanaf €250</em></div>
<div class='price'><small>overnamecheck</small><strong>Webapp of koppeling</strong><em>vanaf €500</em></div></div>"""
care_note = f"""<div class='note'>{icon('shield-check', 40, stroke='#0b6e75')}<span>Stap je binnen 30 dagen in Collisa Care, dan wordt de check verrekend.</span></div>"""

li_over = p49(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; overname van een bestaande site</div>
<h1 style='font-size:100px'>Je site overzetten?<br><mark>Eerst een check.</mark></h1>
{prices}{care_note}</div>
{FOOT.format(left='Antwoord binnen 1 werkdag', pill='collisa.be')}</div>""")

ig_over = p49(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; overname</div>
<h1 style='font-size:96px'>Je site<br>overzetten?<br><mark>Eerst een check.</mark></h1>
{prices}{care_note}</div>
{FOOT.format(left='Antwoord binnen<br>1 werkdag', pill='collisa.be')}</div>""")

story_over = s49(f"""{logo()}<div class='main'><div class='kicker'>&gt; overname</div>
<h1 style='font-size:104px'>Je site<br>overzetten?<br><mark>Eerst een<br>check.</mark></h1>
<p class='sub' style='margin-top:44px'>Vanaf €250 voor een website, vanaf €500 voor een webapp of koppeling.</p></div>""")

JOBS = [
    (li_tm, "linkedin-medifootz", S, S), (ig_tm, "ig-medifootz", IGW, IGH), (story_tm, "story-medifootz", 1080, 1920),
    *[(s, f"linkedin-api-koppeling-{i}", CW, CH) for i, s in enumerate(api_slides, 1)],
    *[(s, f"ig-api-koppeling-{i}", CW, CH) for i, s in enumerate(api_slides, 1)],
    (story_api, "story-api-koppeling", 1080, 1920),
    *[(s, f"linkedin-contrast-{i}", CW, CH) for i, s in enumerate(contrast_slides, 1)],
    *[(s, f"ig-contrast-{i}", CW, CH) for i, s in enumerate(contrast_slides, 1)],
    (story_contrast, "story-contrast", 1080, 1920),
    (li_home, "linkedin-home-repo", S, S), (ig_home, "ig-home-repo", IGW, IGH), (story_home, "story-home-repo", 1080, 1920),
    (li_over, "linkedin-overname", S, S), (ig_over, "ig-overname", IGW, IGH), (story_over, "story-overname", 1080, 1920),
]


async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for html, name, w, h in JOBS:
            f = OUT / f"{name}.html"
            f.write_text(html)
            pg = await browser.new_page(viewport={"width": w, "height": h})
            await pg.goto(f.as_uri())
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            if name.startswith("story"):
                # content must end above y=1260; slot at ~1330, sticker zone 1400-1540 stays empty
                bottom = await pg.evaluate("Math.max(...[...document.querySelectorAll('.main *')].map(e => e.getBoundingClientRect().bottom))")
                top = await pg.evaluate("Math.min(...[...document.querySelectorAll('.main *')].map(e => e.getBoundingClientRect().top))")
                slot = await pg.evaluate("(() => { const r = document.querySelector('.slot').getBoundingClientRect(); return [r.top, r.bottom]; })()")
                print(name, "content", round(top), "-", round(bottom), "slot", [round(x) for x in slot],
                      "OK" if top >= 250 and bottom <= 1260 and slot[1] < 1400 else "CHECK")
            # main content must not run into the footer
            clash = await pg.evaluate("""(() => { const m = document.querySelector('.main'); const f = document.querySelector('.foot');
              if (!f) return false; const kids = [...m.querySelectorAll('*')]; const b = Math.max(...kids.map(e => e.getBoundingClientRect().bottom));
              return b > f.getBoundingClientRect().top - 10; })()""")
            if clash:
                print(name, "content runs into footer")
            await pg.screenshot(path=str(OUT / f"{name}.png"))
            await pg.close()
        await browser.close()


asyncio.run(main())
