import math, random, sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else '/mnt/user-data/outputs/artifacts/ded0d34d-c6f1-4172-ab45-c4ebf4d48829/project/'
B = {
 'logo':'2dcd27cacee3c10297c7dd2479eaab58','emblem':'6d3bdb1142faf49fb7e8f7bf5df1983a','hero':'d0446882c6ee07436a4841b625051ba8','range':'86cafc7ac10fe4ff7c7427ddfe4a82c6',
 'sprinkler':'15d44192611b3b1c2f6a675abeb658ea','valve':'eaf7bb7265153a1ffb4527f4925350d2','pump':'160ac7a7fe3ae86f0cf43566ddf8ae78',
 'hydrant':'6b689102749ab6a3367afc8fb27382ec','teahill':'c4a3ddee69e4bf6f19cead56b38066f3','construction':'2388ab5d13a793859149bb2e4736572b',
 'bell':'b453b821a4c36c81aec8278307671a12','doors':'deb4511f6a9cdd47e0f8340878200325','blueprints':'ab5ef7928be1ba48714d0138349e8d4c',
 'engineer':'94d783a2979a75d3840fee35c375bd88','hvac':'472c4c6a9068891045e3d89fc72f23da','steel':'60436b6d92e4a28a8c0942a75d436e36',
 'pickers':'b034a53e8113a8aeee5c3106b159b078','court':'aa05b3d00252a68a87ec7617b1654779','aerospace':'aca66b2df2ae73c619cb2e28979d5b98',
 'campus':'70c1e0120059f7ef929a42b92edf1b82','refinery':'7196865410fb8dc5657b0a37343c8eb3','silos':'dbe211126556b476bc0da98358b076be',
 'callpoint':'76b05ee62317a7c3b5278dec8cac288e','elv':'b863f866c907f35bfa125c047132165d','hillhotel':'3c854889e61de763c7476cd1cbe0a62e',
 'warehouse':'a48a3afb1abadb2fcfb5d5668bb21e1f','manifold':'de322cf4f430337b0189eaa8a17bd0f8'}
TOPO_L, TOPO_D, GRAIN = '145b9a0050ed3141db19d56a2b632c8b', '053f108d2bc632f8e9d7c1fffeb3326a', 'b4c7b63f891155a12714bc6a5b4ef02a'
def img(k): return '/_blob/' + B[k]

PAPER, PAPER2, INK, BODY, MUTED, RED, ORANGE, FOREST, CHAR, CREAM, PEACH = '#FAF9F6', '#F1EEE8', '#121212', '#3A3631', '#736C62', '#B00000', '#E04000', '#0F2A19', '#14110F', '#F3E9CF', '#F0A27A'
SERIF = "'Cormorant Garamond',serif"
CAPS = "font-size:12px;font-weight:500;letter-spacing:2.6px;text-transform:uppercase"
EYEBROW = f"margin:0;{CAPS};letter-spacing:4px;color:{RED}"
H2 = f"margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(40px,4.4vw,64px);line-height:1.05;letter-spacing:-.5px"
P = f"margin:0;font-size:18px;line-height:1.7;color:{BODY}"
WRAP = "max-width:1320px;margin:0 auto;padding-left:40px;padding-right:40px"

