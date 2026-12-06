"""Builds the static FWUI site pages from one shared layout.
Run from the repo root:  python3 tools/build_site.py
Edit page content below, re-run, commit the generated .html files."""
import os, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL="hello@fortworthuas.org"  # TODO: confirm once the mailbox exists

NAV=[("research.html","Research"),("blog/","Blog"),("training.html","Education"),("about.html","About"),("resources.html","Resources"),("contact.html","Contact")]

def layout(page,title,desc,body,jekyll=False):
    nav="".join(f'<a href="{h}"{" class=\"on\"" if h==page else ""}>{t}</a>' for h,t in NAV)
    html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{"{% seo %}{% feed_meta %}" if jekyll else f'''<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">'''}
<meta name="theme-color" content="#1C1A19">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="masthead"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Fort Worth UAS Institute home"><img src="assets/wordmark-horizontal.svg" alt="Fort Worth UAS Institute"></a>
  <button class="menu-toggle" aria-label="Menu" onclick="document.querySelector('.nav').classList.toggle('open')">Menu</button>
  <nav class="nav">{nav}<a class="btn" href="contact.html#updates">Get updates</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="foot">
    <div><img class="wm" src="assets/wordmark-reversed.svg" alt="Fort Worth UAS Institute"><p>Unmanned aircraft safety education and research.<br>Fort Worth, Texas.</p></div>
    <div><h4>Courses</h4><a href="training.html#deconfliction">Deconfliction for Remote Pilots</a><a href="training.html#recurrent">Remote Pilot Recurrent+</a><a href="training.html#certification">Remote Pilot Certification Course</a></div>
    <div><h4>Institute</h4><a href="research.html">Research</a><a href="blog/">Research Blog</a><a href="deconfliction.html">Deconfliction</a><a href="about.html">About</a><a href="resources.html">Resources</a></div>
    <div><h4>Contact</h4><a href="contact.html">Contact &amp; FAQ</a><a href="contact.html#updates">Get updates</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
  <div class="legal"><span>Fort Worth UAS Institute is an independent organization for unmanned aircraft safety education and research. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Instructor views are the instructor's own and do not represent any current or former employer. Course content is for training purposes; always consult current FAA regulations and guidance.</span><span>© <span class="yr">2026</span> Fort Worth UAS Institute</span></div>
</div></footer>
<script>document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear())</script>
</body>
</html>
'''
    return re.sub(r'(href|src)="(?!https?:|mailto:|#|/|\{)', r'\1="/', html)

def pagehead(kicker,title,lede):
    return f'''<section class="pagehead" style="padding:0"><div class="wrap">
  <p class="kicker">{kicker}</p><h1>{title}</h1><p class="lede">{lede}</p>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>'''

SIGNUP='''<section class="signup" id="updates"><div class="wrap">
  <div><h2>Get updates</h2>
  <p>We'll email you when we publish new research and when the first lessons are ready. No spam, and you can unsubscribe any time.</p></div>
  <!-- TODO: point action at your email-list provider (Buttondown, MailerLite, Kit) and remove onsubmit -->
  <form action="#" method="post" onsubmit="this.querySelector('button').textContent='Coming soon';return false;">
    <label for="email" class="sr">Email</label><input id="email" type="email" name="email" placeholder="Your email address" required>
    <button class="btn" type="submit">Sign up</button>
  </form>
</div></section>'''

COURSES='''<div class="three">
  <a class="course" href="training.html#deconfliction"><span class="tag hot">First course · 2027</span><h3>Deconfliction for Remote Pilots</h3><p>How to plan around, spot, and give way to other aircraft at low altitude, including drone delivery and BVLOS operations.</p><div class="meta">For current Part 107 pilots · 6 lessons</div></a>
  <a class="course" href="training.html#recurrent"><span class="tag">Late 2027</span><h3>Remote Pilot Recurrent+</h3><p>A refresher for certificated pilots: rule changes since your test, night operations, operations over people, waivers, and writing your own procedures.</p><div class="meta">For current Part 107 pilots · 6 lessons</div></a>
  <a class="course" href="training.html#certification"><span class="tag">Planned · 2028</span><h3>Remote Pilot Certification Course</h3><p>Preparation for the Part 107 knowledge test, organized by the FAA Airman Certification Standards.</p><div class="meta">For new remote pilots</div></a>
