"""Week 52 (2026): A5 AI-chat op je site, A8 skills tegen slop en overbodige comments.
Run next to render_example.py, profile_kit.py and stories_example.py (they are loaded via exec)."""
import asyncio
from pathlib import Path

ROOT = Path(__file__).parent
# CSS, page(), logo(), FOOT, OUT, kit_page(), icon()
exec((ROOT / "profile_kit.py").read_text().split("\nasync def main")[0])
# STORY_CSS, SLOT, story()
exec((ROOT / "stories_example.py").read_text().split("stories = {")[0])

from playwright.async_api import async_playwright

W52 = """
.svc { display:flex; flex-direction:column; gap:20px; margin-top:54px; }
.svc div { display:flex; align-items:center; gap:28px; background:#fff; border:2px solid var(--line); border-radius:24px; padding:22px 30px; }
.svc div i { flex:none; width:72px; height:72px; border-radius:16px; background:var(--cyan); display:grid; place-items:center; }
.svc div span { font-size:38px; font-weight:600; letter-spacing:-0.02em; }
.svc div span small { display:block; font-size:26px; font-weight:400; color:var(--body); letter-spacing:0; }
.yesno { display:flex; flex-direction:column; gap:26px; margin-top:52px; }
.yesno div { background:#fff; border:2px solid var(--line); border-radius:24px; padding:30px 38px; }
.yesno div.yes { border-color:var(--cyan); border-width:3px; }
.yesno small { display:block; font-family:Fira; font-weight:500; font-size:26px; color:var(--teal); margin-bottom:14px; }
.yesno ul { list-style:none; display:flex; flex-direction:column; gap:10px; }
.yesno li { font-size:32px; line-height:1.3; color:var(--body); font-weight:500; padding-left:34px; position:relative; }
.yesno li::before { content:''; position:absolute; left:0; top:15px; width:14px; height:14px; border-radius:4px; background:var(--ink); }
.yesno div.yes li::before { background:var(--cyan); }
"""


def p52(w, h, inner):
    return kit_page(w, h, inner).replace("</style>", W52 + "</style>")


# Keep the arrow above the sticker zone (y 1400-1540): text at ~1300, arrow ~1337-1381.
SLOT_FIX = ".slot { top:1300px; line-height:1.1; } .slot i { line-height:1; margin-top:4px; }"


def s52(inner):
    return story(inner).replace("</style>", W52 + SLOT_FIX + "</style>")


S = 1200
IGW, IGH = 1080, 1350
CW, CH = 1080, 1350

# ---------- A5 AI-chat op je site (carousel 3) ----------
aichat_slides = [
    p52(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; ai voor kmo's</div>
<h1 style='font-size:108px'>Een AI-chat<br>op je site?<br><mark>Soms wel.</mark></h1>
<p class='sub'>Of hij iets oplevert, hangt af van wat je bezoekers komen doen.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p52(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; wanneer wel, wanneer niet</div>
<h1 style='font-size:100px'>Wel of <mark>niet?</mark></h1>
<div class='yesno'>
<div class='yes'><small>zinvol als</small><ul>
<li>dezelfde vragen telkens terugkomen</li>
<li>het antwoord ergens vastligt</li>
<li>hij kan nakijken wat in je systemen staat</li></ul></div>
<div><small>beter niet als</small><ul>
<li>je site klein is en vlot leest</li>
<li>elk antwoord maatwerk is</li></ul></div></div></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p52(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; eerlijk gezegd</div>
<h1 style='font-size:104px'>Hij kan er<br><mark>naast zitten.</mark></h1>
<ul class='checks'>
<li><b>€</b>Reken de maandelijkse kosten mee</li>
<li><b>?</b>Weet wat er met de vragen gebeurt</li>
<li><b>→</b>Zorg altijd voor een weg naar een mens</li></ul></div>
{FOOT.format(left='Test hem grondig<br>voor hij live gaat', pill='collisa.be')}</div>"""),
]

story_aichat = s52(f"""{logo()}<div class='main'><div class='kicker'>&gt; ai voor kmo's</div>
<h1 style='font-size:110px'>Een AI-chat<br>op je site?<br><mark>Soms wel.</mark></h1>
<p class='sub' style='margin-top:44px'>Zinvol als dezelfde vragen<br>telkens terugkomen.</p></div>""")

# ---------- A8 Skills tegen slop en overbodige comments ----------
def skills_list():
    return f"""<div class='svc'>
<div><i>{icon('trash-2', 40)}</i><span>Geen slop<small>geen slordige of overbodige code</small></span></div>
<div><i>{icon('message-square-off', 40)}</i><span>Geen overkill aan commentaar<small>uitleg waar ze echt helpt</small></span></div>
<div><i>{icon('eye', 40)}</i><span>Ik kijk alles na<small>de controle blijft bij mij</small></span></div></div>"""

li_skills = p52(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; achter de schermen</div>
<h1 style='font-size:90px'>AI mag meebouwen.<br><mark>Netjes graag.</mark></h1>
{skills_list()}</div>
{FOOT.format(left='Eigen AI-skills, al in gebruik<br>in mijn projecten', pill='collisa.be')}</div>""")

ig_skills = p52(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; achter de schermen</div>
<h1 style='font-size:100px'>AI mag<br>meebouwen.<br><mark>Netjes graag.</mark></h1>
{skills_list()}</div>
{FOOT.format(left='Eigen AI-skills,<br>al in gebruik', pill='collisa.be')}</div>""")

story_skills = s52(f"""{logo()}<div class='main'><div class='kicker'>&gt; achter de schermen</div>
<h1 style='font-size:110px'>AI mag<br>meebouwen.<br><mark>Netjes graag.</mark></h1>
<p class='sub' style='margin-top:44px'>Eigen AI-skills tegen slordige<br>code en overbodig commentaar.</p></div>""")

JOBS = [
    *[(s, f"linkedin-ai-chat-{i}", CW, CH) for i, s in enumerate(aichat_slides, 1)],
    *[(s, f"ig-ai-chat-{i}", CW, CH) for i, s in enumerate(aichat_slides, 1)],
    (story_aichat, "story-ai-chat", 1080, 1920),
    (li_skills, "linkedin-ai-skills", S, S), (ig_skills, "ig-ai-skills", IGW, IGH), (story_skills, "story-ai-skills", 1080, 1920),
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
