"""Builds the static FWUI site pages from one shared layout.
Run from the repo root:  python3 tools/build_site.py
Edit page content below, re-run, commit the generated .html files."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMAIL="hello@fortworthuas.org"  # TODO: confirm once the mailbox exists

NAV=[("training.html","Training"),("safety.html","Safety"),("shared-airspace.html","Shared Airspace"),("about.html","About"),("resources.html","Resources"),("contact.html","Contact")]

def ico(d): return f'<div class="icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg></div>'
I_SHIELD=ico('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>')
I_DOC=ico('<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/>')
I_RADAR=ico('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-6"/>')
I_FIELD=ico('<path d="M3 20h18M6 20V10l6-5 6 5v10"/><path d="M10 20v-5h4v5"/>')
I_CHECK=ico('<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12l1.5 1.5L14 10M9 17h6"/>')
I_CLOCK=ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I_EYE=ico('<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>')
I_USERS=ico('<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.5 3.4-5.5 6.5-5.5s5.7 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 010 7M18 14.8c2 .8 3.2 2.6 3.6 5.2"/>')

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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header class="masthead"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Fort Worth UAS Institute home"><img src="assets/wordmark-primary.svg" alt="Fort Worth UAS Institute"></a>
  <button class="menu-toggle" aria-label="Menu" onclick="document.querySelector('.nav').classList.toggle('open')">Menu</button>
  <nav class="nav">{nav}<a class="btn" href="contact.html#updates">Get updates</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div class="foot">
    <div><img class="wm" src="assets/wordmark-reversed.svg" alt="Fort Worth UAS Institute"><p>Safety-first training for remote pilots.<br>Fort Worth, Texas.</p></div>
    <div><h4>Training</h4><a href="training.html#shared-airspace-series">Shared Airspace Series</a><a href="training.html#recurrent">Remote Pilot Recurrent+</a><a href="training.html#ground-school">Remote Pilot Ground School</a></div>
    <div><h4>Institute</h4><a href="safety.html">Safety Standards</a><a href="shared-airspace.html">Shared Airspace</a><a href="about.html">About</a><a href="resources.html">Resources</a></div>
    <div><h4>Contact</h4><a href="contact.html">Contact &amp; FAQ</a><a href="contact.html#updates">Get updates</a><a href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
  <div class="legal"><span>Fort Worth UAS Institute is an independent drone pilot ground school. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Instructor views are the instructor's own and do not represent any current or former employer. Course content is for training purposes; always consult current FAA regulations and guidance.</span><span>© <span class="yr">2026</span> Fort Worth UAS Institute</span></div>
</div></footer>
<script>document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear())</script>
</body>
</html>
'''

def pagehead(kicker,title,lede):
    return f'''<section class="pagehead" style="padding:0"><div class="wrap">
  <p class="kicker">{kicker}</p><h1>{title}</h1><p class="lede">{lede}</p>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>'''

SIGNUP='''<section class="signup" id="updates"><div class="wrap">
  <div><h2>Be first to train with us.</h2>
  <p>Get the free first lesson, <em>Sharing the Sky with Delivery Drones</em>, plus a pre-flight deconfliction checklist and early pricing when the Shared Airspace Series opens in 2027.</p></div>
  <!-- TODO: point action at your email-list provider (Buttondown, MailerLite, Kit) and remove onsubmit -->
  <form action="#" method="post" onsubmit="this.querySelector('button').textContent='Coming soon';return false;">
    <label for="email" class="sr">Email</label><input id="email" type="email" name="email" placeholder="Your email address" required>
    <button class="btn" type="submit">Notify me</button>
  </form>
</div></section>'''

COURSES='''<div class="three">
  <a class="course" href="training.html#shared-airspace-series"><span class="tag hot">First course · 2027</span><h3>Shared Airspace Series</h3><p>Deconfliction with Part 135 delivery operators, the coming Part 108 BVLOS rule, and manned traffic below 400 feet.</p><div class="meta">For current Part 107 pilots · 6 lessons</div></a>
  <a class="course" href="training.html#recurrent"><span class="tag">Late 2027</span><h3>Remote Pilot Recurrent+</h3><p>What's changed since your test, plus night operations, operations over people, waivers and LAANC, and building your own SOPs.</p><div class="meta">For current Part 107 pilots · 6 lessons</div></a>
  <a class="course" href="training.html#ground-school"><span class="tag">Planned · 2028</span><h3>Remote Pilot Ground School</h3><p>Complete Part 107 knowledge test preparation, mapped to the FAA Airman Certification Standards and taught to the same safety standard.</p><div class="meta">For new remote pilots</div></a>
</div>'''

pages={}

# ---------------- HOME ----------------
pages["index.html"]=("Fort Worth UAS Institute | Drone Pilot Ground School",
"Fort Worth UAS Institute is an independent, safety-first drone pilot ground school in Fort Worth, Texas.",
f'''<section class="hero" style="padding:0"><div class="wrap">
  <p class="kicker">Drone Pilot Ground School · Fort Worth, Texas</p>
  <h1>Certified is <em>the minimum.</em></h1>
  <p class="lede">Fort Worth UAS Institute trains remote pilots to a professional aviation safety standard. We teach the judgment the knowledge test can't measure, and how to share low-altitude airspace with delivery drones, BVLOS operations, and manned aircraft.</p>
  <div class="actions"><a class="btn" href="contact.html#updates">Get the free first lesson</a><a class="btn light" href="training.html">Explore training</a></div>
</div><img class="sky" src="assets/hero-skyline.svg" alt=""></section>

<section><div class="wrap">
  <div class="head-row"><div><p class="kicker">Our approach</p><h2>Safety is the curriculum, not a chapter.</h2></div>
  <p class="lede">The sky below 400 feet is getting busier. Delivery drones fly daily routes over North Texas, a BVLOS rule is on the way, and helicopters, ag aircraft, and general aviation still share the same air.</p></div>
  <div class="four">
    <div class="card">{I_SHIELD}<h4>Aviation-grade</h4><p>Drones taught as aviation, with the checklists, discipline, and decision-making of manned flight.</p></div>
    <div class="card">{I_DOC}<h4>Always cited</h4><p>Every lesson traces to current FAA sources. When a rule changes, the lesson is revised and the change is logged.</p></div>
    <div class="card">{I_RADAR}<h4>Shared airspace</h4><p>Our core subject: deconfliction with Part 135 delivery, Part 108 BVLOS, and manned traffic.</p></div>
    <div class="card">{I_FIELD}<h4>Taught from the field</h4><p>Instruction from a commercial pilot with UAS flight test and Part 135 drone delivery experience.</p></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap">
  <div class="head-row"><div><p class="kicker">Training</p><h2>Courses</h2></div><p class="lede" style="font-size:1.08rem">Short, self-paced video lessons that combine motion graphics, flight footage, and field walkthroughs. Each lesson comes with a study handout, a quiz, and its sources.</p></div>
  {COURSES}
  <p style="margin-top:28px"><a href="training.html">See full course outlines →</a></p>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Built in Fort Worth</p><h2>Trained where low-altitude aviation is already changing.</h2></div>
  <div><p>North Texas is one of the country's most active drone delivery regions. It sits beneath the DFW Class B shelf, with Alliance, Meacham, Spinks, and NAS JRB Fort Worth close by. Pilots trained to operate safely here are ready for airspace anywhere.</p>
  <p><a href="shared-airspace.html" style="color:var(--brick-l)">Why shared airspace matters →</a></p></div>
</div></section>

<section><div class="wrap about">
  <div class="portrait">Instructor photo<br>(assets/instructor.jpg)</div>
  <div><p class="kicker">Founder &amp; Lead Instructor</p><h2>Jonathan Pallmann</h2>
  <p class="lede" style="font-size:1.1rem">Commercial pilot and Part 107 remote pilot with UAS flight test and Part 135 drone delivery experience.</p>
  <p>Jonathan founded the Institute to give remote pilots the training culture manned aviation already takes for granted: checklists, sound decisions, and a clear picture of who else is flying.</p>
  <p><a href="about.html">About the instructor →</a></p></div>
</div></section>

<section class="s-dark center"><div class="wrap"><blockquote>"The test asks if you know the rules. We ask if you know who else is flying."<cite>Fort Worth UAS Institute</cite></blockquote></div></section>
{SIGNUP}''')

# ---------------- TRAINING ----------------
pages["training.html"]=("Training | Fort Worth UAS Institute","Courses from Fort Worth UAS Institute: the Shared Airspace Series, Remote Pilot Recurrent+, and Remote Pilot Ground School.",
pagehead("Training","Courses for remote pilots","Self-paced online video courses. Every lesson includes a study handout, a short quiz, and the FAA sources it's built on.")+f'''
<section><div class="wrap">{COURSES}</div></section>
<section class="s-white"><div class="wrap">
  <div class="course-row" id="shared-airspace-series"><div class="side"><span class="tag hot">Opening 2027</span><h3>Shared Airspace Series</h3><p>For current Part 107 pilots<br>6 lessons · self-paced · online</p></div>
  <div><p>Our first and signature course. It covers how drone delivery and BVLOS operations work, what Part 108 is expected to change, and how a Part 107 pilot deconflicts in practice. Part 108 lessons will be revised when the final rule is published.</p>
  <ol class="lessons"><li class="free">Sharing the Sky with Delivery Drones</li><li>Who Else Is Down Here: Helicopters, Ag &amp; GA</li><li>How Drone Delivery Operations Work</li><li>Deconfliction in Practice: NOTAMs, Remote ID &amp; UTM</li><li>Part 108 Explained</li><li>Safety Management for Small Operators</li></ol></div></div>

  <div class="course-row" id="recurrent"><div class="side"><span class="tag">Late 2027</span><h3>Remote Pilot Recurrent+</h3><p>For current Part 107 pilots<br>6 lessons · self-paced · online</p></div>
  <div><p>A professional refresher that goes beyond the FAA's free recurrent training. It covers what has changed since your knowledge test and the operating skills that separate a certificated pilot from a professional one.</p>
  <ol class="lessons"><li class="free">What's Changed Since Your 107 Test</li><li>Night Operations</li><li>Operations Over People</li><li>Waivers &amp; LAANC in Practice</li><li>Building Your Own SOPs &amp; Checklists</li><li>Airmanship &amp; Human Factors</li></ol></div></div>

  <div class="course-row" id="ground-school"><div class="side"><span class="tag">Planned · 2028</span><h3>Remote Pilot Ground School</h3><p>For new remote pilots<br>self-paced · online</p></div>
  <div><p>Complete preparation for the FAA Part 107 knowledge test, organized by the areas of the Remote Pilot Airman Certification Standards and taught to the same safety standard as our advanced courses.</p>
  <ol class="lessons"><li>Regulations</li><li>Airspace Classification &amp; Requirements</li><li>Weather &amp; Micrometeorology</li><li>Loading &amp; Performance</li><li>Operations &amp; Emergency Procedures</li><li>Aeronautical Decision-Making &amp; Physiology</li></ol></div></div>
</div></section>

<section><div class="wrap">
  <p class="kicker">How it works</p><h2 style="margin-bottom:40px">Every lesson, the same structure</h2>
  <div class="steps">
    <div><h4>Watch</h4><p>A short video lesson, usually under 20 minutes, built for a phone or a desk.</p></div>
    <div><h4>Study</h4><p>A printable handout with the key points, diagrams, and every source cited.</p></div>
    <div><h4>Check</h4><p>A short quiz to confirm understanding before you move on.</p></div>
    <div><h4>Apply</h4><p>A checklist or exercise you can take straight to your next flight.</p></div>
  </div>
</div></section>
'''+SIGNUP)

# ---------------- SAFETY ----------------
pages["safety.html"]=("Safety Standards | Fort Worth UAS Institute","How Fort Worth UAS Institute builds safety into every lesson: sources, currency, review, and the habits we teach.",
pagehead("Safety","Our safety standards","Safety isn't a module at the end of the course. It's how every lesson is built, checked, and kept current.")+f'''
<section><div class="wrap">
  <div class="head-row"><div><p class="kicker">How we build training</p><h2>Four commitments behind every lesson</h2></div><p class="lede" style="font-size:1.08rem">Remote pilots deserve training they can trust. These are the rules we hold ourselves to.</p></div>
  <div class="four">
    <div class="card">{I_DOC}<h4>Cited sources</h4><p>Every lesson lists its FAA sources: 14 CFR, advisory circulars, the Airman Certification Standards, and the AIM.</p></div>
    <div class="card">{I_CLOCK}<h4>Kept current</h4><p>Courses are reviewed every quarter and whenever a rule changes. A public change log records what changed and when.</p></div>
    <div class="card">{I_USERS}<h4>Second-reviewer check</h4><p>Technical lessons are checked by a second qualified reviewer before they're published.</p></div>
    <div class="card">{I_EYE}<h4>Public information only</h4><p>We teach from public sources and general industry practice, never from any operator's proprietary procedures.</p></div>
  </div>
</div></section>

<section class="s-white"><div class="wrap two">
  <div><p class="kicker">What we teach</p><h2>The habits of a professional pilot</h2><p class="lede" style="font-size:1.08rem">Passing the knowledge test proves you know the rules. Flying safely, every time, comes from habits. These run through every course.</p></div>
  <ul class="checks">
    <li>Use a written checklist for every flight, every time</li>
    <li>Check NOTAMs, TFRs, and weather before you go, not on site</li>
    <li>Know who else may be operating nearby, manned or unmanned</li>
    <li>Set personal minimums and keep them</li>
    <li>Brief your visual observer and crew before launch</li>
    <li>Have a lost-link and fly-away plan before takeoff</li>
    <li>Report hazards and close calls through NASA ASRS</li>
    <li>Debrief after every flight, and update your SOPs</li>
  </ul>
</div></section>

<section><div class="wrap two">
  <div><p class="kicker">Just culture</p><h2>Mistakes are data.</h2></div>
  <div><p>Aviation got safer by reporting errors instead of hiding them. We teach the same culture: report close calls, learn from other pilots' reports, and treat every flight as a chance to improve. Our lessons include real-world case studies drawn from public safety reports, with lessons learned and no blame.</p>
  <div class="notice" style="margin-top:24px">Our courses supplement, and do not replace, the FAA knowledge test, the FAA's free recurrent training, and your own review of current regulations.</div></div>
</div></section>
'''+SIGNUP)

# ---------------- SHARED AIRSPACE ----------------
pages["shared-airspace.html"]=("Shared Airspace | Fort Worth UAS Institute","Why deconfliction with drone delivery, BVLOS operations, and manned aircraft matters for Part 107 pilots.",
pagehead("Shared Airspace","The sky below 400 feet is getting busy.","Drone delivery, BVLOS operations, and manned aircraft all use the same low-altitude airspace. Part 107 pilots need to know how to share it.")+f'''
<section><div class="wrap">
  <div class="head-row"><div><p class="kicker">Who's flying down here</p><h2>You are not the only aircraft below 400 feet.</h2></div><p class="lede" style="font-size:1.08rem">Most Part 107 training treats the operating area as empty sky. In North Texas, it often isn't.</p></div>
  <div class="four">
    <div class="card"><h4>Drone delivery</h4><p>Part 135 delivery operators fly scheduled routes over neighborhoods and retail sites across North Texas.</p></div>
    <div class="card"><h4>BVLOS operations</h4><p>Inspection, mapping, and public-safety flights beyond visual line of sight, now under waivers and soon under Part 108.</p></div>
    <div class="card"><h4>Helicopters</h4><p>Air ambulance, news, law enforcement, and utility helicopters routinely fly at low altitude, often with little warning.</p></div>
    <div class="card"><h4>Ag &amp; general aviation</h4><p>Agricultural aircraft, gliders, and light aircraft near uncontrolled fields all share the same air.</p></div>
  </div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">What's changing</p><h2>Part 108 and the BVLOS era</h2></div>
  <div><p>In August 2025 the FAA proposed Part 108, a new rule to make beyond-visual-line-of-sight drone operations routine instead of waiver-by-waiver. As of late 2026 the final rule has not yet been published. When it is, more drones will fly farther, more often, and closer to where you operate.</p>
  <p>Our Shared Airspace Series explains what the proposal covers, what it could mean for a Part 107 pilot, and how to stay ahead of it. Part 108 lessons will be updated when the final rule is published.</p>
  <p><a href="https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations" target="_blank" rel="noopener" style="color:var(--brick-l)">Read the proposed rule in the Federal Register ↗</a></p></div>
</div></section>

<section class="s-white"><div class="wrap">
  <p class="kicker">Deconfliction in practice</p><h2 style="margin-bottom:40px">How a Part 107 pilot shares the sky</h2>
  <div class="steps">
    <div><h4>Plan</h4><p>Check NOTAMs, TFRs, and LAANC, and learn which operators fly near your site and when.</p></div>
    <div><h4>Look</h4><p>Know what delivery drones and low-flying aircraft look and sound like, and keep a dedicated scan.</p></div>
    <div><h4>Yield</h4><p>Part 107 requires you to give way to all other aircraft. Have a plan to descend and hold before you need it.</p></div>
    <div><h4>Report</h4><p>File close calls through NASA ASRS so the whole system gets safer.</p></div>
  </div>
</div></section>

<section><div class="wrap center"><h2>Start with the free lesson.</h2><p class="lede">Lesson one of the Shared Airspace Series, <em>Sharing the Sky with Delivery Drones</em>, is free.</p><div class="actions" style="justify-content:center"><a class="btn" href="contact.html#updates">Get notified when it's out</a><a class="btn line" href="training.html#shared-airspace-series">See the full outline</a></div></div></section>
''')

# ---------------- ABOUT ----------------
pages["about.html"]=("About | Fort Worth UAS Institute","About Fort Worth UAS Institute and its founder and lead instructor, Jonathan Pallmann.",
pagehead("About","An independent ground school, built from the field","Fort Worth UAS Institute was founded to raise the standard of remote pilot training, starting with the airspace we all share.")+'''
<section><div class="wrap two">
  <div><p class="kicker">Mission</p><h2>Train remote pilots to the standard of a professional aviator.</h2></div>
  <div><p class="lede" style="font-size:1.12rem">We prepare pilots to pass the test and then go well beyond it, with a real safety culture, sound judgment, and a working understanding of how to share low-altitude airspace with delivery operators, BVLOS operations, and manned aircraft.</p>
  <p>A Part 107 certificate shows that a pilot passed a test. Everything the Institute teaches is about what comes after.</p></div>
</div></section>

<section class="s-white" id="instructor"><div class="wrap about">
  <div class="portrait">Instructor photo<br>(assets/instructor.jpg)</div>
  <div><p class="kicker">Founder &amp; Lead Instructor</p><h2>Jonathan Pallmann</h2>
  <p>Jonathan Pallmann is a commercial pilot and FAA-certificated remote pilot who works where manned and unmanned aviation meet. Jonathan holds a Commercial Pilot certificate with airplane single-engine land, multi-engine land, and instrument ratings, holds a Part 107 Remote Pilot certificate, and is working toward a Certified Flight Instructor certificate.</p>
  <p>Beyond the Part 107 certificate, Jonathan brings hands-on experience in UAS flight testing and in Part 135 small UAS operations, having served as a Ground Supporting Crewmember, Remote Pilot, and Repairman. That work shows how quickly the low-altitude sky is changing, and how little most drone training prepares pilots for it.</p>
  <p>Jonathan founded Fort Worth UAS Institute to close that gap: to bring the checklists, discipline, and decision-making of manned flight training to remote pilots. A flight simulation enthusiast, photographer, and videographer, Jonathan also produces the Institute's video lessons.</p>
  <ul class="creds" style="margin-top:28px">
    <li>Commercial Pilot <span>Airplane SEL, MEL, Instrument</span></li>
    <li>Remote Pilot <span>FAA Part 107</span></li>
    <li>Certified Flight Instructor <span>In progress</span></li>
    <li>UAS Flight Testing <span>Field experience</span></li>
    <li>Part 135 sUAS Operations <span>Ground Supporting Crewmember, Remote Pilot, Repairman</span></li>
  </ul></div>
</div></section>

<section class="s-dark"><div class="wrap two">
  <div><p class="kicker" style="color:var(--brick-l)">Independence</p><h2>An independent institution</h2></div>
  <div><p>Fort Worth UAS Institute is a private, independent ground school. It is not affiliated with the City of Fort Worth, any law-enforcement agency, any university, or the FAA. Instructor views are the instructor's own and do not represent any current or former employer.</p>
  <p>We teach from public sources and general industry practice only, never from any operator's proprietary procedures.</p></div>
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
pages["resources.html"]=("Resources | Fort Worth UAS Institute","Official FAA and safety references curated by Fort Worth UAS Institute.",
pagehead("Resources","Primary sources for remote pilots","The official references every remote pilot should know. We cite these in every lesson.")+f'''
<section><div class="wrap"><div class="res">{res}</div>
<p style="margin-top:32px;color:var(--muted);font-size:.9rem">Links go to official government sources. Always check the current version of a regulation or advisory circular before relying on it.</p></div></section>
'''+SIGNUP)

# ---------------- CONTACT ----------------
pages["contact.html"]=("Contact & FAQ | Fort Worth UAS Institute","Contact Fort Worth UAS Institute, get course updates, and read frequently asked questions.",
pagehead("Contact","Get in touch","Questions about training, team courses, or the Shared Airspace Series? We'd like to hear from you.")+f'''
<section><div class="wrap two">
  <div><p class="kicker">Email</p><h2>Contact the Institute</h2>
  <p>For course questions, team training, or speaking requests, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <p style="color:var(--muted)">Based in Fort Worth, Texas. Courses are delivered online.</p></div>
  <div class="card"><h4>Interested in training your team?</h4><p>Training for operator teams and in-person sessions in the Fort Worth area are planned after launch. <a href="mailto:{EMAIL}?subject=Team%20training">Email us</a> to register interest.</p></div>
</div></section>
'''+SIGNUP+f'''
<section id="faq" class="s-white"><div class="wrap" style="max-width:860px">
  <p class="kicker">FAQ</p><h2>Frequently asked questions</h2>
  <details><summary>Who are the courses for?</summary><p>Our first courses are for current Part 107 remote pilots who want to fly to a professional standard. The full Remote Pilot Ground School for new pilots is planned for 2028.</p></details>
  <details><summary>Is this FAA-approved training?</summary><p>No. The Institute is an independent ground school. Our courses supplement, but do not replace, the FAA knowledge test and the FAA's free online recurrent training. A certificate of completion from the Institute is not an FAA certificate.</p></details>
  <details><summary>How much does it cost?</summary><p>Introductory lessons are free. Pricing for full courses will be announced before the Shared Airspace Series opens, and people on the updates list get early pricing.</p></details>
  <details><summary>How are courses delivered?</summary><p>Online and self-paced. Lessons are short videos that combine motion graphics, flight footage, and field walkthroughs, each with a study handout and a quiz.</p></details>
  <details><summary>When does training start?</summary><p>The Shared Airspace Series is planned for 2027, with Remote Pilot Recurrent+ later in 2027. Join the updates list to get the free first lesson as soon as it's ready.</p></details>
</div></section>''')

for fn,(t,d,b) in pages.items():
    open(os.path.join(ROOT,fn),"w").write(layout(fn,t,d,b))

# Redirects from the earlier page names
for old,new in {"institute.html":"about.html","academics.html":"training.html","admissions.html":"contact.html"}.items():
    open(os.path.join(ROOT,old),"w").write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | Fort Worth UAS Institute</title><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="https://fortworthuas.org/{new}"></head><body><p>This page has moved to <a href="{new}">{new}</a>.</p></body></html>\n')

open(os.path.join(ROOT,"404.html"),"w").write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found | Fort Worth UAS Institute</title><link rel="icon" href="/assets/favicon.svg"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="/styles.css"></head>
<body><section class="hero" style="padding:0"><div class="wrap"><img src="/assets/wordmark-reversed.svg" alt="Fort Worth UAS Institute" style="width:220px;margin-bottom:48px"><p class="kicker">Error 404</p><h1>Off <em>course.</em></h1><p class="lede">That page isn't on the chart. Head back to base.</p><div class="actions"><a class="btn" href="/">Return home</a></div></div><img class="sky" src="/assets/hero-skyline.svg" alt=""></section></body></html>
''')
print("built", list(pages))