</div>'''

pages={}

# ---------------- HOME ----------------
pages["index.html"]=("Fort Worth UAS Institute | UAS Safety Education & Research",
"Fort Worth UAS Institute is an independent organization in Fort Worth, Texas, focused on unmanned aircraft safety through research and education.",
f'''<section class="hero" style="padding:0"><div class="wrap">
  <p class="kicker">UAS Safety Education &amp; Research · Fort Worth, Texas</p>
  <h1>Research and education for <em>safer drone operations.</em></h1>
  <p class="lede">Fort Worth UAS Institute is an independent organization focused on unmanned aircraft safety. We study how drone accidents and close calls happen, and turn what we learn into free articles and courses for remote pilots and operators.</p>
  <div class="actions"><a class="btn" href="research.html">Our research</a><a class="btn light" href="training.html">Education</a></div>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>

<section><div class="wrap">
  <p class="kicker">How the Institute works</p>
  <h2 style="max-width:18em;margin-bottom:48px">Research, experience, and education</h2>
  <div class="pillars">
    <div><span class="pnum">01</span><h3>Research</h3><p>We review incident reports, accident investigations, FAA rules, and published studies to understand why drone operations go wrong and what prevents it. Findings are published as short, free articles.</p><a href="research.html">Focus areas →</a></div>
    <div><span class="pnum">02</span><h3>Experience</h3><p>The founder has worked in UAS flight testing and in Part 135 drone operations as a crewmember, remote pilot, and repairman. That field work shapes both the research questions and how the material is taught.</p><a href="about.html">About the founder →</a></div>
    <div><span class="pnum">03</span><h3>Education</h3><p>Free articles and briefings for anyone, plus online courses for remote pilots. Each lesson is a short video with a handout, a quiz, and its sources.</p><a href="training.html">Education →</a></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap">
  <div class="head-row"><div><p class="kicker">Education</p><h2>Courses in development</h2></div><p class="lede" style="font-size:1.08rem">Courses are one part of what we do. The first covers deconfliction, one of our research areas, for pilots who already hold a Part 107 certificate.</p></div>
  {COURSES}
  <p style="margin-top:28px"><a href="training.html">Full course outlines →</a></p>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Why safety</p><h2>Drone operations are getting more complex.</h2></div>
  <div><p>Drones now fly at night, over people, beyond visual line of sight, and on daily delivery routes. More flights and more complex operations mean more ways for things to go wrong: loss of control, equipment failures, poor decisions under pressure, and conflicts with other aircraft.</p>
  <p>The Part 107 knowledge test checks that a pilot knows the rules. Safe operations also depend on procedures, maintenance, judgment, and crew coordination. That is what we study and teach.</p>
  <p><a href="research.html" style="color:var(--brick-l)">Our research areas →</a></p></div>
</div></section>

<section><div class="wrap about">
  <div class="portrait">Instructor photo<br>(assets/instructor.jpg)</div>
  <div><p class="kicker">Founder</p><h2>Jonathan Pallmann</h2>
  <p class="lede" style="font-size:1.1rem">Commercial pilot, Part 107 remote pilot, and CFI candidate, with experience in UAS flight testing and Part 135 drone operations.</p>
  <p><a href="about.html">Read more →</a></p></div>