CSS = """body{margin:0}a{color:inherit}a:hover{color:#B00000}
@property --n{syntax:'<integer>';initial-value:0;inherits:false}
@keyframes marquee{to{transform:translateX(-50%)}}@keyframes kenburns{from{transform:scale(1.14)}}@keyframes rise{from{opacity:0;transform:translateY(46px)}}@keyframes dim{from{opacity:.1;filter:blur(3px)}}@keyframes reveal{from{clip-path:inset(18% 0 0 0 round 28px);transform:scale(1.06)}}@keyframes count{from{--n:0}}@keyframes spin{to{transform:rotate(360deg)}}@keyframes sheen{from{transform:translateX(-60%)}to{transform:translateX(160%)}}
.cnt{counter-reset:n var(--n)}.cnt::after{content:counter(n)}
.track{animation:marquee 64s linear infinite}.kb{animation:kenburns 18s cubic-bezier(.2,.6,.2,1) both}.in{animation:rise 1.4s cubic-bezier(.16,.8,.2,1) both}.d1{animation-delay:.2s}.d2{animation-delay:.45s}.d3{animation-delay:.7s}.ring{animation:spin 70s linear infinite}
.go[data-rv="up"]{animation:rise 1.15s cubic-bezier(.16,.8,.2,1) both}.go[data-rv="img"]{animation:reveal 1.5s cubic-bezier(.16,.8,.2,1) both}.go .wd{animation:dim 1.1s ease both}.go .cnt{animation:count 2.2s cubic-bezier(.2,.7,.2,1) both}
.simg{opacity:0;transition:opacity .9s ease,transform 1.6s ease;transform:scale(1.04)}.simg.show{opacity:1;transform:scale(1)}
.tx-forest{background:url(/_blob/145b9a0050ed3141db19d56a2b632c8b) center/cover,radial-gradient(1100px 600px at 85% 0%,rgba(224,64,0,.16),transparent 62%),radial-gradient(900px 600px at 0% 100%,rgba(243,233,207,.07),transparent 60%),#0F2A19}
.tx-char{background:url(/_blob/145b9a0050ed3141db19d56a2b632c8b) center/cover,radial-gradient(900px 520px at 50% 110%,rgba(224,64,0,.28),transparent 65%),radial-gradient(700px 400px at 10% 0%,rgba(176,0,0,.14),transparent 60%),#14110F}
.tx-paper{background:url(/_blob/053f108d2bc632f8e9d7c1fffeb3326a) center/cover,radial-gradient(1000px 520px at 100% 0%,rgba(224,64,0,.06),transparent 60%),#FAF9F6}
.tx-paper2{background:url(/_blob/053f108d2bc632f8e9d7c1fffeb3326a) center/cover,radial-gradient(900px 520px at 0% 0%,rgba(15,42,25,.06),transparent 60%),#F1EEE8}
.grain{position:relative;isolation:isolate}.grain::after{content:"";position:absolute;inset:0;background:url(/_blob/b4c7b63f891155a12714bc6a5b4ef02a);opacity:.55;mix-blend-mode:overlay;pointer-events:none;z-index:-1}
.glass{background:linear-gradient(135deg,rgba(255,255,255,.10),rgba(255,255,255,.03));border:1px solid rgba(243,233,207,.16);backdrop-filter:blur(8px)}
.lift{transition:transform .6s cubic-bezier(.2,.7,.2,1)}.lift:hover{transform:translateY(-6px)}.lift img{transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}.lift:hover img{transform:scale(1.05)}
.ul{text-decoration:none;background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;padding-bottom:5px;transition:background-size .5s}.ul:hover{background-size:100% 1px}
.btn{transition:background-color .3s,transform .3s}.btn:hover{background-color:#8A0000;color:#FFFFFF;transform:translateY(-2px)}.ghost{transition:background-color .3s,color .3s}.ghost:hover{background-color:#FBF8F2;color:#121212}.srow:hover{color:#B00000}
.ptrack{scroll-snap-type:x mandatory;scrollbar-width:none}.ptrack::-webkit-scrollbar{display:none}.ptrack>*{scroll-snap-align:start}
.steps{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:18px}@media (max-width:980px){.steps{grid-template-columns:repeat(2,minmax(0,1fr))}}
.tile{transition:background-color .4s,color .4s}.tile:hover{background-color:#0F2A19;color:#F3E9CF}
@media (prefers-reduced-motion: reduce){.track,.kb,.in,.ring,.go[data-rv],.go .wd,.go .cnt{animation:none}.simg,.lift,.lift img,.ul,.btn,.ghost,.tile{transition:none}}"""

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
""" + CSS + """
</style>
</helmet>
<div style="background:#FAF9F6;color:#121212;font-family:Jost,system-ui,sans-serif;font-weight:400">
"""

SCRIPT = """<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":%d}}'>
class Component extends DCLogic {
  componentDidMount() {
    const d = document;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const els = Array.prototype.slice.call(d.querySelectorAll('[data-rv]'));
    if (!reduce && 'IntersectionObserver' in window) {
      this.io = new IntersectionObserver((entries) => {
        entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('go'); this.io.unobserve(en.target); } });
      }, { rootMargin: '0px 0px 6%% 0px', threshold: 0 });
      els.forEach((e) => this.io.observe(e));
    }
    const blocks = Array.prototype.slice.call(d.querySelectorAll('[data-sb]'));
    const imgs = Array.prototype.slice.call(d.querySelectorAll('[data-si]'));
    if (blocks.length && 'IntersectionObserver' in window) {
      this.io2 = new IntersectionObserver((entries) => {
        entries.forEach((en) => {
          if (en.isIntersecting) {
            const k = en.target.getAttribute('data-sb');
            imgs.forEach((im) => im.classList.toggle('show', im.getAttribute('data-si') === k));
          }
        });
      }, { rootMargin: '-45%% 0px -45%% 0px', threshold: 0 });
      blocks.forEach((b) => this.io2.observe(b));
    }
  }
  componentWillUnmount() { if (this.io) this.io.disconnect(); if (this.io2) this.io2.disconnect(); }
  slide(dir) {
    const t = document.getElementById('ptrack');
    if (!t) return;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    t.scrollBy({ left: dir * 476, behavior: reduce ? 'auto' : 'smooth' });
  }
  renderVals() { return { prev: () => this.slide(-1), next: () => this.slide(1) }; }
}
</script>
</body>
</html>
"""
def tail(h): return SCRIPT % h

def _mix(a, b, t):
    a=[int(a[i:i+2],16) for i in (1,3,5)]; b=[int(b[i:i+2],16) for i in (1,3,5)]
    return '#%02X%02X%02X' % tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def ridge_svg(seed, sky, where='top', h=120, dark=None):
    dark = dark or FOREST
    r = random.Random(seed)
    def line(base, amp, peaks, s):
        pts = []
        for i in range(0, 1441, 24):
            x = i / 1440
            y = base + amp*0.35*math.sin(x*7+s) + amp*0.2*math.sin(x*17+s*2)
            for px, ph, pw in peaks: y -= ph*math.exp(-((x-px)**2)/(2*pw*pw))
            y += r.uniform(-2.5, 2.5); pts.append((i, max(4, min(h-4, y))))
        return pts
    back = line(h*0.5, 24, [(0.28, 30, 0.06), (0.8, 26, 0.07)], seed)
    front = line(h*0.78, 22, [(0.6, 52, 0.05), (0.68, 38, 0.04), (0.16, 20, 0.08)], seed+3)
    hi = [(x, min(b, f)) for (x, b), (_, f) in zip(back, front)]
    fy = lambda y: round(y, 1) if where == 'top' else round(h - y, 1)
    edge = 0 if where == 'top' else h
    sky_path = f'M0,{edge} L1440,{edge} ' + ' '.join(f'L{x},{fy(y)}' for x, y in reversed(hi)) + ' Z'
    band = ' '.join(f'L{x},{fy(y)}' for x, y in hi) + ' ' + ' '.join(f'L{x},{fy(y)}' for x, y in reversed(front))
    band_path = 'M' + band[1:] + ' Z'
    pos = 'top:-1px' if where == 'top' else 'bottom:-1px'
    return f'<svg aria-hidden="true" viewBox="0 0 1440 {h}" preserveAspectRatio="none" style="position:absolute;left:0;{pos};width:100%;height:{h+1}px;z-index:1;pointer-events:none"><path d="{band_path}" fill="{_mix(dark, sky, .2)}"></path><path d="{sky_path}" fill="{sky}"></path></svg>'

def topbar():
    return f"""<div style="background:{FOREST};color:{CREAM};font-size:11.5px;letter-spacing:2px;text-transform:uppercase;display:flex;justify-content:center;gap:24px;flex-wrap:wrap;padding:10px 24px;text-align:center">
<span>Formerly Torrential Ceaseflame Pvt. Ltd.</span><span aria-hidden="true" style="opacity:.5">|</span><span>Fire protection since 1998</span><span aria-hidden="true" style="opacity:.5">|</span><a href="tel:+919800222888" style="text-decoration:none">+91 98002 22888</a><span aria-hidden="true" style="opacity:.5">|</span><a href="mailto:info@firefighter.co.in" style="text-decoration:none;text-transform:none;letter-spacing:1px">info@firefighter.co.in</a>
</div>
<div style="height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></div>
"""

NAV = [('Services','Services.dc.html'),('Sectors','Sectors.dc.html'),('Projects','Projects.dc.html'),('Our Story','Story.dc.html'),('Contact','Contact.dc.html')]
def header(active=''):
    links = ''.join(f'<a href="{h}" class="ul" style="{"color:"+RED+";background-size:100% 1px;" if n==active else ""}">{n}</a>' for n,h in NAV)
    return f"""<header style="position:sticky;top:0;z-index:30;background:rgba(250,249,246,.86);backdrop-filter:saturate(1.4) blur(18px);box-shadow:0 1px 0 rgba(18,18,18,.06)">
<div style="{WRAP};padding-top:12px;padding-bottom:12px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap">
<a href="Main.dc.html" aria-label="Firefighter Automation Pvt. Ltd. — home" style="display:block;line-height:0"><img src="{img('logo')}" alt="Firefighter Automation Pvt. Ltd. — The Power to Fight Fire" style="height:72px;width:auto"></a>
<nav aria-label="Main" style="display:flex;align-items:center;gap:34px;flex-wrap:wrap;{CAPS};font-size:12.5px">
{links}
<a href="Contact.dc.html" class="btn" style="text-decoration:none;background:{RED};color:#FFFFFF;padding:14px 24px;border-radius:999px">Request a Survey</a>
</nav>
</div>
</header>
"""

def page_hero(photo, eyebrow, title, sub, pos='50% 50%', h=600):
    return f"""<section style="position:relative;height:{h}px;overflow:hidden;background:#1A1714">
<img class="kb" src="{img(photo)}" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,12,10,.3) 0%,rgba(14,12,10,.28) 40%,rgba(14,12,10,.74) 100%)"></div>
<div style="position:absolute;left:0;right:0;bottom:84px;display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center;color:#FBF8F2;padding:0 24px;text-shadow:0 2px 24px rgba(0,0,0,.35)">
<p class="in" style="margin:0;{CAPS};letter-spacing:5px">{eyebrow}</p>
<h1 class="in d1" style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(48px,6vw,88px);line-height:1;letter-spacing:-.5px">{title}</h1>
<p class="in d2" style="margin:0;font-family:{SERIF};font-style:italic;font-size:24px;max-width:720px;line-height:1.4">{sub}</p>
</div>
</section>
"""

def cta():
    return f"""<section style="position:relative;height:680px;overflow:hidden;background:#1F2A33">
