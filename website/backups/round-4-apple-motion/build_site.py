OUT = '/mnt/user-data/outputs/artifacts/ded0d34d-c6f1-4172-ab45-c4ebf4d48829/project/'
B = {
 'logo':'2dcd27cacee3c10297c7dd2479eaab58','emblem':'6d3bdb1142faf49fb7e8f7bf5df1983a','hero':'d0446882c6ee07436a4841b625051ba8','range':'86cafc7ac10fe4ff7c7427ddfe4a82c6',
 'sprinkler':'15d44192611b3b1c2f6a675abeb658ea','valve':'eaf7bb7265153a1ffb4527f4925350d2','pump':'160ac7a7fe3ae86f0cf43566ddf8ae78',
 'hydrant':'6b689102749ab6a3367afc8fb27382ec','teahill':'c4a3ddee69e4bf6f19cead56b38066f3','construction':'2388ab5d13a793859149bb2e4736572b',
 'bell':'b453b821a4c36c81aec8278307671a12','doors':'deb4511f6a9cdd47e0f8340878200325','blueprints':'ab5ef7928be1ba48714d0138349e8d4c',
 'engineer':'94d783a2979a75d3840fee35c375bd88','hvac':'472c4c6a9068891045e3d89fc72f23da','steel':'60436b6d92e4a28a8c0942a75d436e36',
 'pickers':'b034a53e8113a8aeee5c3106b159b078','court':'aa05b3d00252a68a87ec7617b1654779','aerospace':'aca66b2df2ae73c619cb2e28979d5b98',
 'campus':'70c1e0120059f7ef929a42b92edf1b82','refinery':'7196865410fb8dc5657b0a37343c8eb3','silos':'dbe211126556b476bc0da98358b076be',
 'callpoint':'76b05ee62317a7c3b5278dec8cac288e','elv':'b863f866c907f35bfa125c047132165d','hillhotel':'3c854889e61de763c7476cd1cbe0a62e'}
def img(k): return '/_blob/' + B[k]

