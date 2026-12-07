"""Builds the static FWUI site pages from one shared layout.
Run from the repo root:  python3 tools/build_site.py
Edit page content below, re-run, commit the generated .html files."""
import os, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL="hello@fortworthuas.org"  # TODO: confirm once the mailbox exists

SITE="https://fortworthuas.org"
NAV=[("research.html","Research"),("blog/","Blog"),("training.html","Education"),("about.html","About"),("resources.html","Resources"),("contact.html","Contact")]

ORG_JSONLD='<script type="application/ld+json">{"@context":"https://schema.org","@type":"EducationalOrganization","name":"Fort Worth UAS Institute","alternateName":"FWUI","url":"https://fortworthuas.org/","logo":"https://fortworthuas.org/assets/icon-512.png","description":"Independent organization focused on unmanned aircraft safety through education and research.","founder":{"@type":"Person","name":"Jonathan Pallmann"},"address":{"@type":"PostalAddress","addressLocality":"Fort Worth","addressRegion":"TX","addressCountry":"US"}}</script>'

FONT_PRELOAD='<link rel="preload" href="assets/fonts/inter-var-latin.woff2" as="font" type="font/woff2" crossorigin>'

def layout(page,title,desc,body,jekyll=False):
    nav="".join(f'<a href="{h}"{" class=\"on\" aria-current=\"page\"" if h==page else ""}>{t}</a>' for h,t in NAV)
    url=SITE+"/"+("" if page=="index.html" else page)
    if jekyll:
        meta="{% seo %}{% feed_meta %}"
    else:
        meta=f"""<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fort Worth UAS Institute">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/atom+xml" title="Fort Worth UAS Institute Research Blog" href="/feed.xml">"""
    jsonld=ORG_JSONLD if page=="index.html" else ""
    html=f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{meta}
