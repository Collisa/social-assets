"""Week 50 (2026): C3 Collibri Transport, W1 gewone taal, T1 focus zichtbaar, W2 als het kan bouw ik het, A6 herinneringen.
Run next to render_example.py, profile_kit.py and stories_example.py (they are loaded via exec)."""
import asyncio
from pathlib import Path

ROOT = Path(__file__).parent
# CSS, page(), logo(), FOOT, OUT, kit_page(), icon()
exec((ROOT / "profile_kit.py").read_text().split("\nasync def main")[0])
# STORY_CSS, SLOT, story()
exec((ROOT / "stories_example.py").read_text().split("stories = {")[0])

from playwright.async_api import async_playwright

W50 = """
.vs { display:flex; gap:26px; margin-top:56px; }
.vs .col { flex:1; background:#fff; border:2px solid var(--line); border-radius:26px; padding:34px 34px; }
.vs .col.now { border-color:var(--cyan); border-width:3px; }
.vs .col small { display:block; font-family:Fira; font-weight:500; font-size:25px; color:var(--teal); margin-bottom:18px; }
.vs .col ul { list-style:none; display:flex; flex-direction:column; gap:16px; }
.vs .col li { font-size:29px; line-height:1.3; color:var(--body); font-weight:500; display:flex; gap:14px; }
.vs .col li b { flex:none; font-weight:700; color:var(--ink); }
.tr { display:flex; flex-direction:column; gap:22px; margin-top:52px; }
.tr .pair { background:#fff; border:2px solid var(--line); border-radius:24px; padding:26px 34px; }
.tr .pair .j { font-family:Fira; font-size:26px; color:#6b6b6b; text-decoration:line-through; text-decoration-color:#b5b5b5; }
.tr .pair .g { font-size:34px; font-weight:600; letter-spacing:-0.02em; line-height:1.25; margin-top:8px; }
.svc { display:flex; flex-direction:column; gap:20px; margin-top:54px; }
.svc div { display:flex; align-items:center; gap:28px; background:#fff; border:2px solid var(--line); border-radius:24px; padding:22px 30px; }
.svc div i { flex:none; width:72px; height:72px; border-radius:16px; background:var(--cyan); display:grid; place-items:center; }
.svc div span { font-size:38px; font-weight:600; letter-spacing:-0.02em; }
.svc div span small { display:block; font-size:26px; font-weight:400; color:var(--body); letter-spacing:0; }
.keys { display:flex; gap:18px; margin-top:44px; }
.keys kbd { font-family:Fira; font-weight:500; font-size:34px; background:#fff; border:3px solid var(--ink); border-bottom-width:8px; border-radius:16px; padding:14px 26px; }
.btns { display:flex; flex-direction:column; gap:40px; margin-top:56px; }
.btnrow { display:flex; align-items:center; gap:36px; }
.btn { flex:none; background:var(--ink); color:#fff; font-weight:600; font-size:32px; padding:24px 40px; border-radius:16px; }
.btn.ring { outline:6px solid var(--teal); outline-offset:8px; }
.btnrow p { font-size:30px; line-height:1.3; color:var(--body); }
.btnrow p b { display:block; font-family:Fira; font-weight:500; font-size:25px; color:var(--teal); margin-bottom:4px; }
.btnrow p b.bad { color:#b42318; }
"""


def p50(w, h, inner):
    return kit_page(w, h, inner).replace("</style>", W50 + "</style>")


def s50(inner):
    return story(inner).replace("</style>", W50 + "</style>")


S = 1200
IGW, IGH = 1080, 1350
CW, CH = 1080, 1350

# ---------- C3 Collibri Transport ----------
def collibri_vs():
    return """<div class='vs'>
<div class='col'><small>voorheen</small><ul>
<li><b>×</b>Bureau moeilijk bereikbaar</li>
<li><b>×</b>Kleine aanpassingen duur</li>
<li><b>×</b>Onvolledige offerte&shy;aanvragen</li></ul></div>
<div class='col now'><small>nu</small><ul>
<li><b>✓</b>Eén aanspreekpunt</li>
<li><b>✓</b>Formulier vraagt alles in één keer</li>
<li><b>✓</b>Teksten, voertuigen en vacatures zelf aanpassen</li></ul></div></div>"""