PAPER, PAPER2, INK, BODY, MUTED, RED, ORANGE, FOREST, CHAR, CREAM = '#FAF9F6', '#F1EEE8', '#121212', '#3A3631', '#7C766C', '#B00000', '#E04000', '#0F2A19', '#111111', '#F3E9CF'
SERIF = "'Cormorant Garamond',serif"
CAPS = "font-size:12px;font-weight:500;letter-spacing:2.6px;text-transform:uppercase"
EYEBROW = f"margin:0;{CAPS};letter-spacing:4px;color:{RED}"
H2 = f"margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(40px,4.4vw,64px);line-height:1.05;letter-spacing:-.5px"
P = f"margin:0;font-size:18px;line-height:1.7;color:{BODY}"
WRAP = "max-width:1320px;margin:0 auto;padding-left:40px;padding-right:40px"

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
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&amp;family=Jost:wght@400;500&amp;display=swap" rel="stylesheet">
<style>
body{margin:0}a{color:inherit}a:hover{color:#B00000}
@property --n{syntax:'<integer>';initial-value:0;inherits:false}
@keyframes marquee{to{transform:translateX(-50%)}}@keyframes kenburns{from{transform:scale(1.14)}}@keyframes rise{from{opacity:0;transform:translateY(48px)}}@keyframes dim{from{opacity:.14}}
@keyframes heroout{to{transform:scale(1.1);filter:brightness(.45)}}@keyframes textout{to{opacity:0;transform:translateY(-90px)}}@keyframes spin{from{transform:rotate(-60deg)}to{transform:rotate(120deg)}}
@keyframes grow{from{transform:scale(.84);border-radius:48px}}@keyframes slide{from{transform:translateX(28%)}}@keyframes count{from{--n:0}}@keyframes zoomin{from{transform:scale(1.22)}}
@keyframes sfirst{0%,82%{opacity:1}100%{opacity:0}}@keyframes smid{0%,100%{opacity:0}18%,82%{opacity:1}}@keyframes slast{0%{opacity:0}18%,100%{opacity:1}}
.cnt{counter-reset:n var(--n)}.cnt::after{content:counter(n)}
.track{animation:marquee 64s linear infinite}.kb{animation:kenburns 18s cubic-bezier(.2,.6,.2,1) both}.in{animation:rise 1.4s cubic-bezier(.16,.8,.2,1) both}.d1{animation-delay:.2s}.d2{animation-delay:.45s}.d3{animation-delay:.7s}
@supports (animation-timeline: view()){.sr{animation:rise linear both;animation-timeline:view();animation-range:entry 0% entry 90%}.wd{animation:dim linear both;animation-timeline:--st}.hx{animation:heroout linear both;animation-timeline:view();animation-range:cover 45% cover 100%}.tx{animation:textout linear both;animation-timeline:view();animation-range:cover 50% cover 85%}.rot{animation:spin linear both;animation-timeline:view()}.gr{animation:grow linear both;animation-timeline:view();animation-range:entry 0% cover 50%}.sl{animation:slide linear both;animation-timeline:view();animation-range:entry 0% cover 55%}.cn{animation:count linear both;animation-timeline:view();animation-range:entry 30% cover 50%}.zi{animation:zoomin linear both;animation-timeline:view();animation-range:entry 0% exit 0%}.si1{animation:sfirst linear both;animation-timeline:--s1;animation-range:cover 30% cover 70%}.si8{animation:slast linear both;animation-timeline:--s8;animation-range:cover 30% cover 70%}.sim{animation:smid linear both;animation-range:cover 30% cover 70%}}
.lift{transition:transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .6s}.lift:hover{transform:translateY(-6px);box-shadow:0 30px 60px -30px rgba(0,0,0,.35)}.lift img{transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}.lift:hover img{transform:scale(1.05)}
.ul{text-decoration:none;background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;padding-bottom:5px;transition:background-size .5s}.ul:hover{background-size:100% 1px}
.btn{transition:background-color .3s,transform .3s}.btn:hover{background-color:#8A0000;color:#FFFFFF;transform:translateY(-2px)}.ghost{transition:background-color .3s,color .3s}.ghost:hover{background-color:#FBF8F2;color:#121212}
.srow{transition:color .3s}.srow:hover{color:#B00000}
@media (prefers-reduced-motion: reduce){.track,.kb,.in,.sr,.wd,.hx,.tx,.rot,.gr,.sl,.cn,.zi,.si1,.si8,.sim{animation:none}.lift,.lift img,.ul,.btn,.ghost{transition:none}}
</style>
</helmet>
<div style="background:#FAF9F6;color:#121212;font-family:Jost,system-ui,sans-serif;font-weight:400">
"""

def topbar():
    return f"""<div style="background:{FOREST};color:{CREAM};font-size:11.5px;letter-spacing:2px;text-transform:uppercase;display:flex;justify-content:center;gap:24px;flex-wrap:wrap;padding:10px 24px;text-align:center">
<span>Formerly Torrential Ceaseflame Pvt. Ltd.</span><span aria-hidden="true" style="opacity:.5">|</span><span>Fire protection since 1998</span><span aria-hidden="true" style="opacity:.5">|</span><a href="tel:+919800222888" style="text-decoration:none">+91 98002 22888</a><span aria-hidden="true" style="opacity:.5">|</span><a href="mailto:info@firefighter.co.in" style="text-decoration:none;text-transform:none;letter-spacing:1px">info@firefighter.co.in</a>
</div>
<div style="height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></div>
"""

NAV = [('Services','Services.dc.html'),('Projects','Projects.dc.html'),('Our Story','Story.dc.html'),('Contact','Contact.dc.html')]
def header(active=''):
    links = ''.join(f'<a href="{h}" class="ul" style="{"color:"+RED+";background-size:100% 1px;" if n==active else ""}">{n}</a>' for n,h in NAV)
    return f"""<header style="position:sticky;top:0;z-index:30;background:rgba(250,249,246,.86);backdrop-filter:saturate(1.4) blur(18px);box-shadow:0 1px 0 rgba(18,18,18,.06)">
<div style="{WRAP};padding-top:12px;padding-bottom:12px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap">
<a href="Main.dc.html" aria-label="Firefighter Automation Pvt. Ltd. — home" style="display:block;line-height:0"><img src="{img('logo')}" alt="Firefighter Automation Pvt. Ltd. — The Power to Fight Fire" style="height:72px;width:auto"></a>
<nav aria-label="Main" style="display:flex;align-items:center;gap:38px;flex-wrap:wrap;{CAPS};font-size:12.5px">
{links}
<a href="Contact.dc.html" class="btn" style="text-decoration:none;background:{RED};color:#FFFFFF;padding:14px 24px;border-radius:999px">Request a Survey</a>
</nav>
</div>
</header>
"""

def page_hero(photo, eyebrow, title, sub, pos='50% 50%', h=600):
    return f"""<section style="position:relative;height:{h}px;overflow:hidden;background:#1A1714">
<div style="position:absolute;inset:0"><img class="kb" src="{img(photo)}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,12,10,.25) 0%,rgba(14,12,10,.1) 40%,rgba(14,12,10,.7) 100%)"></div>
<div style="position:absolute;left:0;right:0;bottom:84px;display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center;color:#FBF8F2;padding:0 24px">
<p class="in" style="margin:0;{CAPS};letter-spacing:5px">{eyebrow}</p>
<h1 class="in d1" style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(48px,6vw,88px);line-height:1;letter-spacing:-.5px">{title}</h1>
<p class="in d2" style="margin:0;font-family:{SERIF};font-style:italic;font-size:24px;max-width:700px;line-height:1.4">{sub}</p>
</div>
</section>
"""

def cta():
    return f"""<section style="position:relative;height:680px;overflow:hidden;background:#1F2A33">
<img class="zi" src="{img('range')}" alt="The Kanchenjunga range above layered blue hills" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,18,24,.15),rgba(14,18,24,.5))"></div>
<div class="sr" style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-align:center;color:#FBF8F2;padding:0 24px">
<p style="margin:0;{CAPS};letter-spacing:5px">Siliguri · Darjeeling · West Bengal</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(48px,6vw,88px);line-height:1">Plan a site survey.</h2>
<p style="margin:0;font-size:17px;letter-spacing:.4px;opacity:.92">+91 98002 22888 &#160;·&#160; +91 97339 13000 &#160;·&#160; info@firefighter.co.in</p>
<div style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center;margin-top:10px">
<a href="Contact.dc.html" class="btn" style="text-decoration:none;color:#FFFFFF;background:{RED};{CAPS};padding:17px 34px;border-radius:999px">Write to us</a>
<a href="https://wa.me/919800222888" class="ghost" style="text-decoration:none;color:#FBF8F2;border:1px solid rgba(251,248,242,.85);{CAPS};padding:16px 34px;border-radius:999px">WhatsApp</a>
</div>
</div>
</section>
"""

def footer():
    col = f"display:flex;flex-direction:column;gap:10px;font-size:15px;line-height:1.7;color:{BODY}"
    lab = f"{CAPS};font-size:11.5px;color:{INK};margin-bottom:6px"
    return f"""<div style="height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></div>
<footer style="background:{PAPER2}">
<div style="{WRAP};padding-top:84px;padding-bottom:40px;display:flex;flex-direction:column;gap:56px">
<div style="display:flex;flex-wrap:wrap;gap:56px;justify-content:space-between;align-items:flex-start">
<div style="display:flex;gap:24px;align-items:center;flex:1 1 360px">
<img src="{img('emblem')}" alt="Firefighter emblem" style="height:120px;width:auto">
<p style="margin:0;font-size:15px;line-height:1.7;color:{BODY}"><span style="font-family:{SERIF};font-size:24px;color:{INK}">Firefighter Automation Pvt. Ltd.</span><br>(Formerly Torrential Ceaseflame Pvt. Ltd.)<br>[CIN removed]</p>
</div>
<div style="{col};flex:0 1 250px"><span style="{lab}">Office</span><span>Avenue Road, Vishal Cinema Lane<br>Sevoke Road, Siliguri 734001<br>Darjeeling District, West Bengal</span></div>
<div style="{col};flex:0 1 210px"><span style="{lab}">Reach us</span><a href="tel:+919800222888" style="text-decoration:none">+91 98002 22888</a><a href="tel:+919733913000" style="text-decoration:none">+91 97339 13000</a><a href="mailto:info@firefighter.co.in" style="text-decoration:none">info@firefighter.co.in</a></div>
<nav aria-label="Footer" style="{col};flex:0 1 170px"><span style="{lab}">Company</span><a href="Services.dc.html" style="text-decoration:none">Services</a><a href="Projects.dc.html" style="text-decoration:none">Projects</a><a href="Story.dc.html" style="text-decoration:none">Our Story</a><a href="Contact.dc.html" style="text-decoration:none">Contact</a></nav>
</div>
<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12.5px;color:{MUTED}">
<span>© 2026 Firefighter Automation Pvt. Ltd. All rights reserved.</span><span style="letter-spacing:3px;text-transform:uppercase">The Power to Fight Fire</span>
</div>
</div>
</footer>
</div>
</x-dc>
"""

def tail(h, extra=''):
    return f"""<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
"""

CLIENTS = ['Larsen &amp; Toubro','Shapoorji Pallonji','Adani Wilmar','Cemindia','Sun Pharma','Cipla','Godrej Properties','Amity University','Bisk Farm','Shyam Group','Summit Hotels &amp; Resorts','PRM Group','Aparna Packaging','Manipal Hospitals']
def marquee():
    names = ''.join(f'<span>{c}</span><span style="color:{RED};font-size:10px" aria-hidden="true">◆</span>' for c in CLIENTS)
    return f"""<section aria-label="Clients" style="background:{PAPER};padding:34px 0 30px;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent)">
<div class="track" style="display:flex;align-items:center;width:max-content;gap:52px;font-family:{SERIF};font-size:27px;font-weight:500;color:#857E73;white-space:nowrap">{names}{names}</div>
</section>
"""

SERVICES = [
 ('Fire Protection Systems','sprinkler','Hydrant, sprinkler and pump-house systems — engineered, installed, tested and commissioned.',
   ['Fire hydrant &amp; hose reel systems','Automatic sprinkler systems','Fire pump houses','Wet riser &amp; downcomer systems','Foam &amp; water monitor systems','Clean agent &amp; kitchen suppression','Portable fire extinguishers']),
 ('Fire Detection &amp; Life Safety','callpoint','Early detection, clear warning and an orderly way out.',
   ['Addressable &amp; conventional fire alarms','Smoke, heat, beam &amp; flame detection','Manual call points, hooters &amp; sounders','Voice evacuation &amp; public address','Fire alarm integration &amp; monitoring']),
 ('Passive Fire Protection','doors','Doors, hardware and coatings that hold a fire back and keep exits open.',
   ['Fire-rated door sets','Panic bars &amp; door closers','Fire-retardant coatings for steel','Repair &amp; refurbishment']),
 ('Electrical &amp; ELV','elv','Power and low-voltage systems that modern buildings depend on.',
   ['HT &amp; LT power distribution &amp; panels','DG synchronisation &amp; integration','Earthing &amp; lightning protection','CCTV &amp; access control','Structured &amp; fibre cabling, LAN','BMS integration']),
 ('Plumbing, HVAC &amp; Utility Piping','hvac','The rest of the MEP package, from the same accountable team.',
   ['Internal &amp; external water supply','Drainage &amp; sewerage networks','Utility pumping &amp; industrial piping','Sanitary plumbing','Ventilation &amp; air-conditioning']),
 ('Engineering, Design &amp; Consultancy','blueprints','From concept to as-built — drawings, calculations and documents that hold up to scrutiny.',
   ['Fire protection design','Hydraulic calculations','BOQ &amp; technical specifications','Shop &amp; as-built drawings','MEP coordination &amp; value engineering']),
 ('Fire Safety Compliance &amp; NOC','valve','We see the building through to its Fire NOC — and keep it compliant afterwards.',
   ['Fire safety audits &amp; risk assessments','Fire NOC consultancy','Liaison with fire authorities','Third-party inspection support','Existing system evaluation']),
 ('Maintenance &amp; AMC','engineer','Systems that work on the one day they are needed.',
   ['Annual maintenance contracts','Preventive &amp; breakdown maintenance','Testing &amp; re-commissioning','Retrofit &amp; modernisation','Spares &amp; technical support']),
]

PROJECTS = [
 ('court','Jalpaiguri, West Bengal','Public infrastructure','Circuit Bench of the Calcutta High Court','Cemindia (ITD Cementation)','Supply, installation, testing and commissioning of the fire-fighting system for the new court complex.'),
 ('aerospace','Palam, New Delhi','Public infrastructure','Aerospace Museum','Cemindia (ITD Cementation)','Fire protection and fire detection systems for a new national museum.'),
 ('construction','Guwahati, Assam','Healthcare','MMCH Kalapahar Medical College','Larsen &amp; Toubro','Sprinkler system and fire-protection pipework for a medical college campus under construction.'),
 ('campus','Ranchi, Jharkhand','Education','Amity University','Shapoorji Pallonji','Fire-fighting system installed and Fire NOC obtained within the stipulated timeline.'),
 ('refinery','Paradeep, Odisha · Haldia, West Bengal','Industrial','Adani Wilmar Refineries','Adani Wilmar','Fire protection for two refineries — the Paradeep Fire NOC came 25 days ahead of schedule.'),
 ('silos','Bihar · West Bengal · Uttar Pradesh','Warehousing','Grain Silo Projects','Adani Agri Logistics','Fire protection for silo complexes at Kishanganj, Araria, Malda, Sultanpur and Raebareli.'),
 ('hillhotel','Guwahati, Assam','Public infrastructure','Convention Centre &amp; State Guest House','Shapoorji Pallonji','Supply, installation, testing, commissioning and handover of the fire-fighting works.'),
 ('bell','Fulbari, West Bengal · Nagpur, Maharashtra','Food processing','Bisk Farm Plants','SAJ Food Products','Fire protection and detection at Fulbari; addressable fire detection on a Morley DXc4 panel at Nagpur.'),
 ('doors','Siliguri, West Bengal','Healthcare','Manipal Hospitals','Manipal Hospitals','Fire-rated door and panic-bar works.'),
]

def pcard(p, w=None, dark=False):
    photo, where, sector, name, client, desc = p
    width = f"flex:0 0 {w}px;" if w else ''
    sub = '#B9B2A5' if dark else MUTED
    body = '#D8D2C6' if dark else BODY
    return f"""<a href="Projects.dc.html" class="lift" style="{width}text-decoration:none;display:flex;flex-direction:column;gap:16px;border-radius:22px">
<span style="display:block;overflow:hidden;border-radius:22px;aspect-ratio:4/3"><img src="{img(photo)}" alt="{name}" style="display:block;width:100%;height:100%;object-fit:cover"></span>
<span style="{CAPS};font-size:11px;color:{'#F0A27A' if dark else RED};padding:0 4px">{sector} · {where}</span>
<span style="font-family:{SERIF};font-weight:500;font-size:30px;line-height:1.1;padding:0 4px">{name}</span>
<span style="font-size:15.5px;line-height:1.6;color:{body};padding:0 4px">{desc}</span>
<span style="font-size:13px;color:{sub};padding:0 4px">Client: {client}</span>
</a>"""

QUOTES = [
 ('Completing the project and obtaining Fire NOC from Govt. of Odisha 25 days ahead of the stipulated timeline is a clear reflection of your organization’s commitment to excellence.','Sr. Manager Procurement, Adani Wilmar Ltd.','Paradeep refinery'),
 ('Your contribution has played a pivotal role towards on time completion of the project and obtaining Fire NOC … within the stipulated timeline.','Asst. General Manager &amp; Project Head, Shapoorji Pallonji','Amity University, Ranchi'),
]

def stat(n, plus, label, dark=True):
    num = f'<span class="cnt cn" style="--n:{n}" aria-hidden="true"></span>' if isinstance(n, int) else f'<span>{n}</span>'
    return f'<div class="sr" style="display:flex;flex-direction:column;gap:12px;align-items:center"><span aria-label="{n}{plus}" style="font-family:{SERIF};font-weight:500;font-size:clamp(64px,7vw,104px);line-height:.9;font-variant-numeric:lining-nums;color:{CREAM}">{num}<span style="color:#F0A27A">{plus}</span></span><span style="{CAPS};font-size:11.5px;color:#B9B2A5">{label}</span></div>'

# ---------------- HOME ----------------
def home():
    statement = "Since 1998, a family firm from the foot of the Darjeeling hills has kept fire where it belongs — in hospitals, refineries, courts and campuses across nine states."
    words = statement.split(' ')
    n = len(words)
    wspans = ' '.join(f'<span class="wd" style="animation-range:cover {int(18+i*34/n)}% cover {int(24+i*34/n)}%">{w}</span>' for i,w in enumerate(words))
    ring = "THE POWER TO FIGHT FIRE · SINCE 1998 · SILIGURI · DARJEELING · "
    # sticky services
    imgs = ''
    for i,s in enumerate(SERVICES):
        cls = 'si1' if i == 0 else ('si8' if i == 7 else 'sim')
        tl = '' if i in (0,7) else f'animation-timeline:--s{i+1};'
        base = '' if i == 0 else 'opacity:0;'
        imgs += f'<img class="{cls}" src="{img(s[1])}" alt="{s[0]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;{base}{tl}">'
    blocks = ''.join(f"""<a href="Services.dc.html" class="srow" style="view-timeline-name:--s{i+1};text-decoration:none;display:flex;flex-direction:column;gap:14px;min-height:300px;justify-content:center;padding:20px 0">
<span style="font-family:{SERIF};font-size:22px;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span>
<span style="font-family:{SERIF};font-weight:500;font-size:clamp(34px,3.4vw,50px);line-height:1.05">{s[0]}</span>
<span style="font-size:17px;line-height:1.65;color:{BODY};max-width:460px">{s[2]}</span>
</a>""" for i,s in enumerate(SERVICES))
    scope = ','.join(f'--s{i+1}' for i in range(8))
    strip = ''.join(pcard(p, 440, dark=True) for p in PROJECTS[:7])
    q = QUOTES[0]
    split = lambda photo, alt, title, sub, btn, href, pos: f"""<a href="{href}" style="flex:1 1 560px;height:720px;position:relative;overflow:hidden;text-decoration:none;color:#FBF8F2;display:block">
<img class="zi" src="{img(photo)}" alt="{alt}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,12,10,0) 35%,rgba(14,12,10,.75) 100%)"></span>
<span class="sr" style="position:absolute;left:0;right:0;bottom:64px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;padding:0 32px">
<span style="font-family:{SERIF};font-weight:500;font-size:60px;line-height:1">{title}</span>
<span style="font-size:16px;opacity:.9;max-width:420px">{sub}</span>
<span class="ghost" style="{CAPS};font-size:11.5px;border:1px solid rgba(251,248,242,.85);padding:12px 24px;border-radius:999px;margin-top:6px">{btn}</span>
</span>
</a>"""
    steps = [('Survey','We walk the site and read the drawings.'),('Design','Layouts and hydraulic calculations to NBC and BIS.'),('Supply','Approved makes, sourced and tracked.'),('Install','Our own supervisors on every site.'),('Commission','Pressure-tested, witnessed, handed over.'),('Maintain','AMC visits long after the handover.')]
    stepsh = ''.join(f'<div class="sr" style="display:flex;flex-direction:column;gap:12px;padding:32px 28px;background:{PAPER};border-radius:22px;animation-delay:{i*0.05}s"><span style="font-family:{SERIF};font-size:56px;line-height:1;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span><span style="font-family:{SERIF};font-weight:500;font-size:28px">{t}</span><span style="font-size:15px;line-height:1.6;color:{BODY}">{d}</span></div>' for i,(t,d) in enumerate(steps))
    return HEAD.replace('{title}','Firefighter — Home') + topbar() + header() + f"""
<section style="position:relative;height:880px;overflow:hidden;background:#1A1714">
<div style="position:absolute;inset:0"><img class="kb" src="{img('hero')}" alt="Kanchenjunga at first light, seen from the Darjeeling hills" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,12,10,.1) 0%,rgba(14,12,10,0) 30%,rgba(14,12,10,.66) 100%)"></div>
<div style="position:absolute;left:0;right:0;bottom:118px;display:flex;flex-direction:column;align-items:center;gap:24px;text-align:center;color:#FBF8F2;padding:0 24px">
<p class="in" style="margin:0;{CAPS};letter-spacing:6px">Siliguri · Darjeeling · West Bengal</p>
<h1 class="in d1" style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(56px,7.4vw,112px);line-height:.98;letter-spacing:-1px">The Power to Fight Fire</h1>
<p class="in d2" style="margin:0;font-family:{SERIF};font-style:italic;font-size:25px;max-width:720px;line-height:1.4">Fire protection, engineered and installed since 1998 — from the foothills of the Himalaya to hospitals, refineries and campuses across India.</p>
<div class="in d3" style="display:flex;gap:14px;flex-wrap:wrap;justify-content:center;margin-top:8px">
<a href="Projects.dc.html" class="btn" style="text-decoration:none;color:#FFFFFF;background:{RED};{CAPS};padding:17px 34px;border-radius:999px">Our Work</a>
<a href="Contact.dc.html" class="ghost" style="text-decoration:none;color:#FBF8F2;border:1px solid rgba(251,248,242,.85);{CAPS};padding:16px 34px;border-radius:999px">Request a Site Survey</a>
</div>
</div>
<div aria-hidden="true" style="position:absolute;left:50%;bottom:30px;width:1px;height:56px;background:linear-gradient(rgba(251,248,242,0),rgba(251,248,242,.9))"></div>
</section>
""" + marquee() + f"""
<section style="background:{PAPER};padding:120px 0 150px">
<div style="{WRAP};display:flex;flex-direction:column;align-items:center;gap:64px;text-align:center">
<div style="position:relative;width:300px;height:300px;display:flex;align-items:center;justify-content:center">
<svg class="rot" viewBox="0 0 300 300" aria-hidden="true" style="position:absolute;inset:0;width:300px;height:300px">
<defs><path id="ring" d="M150,150 m-128,0 a128,128 0 1,1 256,0 a128,128 0 1,1 -256,0"></path></defs>
<text style="font-family:Jost,sans-serif;font-size:15px;font-weight:500;letter-spacing:5.2px;fill:{RED}"><textPath href="#ring">{ring}</textPath></text>
</svg>
<img src="{img('emblem')}" alt="The Firefighter emblem" style="height:190px;width:auto;position:relative">
</div>
<p style="view-timeline-name:--st;margin:0;max-width:1100px;font-family:{SERIF};font-weight:500;font-size:clamp(36px,4.2vw,60px);line-height:1.18;letter-spacing:-.3px">{wspans}</p>
<a href="Story.dc.html" class="ul" style="{CAPS};color:{RED}">Read our story</a>
</div>
</section>

