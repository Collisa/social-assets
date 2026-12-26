"""Week 53 (2026): holiday posts without new topics: terugblik 2026 (carousel) and nieuwjaar.
Run next to render_example.py, profile_kit.py and stories_example.py (they are loaded via exec)."""
import asyncio
from pathlib import Path

ROOT = Path(__file__).parent
exec((ROOT / "profile_kit.py").read_text().split("\nasync def main")[0])
exec((ROOT / "stories_example.py").read_text().split("stories = {")[0])

from playwright.async_api import async_playwright

W53 = """
.svc { display:flex; flex-direction:column; gap:18px; margin-top:50px; }
.svc div { display:flex; align-items:center; gap:28px; background:#fff; border:2px solid var(--line); border-radius:24px; padding:20px 30px; }
.svc div i { flex:none; width:68px; height:68px; border-radius:16px; background:var(--cyan); display:grid; place-items:center; }
.svc div span { font-size:36px; font-weight:600; letter-spacing:-0.02em; }
.svc div span small { display:block; font-size:25px; font-weight:400; color:var(--body); letter-spacing:0; }
.year { font-family:Fira; font-weight:500; font-size:40px; color:var(--teal); margin-bottom:28px; }
.year b { background:var(--cyan); color:var(--ink); padding:2px 14px; border-radius:10px; font-weight:500; }
"""

SLOT_FIX = ".slot { top:1300px; line-height:1.1; } .slot i { line-height:1; margin-top:4px; }"


def p53(w, h, inner):
    return kit_page(w, h, inner).replace("</style>", W53 + "</style>")


def s53(inner):
    return story(inner).replace("</style>", W53 + SLOT_FIX + "</style>")


S = 1200
CW, CH = 1080, 1350

# ---------- Terugblik 2026 (carousel 3) ----------
terugblik = [
    p53(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; terugblik</div>
<h1 style='font-size:120px'>2026,<br><mark>kort.</mark></h1>
<p class='sub'>Een nieuwe website, projecten om te tonen en veel bijgeleerd. Een korte terugblik.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p53(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; waar ik aan werkte</div>
<h1 style='font-size:96px'>Projecten<br>om te <mark>tonen.</mark></h1>
<div class='svc'>
<div><i>{icon('compass', 36)}</i><span>Gymna Elexeo Compass<small>begeleide keuzetool in 7 talen</small></span></div>
<div><i>{icon('refresh-cw', 36)}</i><span>BatSync<small>webshop gekoppeld aan CycleSoftware</small></span></div>
<div><i>{icon('calendar-check', 36)}</i><span>MediFootz TextMeet<small>agenda met herinneringen per mail en sms</small></span></div>
<div><i>{icon('globe', 36)}</i><span>Collibri Transport en K-TEG<small>websites, gehost en ondersteund</small></span></div></div></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p53(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; en verder</div>
<h1 style='font-size:100px'>En ik bleef<br><mark>bijleren.</mark></h1>
<div class='svc'>
<div><i>{icon('accessibility', 36)}</i><span>Practical Accessibility<small>de cursus van Sara Soueidan</small></span></div>
<div><i>{icon('graduation-cap', 36)}</i><span>AI Hero<small>Software Factories for Real Engineers, van Matt Pocock</small></span></div></div>
<p class='sub' style='margin-top:40px'>Wat ik leer, pas ik toe in mijn projecten.</p></div>
{FOOT.format(left='Bedankt voor het vertrouwen', pill='collisa.be')}</div>"""),
]

story_terugblik = s53(f"""{logo()}<div class='main'><div class='kicker'>&gt; terugblik</div>
<h1 style='font-size:120px'>2026,<br><mark>kort.</mark></h1>
<p class='sub' style='margin-top:44px'>Een nieuwe website, projecten<br>om te tonen en veel bijgeleerd.</p></div>""")

# ---------- Nieuwjaar ----------
li_nieuwjaar = p53(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='year'>2026 → <b>2027</b></div>
<h1 style='font-size:150px'>Gelukkig<br><mark>nieuwjaar.</mark></h1>
<p class='sub'>Bedankt aan iedereen die dit jaar met mij<br>samenwerkte, meelas of reageerde.</p></div>
{FOOT.format(left='Lisa Collignon · Geel', pill='collisa.be')}</div>""")

ig_nieuwjaar = p53(CW, CH, f"""<div class='page'>{logo()}
<div class='main'><div class='year'>2026 → <b>2027</b></div>
<h1 style='font-size:140px'>Gelukkig<br><mark>nieuwjaar.</mark></h1>
<p class='sub'>Bedankt aan iedereen die dit jaar met mij samenwerkte, meelas of reageerde.</p></div>
{FOOT.format(left='Lisa Collignon · Geel', pill='collisa.be')}</div>""")

story_nieuwjaar = s53(f"""{logo()}<div class='main'><div class='year'>2026 → <b>2027</b></div>
<h1 style='font-size:136px'>Gelukkig<br><mark>nieuwjaar.</mark></h1>
<p class='sub' style='margin-top:44px'>Bedankt om mee te lezen.</p></div>""")

JOBS = [
    *[(s, f"linkedin-terugblik-2026-{i}", CW, CH) for i, s in enumerate(terugblik, 1)],
    *[(s, f"ig-terugblik-2026-{i}", CW, CH) for i, s in enumerate(terugblik, 1)],
    (story_terugblik, "story-terugblik-2026", 1080, 1920),
    (li_nieuwjaar, "linkedin-nieuwjaar", S, S), (ig_nieuwjaar, "ig-nieuwjaar", CW, CH), (story_nieuwjaar, "story-nieuwjaar", 1080, 1920),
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