</div></section>
{SIGNUP}''')

# ---------------- EDUCATION ----------------
pages["training.html"]=("Education | Fort Worth UAS Institute","Education from Fort Worth UAS Institute: free articles and online courses for remote pilots.",
pagehead("Education","Education","Free articles based on our research, and online courses for remote pilots who want to go further.")+f'''
<section><div class="wrap">{COURSES}</div></section>
<section class="s-white"><div class="wrap">
  <div class="course-row" id="deconfliction"><div class="side"><span class="tag hot">Planned for 2027</span><h3>Deconfliction for Remote Pilots</h3><p>For current Part 107 pilots<br>6 lessons · online</p></div>
  <div><p>Who else flies at low altitude, how to find out before you launch, how to spot traffic in flight, and what to do when you see it. It also covers how drone delivery and BVLOS operations work and what the proposed Part 108 rule would change. The Part 108 lesson will be revised once the final rule is published.</p>
  <ol class="lessons"><li class="free">Who Else Is Flying Down Here</li><li>Helicopters, Ag Aircraft &amp; General Aviation</li><li>How Drone Delivery Operations Work</li><li>Preflight Deconfliction: NOTAMs, Remote ID &amp; UTM</li><li>Part 108 and BVLOS</li><li>Safety Management for Small Operators</li></ol></div></div>

  <div class="course-row" id="recurrent"><div class="side"><span class="tag">Late 2027</span><h3>Remote Pilot Recurrent+</h3><p>For current Part 107 pilots<br>6 lessons · online</p></div>
  <div><p>The FAA's free online recurrent training keeps your certificate current. This course is for pilots who want more depth on the operations that come up in real work.</p>
  <ol class="lessons"><li class="free">What's Changed Since Your 107 Test</li><li>Night Operations</li><li>Operations Over People</li><li>Waivers &amp; LAANC in Practice</li><li>Writing Your Own SOPs &amp; Checklists</li><li>Airmanship &amp; Human Factors</li></ol></div></div>

  <div class="course-row" id="certification"><div class="side"><span class="tag">Planned · 2028</span><h3>Remote Pilot Certification Course</h3><p>For new remote pilots<br>online</p></div>
  <div><p>Preparation for the Part 107 knowledge test, organized by the areas of the Remote Pilot Airman Certification Standards.</p>
  <ol class="lessons"><li>Regulations</li><li>Airspace Classification &amp; Requirements</li><li>Weather &amp; Micrometeorology</li><li>Loading &amp; Performance</li><li>Operations &amp; Emergency Procedures</li><li>Aeronautical Decision-Making &amp; Physiology</li></ol></div></div>
</div></section>

<section><div class="wrap">
  <p class="kicker">Lesson format</p><h2 style="margin-bottom:40px">What each lesson includes</h2>
  <div class="steps">
    <div><h4>Video</h4><p>Usually under 20 minutes, with diagrams, flight footage, and field walkthroughs.</p></div>
    <div><h4>Handout</h4><p>The key points on paper, with every source listed.</p></div>
    <div><h4>Quiz</h4><p>A few questions to check your understanding.</p></div>
    <div><h4>Take-away</h4><p>A checklist or exercise to use on your next flight.</p></div>
  </div>
</div></section>
'''+SIGNUP)

# ---------------- RESEARCH ----------------
pages["research.html"]=("Research | Fort Worth UAS Institute","Research focus areas at Fort Worth UAS Institute: drone and manned aircraft encounters, mixed low-altitude operations, and rules in progress.",
pagehead("Research","Research","We study how unmanned aircraft accidents and close calls happen, and publish what we find in plain language.")+'''
<section id="focus"><div class="wrap">
  <div class="head-row"><div><p class="kicker">Focus areas</p><h2>What we're studying</h2></div><p class="lede" style="font-size:1.08rem">Our work starts with public data: NASA ASRS reports, NTSB investigations, FAA rules and rulemaking, and published studies. We publish findings as short, free articles.</p></div>
  <div class="three">
    <div class="card"><h4>Accidents and close calls</h4><p>Patterns in reported drone accidents and incidents: what happened, in what phase of flight, and what could have been caught earlier.</p></div>
    <div class="card"><h4>Human factors</h4><p>Decision-making, fatigue, task saturation, and pressure to complete the job, and how they show up in small UAS operations.</p></div>
    <div class="card"><h4>Equipment and maintenance</h4><p>Batteries, firmware updates, lost link, and fly-aways, and the inspection and maintenance habits that prevent them.</p></div>
    <div class="card"><h4>Deconfliction</h4><p>How drones avoid conflicts with helicopters, light aircraft, drone delivery, and BVLOS operations. <a href="deconfliction.html">More on deconfliction →</a></p></div>
    <div class="card"><h4>Safety practices for small operators</h4><p>Checklists, procedures, and safety management that work for a one- or two-person operation.</p></div>
    <div class="card"><h4>Rules in progress</h4><p>Tracking Part 108 and other rule changes, and what they mean for safety in day-to-day operations.</p></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap center"><h2>Read the research</h2><p class="lede">Findings are published on the Research Blog, and every post is searchable.</p><div class="actions" style="justify-content:center"><a class="btn" href="blog/">Go to the blog</a></div></div></section>