<section style="background:{CHAR};color:{CREAM}">
<div style="{WRAP};padding-top:110px;padding-bottom:110px;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:48px;text-align:center">
{stat('1998','','Founded')}{stat(150,'+','Projects delivered')}{stat(9,'','States worked in')}{stat(12,'','Sectors served')}
</div>
</section>

<section style="background:{PAPER};padding:140px 0 100px">
<div style="{WRAP};display:flex;flex-direction:column;gap:20px">
<p class="sr" style="{EYEBROW}">What we do</p>
<h2 class="sr" style="{H2};max-width:900px">Everything a building needs to stand up to fire.</h2>
</div>
<div style="{WRAP};timeline-scope:{scope};display:flex;flex-wrap:wrap;gap:80px;align-items:flex-start;margin-top:40px">
<div style="flex:1 1 560px;position:sticky;top:130px;height:640px;border-radius:28px;overflow:hidden;background:#222">{imgs}</div>
<div style="flex:1 1 420px;display:flex;flex-direction:column">{blocks}</div>
</div>
</section>

<section style="background:{FOREST};color:#FBF8F2;padding:130px 0 140px;overflow:hidden">
<div style="{WRAP};display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:64px">
<div class="sr" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW};color:#F0A27A">Selected work</p><h2 style="{H2}">Courts, refineries, hospitals, campuses.</h2></div>
<a href="Projects.dc.html" class="ul" style="{CAPS}">All projects →</a>
</div>
<div class="sl" style="display:flex;gap:36px;width:max-content;padding-left:40px">{strip}</div>
</section>