<img class="kb" src="{img('range')}" alt="The Kanchenjunga range above layered blue hills" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,18,24,.3) 0%,rgba(14,18,24,.34) 40%,rgba(14,18,24,.55) 100%)"></div>
<div data-rv="up" style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;text-align:center;color:#FBF8F2;padding:0 24px">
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
    col = f"display:flex;flex-direction:column;gap:10px;font-size:15px;line-height:1.7;color:#D8D2C6"
    lab = f"{CAPS};font-size:11.5px;color:{PEACH};margin-bottom:6px"
    links = ''.join(f'<a href="{h}" style="text-decoration:none">{n}</a>' for n,h in NAV)
    return f"""<div style="height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></div>
<footer class="tx-forest grain" style="color:{CREAM}">
<div style="{WRAP};padding-top:90px;padding-bottom:40px;display:flex;flex-direction:column;gap:60px">
<div style="display:flex;flex-wrap:wrap;gap:56px;justify-content:space-between;align-items:flex-start">
<div style="display:flex;gap:26px;align-items:center;flex:1 1 380px">
<img src="{img('emblem')}" alt="Firefighter emblem" style="height:128px;width:auto">
<p style="margin:0;font-size:15px;line-height:1.7;color:#D8D2C6"><span style="font-family:{SERIF};font-size:28px;color:{CREAM}">Firefighter Automation Pvt. Ltd.</span><br>Formerly Torrential Ceaseflame Pvt. Ltd.<br>Fire protection engineers since 1998</p>
</div>
<div style="{col};flex:0 1 250px"><span style="{lab}">Office</span><span>Avenue Road, Vishal Cinema Lane<br>Sevoke Road, Siliguri 734001<br>Darjeeling District, West Bengal</span></div>
<div style="{col};flex:0 1 210px"><span style="{lab}">Reach us</span><a href="tel:+919800222888" style="text-decoration:none">+91 98002 22888</a><a href="tel:+919733913000" style="text-decoration:none">+91 97339 13000</a><a href="mailto:info@firefighter.co.in" style="text-decoration:none">info@firefighter.co.in</a></div>
<nav aria-label="Footer" style="{col};flex:0 1 170px"><span style="{lab}">Company</span>{links}</nav>
</div>
<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12.5px;color:#B9B2A5;border-top:1px solid rgba(243,233,207,.14);padding-top:26px">
<span>© 2026 Firefighter Automation Pvt. Ltd. All rights reserved.</span><span style="letter-spacing:3px;text-transform:uppercase">The Power to Fight Fire</span>
</div>
</div>
</footer>
</div>
</x-dc>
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
 ('court','Jalpaiguri, West Bengal','Government','Circuit Bench of the Calcutta High Court','Cemindia (ITD Cementation)','Supply, installation, testing and commissioning of the fire-fighting system for the new court complex.'),
 ('aerospace','Palam, New Delhi','Government','Aerospace Museum','Cemindia (ITD Cementation)','Fire protection and fire detection systems for a new national museum.'),
 ('construction','Guwahati, Assam','Healthcare','MMCH Kalapahar Medical College','Larsen &amp; Toubro','Sprinkler system and fire-protection pipework for a medical college campus under construction.'),
 ('campus','Ranchi, Jharkhand','Education','Amity University','Shapoorji Pallonji','Fire-fighting system installed and Fire NOC obtained within the stipulated timeline.'),
 ('refinery','Paradeep, Odisha · Haldia, West Bengal','Industrial','Adani Wilmar Refineries','Adani Wilmar','Fire protection for two refineries — the Paradeep Fire NOC came 25 days ahead of schedule.'),
 ('silos','Bihar · West Bengal · Uttar Pradesh','Warehousing','Grain Silo Projects','Adani Agri Logistics','Fire protection for silo complexes at Kishanganj, Araria, Malda, Sultanpur and Raebareli.'),
 ('hillhotel','Guwahati, Assam','Government','Convention Centre &amp; State Guest House','Shapoorji Pallonji','Supply, installation, testing, commissioning and handover of the fire-fighting works.'),
 ('bell','Fulbari, West Bengal · Nagpur, Maharashtra','Food processing','Bisk Farm Plants','SAJ Food Products','Fire protection and detection at Fulbari; addressable fire detection on a Morley DXc4 panel at Nagpur.'),
 ('doors','Siliguri, West Bengal','Healthcare','Manipal Hospitals','Manipal Hospitals','Fire-rated door and panic-bar works.'),
]

QUOTES = [
 ('Completing the project and obtaining Fire NOC from Govt. of Odisha 25 days ahead of the stipulated timeline is a clear reflection of your organization’s commitment to excellence.','Sr. Manager Procurement, Adani Wilmar Ltd.','Paradeep refinery · 2024'),
 ('Your contribution has played a pivotal role towards on time completion of the project and obtaining Fire NOC … within the stipulated timeline.','Asst. General Manager &amp; Project Head, Shapoorji Pallonji','Amity University, Ranchi · 2024'),
 ('From the project’s inception to its conclusion, your team’s professionalism, meticulous planning, and unwavering adherence to quality standards have left a lasting and positive impression on us.','Sr. Manager Procurement, Adani Wilmar Ltd.','Haldia Unit-2 · 2024'),
 ('Handed over the entire project within the stipulated given time frame to our satisfaction.','Principal contractor','East Central Railway Workshop, Harnaut · 2010'),
]

SECTORS = [
 ('Government &amp; Public Buildings','court','Courts, museums, guest houses and public works — built to the letter of the code and inspected accordingly.','Calcutta High Court Circuit Bench · Aerospace Museum, Delhi · State Guest House, Guwahati'),
 ('Healthcare &amp; Pharma','construction','Hospitals and pharma plants, where a fire system has to protect people who cannot easily leave.','MMCH Guwahati · Manipal Hospitals · Sun Pharma · Cipla'),
 ('Industrial Manufacturing','refinery','Refineries, process plants and heavy industry — high hazard, high flow, no shortcuts.','Adani Wilmar refineries · Shyam Group'),
 ('Food Processing','bell','Plants that run around the clock, where detection must catch a fire before it stops a line.','Bisk Farm plants at Fulbari and Nagpur'),
 ('Warehouses &amp; Logistics','silos','Silos, godowns and logistics parks — large volumes, long pipe runs, high storage.','Adani Agri Logistics silos · Aparna Packaging'),
 ('Universities &amp; Colleges','campus','Campuses with hostels, labs and auditoriums, each with its own fire risk.','Amity University, Ranchi'),
 ('Hotels &amp; Hospitality','hillhotel','Guests who do not know the building — so detection, alarms and exits must be flawless.','Summit Hotels &amp; Resorts'),
 ('Residential Developments','warehouse','Towers and townships, from wet risers to hose reels on every floor.','Shyam Sel &amp; Power residential, Raniganj · Godrej Properties'),
 ('Infrastructure Projects','steel','Railway workshops and large infrastructure, delivered under principal contractors and third-party inspection.','East Central Railway workshop, Harnaut'),
 ('Commercial Buildings','elv','Malls, showrooms and mixed-use blocks — fire, electrical and ELV under one contract.',''),
 ('Corporate Offices','engineer','Offices where detection, CCTV and access control have to work together.',''),
 ('Educational Institutions','pickers','Schools and institutes that need safe, compliant buildings for children and staff.',''),
]

STATES = ['Delhi','West Bengal','Odisha','Jharkhand','Bihar','Sikkim','Assam','Uttar Pradesh','Maharashtra']

def pcard(p, w=None, dark=False):
    photo, where, sector, name, client, desc = p
    width = f"flex:0 0 {w}px;" if w else ''
    sub = '#B9B2A5' if dark else MUTED
    body = '#D8D2C6' if dark else BODY
    return f"""<a href="Projects.dc.html" class="lift" style="{width}text-decoration:none;display:flex;flex-direction:column;gap:16px;border-radius:22px">
