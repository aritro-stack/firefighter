import os
OUT = '/mnt/user-data/outputs/artifacts/ded0d34d-c6f1-4172-ab45-c4ebf4d48829/project/'
B = {
 'logo':'2dcd27cacee3c10297c7dd2479eaab58','hero':'d0446882c6ee07436a4841b625051ba8','range':'86cafc7ac10fe4ff7c7427ddfe4a82c6',
 'sprinkler':'15d44192611b3b1c2f6a675abeb658ea','valve':'eaf7bb7265153a1ffb4527f4925350d2','pump':'160ac7a7fe3ae86f0cf43566ddf8ae78',
 'hydrant':'6b689102749ab6a3367afc8fb27382ec','manifold':'de322cf4f430337b0189eaa8a17bd0f8','warehouse':'a48a3afb1abadb2fcfb5d5668bb21e1f',
 'teahill':'c4a3ddee69e4bf6f19cead56b38066f3','train':'f793c29162f91488c78b3f8d3fd7b640','construction':'2388ab5d13a793859149bb2e4736572b',
 'bell':'b453b821a4c36c81aec8278307671a12','doors':'deb4511f6a9cdd47e0f8340878200325','blueprints':'ab5ef7928be1ba48714d0138349e8d4c',
 'engineer':'94d783a2979a75d3840fee35c375bd88','hvac':'472c4c6a9068891045e3d89fc72f23da','steel':'60436b6d92e4a28a8c0942a75d436e36',
 'trainfog':'83f71e55fa488b33d2b903f0295213ed','pickers':'b034a53e8113a8aeee5c3106b159b078','trainforest':'bedbbb7de6fad3313e5caa22504f9c08'}
def img(k): return '/_blob/' + B[k]