<section style="background:{PAPER};padding:150px 0">
<figure class="sr" style="{WRAP};margin-top:0;margin-bottom:0;max-width:1100px;display:flex;flex-direction:column;align-items:center;gap:36px;text-align:center">
<span aria-hidden="true" style="font-family:{SERIF};font-size:140px;line-height:.5;color:{RED};height:60px">“</span>
<blockquote style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(32px,3.6vw,50px);line-height:1.25">{q[0]}</blockquote>
<figcaption style="{CAPS};font-size:12px;color:{MUTED}">{q[1]} &#160;—&#160; {q[2]}</figcaption>
</figure>
</section>

<section style="display:flex;flex-wrap:wrap">
{split('sprinkler','Engineer installing sprinkler pipework at ceiling level','Built for Industry','Factories, refineries, silos and warehouses — protected end to end.','Our services','Services.dc.html','50% 50%')}
{split('teahill','Tea garden on a hill near Darjeeling','Rooted in the Hills','A family firm from Siliguri, gateway to Darjeeling and the North-East.','Our story','Story.dc.html','50% 50%')}
</section>

<section style="background:{PAPER2};padding:130px 0 140px">
<div style="{WRAP};display:flex;flex-direction:column;gap:56px">
<div class="sr" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW}">How we work</p><h2 style="{H2}">From survey to handover — and after.</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:20px">{stepsh}</div>
</div>
</section>
""" + cta() + footer() + tail(8000)

# ---------------- SERVICES ----------------
def services():
    blocks = ''
    for i,(name,photo,desc,items) in enumerate(SERVICES):
        rev = 'row-reverse' if i % 2 else 'row'
        lis = ''.join(f'<li style="display:flex;gap:12px;align-items:baseline"><span aria-hidden="true" style="color:{RED};font-size:9px">◆</span><span>{x}</span></li>' for x in items)
        blocks += f"""<section id="s{i+1}" style="{WRAP};padding-top:70px;padding-bottom:70px;display:flex;flex-wrap:wrap;flex-direction:{rev};gap:88px;align-items:center">