<span style="display:block;overflow:hidden;border-radius:22px;aspect-ratio:4/3"><img src="{img(photo)}" alt="{name}" style="display:block;width:100%;height:100%;object-fit:cover"></span>
<span style="{CAPS};font-size:11px;color:{PEACH if dark else RED};padding:0 4px">{sector} · {where}</span>
<span style="font-family:{SERIF};font-weight:500;font-size:30px;line-height:1.1;padding:0 4px">{name}</span>
<span style="font-size:15.5px;line-height:1.6;color:{body};padding:0 4px">{desc}</span>
<span style="font-size:13px;color:{sub};padding:0 4px">Client: {client}</span>
</a>"""

def stat(n, plus, label):
    num = f'<span class="cnt" style="--n:{n}" aria-hidden="true"></span>' if isinstance(n, int) else f'<span>{n}</span>'
    return f'<div style="display:flex;flex-direction:column;gap:12px;align-items:center"><span role="img" aria-label="{n}{plus} {label}" style="font-family:{SERIF};font-weight:500;font-size:clamp(64px,7vw,108px);line-height:.9;font-variant-numeric:lining-nums;color:{CREAM}">{num}<span style="color:{PEACH}">{plus}</span></span><span style="{CAPS};font-size:11.5px;color:#C9C2B4">{label}</span></div>'

def quote_card(q, dark=False):
    bg = 'class="glass" ' if dark else ''
    st = f"background:{PAPER};" if not dark else ''
    return f"""<figure {bg}data-rv="up" style="margin:0;flex:1 1 360px;display:flex;flex-direction:column;gap:22px;padding:44px 40px;{st}border-radius:28px">
<span aria-hidden="true" style="font-family:{SERIF};font-size:100px;line-height:.4;color:{PEACH if dark else RED};height:36px">“</span>
<blockquote style="margin:0;font-family:{SERIF};font-weight:500;font-size:26px;line-height:1.32">{q[0]}</blockquote>
<figcaption style="{CAPS};font-size:11px;color:{'#C9C2B4' if dark else MUTED};line-height:1.8;margin-top:auto">{q[1]}<br>{q[2]}</figcaption>
</figure>"""

def carousel(dark=True, title='Courts, refineries, hospitals, campuses.', eyebrow='Selected work'):
    cards = ''.join(pcard(p, 440, dark) for p in PROJECTS)
    arrow = lambda d, lab, fn: f'<button type="button" aria-label="{lab}" onClick="{{{{{fn}}}}}" class="ghost" style="width:56px;height:56px;border-radius:999px;border:1px solid rgba(243,233,207,.5);background:transparent;color:{CREAM};display:flex;align-items:center;justify-content:center;cursor:pointer"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="{d}"></path></svg></button>'
    return f"""<section class="tx-forest grain" style="color:#FBF8F2;padding:190px 0 190px;position:relative;overflow:hidden">
{ridge_svg(11, PAPER, 'top')}
<div style="{WRAP};display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap;margin-bottom:56px;position:relative;z-index:2">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW};color:{PEACH}">{eyebrow}</p><h2 style="{H2}">{title}</h2></div>
<div style="display:flex;gap:12px;align-items:center">{arrow('M15 5l-7 7 7 7','Previous projects','prev')}{arrow('M9 5l7 7-7 7','Next projects','next')}<a href="Projects.dc.html" class="ul" style="{CAPS};margin-left:14px">All projects →</a></div>
</div>
<div id="ptrack" class="ptrack" tabindex="0" aria-label="Projects, scroll sideways" style="display:flex;gap:36px;overflow-x:auto;padding:0 40px 10px max(40px,calc((100% - 1240px) / 2));position:relative;z-index:2">{cards}<span aria-hidden="true" style="flex:0 0 4px"></span></div>
{ridge_svg(12, PAPER, 'bottom')}
</section>"""

# ---------------- HOME ----------------
def home():
    statement = "Since 1998, a family firm from the foot of the Darjeeling hills has kept fire where it belongs — in hospitals, refineries, courts and campuses across nine states."
    words = statement.split(' ')
    wspans = ' '.join(f'<span class="wd" style="display:inline-block;animation-delay:{i*0.055:.2f}s">{w}</span>' for i,w in enumerate(words))
    ring = "THE POWER TO FIGHT FIRE · SINCE 1998 · SILIGURI · DARJEELING · "
    imgs = ''.join(f'<img class="simg{" show" if i==0 else ""}" data-si="{i}" src="{img(s[1])}" alt="{s[0]}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">' for i,s in enumerate(SERVICES))
    blocks = ''.join(f"""<a href="Services.dc.html" data-sb="{i}" class="srow" style="text-decoration:none;display:flex;flex-direction:column;gap:14px;min-height:300px;justify-content:center;padding:20px 0">
<span style="font-family:{SERIF};font-size:22px;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span>
<span style="font-family:{SERIF};font-weight:500;font-size:clamp(34px,3.4vw,50px);line-height:1.05">{s[0]}</span>
<span style="font-size:17px;line-height:1.65;color:{BODY};max-width:460px">{s[2]}</span>
<span style="font-size:14px;line-height:1.7;color:{MUTED};max-width:460px">{' · '.join(s[3][:4])}</span>
</a>""" for i,s in enumerate(SERVICES))
    split = lambda photo, alt, title, sub, btn, href, pos: f"""<a href="{href}" style="flex:1 1 560px;height:720px;position:relative;overflow:hidden;text-decoration:none;color:#FBF8F2;display:block">
