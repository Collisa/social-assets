"""Week 51 (2026): C4 K-TEG, W7 geen code slop, A4 AI-website testen, T3 Practical Accessibility, A2 AI + bestaande systemen.
Run next to render_example.py, profile_kit.py and stories_example.py (they are loaded via exec)."""
import asyncio
from pathlib import Path

ROOT = Path(__file__).parent
# CSS, page(), logo(), FOOT, OUT, kit_page(), icon()
exec((ROOT / "profile_kit.py").read_text().split("\nasync def main")[0])
# STORY_CSS, SLOT, story()
exec((ROOT / "stories_example.py").read_text().split("stories = {")[0])

from playwright.async_api import async_playwright

W51 = """
.svc { display:flex; flex-direction:column; gap:20px; margin-top:54px; }
.svc div { display:flex; align-items:center; gap:28px; background:#fff; border:2px solid var(--line); border-radius:24px; padding:22px 30px; }
.svc div i { flex:none; width:72px; height:72px; border-radius:16px; background:var(--cyan); display:grid; place-items:center; }
.svc div span { font-size:38px; font-weight:600; letter-spacing:-0.02em; }
.svc div span small { display:block; font-size:26px; font-weight:400; color:var(--body); letter-spacing:0; }
.facts { display:flex; gap:22px; margin-top:56px; }
.facts div { flex:1; background:#fff; border:2px solid var(--line); border-radius:24px; padding:28px 30px; }
.facts div b { display:block; font-size:64px; font-weight:700; letter-spacing:-0.04em; line-height:1; }
.facts div span { display:block; font-size:26px; line-height:1.3; color:var(--body); margin-top:14px; }
.score { display:flex; flex-direction:column; gap:24px; margin-top:56px; }
.score div { display:flex; align-items:center; justify-content:space-between; gap:30px; background:#fff; border:2px solid var(--line); border-radius:24px; padding:30px 40px; }
.score div.fix { border-color:var(--cyan); border-width:3px; }
.score div span { font-size:36px; font-weight:600; letter-spacing:-0.02em; }
.score div span small { display:block; font-family:Fira; font-weight:500; font-size:25px; color:var(--teal); letter-spacing:0; margin-bottom:6px; }
.score div b { font-size:88px; font-weight:700; letter-spacing:-0.04em; line-height:1; }
.course { margin-top:56px; background:#fff; border:3px solid var(--cyan); border-radius:28px; padding:40px 46px; }
.course small { display:block; font-family:Fira; font-weight:500; font-size:26px; color:var(--teal); margin-bottom:14px; }
.course strong { display:block; font-size:54px; letter-spacing:-0.03em; line-height:1.1; }
.course span { display:block; font-size:32px; color:var(--body); margin-top:10px; }
"""


def p51(w, h, inner):
    return kit_page(w, h, inner).replace("</style>", W51 + "</style>")


def s51(inner):
    return story(inner).replace("</style>", W51 + "</style>")


S = 1200
IGW, IGH = 1080, 1350
CW, CH = 1080, 1350

# ---------- C4 K-TEG ----------
kteg_facts = """<div class='facts'>
<div><b>±30</b><span>herbruikbare blokken</span></div>
<div><b>3</b><span>talen: NL, EN, FR</span></div>
<div><b>1</b><span>CMS waarin het team zelf werkt</span></div></div>"""

li_kteg = p51(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; case: k-teg</div>
<h1 style='font-size:108px'>Zelf pagina's bouwen<br><mark>met blokken.</mark></h1>
{kteg_facts}</div>
{FOOT.format(left='Gebouwd naar het ontwerp van K-TEG.<br>Gehost en onderhouden door Collisa.', pill='collisa.be')}</div>""")

ig_kteg = p51(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; case: k-teg</div>
<h1 style='font-size:100px'>Zelf pagina's<br>bouwen<br><mark>met blokken.</mark></h1>
{kteg_facts}</div>
{FOOT.format(left='Naar het ontwerp<br>van K-TEG', pill='collisa.be')}</div>""")

story_kteg = s51(f"""{logo()}<div class='main'><div class='kicker'>&gt; case: k-teg</div>
<h1 style='font-size:110px'>Zelf pagina's<br>bouwen met<br><mark>±30 blokken.</mark></h1>
<p class='sub' style='margin-top:44px'>Een meertalige website met eigen paginabouwer, naar het ontwerp van K-TEG.</p></div>""")