<section><div class="wrap two">
  <div><p class="kicker">Sources</p><h2>What we work from</h2><p>Every article and lesson cites where its claims come from. Our main sources are:</p></div>
  <ul class="checks">
    <li>14 CFR Part 107, and Part 91 where it applies</li>
    <li>FAA advisory circulars, especially AC 107-2</li>
    <li>The Remote Pilot Airman Certification Standards</li>
    <li>The Aeronautical Information Manual</li>
    <li>FAA rulemaking, including the 2025 Part 108 proposal</li>
    <li>NASA ASRS reports and NTSB investigations</li>
  </ul>
</div></section>

<section class="s-white"><div class="wrap two">
  <div><p class="kicker">Incident reports</p><h2>Learning from what's already happened</h2></div>
  <div><p>Pilots file reports with NASA's Aviation Safety Reporting System when something goes wrong or almost does. Many involve drones, and many involve two aircraft that didn't know the other was there.</p>
  <p>We review these reports for patterns and use them as case studies. Each one covers what happened, what the pilot could have known in advance, and what would have helped. Reports are de-identified, and we don't assign blame.</p></div>
</div></section>

<section><div class="wrap two">
  <div><p class="kicker">Keeping material current</p><h2>When rules change</h2></div>
  <div><p>Drone regulations change often. When a rule, advisory circular, or testing standard changes, we update the affected articles and lessons and note the change and its date.</p>
  <p>We only teach from public information and general industry practice. We don't use any operator's internal or proprietary procedures.</p>
  <div class="notice" style="margin-top:24px">Our courses are not FAA-approved training and do not replace the FAA knowledge test, the FAA's recurrent training, or your own review of current regulations.</div></div>
</div></section>
'''+SIGNUP)

# ---------------- DECONFLICTION ----------------
pages["deconfliction.html"]=("Deconfliction | Fort Worth UAS Institute","What deconfliction means for a Part 107 remote pilot, and how to do it.",
pagehead("Research area","Deconfliction: flying safely around other aircraft","Deconfliction is everything a pilot does to avoid conflict with other aircraft: before the flight, during it, and after.")+'''
<section><div class="wrap">
  <div class="head-row"><div><p class="kicker">Who else is flying</p><h2>Traffic you may meet below 400 feet</h2></div><p class="lede" style="font-size:1.08rem">The Part 107 test teaches that you must give way to other aircraft. In practice, that means knowing who they are and where to look.</p></div>
  <div class="four">
    <div class="card"><h4>Helicopters</h4><p>Air ambulance, news, law enforcement, and utility helicopters often fly low and land off-airport with little warning.</p></div>
    <div class="card"><h4>Ag &amp; general aviation</h4><p>Crop dusters, gliders, and light aircraft near small airports regularly operate in the same altitudes as drones.</p></div>
    <div class="card"><h4>Drone delivery</h4><p>Part 135 delivery operators fly regular routes in parts of North Texas and other markets.</p></div>
    <div class="card"><h4>Other drones</h4><p>Inspection, survey, and public-safety drones, including BVLOS flights under waivers.</p></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap">
  <p class="kicker">In practice</p><h2 style="margin-bottom:40px">What deconfliction looks like</h2>
  <div class="steps">
    <div><h4>Before the flight</h4><p>Check NOTAMs, TFRs, and LAANC. Look for nearby airports, heliports, and known drone operations.</p></div>
    <div><h4>On site</h4><p>Brief your visual observer. Agree on who scans where and what you'll do if traffic appears.</p></div>
    <div><h4>In flight</h4><p>Keep a regular scan, listen for engines and rotors, and descend and hold early if something approaches.</p></div>
    <div><h4>After</h4><p>If you had a close call, file a NASA ASRS report and update your procedures.</p></div>
  </div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Part 108</p><h2>The proposed BVLOS rule</h2></div>
  <div><p>In August 2025 the FAA proposed Part 108, which would let many beyond-visual-line-of-sight drone operations fly under a standard rule rather than individual waivers. As of late 2026, the final rule has not been published.</p>
  <p>If it's adopted, more drones would fly farther from their pilots. Our course covers what the proposal says and what it could mean for Part 107 pilots, and we'll revise that lesson when the final rule comes out.</p>
  <p><a href="https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations" target="_blank" rel="noopener" style="color:var(--brick-l)">Read the proposed rule in the Federal Register ↗</a></p></div>