<img class="kb" src="{img(photo)}" alt="{alt}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}">
<span style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,12,10,0) 35%,rgba(14,12,10,.75) 100%)"></span>
<span data-rv="up" style="position:absolute;left:0;right:0;bottom:64px;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;padding:0 32px">
<span style="font-family:{SERIF};font-weight:500;font-size:60px;line-height:1">{title}</span>
<span style="font-size:16px;opacity:.92;max-width:420px">{sub}</span>
<span class="ghost" style="{CAPS};font-size:11.5px;border:1px solid rgba(251,248,242,.85);padding:12px 24px;border-radius:999px;margin-top:6px">{btn}</span>
</span>
</a>"""
    steps = [('Survey','We walk the site, read the drawings and note what the authority will ask for.'),('Design','Layouts and hydraulic calculations to NBC and BIS.'),('Supply','Approved makes, sourced and tracked to site.'),('Install','Our own supervisors on every site, every day.'),('Commission','Pressure-tested, witnessed and handed over with the Fire NOC file.'),('Maintain','AMC visits, testing and spares long after handover.')]
    stepsh = ''.join(f'<div data-rv="up" style="display:flex;flex-direction:column;gap:12px;padding:30px 24px;background:rgba(255,255,255,.72);border-radius:22px;box-shadow:0 1px 0 rgba(18,18,18,.04);animation-delay:{i*0.08:.2f}s"><span style="font-family:{SERIF};font-size:54px;line-height:1;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span><span style="font-family:{SERIF};font-weight:500;font-size:27px">{t}</span><span style="font-size:14.5px;line-height:1.6;color:{BODY}">{d}</span></div>' for i,(t,d) in enumerate(steps))
    tiles = ''.join(f'<a href="Sectors.dc.html" class="tile" data-rv="up" style="text-decoration:none;display:flex;flex-direction:column;gap:10px;padding:28px 26px;border-radius:22px;background:rgba(255,255,255,.66);min-height:150px;animation-delay:{(i%4)*0.07:.2f}s"><span style="font-family:{SERIF};font-size:18px;color:{RED};font-variant-numeric:lining-nums">{i+1:02d}</span><span style="font-family:{SERIF};font-weight:500;font-size:26px;line-height:1.12">{s[0]}</span><span style="font-size:13.5px;line-height:1.6;opacity:.75">{s[3] or "&#160;"}</span></a>' for i,s in enumerate(SECTORS))
    why = [('One contract, every system','Fire protection, detection, electrical, ELV and plumbing from a single accountable team.'),('Code first','Every job designed and executed to NBC, BIS and State Fire &amp; Emergency Services rules.'),('Fire NOC, handled','We prepare the drawings and documents, liaise with the authority and see the NOC through.'),('Our own people on site','Supervisors and engineers who answer for the work — not a chain of subcontractors.'),('Proven with the best','Work for L&amp;T, Shapoorji Pallonji, Adani Wilmar, Cemindia and more.'),('There after handover','AMC, testing, retrofit and spares, so systems stay ready.')]
    whyh = ''.join(f'<div data-rv="up" style="display:flex;gap:22px;align-items:flex-start;padding:30px 0;border-top:1px solid rgba(243,233,207,.14);animation-delay:{(i%2)*0.1:.2f}s"><span style="font-family:{SERIF};font-size:44px;line-height:.9;color:{PEACH};font-variant-numeric:lining-nums;min-width:58px">0{i+1}</span><div style="display:flex;flex-direction:column;gap:8px"><span style="font-family:{SERIF};font-weight:500;font-size:30px;line-height:1.1;color:{CREAM}">{t}</span><span style="font-size:16px;line-height:1.65;color:#D8D2C6">{d}</span></div></div>' for i,(t,d) in enumerate(why))
    states = ''.join(f'<span data-rv="up" style="display:inline-flex;align-items:center;gap:16px;animation-delay:{i*0.06:.2f}s"><span aria-hidden="true" style="width:9px;height:9px;border-radius:50%;background:{RED};box-shadow:0 0 0 6px rgba(176,0,0,.12)"></span>{s}</span>' for i,s in enumerate(STATES))
    quotes3 = ''.join(quote_card(q) for q in QUOTES[:3])
    return HEAD.replace('{title}','Firefighter — Home') + topbar() + header() + f"""
<section style="position:relative;height:880px;overflow:hidden;background:#1A1714">
<img class="kb" src="{img('hero')}" alt="Kanchenjunga at first light, seen from the Darjeeling hills" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%">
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
<section class="tx-paper" style="padding:110px 0 220px">
<div style="{WRAP};display:flex;flex-direction:column;align-items:center;gap:60px;text-align:center">
<div style="position:relative;width:310px;height:310px;display:flex;align-items:center;justify-content:center">
<svg class="ring" viewBox="0 0 300 300" aria-hidden="true" style="position:absolute;inset:0;width:310px;height:310px">
<defs><path id="ring" d="M150,150 m-128,0 a128,128 0 1,1 256,0 a128,128 0 1,1 -256,0"></path></defs>
<text style="font-family:Jost,sans-serif;font-size:15px;font-weight:500;letter-spacing:5.2px;fill:{RED}"><textPath href="#ring">{ring}</textPath></text>
</svg>
<img src="{img('emblem')}" alt="The Firefighter emblem" style="height:196px;width:auto;position:relative">
</div>
<p data-rv="words" style="margin:0;max-width:1100px;font-family:{SERIF};font-weight:500;font-size:clamp(36px,4.2vw,60px);line-height:1.18;letter-spacing:-.3px">{wspans}</p>
<a href="Story.dc.html" class="ul" style="{CAPS};color:{RED}">Read our story</a>
</div>
</section>

<section class="tx-char grain" data-rv="count" style="color:{CREAM};position:relative">
{ridge_svg(5, PAPER, 'top', dark=CHAR)}
<div style="{WRAP};padding-top:200px;padding-bottom:210px;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:48px;text-align:center;position:relative;z-index:2">
{stat('1998','','Founded')}{stat(150,'+','Projects delivered')}{stat(9,'','States worked in')}{stat(12,'','Sectors served')}
</div>
{ridge_svg(6, PAPER, 'bottom', dark=CHAR)}
</section>

<section class="tx-paper" style="padding:110px 0 100px">
<div style="{WRAP};display:flex;flex-direction:column;gap:20px">
<p data-rv="up" style="{EYEBROW}">What we do</p>
<h2 data-rv="up" style="{H2};max-width:900px">Everything a building needs to stand up to fire.</h2>
</div>
<div style="{WRAP};display:flex;flex-wrap:wrap;gap:80px;align-items:flex-start;margin-top:40px">
<div style="flex:1 1 560px;position:sticky;top:130px;height:640px;border-radius:28px;overflow:hidden;background:#222;box-shadow:0 40px 80px -40px rgba(18,18,18,.45)">{imgs}</div>
<div style="flex:1 1 420px;display:flex;flex-direction:column">{blocks}</div>
</div>
</section>

{carousel()}

<section class="tx-paper2" style="padding:120px 0 130px">
<div style="{WRAP};display:flex;flex-direction:column;gap:52px">
<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap"><div data-rv="up" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW}">Sectors</p><h2 style="{H2}">Twelve sectors, one standard.</h2></div><a href="Sectors.dc.html" class="ul" style="{CAPS};color:{RED}">All sectors →</a></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:16px">{tiles}</div>
</div>
</section>

<section class="tx-paper" style="padding:130px 0 140px">
<div style="{WRAP};display:flex;flex-direction:column;gap:52px">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW}">In their words</p><h2 style="{H2}">Fire NOCs on time — and ahead of it.</h2></div>
<div style="display:flex;flex-wrap:wrap;gap:24px;align-items:stretch">{quotes3}</div>
</div>
</section>

<section class="tx-forest grain" style="color:{CREAM};padding:200px 0 210px;position:relative">
{ridge_svg(21, PAPER, 'top')}
<div style="{WRAP};display:flex;flex-wrap:wrap;gap:72px;position:relative;z-index:2">
<div data-rv="up" style="flex:1 1 380px;display:flex;flex-direction:column;gap:22px;position:sticky;top:150px;align-self:flex-start">
<p style="{EYEBROW};color:{PEACH}">Why Firefighter</p>
<h2 style="{H2}">Twenty-eight years of being the contractor people call back.</h2>
<p style="margin:0;font-size:18px;line-height:1.7;color:#D8D2C6;max-width:460px">Large contractors hand us their fire scope because we finish it — drawings approved, systems tested, NOC in hand.</p>
</div>
<div style="flex:1 1 560px;display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));column-gap:44px">{whyh}</div>
</div>
{ridge_svg(22, PAPER2, 'bottom')}
</section>