<div class="gr" style="flex:1 1 560px;height:560px;position:relative;overflow:hidden;border-radius:28px"><img src="{img(photo)}" alt="{name}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
<div class="sr" style="flex:1 1 420px;display:flex;flex-direction:column;gap:22px">
<span style="font-family:{SERIF};font-size:24px;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span>
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(38px,3.6vw,54px);line-height:1.05">{name}</h2>
<p style="{P}">{desc}</p>
<ul style="margin:4px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px 28px;font-size:16px;color:{INK}">{lis}</ul>
<a href="Contact.dc.html" class="ul" style="{CAPS};color:{RED};align-self:flex-start;margin-top:12px">Enquire about this</a>
</div>
</section>"""
    idx = ''.join(f'<a href="#s{i+1}" style="text-decoration:none;font-family:{SERIF};font-weight:500;font-size:20px;padding:11px 20px;border-radius:999px;background:{PAPER2}">{s[0]}</a>' for i,s in enumerate(SERVICES))
    return HEAD.replace('{title}','Firefighter — Services') + topbar() + header('Services') + page_hero('hydrant','Services','One contractor, every fire system.','Design, supply, installation, testing and upkeep — under one roof since 1998.','50% 55%') + f"""
<section class="sr" style="{WRAP};max-width:1100px;padding-top:110px;padding-bottom:50px;display:flex;flex-direction:column;align-items:center;gap:30px;text-align:center">
<p style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(30px,3vw,42px);line-height:1.3">Most buildings need several fire systems working together. We deliver all of them — and the MEP around them — so you deal with one accountable team from first drawing to final handover.</p>
<p style="{P};color:{MUTED};font-size:16px">Every system is designed and executed to the National Building Code, BIS standards and State Fire &amp; Emergency Services rules.</p>
<nav aria-label="Services" style="display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:10px">{idx}</nav>
</section>
""" + blocks + '<div style="height:90px"></div>' + cta() + footer() + tail(8120)

# ---------------- PROJECTS ----------------
def projects():
    chips = ''.join(f'<button type="button" style="font-family:Jost,sans-serif;{CAPS};font-size:11.5px;padding:12px 22px;border:0;border-radius:999px;background:{INK if i==0 else PAPER2};color:{PAPER if i==0 else INK};cursor:pointer">{c}</button>' for i,c in enumerate(['All','Public infrastructure','Healthcare','Industrial','Education','Warehousing','Food processing']))
    cards = ''.join(f'<div class="sr">{pcard(p)}</div>' for p in PROJECTS)
    logos = ''.join(f'<span class="sr" style="font-family:{SERIF};font-weight:500;font-size:30px;color:#8D8679;text-align:center">{c}</span>' for c in CLIENTS)
    quotes = ''.join(f"""<figure class="sr" style="margin:0;flex:1 1 440px;display:flex;flex-direction:column;gap:26px;padding:52px 48px;background:{PAPER};border-radius:28px">