<meta name="theme-color" content="#1E1F21">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
{FONT_PRELOAD}
<link rel="stylesheet" href="styles.css">
{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="utility"><div class="wrap"><span>Independent unmanned aircraft safety research and education</span><span class="u-links"><a href="blog/">Research Blog</a><a href="feed.xml">RSS</a><a href="contact.html">Contact</a></span></div></div>
<header class="masthead"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Fort Worth UAS Institute home"><img src="assets/wordmark-horizontal.svg" alt="Fort Worth UAS Institute" width="300" height="56"></a>
  <button class="menu-toggle" aria-expanded="false" aria-controls="site-nav" onclick="var n=document.getElementById('site-nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">Menu</button>
  <nav class="nav" id="site-nav" aria-label="Main">{nav}<a class="btn{" on" if page=="frat.html" else ""}" href="frat.html">Flight Risk Tool</a></nav>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div class="foot">
    <div><img class="wm" src="assets/wordmark-reversed.svg" alt="Fort Worth UAS Institute" width="230" height="120"><p>Unmanned aircraft safety education and research.<br>Fort Worth, Texas.</p></div>
    <div><h2 class="fh">Research</h2><a href="research.html">Research areas</a><a href="blog/">Research Blog</a><a href="deconfliction.html">Deconfliction</a><a href="frat.html">Flight risk tool (FRAT)</a><a href="feed.xml">RSS feed</a></div>
    <div><h2 class="fh">Institute</h2><a href="training.html">Education</a><a href="about.html">About</a><a href="resources.html">Resources</a><a href="policies.html">Policies</a></div>
    <div><h2 class="fh">Contact</h2><a href="contact.html">Contact &amp; FAQ</a><a href="contact.html#updates">Research updates</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
  <div class="legal"><span>Fort Worth UAS Institute is an independent organization for unmanned aircraft safety education and research. It is not affiliated with or endorsed by the FAA, the City of Fort Worth, any law-enforcement agency, or any university. Views are the author's own and do not represent any current or former employer. Content is for education only; always consult current FAA regulations and guidance. <a href="policies.html">Policies</a></span><span>© <span class="yr">2026</span> Fort Worth UAS Institute</span></div>
</div></footer>
<script>document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear());
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){{document.documentElement.classList.add('rv');var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});document.querySelectorAll('main section:not(.hero):not(.pagehead) .wrap > *').forEach(function(el){{io.observe(el)}})}}</script>
</body>
</html>
"""
    return re.sub(r'(href|src)="(?!https?:|mailto:|#|/|\{)', r'\1="/', html)

def pagehead(kicker,title,lede):
    return f'''<section class="pagehead" style="padding:0"><div class="wrap">
  {('<p class="kicker">'+kicker+'</p><h1>') if kicker else '<h1 class="ruled">'}{title}</h1><p class="lede">{lede}</p>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>'''

SIGNUP='''<section class="signup" id="updates"><div class="wrap">
  <div><h2 style="margin:0">Research updates</h2></div>
  <!-- TODO (Jonathan): when an email-list provider is chosen (Buttondown, MailerLite, Kit), swap these buttons for its signup form. -->
  <div class="actions" style="margin-top:0"><a class="btn dark" href="blog/">Research Blog</a><a class="btn light" href="feed.xml">RSS feed</a></div>
</div></section>'''

COURSES='''<div class="three">
  <a class="course" href="training.html#deconfliction"><span class="tag hot">First course · 2027</span><h3>Deconfliction for Remote Pilots</h3><p>Planning around, detecting, and yielding to BVLOS operators and other aircraft at low altitude.</p><div class="meta">For current Part 107 pilots · 6 lessons</div></a>
  <a class="course" href="training.html#recurrent"><span class="tag">Late 2027</span><h3>Remote Pilot Recurrent+</h3><p>Recent rule changes, night operations, operations over people, waivers, and operator procedures.</p><div class="meta">For current Part 107 pilots · 6 lessons</div></a>
  <a class="course" href="training.html#certification"><span class="tag">Planned · 2028</span><h3>Remote Pilot Certification Course</h3><p>Preparation for the Part 107 knowledge test, organized by the Remote Pilot Airman Certification Standards.</p><div class="meta">For new remote pilots</div></a>
</div>'''

HAS_PHOTO=os.path.exists(os.path.join(ROOT,"assets","jonathan-pallmann.jpg"))  # drop a portrait here to replace the card
def founder_visual(short=False):
    if HAS_PHOTO:
        return '<img class="portrait-img" src="assets/jonathan-pallmann.jpg" alt="Jonathan Pallmann" width="680" height="850" loading="lazy">'
    if short:
        return '<div class="founder-card"><div class="mono" aria-hidden="true">JP</div><p><b>Jonathan Pallmann</b><br>Founder<br>Fort Worth, Texas</p></div>'
    return '''<div class="founder-card"><div class="mono" aria-hidden="true">JP</div>
    <p><b>Jonathan Pallmann</b><br>Founder</p>
    <p>Commercial Pilot (ASEL, AMEL, Instrument)<br>FAA Part 107 Remote Pilot<br>CFI candidate</p>
    <p>UAS flight testing · Part 135 sUAS operations</p></div>'''

pages={}
import json, importlib.util
_spec=importlib.util.spec_from_file_location("frat_data",os.path.join(ROOT,"tools","frat_data.py")); FD=importlib.util.module_from_spec(_spec); _spec.loader.exec_module(FD)
FRAT_N=sum(len(i) for _,_,i in FD.SECTIONS)

# ---------------- HOME ----------------
pages["index.html"]=("Fort Worth UAS Institute | UAS Safety Education & Research",
"Fort Worth UAS Institute is an independent organization in Fort Worth, Texas, focused on unmanned aircraft safety through research and education.",
f'''<section class="hero" style="padding:0"><div class="wrap hero-grid">
  <div>
  <p class="kicker">Fort Worth, Texas</p>
  <h1>Unmanned aircraft safety <em>research and education</em></h1>
  <p class="lede">Fort Worth UAS Institute is an independent organization. It studies the causes of unmanned aircraft accidents and incidents and publishes its findings for remote pilots and operators.</p>
  <div class="actions"><a class="btn" href="research.html">Research</a><a class="btn light" href="training.html">Education</a></div>
  </div>
  <nav class="hero-index" aria-label="Research areas"><p class="hi-head">Research areas</p>
  <a href="research.html#area-accidents-and-close-calls"><span class="hi-n">01</span>Accidents and close calls</a><a href="research.html#area-human-factors"><span class="hi-n">02</span>Human factors</a><a href="research.html#area-equipment-and-maintenance"><span class="hi-n">03</span>Equipment and maintenance</a><a href="research.html#area-deconfliction"><span class="hi-n">04</span>Deconfliction</a><a href="research.html#area-small-operator-safety-practices"><span class="hi-n">05</span>Small-operator safety practices</a><a href="research.html#area-rules-in-progress"><span class="hi-n">06</span>Rules in progress</a>
  <a class="hi-all" href="research.html">All research areas <span aria-hidden="true">→</span></a></nav>
  <div class="sourcebar"><span>Data sources</span><b>FAA</b><b>NTSB</b><b>NASA ASRS</b><b>Federal Register</b></div>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>

<section><div class="wrap">
  <h2 class="ruled" style="margin-bottom:48px">The Institute</h2>
  <div class="pillars">
    <div><span class="pnum">01</span><h3>Research</h3><p>Review of NASA ASRS reports, NTSB investigations, and FAA rules to identify the causes of unmanned aircraft accidents and incidents.</p><a href="research.html">Research areas →</a></div>
    <div><span class="pnum">02</span><h3>Field experience</h3><p>Program content draws on the founder's work in UAS flight testing and Part 135 small UAS operations.</p><a href="about.html">About →</a></div>
    <div><span class="pnum">03</span><h3>Education</h3><p>Research articles are free. Online courses for Part 107 remote pilots are in development.</p><a href="training.html">Education →</a></div>
  </div>
</div></section>

<section class="s-white airspace-sec"><div class="wrap">
  <div class="head-row"><div><p class="kicker">Deconfliction</p><h2>Low-altitude airspace</h2></div><p class="lede" style="font-size:1.08rem">Small unmanned aircraft are limited to 400 feet above ground level. BVLOS operators fly in the same band. Most manned aircraft must remain above 500 feet; helicopters and agricultural aircraft may operate lower.</p></div>
  <figure class="airspace">
  <p class="swipe-hint">Swipe sideways to see the full diagram →</p>
  <div class="airspace-scroll" tabindex="0" aria-label="Airspace diagram, scrolls sideways">
  <svg viewBox="0 0 1000 440" role="img" aria-labelledby="as-t as-d" xmlns="http://www.w3.org/2000/svg">
    <title id="as-t">Low-altitude airspace limits</title>
    <desc id="as-d">Simplified diagram. Small drones may fly up to 400 feet above ground level, or up to 400 feet above a structure when within 400 feet of it. Airplanes must stay 500 feet above the surface over other than congested areas, and 1,000 feet above the highest obstacle within 2,000 feet over congested areas. Helicopters may operate below these minimums, and agricultural aircraft may fly below 500 feet over other than congested areas while dispensing.</desc>
    <g class="ax">
      <line x1="96" y1="400" x2="96" y2="30"/>
      <g class="tick"><line x1="90" y1="400" x2="96" y2="400"/><text x="84" y="404">0 ft</text></g>
      <g class="tick"><line x1="90" y1="300" x2="96" y2="300"/><text x="84" y="304">400</text></g>
      <g class="tick"><line x1="90" y1="275" x2="96" y2="275"/><text x="84" y="279">500</text></g>
      <g class="tick"><line x1="90" y1="150" x2="96" y2="150"/><text x="84" y="154">1,000</text></g>
      <g class="tick"><line x1="90" y1="50" x2="96" y2="50"/><text x="84" y="54">1,400</text></g>
    </g>
    <text class="zone" x="110" y="430">OTHER THAN CONGESTED AREAS</text>
    <text class="zone" x="560" y="430">CONGESTED AREAS</text>
    <line class="divider" x1="540" y1="40" x2="540" y2="400"/>
    <!-- drone band -->
    <path class="uas" d="M96 400V300H860V225H930V300H980V400Z"/>
    <text class="uas-l" x="112" y="334">Small UAS: up to 400 ft</text>
    <text class="uas-l" x="112" y="352">above ground level</text>
    <text class="cite" x="112" y="372">§ 107.51(b)</text>
    <text class="uas-l small" x="895" y="190" text-anchor="middle">Within 400 ft of a structure:</text>
    <text class="uas-l small" x="895" y="206" text-anchor="middle">up to 400 ft above its top</text>
    <!-- 500 ft line rural -->
    <line class="min" x1="96" y1="275" x2="540" y2="275"/>
    <text class="min-l" x="112" y="264">Airplanes: 500 ft above the surface</text>
    <text class="cite" x="112" y="246">§ 91.119(c)</text>
    <!-- congested -->
    <line class="min" x1="540" y1="75" x2="980" y2="75"/>
    <text class="min-l" x="556" y="64">1,000 ft above the highest obstacle within 2,000 ft</text>
    <text class="cite" x="556" y="46">§ 91.119(b)</text>
    <g class="bldg"><rect x="600" y="360" width="34" height="40"/><rect x="640" y="340" width="28" height="60"/><rect x="676" y="352" width="40" height="48"/><rect x="726" y="330" width="30" height="70"/><rect x="770" y="345" width="34" height="55"/><rect x="820" y="355" width="30" height="45"/><rect x="920" y="345" width="26" height="55"/><rect x="952" y="362" width="24" height="38"/></g>
    <rect class="bldg tall" x="880" y="325" width="30" height="75"/>
    <!-- helicopters -->
    <path class="heli" d="M560 262 C620 250, 680 270, 750 252"/>
    <text class="heli-l" x="560" y="222">Helicopters may fly below these minimums</text>
    <text class="heli-l cite2" x="560" y="238">§ 91.119(d)</text>
    <!-- ag aircraft -->
    <path class="ag" d="M380 205 C405 205, 405 372, 430 372 L465 372 C490 372, 495 215, 525 210"/>
    <text class="ag-l" x="360" y="172">Ag aircraft may fly lower</text>
    <text class="ag-l" x="360" y="188">while dispensing · § 137.49</text>
    <line class="ground" x1="96" y1="400" x2="980" y2="400"/>
  </svg>
  </div>
  <figcaption>Simplified, not to scale horizontally. Altitudes in feet above the surface; the congested-area example assumes a 300-foot tallest building. Part 91 minimums don't apply when necessary for takeoff or landing. Sources: <a href="https://www.ecfr.gov/current/title-14/section-107.51" target="_blank" rel="noopener">14 CFR 107.51</a>, <a href="https://www.ecfr.gov/current/title-14/section-91.119" target="_blank" rel="noopener">91.119</a>, <a href="https://www.ecfr.gov/current/title-14/section-137.49" target="_blank" rel="noopener">137.49</a>. <a href="deconfliction.html">More on deconfliction →</a></figcaption>
  </figure>
</div></section>

<section class="s-dark"><div class="wrap two" style="align-items:center">
  <div><p class="kicker" style="color:var(--brick-l)">Tool</p><h2>Flight Risk Assessment Tool</h2></div>
  <div><p>{FRAT_N} yes/no questions in five sections: pilot and crew, aircraft, weather, site, and airspace and deconfliction. Answers that conflict with a Part 107 requirement are marked as a no-go.</p>
  <div class="actions" style="margin-top:20px"><a class="btn" href="frat.html">Open the tool</a><a class="btn light" href="assets/fwui-frat.pdf">Fillable PDF</a></div></div>
</div></section>

<section class="s-white"><div class="wrap">
  <div class="head-row"><div><h2 class="ruled">Courses</h2></div></div>
  {COURSES}
  <p style="margin-top:28px"><a href="training.html">Full course outlines →</a></p>
</div></section>

<section><div class="wrap about">
  {founder_visual()}
  <div><p class="kicker">Founder</p><h2>Jonathan Pallmann</h2>
  <p class="lede" style="font-size:1.1rem">Commercial pilot and Part 107 remote pilot. Experience in UAS flight testing and Part 135 small UAS operations.</p>
  <p><a href="about.html">Biography →</a></p></div>
</div></section>
{SIGNUP}''')

# ---------------- EDUCATION ----------------
def cite(label,url): return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'
E=lambda s: f"https://www.ecfr.gov/current/title-14/section-{s}"
AIM11="https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap11_section_8.html"
COURSE_ROWS=[
 ("deconfliction","hot","Planned for 2027","Deconfliction for Remote Pilots","For current Part 107 pilots<br>6 lessons · online",
  "How BVLOS operators fly, what their systems can and cannot detect, and how a Part 107 pilot plans around them. Also covers manned low-altitude traffic, right-of-way procedures, and the proposed Part 108 rule. The Part 108 lesson will be revised when a final rule is published.",
  ["Identify the BVLOS operators and manned traffic likely near a given site","Build a preflight deconfliction check using NOTAMs, TFRs, and LAANC","Brief a visual observer on scan duties and a yield plan","Describe the changes proposed in Part 108"],
  [("§ 107.37",E("107.37")),("§ 107.41",E("107.41")),("§ 107.43",E("107.43")),("§ 107.49",E("107.49")),("Part 89",'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89'),("Part 108 NPRM","https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations")],
  ["Low-Altitude Traffic","How BVLOS Operators Fly","Detect-and-Avoid, Remote ID &amp; UTM","Preflight Deconfliction: NOTAMs, Service Areas &amp; LAANC","Helicopters, Ag Aircraft &amp; General Aviation","Part 108"],[0]),
 ("recurrent","","Late 2027","Remote Pilot Recurrent+","For current Part 107 pilots<br>6 lessons · online",
  "Covers night operations, operations over people, waivers, and operator procedures in more detail than the FAA's free recurrent training.",
  ["Plan a night operation that meets the lighting and training requirements","Determine which operations-over-people category applies to a flight","Prepare a waiver application the FAA can evaluate","Write a usable SOP and checklist for your own operation"],
  [("§ 107.29",E("107.29")),("Subpart D",'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-D'),("§ 107.200",E("107.200")),("§ 107.65",E("107.65")),("AC 107-2A","https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_107-2A.pdf")],
  ["Recent Rule Changes","Night Operations","Operations Over People","Waivers &amp; LAANC in Practice","Writing Your Own SOPs &amp; Checklists","Airmanship &amp; Human Factors"],[0]),
 ("certification","","Planned · 2028","Remote Pilot Certification Course","For new remote pilots<br>online",
  "Preparation for the Part 107 knowledge test, organized by the Remote Pilot Airman Certification Standards.",
  ["Cover every knowledge area in the Remote Pilot ACS","Read sectional charts and identify airspace requirements","Interpret METARs and TAFs for a planned flight"],
  [("Remote Pilot ACS","https://www.faa.gov/training_testing/testing/acs"),("§ 107.73",E("107.73")),("Part 107",'https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107')],
  ["Regulations","Airspace Classification &amp; Requirements","Weather &amp; Micrometeorology","Loading &amp; Performance","Operations &amp; Emergency Procedures","Aeronautical Decision-Making &amp; Physiology"],[]),
]
def course_row(cid,hot,tag,title,side,desc,outs,cites,lessons,free):
    ls="".join(f'<li{" class=\"free\"" if i in free else ""}>{l}</li>' for i,l in enumerate(lessons))
    return (f'<div class="course-row" id="{cid}"><div class="side"><span class="tag {hot}">{tag}</span><h3>{title}</h3><p>{side}</p></div>'
            f'<div><p>{desc}</p><p class="qlabel">Learning objectives</p><ul class="outcomes">'+"".join(f"<li>{o}</li>" for o in outs)+'</ul>'
            f'<p class="qlabel">Lessons</p><ol class="lessons" style="margin-top:8px">{ls}</ol>'
            f'<p class="builton"><span>Built on</span> '+" · ".join(cite(a,b) for a,b in cites)+'</p></div></div>')
rows="".join(course_row(*r) for r in COURSE_ROWS)

pages["training.html"]=("Education | Fort Worth UAS Institute","Education from Fort Worth UAS Institute: free research articles now, and online courses for remote pilots in development.",
pagehead("","Education","Research articles are free. Online courses for remote pilots are in development.")+f'''
<section><div class="wrap">
  <div class="two" style="gap:24px">
    <a class="card course" href="blog/"><h3>Research articles</h3><p>Research summaries, case reviews of public safety reports, and rule-change explainers.</p></a>
    <a class="card course" href="#deconfliction"><h3>Online courses</h3><p>Self-paced video courses for Part 107 remote pilots. The first is planned for 2027. Selected lessons will be free.</p></a>
  </div>
</div></section>
<section class="s-white"><div class="wrap">
  <h2 class="ruled">Course outlines</h2>
  {rows}
</div></section>

<section><div class="wrap">
  <h2 class="ruled" style="margin-bottom:40px">Lesson components</h2>
  <div class="steps plain">
    <div><h4>Video</h4><p>Short video with diagrams and flight footage.</p></div>
    <div><h4>Handout</h4><p>Summary of key points, with sources.</p></div>
    <div><h4>Quiz</h4><p>Knowledge check.</p></div>
    <div><h4>Checklist</h4><p>A checklist or exercise for use in the field.</p></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap two">
  <div><h2 class="ruled">Relationship to FAA requirements</h2></div>
  <div><p>To keep flying under Part 107, a remote pilot must have passed the knowledge test or completed FAA recurrent training within the previous 24 calendar months ({cite("14 CFR 107.65",E("107.65"))}). The FAA's recurrent training is free on {cite("FAASafety.gov","https://www.faasafety.gov")}.</p>
  <p>Institute courses are not FAA-approved training. They do not replace the knowledge test or FAA recurrent training.</p></div>
</div></section>
'''+SIGNUP)

# ---------------- RESEARCH ----------------
def ecfr(sec): return f"https://www.ecfr.gov/current/title-14/section-{sec}"
BASELINE=[
 ("107.15","Condition for safe operation","Check the aircraft before every flight, and stop flying if you know or have reason to know it is no longer safe to operate."),
 ("107.49","Preflight assessment and briefing","Before flight, assess weather, airspace and flight restrictions, people and property, and ground hazards. Brief everyone involved on conditions, emergency and contingency procedures, roles, and hazards. Confirm control links, enough power, and secure payloads."),
 ("107.37","Right of way","Yield to all aircraft, and don't pass over, under, or ahead of them unless well clear. Never fly close enough to create a collision hazard."),
 ("107.51","Operating limits","No higher than 400 feet above ground level (or 400 feet above a structure, if within 400 feet of it), no faster than 87 knots (100 mph), at least 3 statute miles of flight visibility, and at least 500 feet below and 2,000 feet horizontally from clouds."),
 ("107.9","Safety event reporting","Report to the FAA within 10 calendar days if a flight causes serious injury or loss of consciousness, or more than $500 of damage to property other than the drone."),
 ("107.65","Knowledge recency","To act as remote pilot in command, you must have passed the knowledge test or completed FAA recurrent training within the previous 24 calendar months."),
]
baseline="".join(f'<tr><th scope="row"><a href="{ecfr(s)}" target="_blank" rel="noopener">§ {s}</a></th><td><b>{t}</b><br>{d}</td></tr>' for s,t,d in BASELINE)

AREAS=[
 ("Accidents and close calls","What reported drone accidents and incidents have in common.",["Which phases of flight show up most in reports: launch, transit, or recovery?","How often was a warning sign present before the event?"]),
 ("Human factors","Decisions, workload, and pressure in small UAS operations.",["How does pressure to finish a job show up in pilot reports?","Where does a one-person crew run out of attention?"]),
 ("Equipment and maintenance","Batteries, firmware, lost link, and fly-aways.",["Which equipment failures were detectable during preflight?","How do operators handle firmware updates before revenue flights?"]),
 ("Deconfliction","Part 107 flights, BVLOS operators, and manned aircraft below 400 feet.",["What can a Part 107 pilot find out about a BVLOS operator's routes before a flight?","Where and at what altitude do reported encounters between unmanned aircraft and other aircraft happen?"]),
 ("Small-operator safety practices","Checklists, procedures, and safety management at small scale.",["Which parts of a formal safety management system work for a one- or two-person operation?","What do good small-operator SOPs have in common?"]),
 ("Rules in progress","Part 108 and other changes.",["What would the proposed Part 108 change for Part 107 pilots sharing the same airspace?","Which rule changes since 2021 do pilots most often miss?"]),
]
def slug(t): return "area-"+re.sub(r'[^a-z]+','-',t.lower()).strip('-')
areas="".join(f'<div class="card area" id="{slug(t)}"><h3>{t}</h3><p>{d}</p><p class="qlabel">Open questions</p><ul>'+"".join(f"<li>{q}</li>" for q in qs)+'</ul></div>' for t,d,qs in AREAS)

pages["research.html"]=("Research | Fort Worth UAS Institute","How Fort Worth UAS Institute studies unmanned aircraft safety: focus areas, research questions, methods, and sources.",
pagehead("","Research","The Institute studies the causes of unmanned aircraft accidents and incidents and publishes its findings with sources.")+f'''
<section id="focus"><div class="wrap">
  <div class="head-row"><div><h2 class="ruled">Research areas</h2></div></div>
  <div class="three areas">{areas}</div>
</div></section>

<section class="s-white" id="method"><div class="wrap">
  <div class="head-row"><div><h2 class="ruled">Review method</h2></div></div>
  <div class="steps">
    <div><h4>Find</h4><p>Search the <a href="https://asrs.arc.nasa.gov/search/database.html" target="_blank" rel="noopener">NASA ASRS database</a> and <a href="https://carol.ntsb.gov/" target="_blank" rel="noopener">NTSB CAROL</a> for reports involving small UAS.</p></div>
    <div><h4>Code</h4><p>Record phase of flight, airspace, conditions, equipment, crew size, and contributing factors.</p></div>
    <div><h4>Compare</h4><p>Compare each event with the applicable rules, FAA guidance, and information available before the flight.</p></div>
    <div><h4>Publish</h4><p>Publish the findings with sources and data limitations.</p></div>
  </div>
  <div class="notice" style="margin-top:36px"><b>Data limitations.</b> ASRS reports are voluntary and self-reported. They describe events that occurred, not how often they occur. The Institute does not use them to estimate rates.</div>
</div></section>

<section id="baseline"><div class="wrap">
  <div class="head-row"><div><h2 class="ruled">Part 107 requirements</h2></div></div>
  <table class="regs"><tbody>{baseline}</tbody></table>
  <p class="src-note">Source: 14 CFR Part 107, Electronic Code of Federal Regulations, current as of December 3, 2026. Summaries are simplified; the regulation text governs.</p>
</div></section>

<section class="s-white"><div class="wrap two">
  <div><h2 class="ruled">Primary sources</h2><p>Articles and lessons cite their sources. The <a href="resources.html">Resources</a> page lists them in full.</p></div>
  <ul class="checks">
    <li><a href="https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107" target="_blank" rel="noopener">14 CFR Part 107</a> and <a href="https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89" target="_blank" rel="noopener">Part 89</a> (Remote ID)</li>
    <li><a href="https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_107-2A.pdf" target="_blank" rel="noopener">AC 107-2A</a> and other FAA advisory circulars</li>
    <li>The Remote Pilot <a href="https://www.faa.gov/training_testing/testing/acs" target="_blank" rel="noopener">Airman Certification Standards</a></li>
    <li>The <a href="https://www.faa.gov/air_traffic/publications/atpubs/aim_html/" target="_blank" rel="noopener">Aeronautical Information Manual</a>, Chapter 11</li>
    <li>FAA rulemaking, including the <a href="https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations" target="_blank" rel="noopener">2025 Part 108 proposal</a></li>
    <li>NASA ASRS reports and NTSB investigations</li>
  </ul>
</div></section>

<section><div class="wrap two">
  <div><h2 class="ruled">Rule changes</h2></div>
  <div><p>When a rule, advisory circular, or testing standard changes, affected articles and lessons are updated with a dated note. See the <a href="policies.html#corrections">corrections policy</a>.</p>
  <p>The Institute uses public information and general industry practice. It does not use any operator's internal or proprietary procedures.</p></div>
</div></section>
'''+SIGNUP)

# ---------------- DECONFLICTION ----------------
FAA_DALLAS="https://www.faa.gov/newsroom/faa-makes-drone-history-dallas-area"
NPRM108="https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations"
pages["deconfliction.html"]=("Deconfliction | Fort Worth UAS Institute","How Part 107 remote pilots deconflict with BVLOS operators and other low-altitude aircraft.",
pagehead("Research area","Deconfliction","Procedures for Part 107 remote pilots operating in the same airspace as BVLOS operators and other low-altitude aircraft.")+f'''
<section><div class="wrap">
  <blockquote class="regquote">"Each small unmanned aircraft must yield the right of way to all aircraft, airborne vehicles, and launch and reentry vehicles."<cite><a href="https://www.ecfr.gov/current/title-14/section-107.37" target="_blank" rel="noopener">14 CFR 107.37(a)</a></cite></blockquote>
  <div class="head-row"><div><h2 class="ruled">BVLOS operators</h2></div><p class="lede" style="font-size:1.08rem">The right-of-way rule refers to all aircraft. Below 400 feet, that includes unmanned aircraft flown beyond visual line of sight. In North Texas, BVLOS operators deliver packages to homes in several cities.</p></div>
  <div class="four">
    <div class="card"><h4>No one watching the aircraft</h4><p>Current FAA approvals allow BVLOS operators to fly without visual observers. The pilot monitors the aircraft from an operations center.</p></div>
    <div class="card"><h4>Detect-and-avoid</h4><p>BVLOS operators use detect-and-avoid systems, many of which depend on ADS-B. A Part 107 aircraft may not transmit ADS-B Out (<a href="https://www.ecfr.gov/current/title-14/section-107.53" target="_blank" rel="noopener">§ 107.53</a>) and may not appear to those systems.</p></div>
    <div class="card"><h4>Shared flight plans</h4><p>BVLOS operators in the same area exchange planned routes through UTM services, an arrangement the FAA <a href="{FAA_DALLAS}" target="_blank" rel="noopener">first authorized in the Dallas area in 2024</a>. Part 107 flights are not normally part of that exchange.</p></div>
    <div class="card"><h4>Routes and delivery points</h4><p>Flights run from a fixed launch site to addresses across a service area, below 400 feet. The aircraft slows, descends, or hovers at each delivery point.</p></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap">
  <h2 class="ruled" style="margin-bottom:40px">Deconfliction by phase of flight</h2>
  <div class="steps">
    <div><h4>Preflight</h4><p>Check NOTAMs, TFRs, and LAANC. Check whether the site is inside a BVLOS operator's published service area and locate the nearest launch site. Part 107 requires a preflight assessment of local airspace and flight restrictions (<a href="https://www.ecfr.gov/current/title-14/section-107.49" target="_blank" rel="noopener">§ 107.49</a>).</p></div>
    <div><h4>On site</h4><p>Brief the crew and visual observer on scan sectors, the direction BVLOS aircraft are likely to come from, and the plan if traffic appears (§ 107.49(b)).</p></div>
    <div><h4>In flight</h4><p>Maintain a regular scan and listen for rotors. Assume a BVLOS aircraft has not detected the Part 107 aircraft. Give way early: descend, hold, and wait until it is well clear.</p></div>
    <div><h4>Post-flight</h4><p>File a NASA ASRS report after a close call. Record the time, altitude, and direction of BVLOS traffic for the next flight at the site.</p></div>
  </div>
  <p style="margin-top:36px"><a href="frat.html">Score a planned flight with the Flight Risk Assessment Tool →</a></p>
</div></section>

<section><div class="wrap">
  <div class="head-row"><div><h2 class="ruled">Other low-altitude traffic</h2></div><p class="lede" style="font-size:1.08rem">The same procedures apply to manned aircraft and to other unmanned aircraft flown within visual line of sight.</p></div>
  <div class="three">
    <div class="card"><h4>Helicopters</h4><p>Air ambulance, news, law enforcement, and utility helicopters operate at low altitude and land off-airport.</p></div>
    <div class="card"><h4>Ag &amp; general aviation</h4><p>Agricultural aircraft, gliders, and light aircraft near small airports operate at the same altitudes as drones.</p></div>
    <div class="card"><h4>Other drones</h4><p>Inspection, survey, and public-safety crews fly within visual line of sight and can be contacted on site.</p></div>
  </div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Part 108</p><h2>The proposed BVLOS rule</h2></div>
  <div><p>In August 2025 the FAA proposed Part 108, a standard rule for BVLOS operations in place of individual waivers and exemptions. As of December 6, 2026, the final rule had not been published.</p>
  <p>The proposal would require BVLOS operators to yield to manned aircraft broadcasting ADS-B Out, and to use strategic deconfliction services over certain populated areas. The Institute's deconfliction course covers the proposal and will be revised when a final rule is published.</p>
  <p><a href="{NPRM108}" target="_blank" rel="noopener" style="color:var(--brick-l)">Read the proposed rule in the Federal Register ↗</a></p></div>
</div></section>

<section><div class="wrap center"><h2>Deconfliction for Remote Pilots</h2><p class="lede">Planned for 2027. Lesson one will be free.</p><div class="actions" style="justify-content:center"><a class="btn" href="training.html#deconfliction">Course outline</a><a class="btn line" href="frat.html">Flight Risk Tool</a></div></div></section>
''')


# ---------------- ABOUT ----------------
pages["about.html"]=("About | Fort Worth UAS Institute","About Fort Worth UAS Institute and its founder, Jonathan Pallmann.",
pagehead("","About the Institute","An independent unmanned aircraft safety organization in Fort Worth, Texas.")+'''
<section><div class="wrap two">
  <div><h2 class="ruled">Mission</h2></div>
  <div><p>Fort Worth UAS Institute studies the causes of unmanned aircraft accidents and incidents. It publishes the results as research articles and courses for remote pilots and operators.</p></div>
</div></section>

<section class="s-white" id="instructor"><div class="wrap about">
  '''+founder_visual(short=True)+'''
  <div><p class="kicker">Founder</p><h2>Jonathan Pallmann</h2>
  <p>Jonathan Pallmann is a commercial pilot and FAA-certificated remote pilot, holding a Commercial Pilot certificate with airplane single-engine land, multi-engine land, and instrument ratings and a Part 107 Remote Pilot certificate. Jonathan is working toward a Certified Flight Instructor certificate.</p>
  <p>Jonathan has worked in UAS flight testing and in Part 135 small UAS operations as a Ground Supporting Crewmember, Remote Pilot, and Repairman.</p>
  <ul class="creds" style="margin-top:28px">
    <li>Commercial Pilot <span>Airplane SEL, MEL, Instrument</span></li>
    <li>Remote Pilot <span>FAA Part 107</span></li>
    <li>Certified Flight Instructor <span>In progress</span></li>
    <li>UAS Flight Testing <span>Field experience</span></li>
    <li>Part 135 sUAS Operations <span>Ground Supporting Crewmember, Remote Pilot, Repairman</span></li>
  </ul></div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><h2 class="ruled">Independence</h2></div>
  <div><p>Fort Worth UAS Institute is privately run. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Views expressed are the author's own and do not represent any current or former employer.</p></div>
</div></section>
'''+SIGNUP)

# ---------------- RESOURCES ----------------
RES=[
("Rules and guidance",[
 ("14 CFR Part 107","The small UAS rule, from the official eCFR.","https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107"),
 ("14 CFR Part 89 (Remote ID)","The Remote ID rule, from the official eCFR.","https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89"),
 ("AC 107-2A","The FAA advisory circular that explains how to comply with Part 107 (PDF).","https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_107-2A.pdf"),
 ("Advisory Circulars","Search all FAA advisory circulars.","https://www.faa.gov/regulations_policies/advisory_circulars"),
 ("Aeronautical Information Manual","Chapter 11 covers unmanned aircraft.","https://www.faa.gov/air_traffic/publications/atpubs/aim_html/"),
 ("Part 108 Proposed Rule (2025)","The FAA's BVLOS proposal in the Federal Register. Not yet final.","https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations")]),
("Before you fly",[
 ("FAA DroneZone","Registration, Part 107 waivers, and accident reports.","https://faadronezone-access.faa.gov/"),
 ("LAANC","Near-real-time airspace authorization in controlled airspace.","https://www.faa.gov/uas/getting_started/laanc"),
 ("B4UFLY","Airspace awareness for recreational and Part 107 pilots.","https://www.faa.gov/uas/getting_started/b4ufly"),
 ("NOTAM Search","The FAA's official NOTAM search.","https://notams.aim.faa.gov/notamSearch/"),
 ("Temporary Flight Restrictions","Current TFRs on the FAA's graphic map.","https://tfr.faa.gov/"),
 ("Aviation Weather Center","METARs, TAFs, and forecasts.","https://aviationweather.gov"),
 ("Remote ID","FAA requirements and compliance options.","https://www.faa.gov/uas/getting_started/remote_id"),
 ("Part 107 Waivers","How waivers work and what the FAA looks for.","https://www.faa.gov/uas/commercial_operators/part_107_waivers")]),
("Safety reporting and data",[
 ("Report a safety event","Required within 10 days for serious injury or more than $500 in property damage (14 CFR 107.9). Here's how to file.","https://www.faa.gov/faq/how-do-i-submit-accident-report-under-small-uas-rule-part-107-faa"),
 ("NASA ASRS: file a report","Confidential, voluntary safety reporting.","https://asrs.arc.nasa.gov/report/electronic.html"),
 ("NASA ASRS Database","Search de-identified safety reports, including drone reports.","https://asrs.arc.nasa.gov/search/database.html"),
 ("NTSB CAROL","Search NTSB accident investigations.","https://carol.ntsb.gov/")]),
("Training and testing",[
 ("FAA UAS home","The FAA's main page for drone pilots and operators.","https://www.faa.gov/uas"),
 ("Certificated Remote Pilots","FAA guidance for Part 107 operations.","https://www.faa.gov/uas/commercial_operators"),
 ("Airman Certification Standards","The standards the knowledge test is built from.","https://www.faa.gov/training_testing/testing/acs"),
 ("FAASafety.gov","FAA Safety Team courses, including free recurrent training.","https://www.faasafety.gov")]),
]
res="".join(f'<div class="res-group"><h2>{g}</h2><div class="res {'res4' if len(items)%4==0 else 'res3'}">'+"".join(f'<a href="{u}" target="_blank" rel="noopener"><h4>{t} <span aria-hidden="true">↗</span></h4><p>{d}</p></a>' for t,d,u in items)+'</div></div>' for g,items in RES)
pages["resources.html"]=("Resources | Fort Worth UAS Institute","Official FAA and safety references used by Fort Worth UAS Institute.",
pagehead("Resources","Reference library","Official references for remote pilots. Links checked December 2026.")+f'''
<section><div class="wrap">{res}
<p style="margin-top:32px;color:var(--muted);font-size:.9rem">Links go to official government sources. Always check the current version of a regulation or advisory circular before relying on it.</p></div></section>
'''+SIGNUP)


# ---------------- CONTACT ----------------
pages["contact.html"]=("Contact & FAQ | Fort Worth UAS Institute","Contact Fort Worth UAS Institute, get course updates, and read frequently asked questions.",
pagehead("","Contact","Research questions, corrections, topic suggestions, and team training inquiries.")+f'''
<section><div class="wrap two">
  <div><h2 class="ruled">Email</h2>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
  <p style="color:var(--muted)">Research, articles, courses, team training, and speaking requests.<br>Fort Worth, Texas.</p></div>
  <div style="display:grid;gap:16px"><div class="card"><h4>Corrections</h4><p>Send the page and the suspected error. Confirmed errors are corrected with a dated note. <a href="mailto:{EMAIL}?subject=Correction">Report an error</a> · <a href="policies.html#corrections">Corrections policy</a></p></div>
  <div class="card"><h4>Team training</h4><p>Team and in-person training in the Fort Worth area is planned after the first course launches. <a href="mailto:{EMAIL}?subject=Team%20training">Inquire by email</a>.</p></div></div>
</div></section>
<section id="faq" class="s-white"><div class="wrap" style="max-width:860px">
  <h2 class="ruled">Frequently asked questions</h2>
  <details><summary>Who are the courses for?</summary><p>The first courses are for pilots who already hold a Part 107 certificate. A course for new pilots preparing for the knowledge test is planned for 2028.</p></details>
  <details><summary>Is the Institute affiliated with the FAA?</summary><p>No. Fort Worth UAS Institute is independent. It is not affiliated with or endorsed by the FAA or any other government agency.</p></details>
  <details><summary>Can I suggest a research topic?</summary><p>Yes. Send the question by email. Topics drawn from operational experience are given priority.</p></details>
  <details><summary>Is this FAA-approved training?</summary><p>No. Institute courses do not replace the FAA knowledge test or the FAA's free online recurrent training. A certificate of completion from the Institute is not an FAA certificate.</p></details>
  <details><summary>How much does it cost?</summary><p>Some lessons are free. Prices for full courses will be posted before the first course opens.</p></details>
  <details><summary>Is the Flight Risk Assessment Tool free?</summary><p>Yes. The online tool and the fillable PDF are free. Entries are not sent or stored.</p></details>
  <details><summary>How are courses delivered?</summary><p>Online and self-paced. Each lesson is a short video with a handout and a quiz.</p></details>
  <details><summary>When does training start?</summary><p>Deconfliction for Remote Pilots is planned for 2027, with Remote Pilot Recurrent+ later that year.</p></details>
</div></section>'''+SIGNUP)


FRAT_BODY='''
<section class="frat-wrap"><div class="wrap">
<form id="frat-form" class="frat" onsubmit="return false">
 <div class="frat-main">
  <div class="frat-meta">
   <label>Date<input type="date" id="frat-date"></label>
   <label>Remote pilot<input type="text" autocomplete="off"></label>
   <label>Aircraft<input type="text" autocomplete="off"></label>
   <label>Location<input type="text" autocomplete="off"></label>
  </div>
  <div id="frat-items"><noscript><p>This tool requires JavaScript.</p></noscript></div>
 </div>
 <aside class="frat-side">
  <div id="frat-result" class="frat-result none" aria-live="polite">
   <p class="fr-label">Total score</p>
   <p class="fr-score">0</p>
   <p class="fr-level">Not started</p>
   <p class="fr-msg"></p>
   <p class="fr-decon"></p>
   <p class="fr-ans"></p>
   <div class="fr-scale"><span><b>0 to 12</b> Low</span><span><b>13 to 24</b> Elevated</span><span><b>25+</b> High</span></div>
   <div class="fr-actions"><button type="button" class="btn" id="frat-print">Print results</button><button type="button" class="btn line" id="frat-reset">Clear</button></div>
   <a class="fr-pdf" href="assets/fwui-frat.pdf" download>Download the fillable PDF version</a>
  </div>
  <div class="frat-mit"><h3>Items to mitigate</h3><ul id="frat-mitigations"></ul></div>
 </aside>
</form>
<div id="frat-bar" class="frat-bar none" aria-hidden="true"><span class="fb-score">0</span><span class="fb-level">Not started</span><a href="#frat-result">Results</a></div>
<div class="frat-notes">
 <h2>About this tool</h2>
 <p>Each question is answered yes or no. A yes adds the points shown. A yes marked Stop conflicts with a Part 107 requirement and makes the flight a no-go, unless a waiver or authorization covers the operation.</p>
 <p>Point values and thresholds are set by Fort Worth UAS Institute. They are not an FAA standard. The remote pilot in command remains responsible for the decision to fly (<a href="https://www.ecfr.gov/current/title-14/section-107.19" target="_blank" rel="noopener">§ 107.19</a>).</p>
 <p>Nothing entered on this page is sent or stored. Clearing or closing the page erases it.</p>
 <p>Regulation references: 14 CFR Part 107 and Part 89, eCFR, current as of December 3, 2026.</p>
</div>
</div></section>
<script src="assets/frat-data.js" defer></script>
<script src="assets/frat.js" defer></script>
'''
pages["frat.html"]=("Flight Risk Assessment Tool (FRAT) | Fort Worth UAS Institute",
"A free flight risk assessment tool for Part 107 small UAS operations, with a scored deconfliction section and Part 107 stop items.",
pagehead("Tools","Flight Risk Assessment Tool","A yes/no preflight risk assessment for Part 107 small UAS operations, including airspace and deconfliction. Fill it in here or download the fillable PDF.")+FRAT_BODY)


# FRAT data for the web tool
open(os.path.join(ROOT,"assets","frat-data.js"),"w").write("/* Generated from tools/frat_data.py */\nwindow.FRAT_DATA="+json.dumps({"low":FD.LOW,"high":FD.HIGH,"sections":[{"id":i,"title":t,"items":[{"q":q,"p":p,"r":r,"m":m} for q,p,r,m in items]} for i,t,items in FD.SECTIONS]},ensure_ascii=False)+";\n")

# ---------------- POLICIES ----------------
pages["policies.html"]=("Policies | Fort Worth UAS Institute","Editorial standards, corrections, independence, and privacy at Fort Worth UAS Institute.",
pagehead("","Policies","Editorial standards, corrections, independence, and privacy.")+f'''
<section><div class="wrap policy">
  <nav class="toc" aria-label="On this page"><a href="#editorial">Editorial standards</a><a href="#corrections">Corrections</a><a href="#independence">Independence</a><a href="#not-advice">Not FAA guidance</a><a href="#privacy">Privacy</a></nav>

  <h2 id="editorial">Editorial standards</h2>
  <ul>
    <li>Claims about rules, procedures, or events cite their source. Primary sources (14 CFR, FAA guidance, NTSB reports, NASA ASRS) are used wherever they exist.</li>
    <li>Rules are described as of the date of the article. Proposed rules are labeled as proposed.</li>
    <li>Opinion and analysis are labeled and kept separate from the facts they are based on.</li>
    <li>The Institute uses public information and general industry practice. It does not publish any operator's internal or proprietary procedures.</li>
    <li>Incident case studies use de-identified public reports. They do not identify the people involved or assign blame.</li>
  </ul>

  <h2 id="corrections">Corrections</h2>
  <p>Confirmed errors are corrected, with a dated note at the end of the article stating what changed. Report errors to <a href="mailto:{EMAIL}?subject=Correction">{EMAIL}</a> with the page and the suspected error.</p>

  <h2 id="independence">Independence</h2>
  <p>Fort Worth UAS Institute is privately run. It is not affiliated with or endorsed by the FAA, the City of Fort Worth, any law-enforcement agency, or any university. The founder works in the UAS industry. Articles and courses reflect the author's own views, not those of any current or former employer.</p>
  <p>The Institute does not accept sponsorships or paid content. If that changes, sponsored material will be labeled.</p>

  <h2 id="not-advice">Not FAA guidance or legal advice</h2>
  <p>Institute articles, courses, and tools are for education. They are not FAA-approved training and are not legal or regulatory advice. Check current FAA regulations and guidance before flight, and follow instructions from air traffic control and your operator.</p>

  <h2 id="privacy">Privacy</h2>
  <p>This site does not use cookies, analytics, advertising, or tracking. Fonts and images are served from this site, not from third parties. The site is hosted on GitHub Pages, which may log visitor IP addresses for security purposes; see <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">GitHub's privacy statement</a>. Email addresses are used only to reply.</p>
  <p>The Flight Risk Assessment Tool runs in the browser. Entries are not sent or stored.</p>

  <p style="margin-top:40px;font-size:.9rem;color:var(--muted)">Last updated December 6, 2026.</p>
</div></section>
''')

for fn,(t,d,b) in pages.items():
    open(os.path.join(ROOT,fn),"w").write(layout(fn,t,d,b))

# Redirects from the earlier page names
for old,new in {"institute.html":"about.html","academics.html":"training.html","admissions.html":"contact.html","safety.html":"research.html","shared-airspace.html":"deconfliction.html"}.items():
    open(os.path.join(ROOT,old),"w").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | Fort Worth UAS Institute</title><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="https://fortworthuas.org/{new}"></head><body><p>This page has moved to <a href="{new}">{new}</a>.</p></body></html>\n')

open(os.path.join(ROOT,"404.html"),"w").write(layout("404.html","Page not found | Fort Worth UAS Institute","This page could not be found.",
'''<section class="pagehead" style="padding:0"><div class="wrap"><p class="kicker">Error 404</p><h1>Page not found</h1>
<p class="lede">The page may have moved.</p>
<div class="actions"><a class="btn" href="index.html">Home</a><a class="btn light" href="research.html">Research</a></div></div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>''').replace('<link rel="canonical" href="https://fortworthuas.org/404.html">','<meta name="robots" content="noindex">'))
print("built", list(pages))

# ---------------- BLOG (Jekyll) ----------------
# Posts are Markdown files in _posts/. GitHub Pages builds them with Jekyll.
os.makedirs(os.path.join(ROOT,"_layouts"),exist_ok=True)
os.makedirs(os.path.join(ROOT,"blog"),exist_ok=True)

DEFAULT_BODY='{{ content }}'
default=layout("{{ page.nav }}","","",DEFAULT_BODY,jekyll=True)
# active nav highlight for blog pages
default=default.replace('<a href="/blog/">Blog</a>','<a href="/blog/"{% if page.nav == "blog" %} class="on"{% endif %}>Blog</a>')
open(os.path.join(ROOT,"_layouts","default.html"),"w").write(default)

POST='''---
layout: default
nav: blog
---
<section class="pagehead post-head" style="padding:0"><div class="wrap">
  <p class="kicker"><a href="/blog/">Research Blog</a></p>
  <h1>{{ page.title }}</h1>
  {% if page.description %}<p class="lede">{{ page.description }}</p>{% endif %}
  <p class="post-meta">{{ page.author | default: "Jonathan Pallmann" }} · <time datetime="{{ page.date | date_to_xmlschema }}">{{ page.date | date: "%B %-d, %Y" }}</time>{% if page.tags.size > 0 %} · {{ page.tags | join: ", " }}{% endif %}</p>
</div></section>
<section><div class="wrap">
  <article class="prose">{{ content }}</article>
  <div class="post-foot">
    <p class="notice">This article is for education and research. It is not legal or regulatory advice. Always check current FAA regulations and guidance.</p>
    <p><a href="/blog/">← All posts</a></p>
  </div>
</div></section>
'''
open(os.path.join(ROOT,"_layouts","post.html"),"w").write(POST)

BLOG='''---
layout: default
nav: blog
title: Research Blog
description: Research articles on unmanned aircraft safety from Fort Worth UAS Institute.
---
<section class="pagehead" style="padding:0"><div class="wrap">
  <h1 class="ruled">Research Blog</h1>
  <p class="lede">Articles on unmanned aircraft safety: accident and incident reviews, human factors, equipment, deconfliction, and rule changes.</p>
</div><img class="sky" src="/assets/hero-skyline.svg" alt=""></section>
<section><div class="wrap blog">
  <div class="search">
    <label for="q" class="sr">Search posts</label>
    <input id="q" type="search" placeholder="Search posts by title, topic, or text" autocomplete="off">
    <p id="count" class="search-count"></p>
  </div>
  {% if site.posts.size > 0 %}
  <div class="post-list" id="posts">
  {% for post in site.posts %}
    <a class="post-card" href="{{ post.url }}" data-id="{{ forloop.index0 }}">
      <p class="post-meta"><time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%B %-d, %Y" }}</time>{% if post.tags.size > 0 %} · {{ post.tags | join: ", " }}{% endif %}</p>
      <h3>{{ post.title }}</h3>
      <p>{{ post.description | default: post.excerpt | strip_html | truncatewords: 40 }}</p>
    </a>
  {% endfor %}
  </div>
  {% else %}
  <div class="empty card"><h4>No articles published yet</h4><p>New articles appear here and in the <a href="/feed.xml">RSS feed</a>.</p></div>
  {% endif %}
  <p class="empty-search card" id="none" hidden>No posts match your search.</p>
  <p class="feed-link"><a href="/feed.xml">RSS feed</a></p>
</div></section>
<script>
(function(){
  var q=document.getElementById('q'),cards=[].slice.call(document.querySelectorAll('.post-card')),none=document.getElementById('none'),count=document.getElementById('count'),idx=null;
  function norm(t){return (t||'').toLowerCase();}
  function load(){if(idx)return Promise.resolve(idx);return fetch('/search.json').then(function(r){return r.json()}).then(function(d){idx=d;return d;});}
  function run(){
    var terms=norm(q.value).split(/\\s+/).filter(Boolean);
    if(!terms.length){cards.forEach(function(c){c.hidden=false});none.hidden=true;count.textContent='';history.replaceState(null,'',location.pathname);return;}
    load().then(function(d){
      var n=0;
      cards.forEach(function(c){var p=d[+c.dataset.id];var hay=norm(p.title+' '+p.description+' '+p.tags+' '+p.content);
        var ok=terms.every(function(t){return hay.indexOf(t)>-1});c.hidden=!ok;if(ok)n++;});
      none.hidden=n>0||!cards.length; if(!cards.length){none.hidden=false;}
      count.textContent=n+(n===1?' post':' posts')+' found';
      history.replaceState(null,'','?q='+encodeURIComponent(q.value));
    });
  }
  q.addEventListener('input',run);
  var m=location.search.match(/[?&]q=([^&]*)/);if(m){q.value=decodeURIComponent(m[1].replace(/\\+/g,' '));run();}
})();
</script>
'''
open(os.path.join(ROOT,"blog","index.html"),"w").write(BLOG)

SEARCH='''---
layout: null
sitemap: false
---
[{% for post in site.posts %}{"title":{{ post.title | jsonify }},"url":{{ post.url | jsonify }},"date":{{ post.date | date: "%Y-%m-%d" | jsonify }},"description":{{ post.description | jsonify }},"tags":{{ post.tags | join: " " | jsonify }},"content":{{ post.content | strip_html | normalize_whitespace | jsonify }}}{% unless forloop.last %},{% endunless %}{% endfor %}]
'''
open(os.path.join(ROOT,"search.json"),"w").write(SEARCH)
print("built blog")