<section class="tx-paper2" style="padding:120px 0 130px">
<div style="{WRAP};display:flex;flex-direction:column;gap:52px">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW}">How we work</p><h2 style="{H2}">From survey to handover — and after.</h2></div>
<div class="steps">{stepsh}</div>
</div>
</section>

<section style="display:flex;flex-wrap:wrap">
{split('sprinkler','Engineer installing sprinkler pipework at ceiling level','Built for Industry','Factories, refineries, silos and warehouses — protected end to end.','Our services','Services.dc.html','50% 50%')}
{split('teahill','Tea garden on a hill near Darjeeling','Rooted in the Hills','A family firm from Siliguri, gateway to Darjeeling and the North-East.','Our story','Story.dc.html','50% 50%')}
</section>

<section class="tx-paper" style="padding:130px 0 140px">
<div style="{WRAP};display:flex;flex-wrap:wrap;gap:64px;align-items:center">
<div data-rv="up" style="flex:1 1 420px;display:flex;flex-direction:column;gap:20px"><p style="{EYEBROW}">Where we work</p><h2 style="{H2}">Nine states and counting.</h2><p style="{P};max-width:480px">Based in Siliguri, with projects from Delhi to Assam — and the capability to take on work anywhere in India.</p></div>
<div style="flex:1 1 560px;display:flex;flex-wrap:wrap;gap:22px 40px;font-family:{SERIF};font-weight:500;font-size:clamp(28px,2.8vw,40px)">{states}</div>
</div>
</section>
""" + cta() + footer() + tail(8000)

# ---------------- SERVICES ----------------
FAQ = [
 ('Do you take on the full job, or installation only?','Both. We can handle supply, installation, testing and commissioning (SITC) as one contract, or installation, testing and commissioning (ITC) with materials supplied by the client.'),
 ('Will you help us get the Fire NOC?','Yes. We prepare the drawings and documents, liaise with the fire authorities and support the inspection. Clients have received their Fire NOCs on time — and at Paradeep, 25 days early.'),
 ('Which standards do you follow?','Every system is designed and executed to the National Building Code (NBC), BIS standards and the rules of the State Fire &amp; Emergency Services.'),
 ('Can you maintain a system someone else installed?','Yes. We evaluate existing systems, fix what is needed, and take them over under an annual maintenance contract — including retrofits and modernisation.'),
 ('Where do you work?','We have delivered projects in nine states — Delhi, West Bengal, Odisha, Jharkhand, Bihar, Sikkim, Assam, Uttar Pradesh and Maharashtra — and can take on work anywhere in India.'),
 ('Do you also do electrical, ELV and plumbing?','Yes. Many clients give us the full MEP package so that one accountable team coordinates every service.'),
]
def services():
    blocks = ''
    for i,(name,photo,desc,items) in enumerate(SERVICES):
        rev = 'row-reverse' if i % 2 else 'row'
        lis = ''.join(f'<li style="display:flex;gap:12px;align-items:baseline"><span aria-hidden="true" style="color:{RED};font-size:9px">◆</span><span>{x}</span></li>' for x in items)
        blocks += f"""<section id="s{i+1}" style="{WRAP};padding-top:70px;padding-bottom:70px;display:flex;flex-wrap:wrap;flex-direction:{rev};gap:88px;align-items:center">
<div data-rv="img" style="flex:1 1 560px;height:560px;position:relative;overflow:hidden;border-radius:28px;box-shadow:0 40px 80px -44px rgba(18,18,18,.45)"><img src="{img(photo)}" alt="{name}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div>
<div data-rv="up" style="flex:1 1 420px;display:flex;flex-direction:column;gap:22px">
<span style="font-family:{SERIF};font-size:24px;color:{RED};font-variant-numeric:lining-nums">0{i+1}</span>
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(38px,3.6vw,54px);line-height:1.05">{name}</h2>
<p style="{P}">{desc}</p>
<ul style="margin:4px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px 28px;font-size:16px;color:{INK}">{lis}</ul>
<a href="Contact.dc.html" class="ul" style="{CAPS};color:{RED};align-self:flex-start;margin-top:12px">Enquire about this</a>
</div>
</section>"""
    idx = ''.join(f'<a href="#s{i+1}" style="text-decoration:none;font-family:{SERIF};font-weight:500;font-size:20px;padding:11px 20px;border-radius:999px;background:rgba(255,255,255,.75);box-shadow:0 1px 0 rgba(18,18,18,.05)">{s[0]}</a>' for i,s in enumerate(SERVICES))
    faq = ''.join(f'<details data-rv="up" style="padding:28px 0;border-top:1px solid rgba(243,233,207,.16)"><summary style="cursor:pointer;font-family:{SERIF};font-weight:500;font-size:28px;line-height:1.2;color:{CREAM};list-style-position:outside">{q}</summary><p style="margin:16px 0 0;font-size:17px;line-height:1.75;color:#D8D2C6;max-width:760px">{a}</p></details>' for q,a in FAQ)
    return HEAD.replace('{title}','Firefighter — Services') + topbar() + header('Services') + page_hero('hydrant','Services','One contractor, every fire system.','Design, supply, installation, testing and upkeep — under one roof since 1998.','50% 55%') + f"""
<div class="tx-paper">
<section data-rv="up" style="{WRAP};max-width:1100px;padding-top:110px;padding-bottom:50px;display:flex;flex-direction:column;align-items:center;gap:30px;text-align:center">
<p style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(30px,3vw,42px);line-height:1.3">Most buildings need several fire systems working together. We deliver all of them — and the MEP around them — so you deal with one accountable team from first drawing to final handover.</p>
<p style="{P};color:{MUTED};font-size:16px">Every system is designed and executed to the National Building Code, BIS standards and State Fire &amp; Emergency Services rules.</p>
<nav aria-label="Services" style="display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:10px">{idx}</nav>
</section>
""" + blocks + f"""<div style="height:110px"></div></div>
<section class="tx-forest grain" style="color:{CREAM};padding:200px 0 200px;position:relative">
{ridge_svg(31, PAPER, 'top')}
<div style="{WRAP};max-width:1000px;display:flex;flex-direction:column;gap:30px;position:relative;z-index:2">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px;margin-bottom:10px"><p style="{EYEBROW};color:{PEACH}">Questions clients ask</p><h2 style="{H2}">Before you call us.</h2></div>
<div>{faq}</div>
</div>
</section>
""" + cta() + footer() + tail(8000)

# ---------------- SECTORS ----------------
def sectors():
    cards = ''.join(f"""<article data-rv="up" class="lift" style="display:flex;flex-direction:column;gap:16px;animation-delay:{(i%3)*0.08:.2f}s">
<span style="display:block;overflow:hidden;border-radius:22px;aspect-ratio:16/10;box-shadow:0 30px 60px -40px rgba(18,18,18,.5)"><img src="{img(s[1])}" alt="{s[0]}" style="display:block;width:100%;height:100%;object-fit:cover"></span>
<span style="font-family:{SERIF};font-size:18px;color:{RED};font-variant-numeric:lining-nums;padding:0 4px">{i+1:02d}</span>
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:32px;line-height:1.1;padding:0 4px">{s[0]}</h2>
<p style="margin:0;font-size:16px;line-height:1.65;color:{BODY};padding:0 4px">{s[2]}</p>
{f'<p style="margin:0;font-size:13.5px;line-height:1.6;color:{MUTED};padding:0 4px"><span style="{CAPS};font-size:10.5px;color:{RED}">Our work · </span>{s[3]}</p>' if s[3] else ''}
</article>""" for i,s in enumerate(SECTORS))
    return HEAD.replace('{title}','Firefighter — Sectors') + topbar() + header('Sectors') + page_hero('silos','Sectors','Twelve sectors, one standard.','Every building burns differently. We design for the one in front of us.','50% 55%') + f"""