li_collibri = p50(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; case: collibri transport</div>
<h1 style='font-size:104px'>Zelfde ontwerp.<br><mark>Nieuwe basis.</mark></h1>
{collibri_vs()}</div>
{FOOT.format(left='Opnieuw opgebouwd vanaf nul.<br>Gehost en onderhouden door Collisa.', pill='collisa.be')}</div>""")

ig_collibri = p50(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; case: collibri transport</div>
<h1 style='font-size:96px'>Zelfde<br>ontwerp.<br><mark>Nieuwe basis.</mark></h1>
{collibri_vs()}</div>
{FOOT.format(left='Opnieuw opgebouwd<br>vanaf nul', pill='collisa.be')}</div>""")

story_collibri = s50(f"""{logo()}<div class='main'><div class='kicker'>&gt; case: collibri transport</div>
<h1 style='font-size:110px'>Zelfde<br>ontwerp.<br><mark>Nieuwe<br>basis.</mark></h1>
<p class='sub' style='margin-top:44px'>Een website overgenomen van een bureau en opnieuw opgebouwd vanaf nul.</p></div>""")

# ---------- W1 Communicatie in gewone taal ----------
pairs = """<div class='tr'>
<div class='pair'><div class='j'>"De DNS-records moeten nog propageren."</div>
<div class='g'>Je nieuwe adres werkt nog niet overal. Dat komt vanzelf goed.</div></div>
<div class='pair'><div class='j'>"Er zit een 500-error in de checkout."</div>
<div class='g'>Bij het afrekenen loopt iets mis. Ik zoek uit wat.</div></div></div>"""

li_taal = p50(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; zo werk ik</div>
<h1 style='font-size:110px'>Geen jargon.<br><mark>Gewone taal.</mark></h1>
{pairs}</div>
{FOOT.format(left='Antwoord op je aanvraag<br>binnen 1 werkdag', pill='collisa.be')}</div>""")

ig_taal = p50(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; zo werk ik</div>
<h1 style='font-size:100px'>Geen jargon.<br><mark>Gewone taal.</mark></h1>
{pairs}</div>
{FOOT.format(left='Antwoord binnen<br>1 werkdag', pill='collisa.be')}</div>""")

story_taal = s50(f"""{logo()}<div class='main'><div class='kicker'>&gt; zo werk ik</div>
<h1 style='font-size:116px'>Geen<br>jargon.<br><mark>Gewone<br>taal.</mark></h1>
<p class='sub' style='margin-top:44px'>En antwoord op je aanvraag binnen 1 werkdag.</p></div>""")