</div></section>

<section><div class="wrap center"><h2>The first lesson is free.</h2><p class="lede">Lesson one of Deconfliction for Remote Pilots will be free to everyone on the updates list.</p><div class="actions" style="justify-content:center"><a class="btn" href="contact.html#updates">Get updates</a><a class="btn line" href="training.html#deconfliction">Course outline</a></div></div></section>
''')

# ---------------- ABOUT ----------------
pages["about.html"]=("About | Fort Worth UAS Institute","About Fort Worth UAS Institute and its founder and lead instructor, Jonathan Pallmann.",
pagehead("About","About the Institute","An independent organization in Fort Worth, Texas, focused on unmanned aircraft safety.")+'''
<section><div class="wrap two">
  <div><p class="kicker">Why it exists</p><h2>Drone operations are growing faster than safety training.</h2></div>
  <div><p>The Part 107 knowledge test checks that a pilot knows the rules. It doesn't teach much about maintaining equipment, managing risk on a real job, working with a crew, or spotting a helicopter in time.</p>
  <p>Fort Worth UAS Institute was started to improve unmanned aircraft safety by studying those problems and sharing what we learn, through published research, free articles, and courses, drawing on the founder's own experience in drone operations.</p></div>
</div></section>

<section class="s-white" id="instructor"><div class="wrap about">
  <div class="portrait">Instructor photo<br>(assets/instructor.jpg)</div>
  <div><p class="kicker">Founder</p><h2>Jonathan Pallmann</h2>
  <p>Jonathan Pallmann is a commercial pilot and FAA-certificated remote pilot. Jonathan holds a Commercial Pilot certificate with airplane single-engine land, multi-engine land, and instrument ratings, holds a Part 107 Remote Pilot certificate, and is working toward a Certified Flight Instructor certificate.</p>
  <p>Beyond the Part 107 certificate, Jonathan brings hands-on experience in UAS flight testing and in Part 135 small UAS operations, having served as a Ground Supporting Crewmember, Remote Pilot, and Repairman.</p>
  <p>Jonathan started the Institute to share what that work has taught: how operations really run, where the risks are, and how other aircraft fit in. Jonathan is also a photographer, videographer, and flight simulation enthusiast, and produces the Institute's video lessons.</p>
  <ul class="creds" style="margin-top:28px">
    <li>Commercial Pilot <span>Airplane SEL, MEL, Instrument</span></li>
    <li>Remote Pilot <span>FAA Part 107</span></li>
    <li>Certified Flight Instructor <span>In progress</span></li>
    <li>UAS Flight Testing <span>Field experience</span></li>
    <li>Part 135 sUAS Operations <span>Ground Supporting Crewmember, Remote Pilot, Repairman</span></li>
  </ul></div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Independence</p><h2>An independent school</h2></div>
  <div><p>Fort Worth UAS Institute is privately run. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Instructor views are the instructor's own and do not represent any current or former employer.</p></div>