<section class="tx-paper" style="padding:110px 0 130px">
<div style="{WRAP};display:flex;flex-direction:column;gap:64px">
<p data-rv="up" style="margin:0 auto;max-width:980px;text-align:center;font-family:{SERIF};font-weight:500;font-size:clamp(30px,3vw,42px);line-height:1.3">A refinery, a hospital and a hill-station hotel need very different fire systems. Twenty-eight years across twelve sectors means we have usually built something like yours before.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:64px 40px">{cards}</div>
</div>
</section>
""" + carousel(eyebrow='Selected work', title='See it in our projects.') + cta() + footer() + tail(6600)

# ---------------- PROJECTS ----------------
def projects():
    chips = ''.join(f'<button type="button" style="font-family:Jost,sans-serif;{CAPS};font-size:11.5px;padding:12px 22px;border:0;border-radius:999px;background:{INK if i==0 else "rgba(255,255,255,.8)"};color:{PAPER if i==0 else INK};cursor:pointer">{c}</button>' for i,c in enumerate(['All','Government','Healthcare','Industrial','Education','Warehousing','Food processing']))
    cards = ''.join(f'<div data-rv="up" style="animation-delay:{(i%3)*0.08:.2f}s">{pcard(p)}</div>' for i,p in enumerate(PROJECTS))
    logos = ''.join(f'<span data-rv="up" style="font-family:{SERIF};font-weight:500;font-size:30px;color:#D8D2C6;text-align:center;animation-delay:{(i%4)*0.06:.2f}s">{c}</span>' for i,c in enumerate(CLIENTS))
    quotes = ''.join(quote_card(q) for q in QUOTES)
    return HEAD.replace('{title}','Firefighter — Projects') + topbar() + header('Projects') + page_hero('court','Projects','Work that stands up to fire.','150+ projects since 1998, across nine states — a selection.','50% 45%') + f"""
<section class="tx-paper" style="padding:100px 0 140px">
<div style="{WRAP};display:flex;flex-direction:column;gap:48px">
<div role="group" aria-label="Filter projects" style="display:flex;flex-wrap:wrap;gap:10px">{chips}</div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(360px,1fr));gap:64px 40px">{cards}</div>
</div>
</section>
<section class="tx-paper2" style="padding:120px 0 140px">
<div style="{WRAP};display:flex;flex-direction:column;gap:56px">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW}">Letters of appreciation</p><h2 style="{H2}">In their words.</h2></div>
<div style="display:flex;flex-wrap:wrap;gap:24px">{quotes}</div>
</div>
</section>
<section class="tx-char grain" style="color:{CREAM};padding:200px 0 200px;position:relative">
{ridge_svg(41, PAPER2, 'top', dark=CHAR)}
<div style="{WRAP};display:flex;flex-direction:column;gap:64px;position:relative;z-index:2">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW};color:{PEACH}">Clients</p><h2 style="{H2}">Trusted on site by</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:48px 40px;align-items:center">{logos}</div>
</div>
</section>
""" + cta() + footer() + tail(6020)

# ---------------- STORY ----------------
def story():
    tl = [('1998','Firefighter begins','Rajat Mukherjee founds the family business under the name Firefighter — the name behind most of its early success.'),
          ('2010','A railway workshop in Bihar','A turnkey fire-fighting job for the East Central Railway workshop at Harnaut, Nalanda — built under EPIL, inspected by RITES, and handed over on time.'),
          ('2018','Torrential Ceaseflame','The business is incorporated as Torrential Ceaseflame Private Limited and grows into hospitals, refineries and campuses.'),
          ('2023','A High Court bench','Fire-fighting works for the new Circuit Bench of the Calcutta High Court at Jalpaiguri — one of our largest contracts.'),
          ('2024','Ahead of schedule','Letters of appreciation from Adani Wilmar and Shapoorji Pallonji — the Paradeep refinery’s Fire NOC came 25 days early.'),
          ('2025','Delhi and Guwahati','The Aerospace Museum at Palam, New Delhi, and the MMCH medical college campus in Guwahati for Larsen &amp; Toubro.'),
          ('2026','The name comes home','The company returns to its original name: Firefighter Automation Pvt. Ltd. M/s The Firefighter merges into the company.'),
          ('Today','150+ projects, nine states','Delhi, West Bengal, Odisha, Jharkhand, Bihar, Sikkim, Assam, Uttar Pradesh and Maharashtra.')]
    tlh = ''.join(f"""<div data-rv="up" style="display:grid;grid-template-columns:minmax(140px,240px) 1fr;gap:48px;padding:44px 0;border-top:1px solid rgba(18,18,18,.07)">
<span style="font-family:{SERIF};font-weight:500;font-size:clamp(56px,5.6vw,84px);line-height:.9;color:{RED};font-variant-numeric:lining-nums">{y}</span>
<div style="display:flex;flex-direction:column;gap:12px;padding-top:6px"><h3 style="margin:0;font-family:{SERIF};font-weight:500;font-size:36px;line-height:1.1">{t}</h3><p style="{P};max-width:640px">{d}</p></div>
</div>""" for y,t,d in tl)
    vals = [('One accountable team','Design, supply, installation and testing under one contract — no gaps between trades.'),('Our own supervisors','Our own supervisors run every site; the work is checked by the people who answer for it.'),('We stay after handover','Annual maintenance keeps systems ready on the day they are needed.')]
    valh = ''.join(f'<div data-rv="up" class="glass" style="display:flex;flex-direction:column;gap:16px;padding:44px 38px;border-radius:28px;animation-delay:{i*0.1:.2f}s"><span aria-hidden="true" style="width:36px;height:3px;background:linear-gradient(90deg,{ORANGE},{RED})"></span><h3 style="margin:0;font-family:{SERIF};font-weight:500;font-size:32px;color:{CREAM}">{t}</h3><p style="margin:0;font-size:16px;line-height:1.7;color:#D8D2C6">{d}</p></div>' for i,(t,d) in enumerate(vals))
    people = [('Rajat Mukherjee','Founder &amp; Managing Director','Founded Firefighter in 1998 and has led its work from Siliguri ever since.'),('Aritro Mukherjee','Projects','Runs projects, clients and documentation across the company’s sites.')]
    peopleh = ''.join(f'<div data-rv="up" style="display:flex;flex-direction:column;gap:16px;flex:1 1 320px;max-width:420px"><div data-picture-slot style="width:100%;aspect-ratio:4 / 5;border-radius:28px;background:#E7E1D6;display:flex;align-items:center;justify-content:center;color:{MUTED};font-size:13px;letter-spacing:2px;text-transform:uppercase">Portrait</div><h3 style="margin:0;font-family:{SERIF};font-weight:500;font-size:34px">{n}</h3><span style="{CAPS};font-size:11.5px;color:{RED}">{r}</span><p style="margin:0;font-size:16px;line-height:1.65;color:{BODY}">{d}</p></div>' for n,r,d in people)
    quotes = ''.join(quote_card(q) for q in QUOTES[2:])
    return HEAD.replace('{title}','Firefighter — Our Story') + topbar() + header('Our Story') + page_hero('pickers','Our Story','Rooted in the hills since 1998.','A family firm from Siliguri, at the foot of the Darjeeling hills.','50% 55%',680) + f"""