<span aria-hidden="true" style="font-family:{SERIF};font-size:110px;line-height:.4;color:{RED};height:40px">“</span>
<blockquote style="margin:0;font-family:{SERIF};font-weight:500;font-size:30px;line-height:1.3">{q[0]}</blockquote>
<figcaption style="{CAPS};font-size:11.5px;color:{MUTED};line-height:1.7">{q[1]}<br>{q[2]}</figcaption>
</figure>""" for q in QUOTES)
    return HEAD.replace('{title}','Firefighter — Projects') + topbar() + header('Projects') + page_hero('court','Projects','Work that stands up to fire.','150+ projects since 1998, across nine states — a selection.','50% 45%') + f"""
<section style="{WRAP};padding-top:100px;padding-bottom:130px;display:flex;flex-direction:column;gap:48px">
<div role="group" aria-label="Filter projects" style="display:flex;flex-wrap:wrap;gap:10px">{chips}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(360px,1fr));gap:64px 40px">{cards}</div>
</section>
<section style="background:{PAPER2};padding:130px 0">
<div style="{WRAP};display:flex;flex-direction:column;gap:56px">
<div class="sr" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW}">In their words</p><h2 style="{H2}">Fire NOCs on time — and ahead of it.</h2></div>
<div style="display:flex;flex-wrap:wrap;gap:28px">{quotes}</div>
</div>
</section>
<section style="background:{PAPER};padding:130px 0">
<div style="{WRAP};display:flex;flex-direction:column;gap:64px">
<div class="sr" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW}">Clients</p><h2 style="{H2}">Trusted on site by</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:48px 40px;align-items:center">{logos}</div>
</div>
</section>
""" + cta() + footer() + tail(5470)

# ---------------- STORY ----------------
def story():
    tl = [('1998','Firefighter begins','Rajat Mukherjee founds the family business under the name Firefighter — the name behind most of its early success.'),
          ('2010','A railway workshop in Bihar','A turnkey fire-fighting job for the East Central Railway workshop at Harnaut, Nalanda — built under EPIL, inspected by RITES, and handed over on time.'),
          ('2018','Torrential Ceaseflame','The business is incorporated as Torrential Ceaseflame Private Limited and grows into hospitals, refineries and campuses.'),
          ('2023','A High Court bench','Fire-fighting works for the new Circuit Bench of the Calcutta High Court at Jalpaiguri — one of our largest contracts.'),
          ('2024','Ahead of schedule','Letters of appreciation from Adani Wilmar and Shapoorji Pallonji — the Paradeep refinery’s Fire NOC came 25 days early.'),
          ('2026','The name comes home','The company returns to its original name: Firefighter Automation Pvt. Ltd. M/s The Firefighter merges into the company.'),
          ('Today','150+ projects, nine states','Delhi, West Bengal, Odisha, Jharkhand, Bihar, Sikkim, Assam, Uttar Pradesh and Maharashtra.')]
    tlh = ''.join(f"""<div class="sr" style="display:grid;grid-template-columns:minmax(140px,240px) 1fr;gap:48px;padding:44px 0">
