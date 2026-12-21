"""Turn the design-canvas pages (website/pages/*.dc.html) into a plain static website (website/site/).

Run from the website folder:   python3 source/export_static.py
Output: site/index.html, services.html, sectors.html, projects.html, story.html, contact.html + site/assets/
The site/ folder is what gets hosted (GitHub Pages now, firefighter.co.in later).
"""
import json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, 'pages'), os.path.join(ROOT, 'site')
BLOBS = json.load(open(os.path.join(ROOT, 'source', 'blob-map.json')))

PAGES = {  # canvas file -> site file, title, description
    'Main.dc.html': ('index.html', 'Firefighter Automation Pvt. Ltd. — The Power to Fight Fire',
                     'Fire protection engineers since 1998. Hydrant, sprinkler, detection, passive protection, electrical and MEP — from Siliguri, at the foot of the Darjeeling hills, to sites across India.'),
    'Services.dc.html': ('services.html', 'Services — Firefighter Automation Pvt. Ltd.',
                         'Fire protection systems, detection and life safety, passive fire protection, electrical and ELV, plumbing and HVAC, design, Fire NOC and maintenance.'),
    'Sectors.dc.html': ('sectors.html', 'Sectors — Firefighter Automation Pvt. Ltd.',
                        'Fire protection for government buildings, hospitals, refineries, food plants, warehouses, campuses, hotels and homes.'),
    'Projects.dc.html': ('projects.html', 'Projects — Firefighter Automation Pvt. Ltd.',
                         'Selected fire protection projects: Calcutta High Court Circuit Bench, Aerospace Museum Delhi, MMCH Guwahati, Amity University, Adani Wilmar refineries and more.'),
    'Story.dc.html': ('story.html', 'Our Story — Firefighter Automation Pvt. Ltd.',
                      'A family fire protection firm from Siliguri, founded in 1998 by Rajat Mukherjee.'),
    'Contact.dc.html': ('contact.html', 'Contact — Firefighter Automation Pvt. Ltd.',
                        'Plan a site survey. Avenue Road, Vishal Cinema Lane, Sevoke Road, Siliguri 734001. +91 98002 22888 · info@firefighter.co.in'),
}

SCRIPT = """<script>
(function () {
  var d = document;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var io = 'IntersectionObserver' in window;
  var els = [].slice.call(d.querySelectorAll('[data-rv]'));
  if (!reduce && io) {
    var o1 = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('go'); o1.unobserve(en.target); } });
    }, { rootMargin: '0px 0px 6% 0px', threshold: 0 });
    els.forEach(function (e) { o1.observe(e); });
  }
  var blocks = [].slice.call(d.querySelectorAll('[data-sb]'));
  var imgs = [].slice.call(d.querySelectorAll('[data-si]'));
  if (blocks.length && io) {
    var o2 = new IntersectionObserver(function (es) {
      es.forEach(function (en) {
        if (en.isIntersecting) {
          var k = en.target.getAttribute('data-sb');
          imgs.forEach(function (im) { im.classList.toggle('show', im.getAttribute('data-si') === k); });
        }
      });
    }, { rootMargin: '-45% 0px -45% 0px', threshold: 0 });
    blocks.forEach(function (b) { o2.observe(b); });
  }
  window.ffSlide = function (dir) {
    var t = d.getElementById('ptrack');
    if (t) t.scrollBy({ left: dir * 476, behavior: reduce ? 'auto' : 'smooth' });
  };
  var f = d.querySelector('form');
  if (f && d.getElementById('msg')) {
    var send = function (ev) {
      if (ev) ev.preventDefault();
      var v = function (id) { var e = d.getElementById(id); return e ? e.value.trim() : ''; };
      var body = 'Name: ' + v('name') + '\\nCompany: ' + v('company') + '\\nPhone: ' + v('phone') +
        '\\nEmail: ' + v('email') + '\\nSite location: ' + v('site') + '\\nSystem needed: ' + v('system') + '\\n\\n' + v('msg');
      location.href = 'mailto:info@firefighter.co.in?subject=' + encodeURIComponent('Site survey enquiry — ' + (v('company') || v('name'))) +
        '&body=' + encodeURIComponent(body);
    };
    f.addEventListener('submit', send);
    var b = f.querySelector('button');
    if (b) b.addEventListener('click', send);
  }
})();
</script>"""


def convert(html, desc, title):
    head_extra = re.search(r'<helmet>(.*?)</helmet>', html, re.S).group(1)
    body = html.split('</helmet>', 1)[1]
    body = re.sub(r'<script type="text/x-dc".*?</script>', lambda _: SCRIPT, body, flags=re.S)
    body = body.replace('</x-dc>', '')
    body = body.replace('onClick="{{prev}}"', 'onclick="ffSlide(-1)"').replace('onClick="{{next}}"', 'onclick="ffSlide(1)"')
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/photos/hero-kanchenjunga.jpg">
<meta name="theme-color" content="#0F2A19">
<link rel="icon" type="image/png" href="assets/logo/firefighter-emblem.png">
{head_extra.strip()}
</head>
<body>
{body.strip()}"""
    for src, (dst, _, _) in PAGES.items():
        page = page.replace(f'href="{src}', f'href="{dst}')
    for blob, path in BLOBS.items():
        page = page.replace('/_blob/' + blob, path)
    left = re.findall(r'/_blob/[0-9a-f]+|\.dc\.html|\{\{', page)
    assert not left, left
    return page


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    used = set()
    for src, (dst, title, desc) in PAGES.items():
        html = convert(open(os.path.join(SRC, src)).read(), desc, title)
        used |= set(re.findall(r'assets/[\w/.-]+\.(?:jpg|png)', html))
        open(os.path.join(OUT, dst), 'w').write(html)
        print(dst, len(html))
    for p in sorted(used):
        os.makedirs(os.path.dirname(os.path.join(OUT, p)), exist_ok=True)
        shutil.copy(os.path.join(ROOT, p), os.path.join(OUT, p))
    open(os.path.join(OUT, '.nojekyll'), 'w').close()
    open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')  # draft: keep out of search until launch
    print(len(used), 'assets copied')


if __name__ == '__main__':
    main()