<div class="tx-paper">
<section style="{WRAP};max-width:1000px;padding-top:130px;padding-bottom:70px;display:flex;flex-direction:column;align-items:center;gap:30px;text-align:center">
<img data-rv="up" src="{img('emblem')}" alt="The Firefighter emblem" style="height:160px;width:auto">
<h2 data-rv="up" style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(36px,4vw,56px);line-height:1.18">Some names are earned on site, one job at a time. <em>Firefighter</em> is one of them.</h2>
<p data-rv="up" style="{P};max-width:760px">What began in 1998 as a small family business in Siliguri has grown into a fire and MEP engineering company trusted by some of India’s largest builders and manufacturers. The name changed along the way. The way we work did not.</p>
</section>
<section style="{WRAP};max-width:1120px;padding-bottom:140px">{tlh}</section>
</div>
<section style="position:relative;min-height:780px;overflow:hidden;color:{CREAM}">
<img class="kb" src="{img('teahill')}" alt="Tea garden on a hill near Darjeeling" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(15,42,25,0) 0%,rgba(15,42,25,.35) 38%,rgba(15,42,25,.94) 62%,#0F2A19 100%)"></div>
<div data-rv="up" style="position:relative;margin-left:auto;max-width:620px;display:flex;flex-direction:column;justify-content:center;gap:26px;padding:130px 80px;min-height:780px;box-sizing:border-box">
<p style="{EYEBROW};color:{PEACH}">Why the hills</p>
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:clamp(38px,3.8vw,54px);line-height:1.1">Siliguri is the gateway to Darjeeling, Sikkim and the North-East.</h2>
<p style="margin:0;font-size:18px;line-height:1.75;color:#D9D2BE">Working from the foot of the hills taught us to plan for long supply lines, hard terrain and monsoon seasons — and to finish the job anyway. That same discipline now travels with us to sites across India.</p>
</div>
</section>
<section class="tx-forest grain" style="padding:120px 0 200px;position:relative">
<div style="{WRAP};display:flex;flex-direction:column;gap:52px;position:relative;z-index:2">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px"><p style="{EYEBROW};color:{PEACH}">How we work</p><h2 style="{H2};color:{CREAM}">What our clients can count on.</h2></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px">{valh}</div>
</div>
{ridge_svg(51, PAPER, 'bottom')}
</section>
<section class="tx-paper" style="padding:120px 0 140px">
<div style="{WRAP};display:flex;flex-direction:column;gap:56px">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW}">Leadership</p><h2 style="{H2}">The family behind the name.</h2></div>
<div style="display:flex;flex-wrap:wrap;gap:48px;justify-content:center">{peopleh}</div>
</div>
</section>
<section class="tx-paper2" style="padding:120px 0 140px">
<div style="{WRAP};display:flex;flex-direction:column;gap:52px">
<div data-rv="up" style="display:flex;flex-direction:column;gap:18px;align-items:center;text-align:center"><p style="{EYEBROW}">On the record</p><h2 style="{H2}">Handed over on time — then and now.</h2></div>
<div style="display:flex;flex-wrap:wrap;gap:24px">{quotes}</div>
</div>
</section>
""" + cta() + footer() + tail(7720)

# ---------------- CONTACT ----------------
def contact():
    inp = f"font-family:Jost,sans-serif;font-size:17px;padding:16px 18px;border:1px solid #DDD7CC;border-radius:14px;background:#FFFFFF;color:{INK}"
    f = lambda id, label, typ='text', ph='': f'<div style="display:flex;flex-direction:column;gap:10px"><label for="{id}" style="{CAPS};font-size:11px;color:{MUTED}">{label}</label><input id="{id}" type="{typ}" placeholder="{ph}" style="{inp}"></div>'
    opts = ''.join(f'<option>{s[0]}</option>' for s in SERVICES) + '<option>Something else</option>'
    info = lambda lab, val: f'<div style="display:flex;flex-direction:column;gap:8px"><span style="{CAPS};font-size:11px;color:#C9C2B4">{lab}</span><span style="font-family:{SERIF};font-weight:500;font-size:26px;line-height:1.35">{val}</span></div>'
    return HEAD.replace('{title}','Firefighter — Contact') + topbar() + header('Contact') + page_hero('range','Contact','Plan a site survey.','Tell us about your building — we will come and see it.','50% 40%',520) + f"""
<section class="tx-paper" style="padding:110px 0 140px">
<div style="{WRAP};display:flex;flex-wrap:wrap;gap:40px;align-items:stretch">
<form data-rv="up" style="flex:1 1 600px;display:flex;flex-direction:column;gap:26px;padding:52px;background:rgba(255,255,255,.7);border-radius:28px;box-shadow:0 40px 80px -50px rgba(18,18,18,.35)">
<h2 style="margin:0;font-family:{SERIF};font-weight:500;font-size:48px">Write to us</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:22px 24px">
{f('name','Your name')}{f('company','Company')}{f('phone','Phone','tel')}{f('email','Email','email')}{f('site','Site location','text','e.g. Sevoke Road, Siliguri')}
<div style="display:flex;flex-direction:column;gap:10px"><label for="system" style="{CAPS};font-size:11px;color:{MUTED}">System needed</label><select id="system" style="{inp}">{opts}</select></div>
</div>
<div style="display:flex;flex-direction:column;gap:10px"><label for="msg" style="{CAPS};font-size:11px;color:{MUTED}">Tell us about the building</label><textarea id="msg" rows="5" style="{inp};resize:vertical"></textarea></div>
<button type="button" class="btn" style="align-self:flex-start;font-family:Jost,sans-serif;{CAPS};border:0;background:{RED};color:#FFFFFF;padding:18px 38px;border-radius:999px;cursor:pointer">Send enquiry</button>
</form>
<aside data-rv="up" class="tx-forest grain" style="flex:1 1 380px;color:{CREAM};padding:52px;border-radius:28px;display:flex;flex-direction:column;gap:34px;overflow:hidden">
<p style="{EYEBROW};color:{PEACH}">Office</p>
{info('Address','Avenue Road, Vishal Cinema Lane<br>Sevoke Road, Siliguri 734001<br>West Bengal, India')}
{info('Phone','+91 98002 22888<br>+91 97339 13000')}
{info('Email','info@firefighter.co.in')}
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:auto">
<a href="https://www.google.com/maps/search/?api=1&amp;query=Vishal+Cinema+Sevoke+Road+Siliguri" class="ghost" style="text-decoration:none;{CAPS};font-size:11.5px;border:1px solid rgba(243,233,207,.7);padding:13px 22px;border-radius:999px">Google Maps</a>
<a href="https://wa.me/919800222888" class="ghost" style="text-decoration:none;{CAPS};font-size:11.5px;border:1px solid rgba(243,233,207,.7);padding:13px 22px;border-radius:999px">WhatsApp</a>
</div>
</aside>
</div>
</section>
""" + footer() + tail(2150)

pages = {'Main.dc.html':home(),'Services.dc.html':services(),'Sectors.dc.html':sectors(),'Projects.dc.html':projects(),'Story.dc.html':story(),'Contact.dc.html':contact()}
os.makedirs(OUT, exist_ok=True)
for n,s in pages.items():
    open(os.path.join(OUT,n),'w').write(s); print(n, len(s))