<span style="font-family:{SERIF};font-weight:500;font-size:clamp(56px,5.6vw,84px);line-height:.9;color:{RED};font-variant-numeric:lining-nums">{y}</span>
<div style="display:flex;flex-direction:column;gap:12px;padding-top:6px"><h3 style="margin:0;font-family:{SERIF};font-weight:500;font-size:36px;line-height:1.1">{t}</h3><p style="{P};max-width:640px">{d}</p></div>
</div>""" for y,t,d in tl)
    vals = [('One accountable team','Design, supply, installation and testing under one contract — no gaps between trades.'),('Our own supervisors','Our own supervisors run every site; the work is checked by the people who answer for it.'),('We stay after handover','Annual maintenance keeps systems ready on the day they are needed.')]
    valh = ''.join(f'<div class="sr" style="display:flex;flex-direction:column;gap:16px;padding:44px 38px;background:{PAPER};border-radius:28px"><span aria-hidden="true" style="width:36px;height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></span><h3 style="margin:0;font-family:{SERIF};font-weight:500;font-size:32px">{t}</h3><p style="margin:0;font-size:16px;line-height:1.7;color:{BODY}">{d}</p></div>' for t,d in vals)
    return HEAD.replace('{title}','Firefighter — Our Story') + topbar() + header('Our Story') + page_hero('pickers','Our Story','Rooted in the hills since 1998.','A family firm from Siliguri, at the foot of the Darjeeling hills.','50% 55%',680) + f"""