INK, IVORY, RED, ORANGE, FOREST, CREAM, MUTED, BODY, RULE = '#1B1A17', '#F7F3EC', '#B00000', '#E04000', '#12351C', '#F3E9CF', '#857E72', '#4A463F', '#DDD5C8'
SERIF = "'Cormorant Garamond',serif"
EYEBROW = f"margin:0;font-size:12px;font-weight:500;letter-spacing:4px;text-transform:uppercase;color:{RED}"
SMALLCAPS = "font-size:12px;font-weight:500;letter-spacing:2.4px;text-transform:uppercase"

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Jost:wght@300;400;500&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}
a{color:inherit}a:hover{color:#B00000}
@keyframes marquee{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@keyframes kenburns{from{transform:scale(1.14)}to{transform:scale(1)}}
@keyframes rise{from{opacity:0;transform:translateY(32px)}}
@keyframes reveal{from{clip-path:inset(22% 0 0 0)}}
@keyframes drift{from{transform:translateY(-7%) scale(1.16)}to{transform:translateY(7%) scale(1.16)}}
.track{animation:marquee 52s linear infinite}
.kb{animation:kenburns 16s cubic-bezier(.2,.6,.2,1) both}
.in{animation:rise 1.2s cubic-bezier(.2,.7,.2,1) both}.d1{animation-delay:.3s}.d2{animation-delay:.6s}.d3{animation-delay:.9s}
@supports (animation-timeline: view()){.sr{animation:rise linear both;animation-timeline:view();animation-range:entry 0% entry 80%}.ir{animation:reveal linear both;animation-timeline:view();animation-range:entry 0% cover 40%}.px{animation:drift linear both;animation-timeline:view();animation-range:cover 0% cover 100%}}
.row{transition:padding .45s cubic-bezier(.2,.7,.2,1),color .3s}.row:hover{padding-left:16px;color:#B00000}
.zoom img{transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}.zoom:hover img{transform:scale(1.05)}
.ul{text-decoration:none;background:linear-gradient(#B00000,#B00000) 0 100%/0 1px no-repeat;padding-bottom:4px;transition:background-size .45s}.ul:hover{background-size:100% 1px}
.btn{transition:background-color .3s,color .3s}.btn:hover{background-color:#8C0000;color:#FFFFFF}
.ghost{transition:background-color .3s,color .3s}.ghost:hover{background-color:#FBF8F2;color:#1B1A17}
@media (prefers-reduced-motion: reduce){.track,.kb,.in,.sr,.ir,.px{animation:none}.row,.zoom img,.ul,.btn,.ghost{transition:none}}
</style>
</helmet>
<div style="background:#F7F3EC;color:#1B1A17;font-family:Jost,system-ui,sans-serif;font-weight:400">
"""

def topbar():
    return f"""<div style="background:{FOREST};color:{CREAM};font-size:11.5px;letter-spacing:2px;text-transform:uppercase;display:flex;justify-content:center;gap:26px;flex-wrap:wrap;padding:10px 24px;text-align:center">
<span>Formerly Torrential Ceaseflame Pvt. Ltd.</span><span aria-hidden="true">·</span><span>Fire protection since 1998</span><span aria-hidden="true">·</span><a href="tel:+919800222888" style="text-decoration:none">+91 98002 22888</a><span aria-hidden="true">·</span><a href="mailto:info@firefighter.co.in" style="text-decoration:none;text-transform:none;letter-spacing:1px">info@firefighter.co.in</a>
</div>
<div style="height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></div>
"""

NAV = [('Services','Services.dc.html'),('Projects','Projects.dc.html'),('Our Story','Story.dc.html'),('Contact','Contact.dc.html')]
def header(active=''):
    links = ''.join(
        f'<a href="{h}" class="ul" style="{"color:"+RED+";background-size:100% 1px;" if n==active else ""}">{n}</a>' for n,h in NAV)
    return f"""<header style="position:sticky;top:0;z-index:20;background:rgba(247,243,236,.94);backdrop-filter:blur(10px);border-bottom:1px solid {RULE}">
<div style="max-width:1320px;margin:0 auto;padding:14px 40px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap">
<a href="Main.dc.html" aria-label="Firefighter Automation Pvt. Ltd. — home" style="display:block;line-height:0"><img src="{img('logo')}" alt="Firefighter Automation Pvt. Ltd. — The Power to Fight Fire" style="height:74px;width:auto"></a>
<nav aria-label="Main" style="display:flex;align-items:center;gap:36px;flex-wrap:wrap;{SMALLCAPS};font-size:12.5px">
{links}
<a href="Contact.dc.html" class="btn" style="text-decoration:none;background:{RED};color:#FFFFFF;padding:13px 22px">Request a Survey</a>
</nav>
</div>
</header>
"""

def page_hero(photo, eyebrow, title, sub, pos='50% 50%', h=520):
    return f"""<section style="position:relative;height:{h}px;overflow:hidden;background:#2A2520">
<img class="kb" src="{img(photo)}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,12,.2) 0%,rgba(20,16,12,.62) 100%)"></div>
<div style="position:absolute;left:0;right:0;bottom:72px;display:flex;flex-direction:column;align-items:center;gap:18px;text-align:center;color:#FBF8F2;padding:0 24px">
<p class="in" style="margin:0;font-size:12px;letter-spacing:4px;text-transform:uppercase">{eyebrow}</p>
<h1 class="in d1" style="margin:0;font-family:{SERIF};font-weight:400;font-size:clamp(44px,5.4vw,76px);line-height:1.04">{title}</h1>
<p class="in d2" style="margin:0;font-family:{SERIF};font-style:italic;font-size:22px;max-width:680px;line-height:1.45">{sub}</p>
</div>
</section>
"""

def cta(photo='range', title='Plan a site survey', pos='50% 40%'):
    return f"""<section style="position:relative;height:600px;overflow:hidden;background:#24303A">
<img class="px" src="{img(photo)}" alt="The Kanchenjunga range above layered blue hills" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<div style="position:absolute;inset:0;background:rgba(18,22,28,.32)"></div>
<div class="sr" style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;text-align:center;color:#FBF8F2;padding:0 24px">
<p style="margin:0;font-size:12px;letter-spacing:4px;text-transform:uppercase">Siliguri · Darjeeling · West Bengal</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:clamp(40px,4.8vw,64px)">{title}</h2>
<p style="margin:0;font-size:16px;font-weight:300;letter-spacing:.5px">+91 98002 22888 &#160;·&#160; +91 97339 13000 &#160;·&#160; info@firefighter.co.in</p>
<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center;margin-top:8px">
<a href="Contact.dc.html" class="btn" style="text-decoration:none;color:#FFFFFF;background:{RED};{SMALLCAPS};padding:16px 32px">Write to us</a>
<a href="https://wa.me/919800222888" class="ghost" style="text-decoration:none;color:#FBF8F2;border:1px solid rgba(251,248,242,.85);{SMALLCAPS};padding:15px 32px">WhatsApp</a>
</div>
</div>
</section>
"""

def footer():
    col = f"display:flex;flex-direction:column;gap:10px;font-size:14px;font-weight:300;line-height:1.7;color:{BODY}"
    lab = f"{SMALLCAPS};font-size:11.5px;color:{INK}"
    return f"""<div style="height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></div>
<footer style="max-width:1320px;margin:0 auto;padding:72px 40px 40px;display:flex;flex-direction:column;gap:48px">
<div style="display:flex;flex-wrap:wrap;gap:48px;justify-content:space-between">
<div style="display:flex;flex-direction:column;gap:18px;flex:1 1 320px">
<img src="{img('logo')}" alt="Firefighter Automation Pvt. Ltd." style="height:64px;width:auto;align-self:flex-start">
<p style="margin:0;font-size:14px;font-weight:300;line-height:1.7;color:{BODY}">Firefighter Automation Pvt. Ltd.<br>(Formerly Torrential Ceaseflame Pvt. Ltd.)<br>[CIN removed]</p>
</div>
<div style="{col};flex:0 1 250px"><span style="{lab}">Office</span><span>Avenue Road, Vishal Cinema Lane<br>Sevoke Road, Siliguri 734001<br>Darjeeling District, West Bengal</span></div>
<div style="{col};flex:0 1 220px"><span style="{lab}">Reach us</span><a href="tel:+919800222888" style="text-decoration:none">+91 98002 22888</a><a href="tel:+919733913000" style="text-decoration:none">+91 97339 13000</a><a href="mailto:info@firefighter.co.in" style="text-decoration:none">info@firefighter.co.in</a></div>
<nav aria-label="Footer" style="{col};flex:0 1 180px"><span style="{lab}">Company</span><a href="Services.dc.html" style="text-decoration:none">Services</a><a href="Projects.dc.html" style="text-decoration:none">Projects</a><a href="Story.dc.html" style="text-decoration:none">Our Story</a><a href="Contact.dc.html" style="text-decoration:none">Contact</a></nav>
</div>
<div style="border-top:1px solid {RULE};padding-top:22px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12px;color:{MUTED}">
<span>© 2026 Firefighter Automation Pvt. Ltd.</span><span style="letter-spacing:3px;text-transform:uppercase">The Power to Fight Fire</span>
</div>
</footer>
</div>
</x-dc>
"""

def tail(h):
    return f"""<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
"""

CLIENTS = ['Shapoorji Pallonji','Adani Wilmar','Shyam Metalics','Sun Pharma','Cemindia','Bisk Farm','Larsen &amp; Toubro','Manipal Hospitals']
def marquee():
    names = ''.join(f'<span>{c}</span><span style="color:{RED};font-size:14px" aria-hidden="true">◆</span>' for c in CLIENTS)
    return f"""<section aria-label="Clients" style="border-bottom:1px solid {RULE};display:flex;align-items:center;overflow:hidden">
<span style="flex:0 0 auto;padding:28px 32px 28px 40px;{SMALLCAPS};font-size:11px;color:{MUTED};background:{IVORY};position:relative;z-index:1;border-right:1px solid {RULE}">Trusted by</span>
<div style="overflow:hidden;flex:1 1 auto;padding:26px 0">
<div class="track" style="display:flex;align-items:center;width:max-content;gap:56px;font-family:{SERIF};font-size:25px;color:#8A8276;white-space:nowrap;padding-left:56px">{names}{names}</div>
</div>
</section>
"""

SERVICES = [
 ('Hydrant &amp; Sprinkler Systems','sprinkler','Wet-riser, hydrant and automatic sprinkler networks, laid out to the building’s hazard class, then installed, pressure-tested and commissioned.',['Internal &amp; yard hydrants, hose reels','Automatic sprinklers, drops &amp; rosettes','Fire brigade inlets &amp; landing valves']),
 ('Pump Rooms &amp; Valve Stations','pump','The heart of a water-based system: pump sets, headers and control valves sized for the demand they must meet on the worst day.',['Main, standby &amp; jockey pumps','Installation &amp; alarm valve stations','Headers, manifolds &amp; pipework']),
 ('Fire Detection &amp; Alarm','bell','Addressable and conventional detection that finds a fire early and tells the right people at once.',['Addressable panels, e.g. Morley','Smoke, heat &amp; beam detectors','Sounders, call points &amp; cabling']),
 ('Fire Doors &amp; Panic Hardware','doors','Fire-rated doors and exit hardware that hold a fire back and let people out — supplied, fitted and repaired.',['Fire-rated door sets','Panic bars &amp; door closers','Repair &amp; refurbishment']),
 ('Fire-Retardant Coatings','steel','Protective coatings that buy structural steel and services precious time when it matters.',['Fire-retardant paint for steel','Surface preparation &amp; application','Coating thickness checks']),
 ('Plumbing, Electrical &amp; HVAC','hvac','The wider MEP package, delivered by the same team that builds the fire systems — one contractor, one point of contact.',['Plumbing &amp; drainage','Electrical installation','Ventilation &amp; air-conditioning']),
 ('Design, Drawings &amp; Approvals','blueprints','Layouts, calculations and drawings prepared for construction and for submission to the fire authorities.',['System design &amp; layouts','Hydraulic calculations','Drawings for fire-NOC submission']),
 ('Maintenance &amp; AMC','engineer','Inspection, testing and servicing after handover, so the system works on the day it is needed.',['Annual maintenance contracts','Periodic testing &amp; reports','Breakdown attendance']),
]

PROJECTS = [
 ('construction','Guwahati, Assam · Healthcare','MMCH Kalapahar Hospital Campus','Sprinkler system and fire-protection pipework for Larsen &amp; Toubro, on a hospital campus under construction.','Client: Larsen &amp; Toubro','In progress'),
 ('bell','Butibori, Nagpur · Food processing','SAJ Foods — Bisk Farm Plant','Addressable fire detection and alarm built around a Morley DXc4 panel, handed over in working order.','Client: SAJ Foods (Bisk Farm)','Handed over July 2026'),
 ('doors','Siliguri, West Bengal · Healthcare','Manipal Hospitals','Fire-rated door and panic-bar works for the Siliguri hospital.','Client: Manipal Hospitals','2026'),
]

def project_card(p, big=False):
    photo, where, name, desc, client, status = p
    return f"""<a href="Projects.dc.html" class="zoom sr" style="text-decoration:none;display:flex;flex-direction:column;gap:16px">
<span style="display:block;overflow:hidden;aspect-ratio:4/5"><img src="{img(photo)}" alt="{name}" style="display:block;width:100%;height:100%;object-fit:cover"></span>
<span style="{SMALLCAPS};font-size:11.5px;color:{RED}">{where}</span>
<span style="font-family:{SERIF};font-size:30px;line-height:1.12">{name}</span>
<span style="font-size:15px;font-weight:300;line-height:1.65;color:{BODY}">{desc}</span>
</a>"""

# ---------------- HOME ----------------
def home():
    rows = ''.join(f'<a href="Services.dc.html" class="row" style="text-decoration:none;display:flex;gap:28px;align-items:baseline;padding:19px 0;border-bottom:1px solid {RULE};font-family:{SERIF};font-size:29px"><span style="font-family:Jost,sans-serif;font-size:12px;color:{RED};letter-spacing:1px">0{i+1}</span><span style="flex:1">{s[0]}</span><span aria-hidden="true" style="font-family:Jost,sans-serif;font-size:16px;color:{MUTED}">→</span></a>' for i,s in enumerate(SERVICES))
    steps = [('Survey','We walk the site and read the drawings.'),('Design','Layouts and calculations to the right code.'),('Supply','Approved makes, sourced and tracked.'),('Install','Our own supervisors on every site.'),('Test &amp; Commission','Pressure-tested, witnessed, handed over.'),('Maintain','AMC visits long after the handover.')]
    stepsh = ''.join(f'<div class="sr" style="display:flex;flex-direction:column;gap:12px;padding:28px 22px 6px;border-left:1px solid {RULE}"><span style="font-family:{SERIF};font-size:44px;line-height:1;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span><span style="font-family:{SERIF};font-size:24px">{t}</span><span style="font-size:14px;font-weight:300;line-height:1.6;color:{BODY}">{d}</span></div>' for i,(t,d) in enumerate(steps))
    cards = ''.join(project_card(p) for p in PROJECTS)
    split = lambda photo, alt, title, btn, href, pos: f"""<a href="{href}" style="flex:1 1 560px;height:680px;position:relative;overflow:hidden;text-decoration:none;color:#FBF8F2;display:block">
<img class="px" src="{img(photo)}" alt="{alt}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,12,0) 38%,rgba(20,16,12,.74) 100%)"></span>
<span class="sr" style="position:absolute;left:0;right:0;bottom:60px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;padding:0 24px">
<span style="font-family:{SERIF};font-size:56px;line-height:1">{title}</span>
<span class="ghost" style="{SMALLCAPS};font-size:11.5px;border:1px solid rgba(251,248,242,.85);padding:11px 22px">{btn}</span>
</span>
</a>"""
    stat = lambda n, l: f'<div class="sr" style="display:flex;flex-direction:column;gap:10px;align-items:center"><span style="font-family:{SERIF};font-size:64px;line-height:1;font-variant-numeric:lining-nums;color:{CREAM}">{n}</span><span style="{SMALLCAPS};font-size:11.5px;color:#C9C2AE">{l}</span></div>'
    body = HEAD.replace('{title}','Firefighter — Home') + topbar() + header() + f"""
<section style="position:relative;height:820px;overflow:hidden;background:#2A2520">
<img class="kb" src="{img('hero')}" alt="Kanchenjunga at first light, seen from the Darjeeling hills" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,12,.12) 0%,rgba(20,16,12,.04) 35%,rgba(20,16,12,.62) 100%)"></div>
<div style="position:absolute;left:0;right:0;bottom:110px;display:flex;flex-direction:column;align-items:center;gap:22px;text-align:center;color:#FBF8F2;padding:0 24px">
<p class="in" style="margin:0;font-size:12.5px;letter-spacing:5px;text-transform:uppercase">Siliguri · Darjeeling · West Bengal &#160;—&#160; Est. 1998</p>
<h1 class="in d1" style="margin:0;font-family:{SERIF};font-weight:400;font-size:clamp(48px,6.4vw,92px);line-height:1.02;letter-spacing:.5px">The Power to Fight Fire</h1>
<p class="in d2" style="margin:0;font-family:{SERIF};font-style:italic;font-size:23px;max-width:680px;line-height:1.45">Fire protection, engineered and installed — from the foothills of the Himalaya to plants and hospitals across India.</p>
<div class="in d3" style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center;margin-top:8px">
<a href="Projects.dc.html" class="btn" style="text-decoration:none;color:#FFFFFF;background:{RED};{SMALLCAPS};padding:16px 32px">Our Work</a>
<a href="Contact.dc.html" class="ghost" style="text-decoration:none;color:#FBF8F2;border:1px solid rgba(251,248,242,.85);{SMALLCAPS};padding:15px 32px">Request a Site Survey</a>
</div>
</div>
<div aria-hidden="true" style="position:absolute;left:50%;bottom:28px;width:1px;height:48px;background:linear-gradient(rgba(251,248,242,0),rgba(251,248,242,.9))"></div>
</section>
""" + marquee() + f"""
<section class="sr" style="max-width:900px;margin:0 auto;padding:130px 32px 120px;display:flex;flex-direction:column;align-items:center;gap:28px;text-align:center">
<img src="/_blob/6d3bdb1142faf49fb7e8f7bf5df1983a" alt="" aria-hidden="true" style="height:96px;width:auto">
<p style="{EYEBROW}">Since 1998</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:50px;line-height:1.18">A family firm that has spent <em>twenty-eight years</em> keeping fire where it belongs.</h2>
<p style="margin:0;font-size:17px;font-weight:300;line-height:1.8;color:{BODY};max-width:660px">We design, supply, install, test and maintain complete fire-protection systems for factories, warehouses, hospitals and campuses — one accountable team from the first drawing to the final handover, and long after.</p>
<a href="Story.dc.html" class="ul" style="{SMALLCAPS}">Read our story</a>
</section>

<section style="max-width:1320px;margin:0 auto;padding:0 40px 130px;display:flex;flex-wrap:wrap;gap:72px;align-items:stretch">
<div class="ir" style="flex:1 1 520px;min-height:700px;position:relative;overflow:hidden">
<img class="px" src="{img('pump')}" alt="Pump-room pipework with red valves" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
</div>
<div style="flex:1 1 480px;display:flex;flex-direction:column;justify-content:center;gap:6px">
<p style="{EYEBROW};margin-bottom:10px">What we do</p>
<h2 style="margin:0 0 18px;font-family:{SERIF};font-weight:400;font-size:44px;line-height:1.1">Everything a building needs to stand up to fire.</h2>
{rows}
</div>
</section>

<section style="background:#EFE8DC;padding:110px 0 120px">
<div style="max-width:1320px;margin:0 auto;padding:0 40px;display:flex;flex-direction:column;gap:48px">
<div class="sr" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap">
<div style="display:flex;flex-direction:column;gap:14px"><p style="{EYEBROW}">How we work</p><h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:46px">From survey to handover — and after.</h2></div>
<a href="Services.dc.html" class="ul" style="{SMALLCAPS}">All services</a>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:0">{stepsh}</div>
</div>
</section>

<section style="display:flex;flex-wrap:wrap">
{split('sprinkler','Engineer installing sprinkler pipework at ceiling level','Built for Industry','Our services','Services.dc.html','50% 50%')}
{split('trainfog','The Darjeeling toy train in morning mist','Rooted in the Hills','Our story','Story.dc.html','50% 60%')}
</section>

<section style="max-width:1320px;margin:0 auto;padding:130px 40px;display:flex;flex-direction:column;gap:52px">
<div class="sr" style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap">
<div style="display:flex;flex-direction:column;gap:14px"><p style="{EYEBROW}">Selected projects</p><h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:46px">Hospitals, plants and campuses.</h2></div>
<a href="Projects.dc.html" class="ul" style="{SMALLCAPS}">All projects</a>
</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:36px">{cards}</div>
</section>

<section style="background:{FOREST};color:{CREAM}">
<div style="max-width:1320px;margin:0 auto;padding:84px 40px;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:40px;text-align:center">
{stat('1998','Founded')}{stat('28','Years in fire protection')}{stat('[XXX]','Projects delivered')}{stat('[XX] lakh','Sq ft protected')}
</div>
</section>
""" + cta() + footer() + tail(6200)
    return body

# ---------------- SERVICES ----------------
def services():
    blocks = ''
    for i,(name,photo,desc,items) in enumerate(SERVICES):
        rev = 'row-reverse' if i % 2 else 'row'
        lis = ''.join(f'<li style="padding:12px 0;border-bottom:1px solid {RULE}">{x}</li>' for x in items)
        blocks += f"""<section id="s{i+1}" style="max-width:1320px;margin:0 auto;padding:60px 40px;display:flex;flex-wrap:wrap;flex-direction:{rev};gap:72px;align-items:center">
<div class="ir zoom" style="flex:1 1 520px;height:520px;position:relative;overflow:hidden"><img src="{img(photo)}" alt="{name}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
<div class="sr" style="flex:1 1 440px;display:flex;flex-direction:column;gap:18px">
<span style="font-family:{SERIF};font-size:54px;line-height:1;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span>
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:42px;line-height:1.1">{name}</h2>
<p style="margin:0;font-size:17px;font-weight:300;line-height:1.75;color:{BODY}">{desc}</p>
<ul style="margin:6px 0 0;padding:0;list-style:none;font-size:15px;border-top:1px solid {RULE}">{lis}</ul>
<a href="Contact.dc.html" class="ul" style="{SMALLCAPS};align-self:flex-start;margin-top:10px">Enquire about this</a>
</div>
</section>"""
    idx = ''.join(f'<a href="#s{i+1}" class="ul" style="font-family:{SERIF};font-size:21px;text-decoration:none">{s[0]}</a>' for i,s in enumerate(SERVICES))
    return HEAD.replace('{title}','Firefighter — Services') + topbar() + header('Services') + page_hero('hydrant','Services','One contractor, every fire system.','Design, supply, installation, testing and upkeep — under one roof since 1998.','50% 55%') + f"""
<section class="sr" style="max-width:1100px;margin:0 auto;padding:90px 40px 40px;display:flex;flex-direction:column;align-items:center;gap:26px;text-align:center">
<p style="margin:0;font-size:18px;font-weight:300;line-height:1.8;color:{BODY};max-width:760px">Most buildings need several fire systems working together. We deliver all of them — and the plumbing, electrical and HVAC around them — so you deal with one accountable team from first drawing to final handover.</p>
<nav aria-label="Services" style="display:flex;flex-wrap:wrap;justify-content:center;gap:14px 34px;margin-top:10px">{idx}</nav>
</section>
""" + blocks + '<div style="height:60px"></div>' + cta() + footer() + tail(7140)

# ---------------- PROJECTS ----------------
def projects():
    chips = ''.join(f'<button type="button" style="font-family:Jost,sans-serif;{SMALLCAPS};font-size:11.5px;padding:11px 20px;border:1px solid {INK if i==0 else RULE};background:{INK if i==0 else "transparent"};color:{IVORY if i==0 else INK};cursor:pointer">{c}</button>' for i,c in enumerate(['All','Healthcare','Industrial','Warehousing','Campuses']))
    feats = ''
    for i,p in enumerate(PROJECTS):
        photo, where, name, desc, client, status = p
        rev = 'row-reverse' if i % 2 else 'row'
        feats += f"""<article style="display:flex;flex-wrap:wrap;flex-direction:{rev};gap:64px;align-items:center;padding:56px 0;border-top:1px solid {RULE}">
<div class="ir zoom" style="flex:1 1 560px;height:560px;position:relative;overflow:hidden"><img src="{img(photo)}" alt="{name}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
<div class="sr" style="flex:1 1 400px;display:flex;flex-direction:column;gap:18px">
<span style="{SMALLCAPS};font-size:11.5px;color:{RED}">{where}</span>
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:44px;line-height:1.08">{name}</h2>
<p style="margin:0;font-size:17px;font-weight:300;line-height:1.75;color:{BODY}">{desc}</p>
<dl style="margin:8px 0 0;display:grid;grid-template-columns:auto 1fr;gap:10px 28px;font-size:14px;border-top:1px solid {RULE};padding-top:18px">
<dt style="{SMALLCAPS};font-size:11px;color:{MUTED}">Client</dt><dd style="margin:0">{client.replace('Client: ','')}</dd>
<dt style="{SMALLCAPS};font-size:11px;color:{MUTED}">Status</dt><dd style="margin:0">{status}</dd>
</dl>
</div>
</article>"""
    logos = ''.join(f'<div class="sr" style="display:flex;align-items:center;justify-content:center;height:130px;border-right:1px solid {RULE};border-bottom:1px solid {RULE};font-family:{SERIF};font-size:26px;color:#6E675C;text-align:center;padding:0 16px">{c}</div>' for c in CLIENTS)
    return HEAD.replace('{title}','Firefighter — Projects') + topbar() + header('Projects') + page_hero('construction','Projects','Work that stands up to fire.','A selection of recent work — more case studies, with site photographs, to follow.','50% 40%') + f"""
<section style="max-width:1320px;margin:0 auto;padding:80px 40px 40px;display:flex;flex-direction:column;gap:28px">
<div role="group" aria-label="Filter projects" style="display:flex;flex-wrap:wrap;gap:10px">{chips}</div>
{feats}
</section>
<section style="background:#EFE8DC;padding:110px 0">
<div style="max-width:1320px;margin:0 auto;padding:0 40px;display:flex;flex-direction:column;gap:44px">
<div class="sr" style="display:flex;flex-direction:column;gap:14px;align-items:center;text-align:center"><p style="{EYEBROW}">Clients</p><h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:46px">Trusted on site by</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));border-top:1px solid {RULE};border-left:1px solid {RULE}">{logos}</div>
</div>
</section>
""" + cta() + footer() + tail(4500)

# ---------------- STORY ----------------
def story():
    tl = [('1998','Firefighter begins','The family business is founded by Rajat Mukherjee under the name Firefighter — the name behind most of its early success.'),
          ('2018','Torrential Ceaseflame','The business is incorporated as Torrential Ceaseflame Private Limited and grows into hospitals, plants and campuses.'),
          ('2026','The name comes home','The company returns to its original name: Firefighter Automation Pvt. Ltd. M/s The Firefighter merges into the company.'),
          ('Today','Across India','Fire-protection work in West Bengal, Assam and Maharashtra, for clients from Shapoorji Pallonji to Sun Pharma.')]
    tlh = ''.join(f"""<div class="sr" style="display:grid;grid-template-columns:minmax(120px,220px) 1fr;gap:40px;padding:40px 0;border-top:1px solid {RULE}">
<span style="font-family:{SERIF};font-size:64px;line-height:1;color:{RED};font-variant-numeric:lining-nums">{y}</span>
<div style="display:flex;flex-direction:column;gap:12px"><h3 style="margin:0;font-family:{SERIF};font-weight:400;font-size:34px">{t}</h3><p style="margin:0;font-size:17px;font-weight:300;line-height:1.75;color:{BODY};max-width:640px">{d}</p></div>
</div>""" for y,t,d in tl)
    vals = [('One accountable team','Design, supply, installation and testing under one contract — no gaps between trades.'),('Our own supervisors','Our own supervisors run every site; the work is checked by the people who answer for it.'),('We stay after handover','Annual maintenance keeps systems ready on the day they are needed.')]
    valh = ''.join(f'<div class="sr" style="display:flex;flex-direction:column;gap:14px;padding:34px 30px;background:#FBF8F2;border-top:3px solid {RED}"><h3 style="margin:0;font-family:{SERIF};font-weight:400;font-size:30px">{t}</h3><p style="margin:0;font-size:15.5px;font-weight:300;line-height:1.7;color:{BODY}">{d}</p></div>' for t,d in vals)
    return HEAD.replace('{title}','Firefighter — Our Story') + topbar() + header('Our Story') + page_hero('trainfog','Our Story','Rooted in the hills since 1998.','A family firm from Siliguri, at the foot of the Darjeeling hills.','50% 60%',620) + f"""
<section class="sr" style="max-width:900px;margin:0 auto;padding:120px 32px 90px;display:flex;flex-direction:column;align-items:center;gap:26px;text-align:center">
<p style="{EYEBROW}">The Power to Fight Fire</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:48px;line-height:1.2">Some names are earned on site, one job at a time. <em>Firefighter</em> is one of them.</h2>
</section>
<section style="max-width:1100px;margin:0 auto;padding:0 40px 110px">{tlh}</section>
<section style="display:flex;flex-wrap:wrap;align-items:stretch;background:{FOREST};color:{CREAM}">
<div class="ir" style="flex:1 1 560px;min-height:720px;position:relative;overflow:hidden"><img class="px" src="{img('pickers')}" alt="Tea pickers on a hillside garden" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
<div class="sr" style="flex:1 1 480px;display:flex;flex-direction:column;justify-content:center;gap:24px;padding:80px 72px">
<p style="margin:0;font-size:12px;font-weight:500;letter-spacing:4px;text-transform:uppercase;color:#F0A27A">Why the hills</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:46px;line-height:1.12">Siliguri is the gateway to Darjeeling, Sikkim and the North-East.</h2>
<p style="margin:0;font-size:17px;font-weight:300;line-height:1.8;color:#D9D2BE">Working from the foot of the hills has taught us to plan for long supply lines, hard terrain and monsoon seasons — and to finish the job anyway. That same discipline now travels with us to sites across India.</p>
</div>
</section>
<section style="max-width:1320px;margin:0 auto;padding:120px 40px;display:flex;flex-direction:column;gap:44px">
<div class="sr" style="display:flex;flex-direction:column;gap:14px"><p style="{EYEBROW}">How we work</p><h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:46px">What our clients can count on.</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:28px">{valh}</div>
</section>
""" + cta() + footer() + tail(4380)

# ---------------- CONTACT ----------------
def contact():
    f = lambda id, label, typ='text', ph='': f'<div style="display:flex;flex-direction:column;gap:8px"><label for="{id}" style="{SMALLCAPS};font-size:11px;color:{MUTED}">{label}</label><input id="{id}" type="{typ}" placeholder="{ph}" style="font-family:Jost,sans-serif;font-size:16px;padding:14px 0;border:0;border-bottom:1px solid #BDB4A5;background:transparent;color:{INK};outline-offset:4px"></div>'
    opts = ''.join(f'<option>{o}</option>' for o in ['Hydrant &amp; sprinkler system','Pump room &amp; valve station','Fire detection &amp; alarm','Fire doors &amp; panic hardware','Fire-retardant coating','Plumbing, electrical &amp; HVAC','Design &amp; approvals','Maintenance / AMC','Something else'])
    info = lambda lab, val: f'<div style="display:flex;flex-direction:column;gap:8px;padding:22px 0;border-bottom:1px solid #2E5338"><span style="{SMALLCAPS};font-size:11px;color:#C9C2AE">{lab}</span><span style="font-family:{SERIF};font-size:24px;line-height:1.35">{val}</span></div>'
    return HEAD.replace('{title}','Firefighter — Contact') + topbar() + header('Contact') + page_hero('range','Contact','Plan a site survey.','Tell us about your building — we will come and see it.','50% 40%',460) + f"""
<section style="max-width:1320px;margin:0 auto;padding:100px 40px 120px;display:flex;flex-wrap:wrap;gap:80px;align-items:flex-start">
<form class="sr" style="flex:1 1 560px;display:flex;flex-direction:column;gap:28px">
<h2 style="margin:0;font-family:{SERIF};font-weight:400;font-size:44px">Write to us</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:28px 36px">
{f('name','Your name')}{f('company','Company')}{f('phone','Phone','tel')}{f('email','Email','email')}{f('site','Site location','text','e.g. Sevoke Road, Siliguri')}
<div style="display:flex;flex-direction:column;gap:8px"><label for="system" style="{SMALLCAPS};font-size:11px;color:{MUTED}">System needed</label><select id="system" style="font-family:Jost,sans-serif;font-size:16px;padding:14px 0;border:0;border-bottom:1px solid #BDB4A5;background:transparent;color:{INK}">{opts}</select></div>
</div>
<div style="display:flex;flex-direction:column;gap:8px"><label for="msg" style="{SMALLCAPS};font-size:11px;color:{MUTED}">Tell us about the building</label><textarea id="msg" rows="5" style="font-family:Jost,sans-serif;font-size:16px;padding:14px 0;border:0;border-bottom:1px solid #BDB4A5;background:transparent;color:{INK};resize:vertical"></textarea></div>
<button type="button" class="btn" style="align-self:flex-start;font-family:Jost,sans-serif;{SMALLCAPS};border:0;background:{RED};color:#FFFFFF;padding:17px 36px;cursor:pointer">Send enquiry</button>
</form>
<aside class="sr" style="flex:1 1 400px;background:{FOREST};color:{CREAM};padding:44px 44px 30px;display:flex;flex-direction:column">
<p style="margin:0 0 6px;font-size:12px;font-weight:500;letter-spacing:4px;text-transform:uppercase;color:#F0A27A">Office</p>
{info('Address','Avenue Road, Vishal Cinema Lane<br>Sevoke Road, Siliguri 734001<br>West Bengal, India')}
{info('Phone','+91 98002 22888<br>+91 97339 13000')}
{info('Email','info@firefighter.co.in')}
<a href="https://www.google.com/maps/search/?api=1&amp;query=Vishal+Cinema+Sevoke+Road+Siliguri" class="ghost" style="text-decoration:none;align-self:flex-start;margin-top:28px;{SMALLCAPS};font-size:11.5px;border:1px solid rgba(243,233,207,.7);padding:12px 22px">Open in Google Maps</a>
</aside>
</section>
""" + footer() + tail(2060)

pages = {'Main.dc.html':home(),'Services.dc.html':services(),'Projects.dc.html':projects(),'Story.dc.html':story(),'Contact.dc.html':contact()}
for n,s in pages.items():
    open(OUT+n,'w').write(s); print(n, len(s))