# ---------- T1 Focus zichtbaar houden (carousel 3) ----------
focus_slides = [
    p50(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; toegankelijkheid in 30 seconden</div>
<h1 style='font-size:104px'>Waar ben ik<br><mark>op deze pagina?</mark></h1>
<p class='sub'>Wie met het toetsenbord surft, volgt de focusring. Zie je die niet, dan ben je de weg kwijt.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p50(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; test het zelf</div>
<h1 style='font-size:112px'>Druk eens<br>op <mark>Tab.</mark></h1>
<div class='keys'><kbd>Tab</kbd><kbd>Shift + Tab</kbd><kbd>Enter</kbd></div>
<ul class='checks' style='margin-top:48px'>
<li><b>?</b>Zie je bij elke stap waar je bent?</li>
<li><b>?</b>Kun je elk menu en formulier bereiken?</li></ul></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p50(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; het verschil</div>
<h1 style='font-size:104px'>Maak de focus<br><mark>zichtbaar.</mark></h1>
<div class='btns'>
<div class='btnrow'><span class='btn'>Offerte aanvragen</span><p><b class='bad'>geen focusring</b>Waar ben ik?</p></div>
<div class='btnrow'><span class='btn ring'>Offerte aanvragen</span><p><b>duidelijke focusring</b>Hier ben ik.</p></div></div></div>
{FOOT.format(left='Ook nagekeken<br>op kia-ora.be', pill='collisa.be')}</div>"""),
]

story_focus = s50(f"""{logo()}<div class='main'><div class='kicker'>&gt; tip: toegankelijkheid</div>
<h1 style='font-size:116px'>Druk eens<br>op <mark>Tab.</mark></h1>
<div class='keys'><kbd>Tab</kbd><kbd>Shift + Tab</kbd><kbd>Enter</kbd></div>
<p class='sub' style='margin-top:44px'>Zie je bij elke stap waar je bent? Zo niet, dan ontbreekt er een zichtbare focusring.</p></div>""")

# ---------- W2 Als het technisch kan, bouw ik het ----------
def svc():
    return f"""<div class='svc'>
<div><i>{icon('globe', 40)}</i><span>Websites<small>van een paar pagina's tot een volledige site</small></span></div>
<div><i>{icon('app-window', 40)}</i><span>Webapps<small>tools op maat voor jouw werk</small></span></div>
<div><i>{icon('plug', 40)}</i><span>API-koppelingen<small>systemen die zelf met elkaar praten</small></span></div></div>"""

li_bouw = p50(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; wat ik bouw</div>
<h1 style='font-size:90px'>Als het technisch kan,<br><mark>bouw ik het.</mark></h1>
{svc()}</div>
{FOOT.format(left='Ook kleine projecten<br>zijn welkom', pill='collisa.be')}</div>""")

ig_bouw = p50(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; wat ik bouw</div>
<h1 style='font-size:96px'>Als het<br>technisch kan,<br><mark>bouw ik het.</mark></h1>
{svc()}</div>
{FOOT.format(left='Ook kleine projecten<br>zijn welkom', pill='collisa.be')}</div>""")

story_bouw = s50(f"""{logo()}<div class='main'><div class='kicker'>&gt; wat ik bouw</div>
<h1 style='font-size:104px'>Als het<br>technisch kan,<br><mark>bouw ik het.</mark></h1>
<p class='sub' style='margin-top:44px'>Websites, webapps en API-koppelingen. Ook kleine projecten zijn welkom.</p></div>""")

# ---------- A6 Automatische herinneringen (carousel 3) ----------
remind_slides = [
    p50(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; automatisering, geen ai</div>
<h1 style='font-size:104px'>Kleine<br>automatisering.<br><mark>Groot effect.</mark></h1>
<p class='sub'>Wat een herinnering per sms of mail deed voor een pedicurepraktijk.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p50(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; het probleem</div>
<h1 style='font-size:104px'>Een vergeten<br>afspraak is een<br><mark>leeg uur.</mark></h1>
<p class='sub'>Herinneringen met de hand sturen kost elke dag tijd. En op drukke dagen schiet het erbij in.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p50(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; de oplossing</div>
<h1 style='font-size:104px'>De agenda<br><mark>herinnert zelf.</mark></h1>
<ul class='checks'>
<li><b>✓</b>Elk halfuur een herinnering voor de afspraken van de komende 24 uur</li>
<li><b>✓</b>Per klant: sms, mail, allebei of geen</li>
<li><b>✓</b>Sms mislukt? Dan krijgt de<br>praktijk een mail</li></ul></div>
{FOOT.format(left='Case: MediFootz TextMeet', pill='collisa.be')}</div>"""),
]

story_remind = s50(f"""{logo()}<div class='main'><div class='kicker'>&gt; automatisering, geen ai</div>
<h1 style='font-size:110px'>De agenda<br><mark>herinnert<br>zelf.</mark></h1>
<p class='sub' style='margin-top:44px'>Een kleine automatisering die vergeten afspraken liet verdwijnen.</p></div>""")

JOBS = [
    (li_collibri, "linkedin-collibri", S, S), (ig_collibri, "ig-collibri", IGW, IGH), (story_collibri, "story-collibri", 1080, 1920),
    (li_taal, "linkedin-gewone-taal", S, S), (ig_taal, "ig-gewone-taal", IGW, IGH), (story_taal, "story-gewone-taal", 1080, 1920),
    *[(s, f"linkedin-focus-{i}", CW, CH) for i, s in enumerate(focus_slides, 1)],
    *[(s, f"ig-focus-{i}", CW, CH) for i, s in enumerate(focus_slides, 1)],
    (story_focus, "story-focus", 1080, 1920),
    (li_bouw, "linkedin-bouwen", S, S), (ig_bouw, "ig-bouwen", IGW, IGH), (story_bouw, "story-bouwen", 1080, 1920),
    *[(s, f"linkedin-herinneringen-{i}", CW, CH) for i, s in enumerate(remind_slides, 1)],
    *[(s, f"ig-herinneringen-{i}", CW, CH) for i, s in enumerate(remind_slides, 1)],
    (story_remind, "story-herinneringen", 1080, 1920),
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
            clash = await pg.evaluate("""(() => { const m = document.querySelector('.main'); const f = document.querySelector('.foot');
              if (!f) return false; const kids = [...m.querySelectorAll('*')]; const b = Math.max(...kids.map(e => e.getBoundingClientRect().bottom));
              return b > f.getBoundingClientRect().top - 10; })()""")
            if clash:
                print(name, "content runs into footer")
            await pg.screenshot(path=str(OUT / f"{name}.png"))
            await pg.close()
        await browser.close()


asyncio.run(main())
