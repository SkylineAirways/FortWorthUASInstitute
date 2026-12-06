"""Builds the static FWUI site pages from one shared layout.
Run from the repo root:  python3 tools/build_site.py
Edit page content below, re-run, commit the generated .html files."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV=[("institute.html","The Institute"),("academics.html","Academics"),("admissions.html","Admissions"),("resources.html","Resources")]

def layout(page,title,desc,body):
    nav="".join(f'<a href="{h}"{" class=\"on\"" if h==page else ""}>{t}</a>' for h,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#1C1A19">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400;1,8..60,600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<div class="utility"><div class="wrap"><span>Fort Worth, Texas · An independent drone pilot ground school</span><nav><a href="resources.html">Resources</a><a href="admissions.html#faq">FAQ</a><a href="mailto:hello@fortworthuas.org">Contact</a></nav></div></div>
<header class="masthead"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Fort Worth UAS Institute home"><img src="assets/wordmark-primary.svg" alt="Fort Worth UAS Institute"></a>
  <button class="menu-toggle" aria-label="Menu" onclick="document.querySelector('.nav').classList.toggle('open')">Menu</button>
  <nav class="nav">{nav}<a class="btn" href="admissions.html#enroll">Join the Founding Class</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="foot">
    <div><img class="seal-sm" src="assets/badge-primary.svg" alt="Fort Worth UAS Institute seal"><p>Aviation-grade training for remote pilots.<br>Fort Worth, Texas.</p></div>
    <div><h4>The Institute</h4><a href="institute.html#mission">Mission &amp; Motto</a><a href="institute.html#standards">Academic Standards</a><a href="institute.html#faculty">Faculty</a></div>
    <div><h4>Academics</h4><a href="academics.html#uas110">UAS 110 · Shared Airspace</a><a href="academics.html#uas210">UAS 210 · Recurrent+</a><a href="academics.html#uas101">UAS 101 · Ground School</a></div>
    <div><h4>Admissions</h4><a href="admissions.html#enroll">Founding Class 2027</a><a href="admissions.html#faq">FAQ</a><a href="mailto:hello@fortworthuas.org">hello@fortworthuas.org</a></div>
  </div>
  <div class="legal"><span>Fort Worth UAS Institute is an independent drone pilot ground school. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Instructor views are the instructor's own and do not represent any current or former employer. Course content is for training purposes; always consult current FAA regulations and guidance.</span><span>© <span class="yr">2026</span> Fort Worth UAS Institute</span></div>
</div></footer>
<script>document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear())</script>
</body>
</html>
'''

def pagehead(kicker,title,lede,crumb):
    return f'''<section class="pagehead" style="padding:0"><div class="wrap">
  <div class="crumbs"><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div>
  <p class="kicker">{kicker}</p><h1>{title}</h1><p class="lede">{lede}</p>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>'''

ENROLL='''<section class="enroll" id="enroll"><div class="wrap">
  <div><p class="kicker" style="color:#F6D9D2">Admissions · Founding Class of 2027</p><h2>Join the Founding Class.</h2>
  <p>Founding Class members get the free introductory lesson, <em>Sharing the Sky with Delivery Drones</em>, first, along with the pre-flight deconfliction checklist and founding-member pricing when UAS 110 opens.</p></div>
  <!-- TODO: point action at your email-list provider (Buttondown, MailerLite, Kit) and remove onsubmit -->
  <form action="#" method="post" onsubmit="this.querySelector('button').textContent='Coming soon';return false;">
    <label for="email" class="sr">Email</label><input id="email" type="email" name="email" placeholder="Your email address" required>
    <button class="btn" type="submit">Request a seat</button>
  </form>
</div></section>'''

PROGRAMS='''<div class="three">
  <a class="program featured" href="academics.html#uas110" style="text-decoration:none;color:inherit"><span class="status">Opening 2027 · First offering</span><span class="code">UAS 110</span><h3>Shared Airspace Series</h3><p>Deconfliction with Part 135 delivery operators, the coming Part 108 BVLOS rule, and manned traffic below 400 feet.</p><div class="meta">For current Part 107 holders · 6 lessons</div></a>
  <a class="program" href="academics.html#uas210" style="text-decoration:none;color:inherit"><span class="status">Late 2027</span><span class="code">UAS 210</span><h3>Remote Pilot Recurrent+</h3><p>What's changed since your test, plus night operations, operations over people, waivers and LAANC in practice, and building your own SOPs.</p><div class="meta">For current Part 107 holders · 6 lessons</div></a>
  <a class="program" href="academics.html#uas101" style="text-decoration:none;color:inherit"><span class="status">Planned · 2028</span><span class="code">UAS 101</span><h3>Remote Pilot Ground School</h3><p>Complete Part 107 knowledge test preparation mapped to the FAA Airman Certification Standards, taught to an aviation-grade standard.</p><div class="meta">For new remote pilots</div></a>
</div>'''

pages={}

pages["index.html"]=("Fort Worth UAS Institute | Drone Pilot Ground School",
"Fort Worth UAS Institute is an independent, aviation-grade drone pilot ground school in Fort Worth, Texas.",
f'''<section class="hero" style="padding:0"><div class="wrap">
  <div>
    <p class="kicker">Fort Worth, Texas · Drone Pilot Ground School</p>
    <h1>Certified is <em>the minimum.</em></h1>
    <p class="lede">Fort Worth UAS Institute trains remote pilots to an aviator's standard. We teach the safety culture and judgment the knowledge test can't measure, and how to share low-altitude airspace with delivery operators, BVLOS flights, and manned aircraft.</p>
    <div class="actions"><a class="btn" href="admissions.html#enroll">Join the Founding Class</a><a class="btn light" href="academics.html">View the catalog</a></div>
    <p class="motto"><b>Motto</b> Ultra Certificatum · <span>Beyond the certificate</span></p>
  </div>
  <img class="seal" src="assets/badge-primary.svg" alt="Fort Worth UAS Institute seal">
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>

<section><div class="wrap center">
  <p class="kicker">The Institute</p>
  <h2>A ground school built on aviation's standards.</h2>
  <p class="lede">The sky below 400 feet is getting busier. Delivery drones fly daily routes over North Texas, the BVLOS rule is on the way, and helicopters, ag aircraft, and general aviation still share the same air. Our curriculum starts where the test ends.</p>
</div>
<div class="wrap" style="margin-top:56px"><div class="four">
  <div><div class="numeral">I.</div><h4>Aviation-grade</h4><p>Drones taught as aviation, with the checklists, discipline, and judgment of manned flight.</p></div>
  <div><div class="numeral">II.</div><h4>Always cited</h4><p>Every lesson traces to current FAA sources. When the rules change, the course is revised and the change is logged.</p></div>
  <div><div class="numeral">III.</div><h4>Shared airspace</h4><p>Our signature subject: deconfliction with Part 135 delivery, Part 108 BVLOS, and manned traffic.</p></div>
  <div><div class="numeral">IV.</div><h4>Taught from the field</h4><p>Instruction from a commercial pilot who works in drone delivery operations every week.</p></div>
</div></div></section>

<section class="s-white"><div class="wrap">
  <div class="two" style="align-items:end;margin-bottom:44px"><div><p class="kicker">Academics</p><h2>Programs of study</h2></div><p class="lede" style="font-size:1.1rem">Short video lessons that combine motion graphics, flight footage, and field walkthroughs. Each lesson includes a study handout, a quiz, and a list of sources.</p></div>
  {PROGRAMS}
  <p style="margin-top:28px"><a href="academics.html">View the full course catalog →</a></p>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Built in Fort Worth</p><h2>Trained where low-altitude aviation is already changing.</h2></div>
  <div><p>North Texas is one of the country's most active drone-delivery regions. It sits beneath the DFW Class B shelf, with Alliance, Meacham, Spinks, and NAS JRB Fort Worth nearby. Remote pilots trained to operate safely here are ready for airspace anywhere.</p>
  <p>The Institute was founded in Fort Worth to teach that standard.</p></div>
</div></section>

<section><div class="wrap faculty">
  <div class="portrait">Faculty portrait<br>(assets/instructor.jpg)</div>
  <div><p class="kicker">Faculty</p><h2>Jonathan [Last name]</h2><p class="lede" style="font-size:1.15rem">Founder and Lead Instructor</p>
  <p>Jonathan flies airplanes and drones and works where the two meet. As a field test operator in drone delivery, he sees every day how the low-altitude sky over North Texas is changing. He founded the Institute to help remote pilots fly like aviators: safe, current, and ready for what comes next.</p>
  <p><a href="institute.html#faculty">Faculty profile →</a></p></div>
</div></section>

<section class="s-dark center"><div class="wrap"><blockquote>"The test asks if you know the rules. We ask if you know who else is flying."<cite>The Institute's teaching principle</cite></blockquote></div></section>
{ENROLL}''')

pages["institute.html"]=("The Institute | Fort Worth UAS Institute","Mission, motto, academic standards, and faculty of Fort Worth UAS Institute.",
pagehead("The Institute","About the Institute","An independent ground school in Fort Worth, Texas, founded to raise the standard of remote pilot training.","The Institute")+'''
<section id="mission"><div class="wrap two">
  <div><p class="kicker">Mission</p><h2>Train remote pilots to the standard of a professional aviator.</h2></div>
  <div><p class="lede" style="font-size:1.15rem">We prepare pilots to pass the test and then go beyond it, with real safety culture, sound judgment, and a working understanding of how to share low-altitude airspace with delivery operators, BVLOS operations, and manned aircraft.</p>
  <div class="rule-orn" style="margin:36px 0 24px;max-width:none"><span>MOTTO</span></div>
  <p style="font-family:var(--serif);font-size:1.6rem;margin:0;color:var(--char)"><em>Ultra Certificatum</em></p><p style="color:var(--muted)">"Beyond the certificate." A Part 107 certificate shows that a pilot passed a test. The Institute exists for everything that comes after.</p></div>
</div></section>

<section class="s-white" id="standards"><div class="wrap">
  <p class="kicker">Academic Standards</p><h2>How we teach</h2>
  <div class="four" style="margin-top:36px">
    <div><div class="numeral">I.</div><h4>Cited sources</h4><p>Every lesson lists its FAA sources: 14 CFR, Advisory Circulars, the Airman Certification Standards, and the AIM.</p></div>
    <div><div class="numeral">II.</div><h4>Regulatory currency</h4><p>Courses are reviewed quarterly and updated whenever a rule changes. A public change log records what changed and when.</p></div>
    <div><div class="numeral">III.</div><h4>Peer review</h4><p>Technical lessons are checked by a second qualified reviewer before they are published.</p></div>
    <div><div class="numeral">IV.</div><h4>Public information only</h4><p>We teach from public sources and general industry practice, never from any operator's proprietary procedures.</p></div>
  </div>
</div></section>

<section id="faculty"><div class="wrap faculty">
  <div class="portrait">Faculty portrait<br>(assets/instructor.jpg)</div>
  <div><p class="kicker">Faculty</p><h2>Jonathan [Last name]</h2><p class="lede" style="font-size:1.15rem">Founder and Lead Instructor</p>
  <p>Jonathan flies airplanes and drones and works where the two meet. As a field test operator in drone delivery, he sees every day how the low-altitude sky over North Texas is changing. He founded the Institute to help remote pilots fly like aviators: safe, current, and ready for what comes next.</p>
  <ul class="creds"><li>Commercial Pilot: Airplane Single &amp; Multi-Engine Land, Instrument</li><li>FAA Part 107 Remote Pilot</li><li>Certified Flight Instructor candidate</li><li>Field Test Operator, drone delivery operations</li></ul></div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Independence</p><h2>An independent institution</h2></div>
  <div><p>Fort Worth UAS Institute is a private, independent ground school. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Our courses supplement, and do not replace, the FAA's required knowledge testing and recurrent training.</p></div>
</div></section>
'''+ENROLL)

pages["academics.html"]=("Academics & Course Catalog | Fort Worth UAS Institute","Course catalog for Fort Worth UAS Institute: UAS 110 Shared Airspace Series, UAS 210 Recurrent+, and UAS 101 Remote Pilot Ground School.",
pagehead("Academics","Course Catalog","Each course is a series of short video lessons. Every lesson includes a study handout, a quiz, and its FAA sources.","Academics")+'''
<section><div class="wrap">
  '''+PROGRAMS+'''
</div></section>
<section class="s-white"><div class="wrap"><div class="catalog">
  <div class="course-row" id="uas110"><div class="side"><span class="code">UAS 110</span><div class="status">Opening 2027</div><p style="color:var(--muted);font-size:.9rem">For current Part 107 holders<br>6 lessons · self-paced</p></div>
  <div><h2 style="font-size:2rem">Shared Airspace Series</h2><p>The Institute's signature course. It covers how drone delivery and BVLOS operations work from the outside, what Part 108 is expected to change, and how a Part 107 pilot deconflicts in practice. Part 108 material will be revised when the final rule is published.</p>
  <ol class="lessons"><li class="free">Sharing the Sky with Delivery Drones</li><li>Who Else Is Down Here: Helicopters, Ag &amp; GA</li><li>How Drone Delivery Operations Work</li><li>Deconfliction in Practice: NOTAMs, Remote ID &amp; UTM</li><li>Part 108 Explained</li><li>Safety Management for Small Operators</li></ol></div></div>

  <div class="course-row" id="uas210"><div class="side"><span class="code">UAS 210</span><div class="status">Late 2027</div><p style="color:var(--muted);font-size:.9rem">For current Part 107 holders<br>6 lessons · self-paced</p></div>
  <div><h2 style="font-size:2rem">Remote Pilot Recurrent+</h2><p>A professional refresher that goes beyond the FAA's recurrent training. It covers what has changed since your knowledge test and the operational skills that separate a certificated pilot from a professional one.</p>
  <ol class="lessons"><li class="free">What's Changed Since Your 107 Test</li><li>Night Operations</li><li>Operations Over People</li><li>Waivers &amp; LAANC in Practice</li><li>Building Your Own SOPs &amp; Checklists</li><li>Airmanship &amp; Human Factors</li></ol></div></div>

  <div class="course-row" id="uas101"><div class="side"><span class="code">UAS 101</span><div class="status">Planned · 2028</div><p style="color:var(--muted);font-size:.9rem">For new remote pilots</p></div>
  <div><h2 style="font-size:2rem">Remote Pilot Ground School</h2><p>Complete preparation for the FAA Part 107 knowledge test, organized by the areas of the Remote Pilot Airman Certification Standards and taught to the same aviation-grade standard as our advanced courses.</p>
  <ol class="lessons"><li>Regulations</li><li>Airspace Classification &amp; Requirements</li><li>Weather &amp; Micrometeorology</li><li>Loading &amp; Performance</li><li>Operations &amp; Emergency Procedures</li><li>Aeronautical Decision-Making &amp; Physiology</li></ol></div></div>
</div></div></section>
'''+ENROLL)

pages["admissions.html"]=("Admissions | Fort Worth UAS Institute","Join the Founding Class of 2027 at Fort Worth UAS Institute.",
pagehead("Admissions","Founding Class of 2027","The Institute opens in 2027 with UAS 110, the Shared Airspace Series. Founding Class members are first in line.","Admissions")+'''
<section><div class="wrap">
  <div class="four">
    <div><div class="numeral">1</div><h4>Request a seat</h4><p>Join the Founding Class list below. There's no cost and no commitment.</p></div>
    <div><div class="numeral">2</div><h4>Free first lesson</h4><p>Receive <em>Sharing the Sky with Delivery Drones</em> and the pre-flight deconfliction checklist.</p></div>
    <div><div class="numeral">3</div><h4>Enroll</h4><p>Enroll in UAS 110 at founding-member pricing when it opens in 2027.</p></div>
    <div><div class="numeral">4</div><h4>Fly beyond</h4><p>Study at your own pace, pass each lesson's quiz, and earn your certificate of completion.</p></div>
  </div>
</div></section>
'''+ENROLL+'''
<section id="faq" class="s-white"><div class="wrap" style="max-width:860px">
  <p class="kicker">Frequently Asked Questions</p><h2>Questions</h2>
  <details><summary>Who is the Institute for?</summary><p>Our first courses are for current Part 107 remote pilots who want to operate at a professional standard. UAS 101, our full ground school for new pilots, is planned for 2028.</p></details>
  <details><summary>Is this FAA-approved training?</summary><p>No. The Institute is an independent ground school. Our courses supplement, but do not replace, the FAA knowledge test and the FAA's free online recurrent training. A certificate of completion from the Institute is not an FAA certificate.</p></details>
  <details><summary>How much does it cost?</summary><p>Introductory lessons are free. Pricing for full courses will be announced before UAS 110 opens, and Founding Class members receive founding-member pricing.</p></details>
  <details><summary>How are courses delivered?</summary><p>Online and self-paced. Lessons are short videos that combine motion graphics, flight footage, and field walkthroughs, each with a study handout and a quiz.</p></details>
  <details><summary>Do you offer in-person or team training?</summary><p>Not yet. In-person sessions in the Fort Worth area and training for operator teams are planned after launch. <a href="mailto:hello@fortworthuas.org">Contact us</a> to register interest.</p></details>
</div></section>''')

R=[("14 CFR Part 107","The small UAS rule, from the official eCFR.","https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107"),
("FAA Drones (UAS)","The FAA's home page for drone pilots and operators.","https://www.faa.gov/uas"),
("Certificated Remote Pilots","FAA guidance for Part 107 commercial operations.","https://www.faa.gov/uas/commercial_operators"),
("Remote ID","FAA requirements and compliance options for Remote ID.","https://www.faa.gov/uas/getting_started/remote_id"),
("B4UFLY & LAANC","Airspace awareness and authorization tools.","https://www.faa.gov/uas/getting_started/b4ufly"),
("Airman Certification Standards","The standards the knowledge test is built from.","https://www.faa.gov/training_testing/testing/acs"),
("Advisory Circulars","Search FAA ACs, including AC 107-2.","https://www.faa.gov/regulations_policies/advisory_circulars"),
("FAASafety.gov","FAA safety team courses, including free recurrent training.","https://www.faasafety.gov"),
("Aviation Weather Center","METARs, TAFs, and forecasts.","https://aviationweather.gov"),
("NASA ASRS","Report safety issues confidentially, and learn from others' reports.","https://asrs.arc.nasa.gov"),
("Part 108 Proposed Rule (2025)","The FAA's BVLOS proposal in the Federal Register.","https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations")]
res="".join(f'<a href="{u}" target="_blank" rel="noopener"><h4>{t} ↗</h4><p>{d}</p></a>' for t,d,u in R)
pages["resources.html"]=("Resources | Fort Worth UAS Institute","Official FAA and safety references curated by Fort Worth UAS Institute.",
pagehead("Resources","The Library","Primary sources every remote pilot should know. We cite these in every lesson.","Resources")+f'''
<section><div class="wrap"><div class="res">{res}</div>
<p style="margin-top:32px;color:var(--muted);font-size:.9rem">Links go to official government sources. Always check the current version of a regulation or advisory circular before relying on it.</p></div></section>
'''+ENROLL)

for fn,(t,d,b) in pages.items():
    open(os.path.join(ROOT,fn),"w").write(layout(fn,t,d,b))
print("built", list(pages))