</div></section>
'''+SIGNUP)

# ---------------- RESOURCES ----------------
R=[("14 CFR Part 107","The small UAS rule, from the official eCFR.","https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107"),
("FAA Drones (UAS)","The FAA's home page for drone pilots and operators.","https://www.faa.gov/uas"),
("Certificated Remote Pilots","FAA guidance for Part 107 commercial operations.","https://www.faa.gov/uas/commercial_operators"),
("Remote ID","FAA requirements and compliance options for Remote ID.","https://www.faa.gov/uas/getting_started/remote_id"),
("B4UFLY & LAANC","Airspace awareness and authorization tools.","https://www.faa.gov/uas/getting_started/b4ufly"),
("Airman Certification Standards","The standards the knowledge test is built from.","https://www.faa.gov/training_testing/testing/acs"),
("Advisory Circulars","Search FAA ACs, including AC 107-2.","https://www.faa.gov/regulations_policies/advisory_circulars"),
("FAASafety.gov","FAA Safety Team courses, including free recurrent training.","https://www.faasafety.gov"),
("Aviation Weather Center","METARs, TAFs, and forecasts.","https://aviationweather.gov"),
("NASA ASRS","Report safety issues confidentially, and learn from others' reports.","https://asrs.arc.nasa.gov"),
("Part 108 Proposed Rule (2025)","The FAA's BVLOS proposal in the Federal Register.","https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations")]
res="".join(f'<a href="{u}" target="_blank" rel="noopener"><h4>{t} ↗</h4><p>{d}</p></a>' for t,d,u in R)
pages["resources.html"]=("Resources | Fort Worth UAS Institute","Official FAA and safety references used by Fort Worth UAS Institute.",
pagehead("Resources","Reference library","Official sources we use in our lessons. All links go to government sites.")+f'''
<section><div class="wrap"><div class="res">{res}</div>
<p style="margin-top:32px;color:var(--muted);font-size:.9rem">Links go to official government sources. Always check the current version of a regulation or advisory circular before relying on it.</p></div></section>
'''+SIGNUP)


# ---------------- CONTACT ----------------
pages["contact.html"]=("Contact & FAQ | Fort Worth UAS Institute","Contact Fort Worth UAS Institute, get course updates, and read frequently asked questions.",
pagehead("Contact","Contact","Questions about the courses or training for a team? Send an email.")+f'''
<section><div class="wrap two">
  <div><p class="kicker">Email</p><h2>Get in touch</h2>
  <p>Email <a href="mailto:{EMAIL}">{EMAIL}</a> with questions about courses, team training, or speaking requests.</p>
  <p style="color:var(--muted)">Based in Fort Worth, Texas. Courses are online.</p></div>
  <div class="card"><h4>Team training</h4><p>Training for operator teams and in-person sessions around Fort Worth are planned after the first course launches. <a href="mailto:{EMAIL}?subject=Team%20training">Email us</a> if you're interested.</p></div>
</div></section>
'''+SIGNUP+f'''
<section id="faq" class="s-white"><div class="wrap" style="max-width:860px">
  <p class="kicker">FAQ</p><h2>Frequently asked questions</h2>
  <details><summary>Who are the courses for?</summary><p>The first courses are for pilots who already hold a Part 107 certificate. A course for new pilots preparing for the knowledge test is planned for 2028.</p></details>
  <details><summary>Is this FAA-approved training?</summary><p>No. The Institute is an independent organization. Our courses add to, but do not replace, the FAA knowledge test and the FAA's free online recurrent training. A certificate of completion from the Institute is not an FAA certificate.</p></details>
  <details><summary>How much does it cost?</summary><p>Some lessons are free. Prices for full courses will be posted before the first course opens.</p></details>
  <details><summary>How are courses delivered?</summary><p>Online and self-paced. Each lesson is a short video with a handout and a quiz.</p></details>
  <details><summary>When does training start?</summary><p>Deconfliction for Remote Pilots is planned for 2027, with Remote Pilot Recurrent+ later that year. Sign up for updates to hear when lessons are ready.</p></details>
</div></section>''')

for fn,(t,d,b) in pages.items():
    open(os.path.join(ROOT,fn),"w").write(layout(fn,t,d,b))

# Redirects from the earlier page names
for old,new in {"institute.html":"about.html","academics.html":"training.html","admissions.html":"contact.html","safety.html":"research.html","shared-airspace.html":"deconfliction.html"}.items():
    open(os.path.join(ROOT,old),"w").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | Fort Worth UAS Institute</title><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="https://fortworthuas.org/{new}"></head><body><p>This page has moved to <a href="{new}">{new}</a>.</p></body></html>\n')

open(os.path.join(ROOT,"404.html"),"w").write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found | Fort Worth UAS Institute</title><link rel="icon" href="/assets/favicon.svg"><link href="https://fonts.googleapis.com/css2?family=Barlow:wght@600;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="/styles.css"></head>
<body><section class="hero" style="padding:0"><div class="wrap"><img src="/assets/wordmark-reversed.svg" alt="Fort Worth UAS Institute" style="width:220px;margin-bottom:48px"><p class="kicker">Error 404</p><h1>Off <em>course.</em></h1><p class="lede">That page isn't on the chart. Head back to base.</p><div class="actions"><a class="btn" href="/">Return home</a></div></div><img class="sky" src="/assets/hero-skyline.svg" alt=""></section></body></html>
''')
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
  <p class="kicker">Research Blog</p><h1>Research Blog</h1>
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
  <div class="empty card"><h4>No posts yet</h4><p>The first research articles are on the way. <a href="/contact.html#updates">Sign up for updates</a> to hear when they're published.</p></div>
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