<section style="{WRAP};max-width:1000px;padding-top:130px;padding-bottom:70px;display:flex;flex-direction:column;align-items:center;gap:30px;text-align:center">
<img class="sr" src="{img('emblem')}" alt="The Firefighter emblem" style="height:150px;width:auto">
<h2 class="sr" style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(36px,4vw,56px);line-height:1.18">Some names are earned on site, one job at a time. <em>Firefighter</em> is one of them.</h2>
</section>
<section style="{WRAP};max-width:1120px;padding-bottom:120px">{tlh}</section>
<section style="display:flex;flex-wrap:wrap;align-items:stretch;background:{FOREST};color:{CREAM}">
<div style="flex:1 1 560px;min-height:760px;position:relative;overflow:hidden"><img class="zi" src="{img('teahill')}" alt="Tea garden on a hill near Darjeeling" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
<div class="sr" style="flex:1 1 480px;display:flex;flex-direction:column;justify-content:center;gap:26px;padding:90px 80px">
<p style="{EYEBROW};color:#F0A27A">Why the hills</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(38px,3.8vw,54px);line-height:1.1">Siliguri is the gateway to Darjeeling, Sikkim and the North-East.</h2>
<p style="margin:0;font-size:18px;line-height:1.75;color:#D9D2BE">Working from the foot of the hills taught us to plan for long supply lines, hard terrain and monsoon seasons — and to finish the job anyway. That same discipline now travels with us to sites across India.</p>
</div>
</section>
<section style="background:{PAPER2};padding:130px 0">
<div style="{WRAP};display:flex;flex-direction:column;gap:52px">
<div class="sr" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW}">How we work</p><h2 style="{H2}">What our clients can count on.</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px">{valh}</div>
</div>
</section>
""" + cta() + footer() + tail(5395)

# ---------------- CONTACT ----------------
def contact():
    inp = f"font-family:Jost,sans-serif;font-size:17px;padding:16px 18px;border:1px solid #DDD7CC;border-radius:14px;background:#FFFFFF;color:{INK}"
    f = lambda id, label, typ='text', ph='': f'<div style="display:flex;flex-direction:column;gap:10px"><label for="{id}" style="{CAPS};font-size:11px;color:{MUTED}">{label}</label><input id="{id}" type="{typ}" placeholder="{ph}" style="{inp}"></div>'
    opts = ''.join(f'<option>{s[0]}</option>' for s in SERVICES) + '<option>Something else</option>'
    info = lambda lab, val: f'<div style="display:flex;flex-direction:column;gap:8px"><span style="{CAPS};font-size:11px;color:#B9B2A5">{lab}</span><span style="font-family:{SERIF};font-weight:500;font-size:26px;line-height:1.35">{val}</span></div>'
    return HEAD.replace('{title}','Firefighter — Contact') + topbar() + header('Contact') + page_hero('range','Contact','Plan a site survey.','Tell us about your building — we will come and see it.','50% 40%',520) + f"""
<section style="{WRAP};padding-top:110px;padding-bottom:140px;display:flex;flex-wrap:wrap;gap:56px;align-items:stretch">
<form class="sr" style="flex:1 1 600px;display:flex;flex-direction:column;gap:26px;padding:52px;background:{PAPER2};border-radius:28px">
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:48px">Write to us</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:22px 24px">
{f('name','Your name')}{f('company','Company')}{f('phone','Phone','tel')}{f('email','Email','email')}{f('site','Site location','text','e.g. Sevoke Road, Siliguri')}
<div style="display:flex;flex-direction:column;gap:10px"><label for="system" style="{CAPS};font-size:11px;color:{MUTED}">System needed</label><select id="system" style="{inp}">{opts}</select></div>
</div>
<div style="display:flex;flex-direction:column;gap:10px"><label for="msg" style="{CAPS};font-size:11px;color:{MUTED}">Tell us about the building</label><textarea id="msg" rows="5" style="{inp};resize:vertical"></textarea></div>
<button type="button" class="btn" style="align-self:flex-start;font-family:Jost,sans-serif;{CAPS};border:0;background:{RED};color:#FFFFFF;padding:18px 38px;border-radius:999px;cursor:pointer">Send enquiry</button>
</form>
<aside class="sr" style="flex:1 1 380px;background:{FOREST};color:{CREAM};padding:52px;border-radius:28px;display:flex;flex-direction:column;gap:34px">
<p style="{EYEBROW};color:#F0A27A">Office</p>
{info('Address','Avenue Road, Vishal Cinema Lane<br>Sevoke Road, Siliguri 734001<br>West Bengal, India')}
{info('Phone','+91 98002 22888<br>+91 97339 13000')}
{info('Email','info@firefighter.co.in')}
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:auto">
<a href="https://www.google.com/maps/search/?api=1&amp;query=Vishal+Cinema+Sevoke+Road+Siliguri" class="ghost" style="text-decoration:none;{CAPS};font-size:11.5px;border:1px solid rgba(243,233,207,.7);padding:13px 22px;border-radius:999px">Google Maps</a>
<a href="https://wa.me/919800222888" class="ghost" style="text-decoration:none;{CAPS};font-size:11.5px;border:1px solid rgba(243,233,207,.7);padding:13px 22px;border-radius:999px">WhatsApp</a>
</div>
</aside>
</section>
""" + footer() + tail(2100)

pages = {'Main.dc.html':home(),'Services.dc.html':services(),'Projects.dc.html':projects(),'Story.dc.html':story(),'Contact.dc.html':contact()}
for n,s in pages.items():
    open(OUT+n,'w').write(s); print(n, len(s))