# ---------- W7 Geen code slop ----------
def slop_list():
    return f"""<div class='svc'>
<div><i>{icon('book-open', 40)}</i><span>Leesbaar<small>een andere developer snapt meteen wat er staat</small></span></div>
<div><i>{icon('wrench', 40)}</i><span>Onderhoudbaar<small>later aanpassen zonder giswerk</small></span></div>
<div><i>{icon('arrow-right-left', 40)}</i><span>Overdraagbaar<small>je zit nooit vast aan één persoon</small></span></div></div>"""

li_slop = p51(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; zo werk ik</div>
<h1 style='font-size:96px'>Code die werkt<br>is <mark>niet genoeg.</mark></h1>
{slop_list()}</div>
{FOOT.format(left='Geen slordige of overbodige code,<br>ook niet als AI meebouwt', pill='collisa.be')}</div>""")

ig_slop = p51(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; zo werk ik</div>
<h1 style='font-size:100px'>Code die werkt<br>is <mark>niet genoeg.</mark></h1>
{slop_list()}</div>
{FOOT.format(left='Ook niet als<br>AI meebouwt', pill='collisa.be')}</div>""")

story_slop = s51(f"""{logo()}<div class='main'><div class='kicker'>&gt; zo werk ik</div>
<h1 style='font-size:112px'>Code die<br>werkt is<br><mark>niet genoeg.</mark></h1>
<p class='sub' style='margin-top:44px'>Ze moet ook leesbaar, onderhoudbaar en overdraagbaar zijn.</p></div>""")

# ---------- A4 AI-website testen (carousel 3) ----------
aisite_slides = [
    p51(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; ai voor kmo's</div>
<h1 style='font-size:104px'>Een AI bouwde<br>je website.<br><mark>Wie test hem?</mark></h1>
<p class='sub'>Een site laten genereren gaat snel. Wat je niet ziet, kijk je beter na.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p51(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; uit mijn eigen werk</div>
<h1 style='font-size:100px'>De testtool vond<br><mark>0 problemen.</mark></h1>
<div class='score'>
<div><span><small>automatische check</small>Problemen gevonden</span><b>0</b></div>
<div class='fix'><span><small>met de hand getest</small>Criteria niet gehaald</span><b>8</b></div></div></div>
{FOOT.format(left='Toegankelijkheid<br>nagekeken op kia-ora.be', pill='collisa.be')}</div>"""),
    p51(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; waar je op let</div>
<h1 style='font-size:104px'>Test hem<br><mark>zoals een mens.</mark></h1>
<ul class='checks'>
<li><b>✓</b>Toegankelijkheid: werkt alles met toetsenbord en schermlezer?</li>
<li><b>✓</b>Beveiliging: wie kan erbij, en wat wordt er bewaard?</li>
<li><b>✓</b>Onderhoud: kan iemand er later aan verder?</li></ul></div>
{FOOT.format(left='Een tool is een begin', pill='collisa.be')}</div>"""),
]

story_aisite = s51(f"""{logo()}<div class='main'><div class='kicker'>&gt; ai voor kmo's</div>
<h1 style='font-size:108px'>Een AI bouwde<br>je website.<br><mark>Wie test hem?</mark></h1>
<p class='sub' style='margin-top:44px'>Een testtool vond 0 problemen. Met de hand getest faalden 8 criteria.</p></div>""")

# ---------- T3 Practical Accessibility ----------
course = """<div class='course'><small>nu aan het volgen</small>
<strong>Practical Accessibility</strong><span>de cursus van Sara Soueidan</span></div>"""

li_learn = p51(S, S, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; achter de schermen</div>
<h1 style='font-size:120px'>Ik blijf<br><mark>bijleren.</mark></h1>
{course}
<p class='sub'>Wat ik leer, pas ik toe in mijn projecten.</p></div>
{FOOT.format(left='Toegankelijk bouwen<br>is geen extraatje', pill='collisa.be')}</div>""")

ig_learn = p51(IGW, IGH, f"""<div class='page'>{logo()}
<div class='main'><div class='kicker'>&gt; achter de schermen</div>
<h1 style='font-size:116px'>Ik blijf<br><mark>bijleren.</mark></h1>
{course}
<p class='sub'>Wat ik leer, pas ik toe in mijn projecten.</p></div>
{FOOT.format(left='Toegankelijk bouwen<br>is geen extraatje', pill='collisa.be')}</div>""")

story_learn = s51(f"""{logo()}<div class='main'><div class='kicker'>&gt; achter de schermen</div>
<h1 style='font-size:120px'>Ik blijf<br><mark>bijleren.</mark></h1>
<p class='sub' style='margin-top:44px'>Ik volg Practical Accessibility van Sara Soueidan. Wat ik leer, pas ik toe in mijn projecten.</p></div>""")

# ---------- A2 AI + bestaande systemen (carousel 3) ----------
aisys_slides = [
    p51(CW, CH, f"""<div class='page'>{logo('01/03')}
<div class='main'><div class='kicker'>&gt; ai voor kmo's</div>
<h1 style='font-size:100px'>AI helpt pas<br>echt als het<br><mark>je zaak kent.</mark></h1>
<p class='sub'>Een losse chatbot kent je klanten en bestellingen niet. Gekoppeld aan wat je al&nbsp;gebruikt,&nbsp;wel.</p></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p51(CW, CH, f"""<div class='page'>{logo('02/03')}
<div class='main'><div class='kicker'>&gt; begin bij wat er al is</div>
<h1 style='font-size:100px'>Wat gebruik<br>je <mark>vandaag al?</mark></h1>
<div class='svc'>
<div><i>{icon('shopping-cart', 40)}</i><span>Webshop<small>bestellingen en klantvragen</small></span></div>
<div><i>{icon('calendar', 40)}</i><span>Agenda<small>afspraken en beschikbaarheid</small></span></div>
<div><i>{icon('calculator', 40)}</i><span>Boekhouding<small>facturen en betalingen</small></span></div></div></div>
{FOOT.format(left='Swipe →', pill='collisa.be')}</div>"""),
    p51(CW, CH, f"""<div class='page'>{logo('03/03')}
<div class='main'><div class='kicker'>&gt; eerlijk gezegd</div>
<h1 style='font-size:100px'>De koppeling is<br><mark>het echte werk.</mark></h1>
<ul class='checks'>
<li><b>€</b>Reken ook de lopende kosten mee</li>
<li><b>?</b>Weet welke gegevens waar naartoe gaan</li>
<li><b>!</b>AI maakt fouten: jij beslist</li></ul></div>
{FOOT.format(left='Een koppeling die ik bouwde:<br>BatSync', pill='collisa.be')}</div>"""),
]

story_aisys = s51(f"""{logo()}<div class='main'><div class='kicker'>&gt; ai voor kmo's</div>
<h1 style='font-size:104px'>AI helpt pas<br>echt als het<br><mark>je zaak kent.</mark></h1>
<p class='sub' style='margin-top:44px'>Webshop, agenda of boekhouding:<br>daar begint het.</p></div>""")

JOBS = [
    (li_kteg, "linkedin-k-teg", S, S), (ig_kteg, "ig-k-teg", IGW, IGH), (story_kteg, "story-k-teg", 1080, 1920),
    (li_slop, "linkedin-code-slop", S, S), (ig_slop, "ig-code-slop", IGW, IGH), (story_slop, "story-code-slop", 1080, 1920),
    *[(s, f"linkedin-ai-website-{i}", CW, CH) for i, s in enumerate(aisite_slides, 1)],
    *[(s, f"ig-ai-website-{i}", CW, CH) for i, s in enumerate(aisite_slides, 1)],
    (story_aisite, "story-ai-website", 1080, 1920),
    (li_learn, "linkedin-bijleren", S, S), (ig_learn, "ig-bijleren", IGW, IGH), (story_learn, "story-bijleren", 1080, 1920),
    *[(s, f"linkedin-ai-systemen-{i}", CW, CH) for i, s in enumerate(aisys_slides, 1)],
    *[(s, f"ig-ai-systemen-{i}", CW, CH) for i, s in enumerate(aisys_slides, 1)],
    (story_aisys, "story-ai-systemen", 1080, 1920),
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
