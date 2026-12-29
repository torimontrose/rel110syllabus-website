# -*- coding: utf-8 -*-
# Exact verbatim text from the live REL 110 site. Same compact system as
# FYW 1323, REL 320, and REL 224, restyled in REL 110's own teal/indigo/gold
# palette. No cover photo exists for this course, so the cover uses a
# line-art globe/compass motif matching the live site's own decorative SVGs
# instead of a photograph.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_schedule import sched_table
from rel110_data import rows as sched_rows

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "rel110-syllabus.html")

TOKENS = """
:root {
  --paper: #ffffff;
  --ink: #14242b;
  --ink-soft: #3f6168;
  --dark: #14242b;
  --on-dark: #eef2ee;
  --on-dark-soft: #c3d2d2;
  --accent-a: #3f8f82;
  --accent-strong: #4a3f82;
  --accent-b: #9c742f;
  --line: #d6e3e0;
  --callout-bg: #eef6f4;
  --photo-bg: #f3f8f7;
  --accent-mark: #e0b954;
  --font-display: "Cormorant Garamond", serif;
  --font-body: "Work Sans", sans-serif;
}
body { background: #ffffff; }
mark { background: var(--accent-mark); color: var(--ink) !important; padding: 0 3px; border-radius: 2px; font-weight: 700; }
a { color: var(--accent-strong); }
table.sched { font-size: 8.3px; }
table.sched td { padding: 3px 4px; line-height: 1.28; }
table.sched td ul { padding-left: 0.95em; }
.globe-mark { color: var(--accent-a); }
"""

HEAD = f"""<!doctype html>
<html><head><meta charset="utf-8">
<title>REL 110 Syllabus</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Work+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="print-system.css">
<style>{TOKENS}</style>
</head><body>
"""

RUNHEAD = '<div class="runhead">Spring 2027 &middot; Furman University &middot; REL 110</div>'

def item(heading, body_html, accent=False):
    return f'<div class="item"><h4>{heading}</h4><div class="prose">{body_html}</div></div>'

# Small reproduction of the site's own line-art globe/compass motif for the
# cover, standing in for a photo.
GLOBE_SVG = """
<svg class="globe-mark" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="currentColor" stroke-width="1.1" style="width:2.6in; height:2.6in; margin:0 auto; display:block;">
  <circle cx="100" cy="100" r="88"/>
  <circle cx="100" cy="100" r="80"/>
  <ellipse cx="100" cy="100" rx="30" ry="80"/>
  <ellipse cx="100" cy="100" rx="55" ry="80"/>
  <path d="M20 100 Q100 70 180 100"/>
  <path d="M20 100 Q100 130 180 100"/>
  <path d="M32 60 Q100 42 168 60"/>
  <path d="M32 140 Q100 158 168 140"/>
  <circle cx="100" cy="100" r="2.5" fill="currentColor"/>
</svg>
"""

pages = []

# ---------------- PAGE 1: COVER ----------------
pages.append(f"""
<div class="page">
  <div class="cover-hero">
    <div class="cover-eyebrow">Spring 2027 &middot; Furman University</div>
    <h1 class="cover-title" style="font-size:50px;">RELIGIONS OF<br>THE WORLD</h1>
    <p class="cover-subtitle">Sites, practices, and beliefs of Buddhism, Islam, and Indigenous religions &mdash; and the global rise of religious nationalism &mdash; REL 110</p>
  </div>
  <div class="pad" style="margin-top:0.34in;">
    {GLOBE_SVG}
    <div class="cols2" style="margin-top:0.32in;">
      <div class="side-head" style="grid-template-columns:1.1in 3px 1fr;">
        <div class="label" style="font-size:15px;">Course<br>Info</div>
        <div class="rule"></div>
        <div class="body prose">
          <p><strong>Meets:</strong> Mon / Wed / Fri, 1:30&ndash;2:20 PM &middot; <mark>Room TBD</mark></p>
          <p><strong>Instructor:</strong> Dr. Tori Montrose<br>victoria.montrose@furman.edu</p>
          <p><strong>Office:</strong> Furman Hall 206J &middot; Office hours Tue/Thu 1:00&ndash;2:00 PM, or <a href="https://outlook.office.com/book/DrToriMontrosesBookingPage@bookings.furman.edu/">by appointment</a></p>
        </div>
      </div>
      <div class="prose">
        <p style="font-size:10.8px;"><strong>Response Time:</strong> I try to respond to emails within 48 hours, Monday&ndash;Friday. If a matter is urgent or I haven&rsquo;t responded within 2 business days, please don&rsquo;t hesitate to send a follow-up email or book an appointment using the link in the Office Hours box.</p>
      </div>
    </div>
  </div>
</div>
""")

# ---------------- PAGE 2: DESCRIPTION, TEXTS, OUTCOMES ----------------
pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.3in;">
    <div class="sec-title">Course Description &amp; Learning Outcomes</div>
    <div class="prose">
      <p>In this course, we will explore and examine several of the world&rsquo;s religious traditions. Drawing from the disciplines of history, anthropology, philosophy, sociology, and ritual studies, we will learn some of the major sites, practices, figures, and beliefs of Buddhism, Islam, and Indigenous religions. We also explore the global rise of religious nationalism in the contemporary period.</p>
    </div>

    <h4 class="block-title" style="margin-top:0.2in;">Course Texts</h4>
    <ul class="prose" style="font-size:11.5px; line-height:1.5;">
      <li>Ahmad Rashin Salim. <em>Islam Explained</em>.</li>
      <li>C. Pierce Salguero. <em>Buddhish: A Guide to the 20 Most Important Buddhist Ideas for the Curious and Skeptical</em>. Beacon Press, 2022.</li>
    </ul>
    <p class="prose" style="font-size:11.5px;"><strong>All other readings and films will be made available on the course Moodle site on the assigned week.</strong></p>

    <h4 class="block-title" style="margin-top:0.2in;">Learning Outcomes</h4>
    <div class="prose">
      <ul>
        <li>We will be able to explain foundational aspects of some of the world&rsquo;s religious traditions and discuss the diversity across and within these communities, expressions, and beliefs.</li>
        <li>We will cultivate and deepen our curiosity using tools from a variety of disciplines used by religious studies scholars to analyze, summarize, and compare religious groups, texts, practices, sites, and objects.</li>
        <li>We will be able to demonstrate changes to religious traditions over time, based on the understanding that elements of religion are &ldquo;embedded in all dimensions of culture&rdquo; and that neither religion nor culture are fixed, unchanging entities. (Drawing inspiration here from Harvard University Divinity School&rsquo;s &ldquo;Religion and Public Life&rdquo; project)</li>
        <li>We will expand our ability to empathize and dialogue with people from backgrounds and with beliefs different from our own.</li>
        <li>We will engage in critical self-reflection on our understanding and perception of religion and &ldquo;world religions&rdquo; as concepts and identify changes to that understanding over time.</li>
      </ul>
    </div>
  </div>
</div>
""")

# ---------------- GRADED ELEMENTS ----------------
attendance = item("Attendance and Engagement &mdash; 20%",
  '<p>Every version of this course is unique to the combination of students that comprise it. Your presence is an essential part of the learning experience for yourself and all of us in the room with you. This course requires you to come prepared to share your questions, struggles, and ideas surrounding the readings and content we cover. Each student is expected to actively participate in all activities and discussions. There are several ways to demonstrate engagement including small group discussions, taking notes, large group discussions, polls. See <a href="#rubrics">Engagement Rubric</a>.</p>')

rrj = item("Reading and Reflection Journal (RRJ) &mdash; 25%",
  '<p>A mix of in-class and at-home short written responses to a prompt about the readings. They will frame your thinking about the readings and help prepare you for in-class discussion or reflect on your learning. Unless you have an accommodation, these journals will be handwritten. There will be 27 entries in total.</p>'
  '<ul>'
  '<li>10% of your grade for this is simply completing all of the RRJs. RRJs will be collected every few days to check for completion. To be considered complete, each entry must be a minimum of 6 sentences long and must address the prompt. RRJs missed due to an excused absence can be made up within 1 week of return to class. RRJs due to unexcused absences may not be made up.</li>'
  '<li>15% of your grade will be based on 3 grading periods. In each grading period, you will select a certain number of your strongest entries along with any required entries (indicated by a * in the RRJ column of the <a href="#schedule">Class Schedule</a>) to be graded for quality. See the <a href="#rrj-rubric">grading rubric</a> for an idea of how these entries will be graded.</li>'
  '</ul>')

quizzes = item("Quizzes &mdash; 30%",
  '<p>There will be 3 quizzes in this class (each quiz is worth 10%) with dates listed on the <a href="#schedule">syllabus schedule</a>. They will be a combination of multiple choice, short answer, and textual/image analysis. After the first quiz, all subsequent quizzes will be cumulative, but with a greater emphasis on the material taught since the previous quiz. Since we will be learning a lot of new terms in multiple global languages, a single 3x5-inch handwritten note card may be used during each quiz.</p>')

pilgrimage_short = item("Religious Pilgrimage Group Project &mdash; 15%",
  '<p>See assignment details and grading rubric on the <a href="#pilgrimage">Projects pages</a>.</p>')

interfaith_short = item("Interfaith Dialogue Simulation &mdash; 10%",
  '<p>See assignment details and grading rubric on the <a href="#interfaith">Projects pages</a>.</p>')

pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.3in;">
    <div class="sec-title" id="graded">Graded Elements</div>
    <div class="sec-kicker">How your final grade is calculated, and what each element involves. The Moodle Gradebook is never an accurate snapshot of your grade in this course &mdash; email me, visit office hours, or make an appointment to ask about your grade.</div>
    <table class="weights">
      <thead><tr><th>Component</th><th class="num">Weight</th></tr></thead>
      <tbody>
        <tr><td>Attendance and Engagement</td><td class="num">20%</td></tr>
        <tr><td>Reading and Reflection Journal (RRJ)</td><td class="num">25%</td></tr>
        <tr><td>Quizzes (3, 10% each)</td><td class="num">30%</td></tr>
        <tr><td>Religious Pilgrimage Group Project</td><td class="num">15%</td></tr>
        <tr><td>Interfaith Dialogue Simulation</td><td class="num">10%</td></tr>
      </tbody>
    </table>
    <h4 class="block-title" style="margin-top:0.15in;">Element Descriptions</h4>
    {attendance}
    {rrj}
  </div>
</div>
""")

pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.32in;">
    {quizzes}
    {pilgrimage_short}
    {interfaith_short}
  </div>
</div>
""")

# ---------------- SCHEDULE PAGES ----------------
headers = ["#", "Date", "Topic", "Pre-class Activity/Assignment", "RRJ #", "Notes"]
widths = ["0.3in", "0.9in", "1.2in", None, "0.6in", "1.1in"]

def sched_page(title, rows_slice, first=False):
    tb = sched_table(headers, rows_slice, ["topic", "preclass", "rrj", "notes"], widths)
    tbar = f'<div class="title-bar" id="schedule">{title}</div>' if first else RUNHEAD
    return f"""
<div class="page">
  {tbar}
  <div class="pad" style="margin-top:0.14in;">{tb}</div>
</div>
"""

# Row chunks tuned by height-measurement pass (see verify step below).
SCHED_CHUNKS = [(0, 15), (15, 30), (30, 43)]

first = True
for start, end in SCHED_CHUNKS:
    title = "CLASS SCHEDULE" if first else ""
    pages.append(sched_page(title, sched_rows[start:end], first=first))
    first = False

# ---------------- PROJECTS: PILGRIMAGE ----------------
pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.28in;">
    <div class="sec-title" id="pilgrimage" style="font-size:20px;">Religious Pilgrimage Group Project</div>
    <div class="prose" style="font-size:10.6px; line-height:1.48;">
      <p><strong>Objective:</strong> We will imagine and design an on-the-ground religious travel experience, gaining practical planning experience and learning about sacred sites in the religious traditions we are studying. In groups of four, you will create a narrative about a set of four religiously significant sites in either Buddhism, Islam, or an indigenous religious tradition.</p>
      <p><strong>Overview:</strong> In a Powerpoint presentation, you will imagine and design an original pilgrimage using real religious sites. Your target audience is believers/practitioners of the relevant religious tradition. It cannot be an established pilgrimage such as the sites that are part of the Hajj pilgrimage, but you may include up to one site that is also part of the Hajj pilgrimage or other pre-existing pilgrimages. Each group member will be responsible for researching and presenting on one of the four sites.</p>
      <p><strong>Format (12&ndash;15 minute Powerpoint presentation):</strong></p>
      <ol>
        <li>Each student will present 2&ndash;3 minutes on their individual site, researching at least 2 academic sources and 2 popular media sources, cited Chicago-style in a &ldquo;Bibliography&rdquo; slide. Guiding questions: physical description of the site; historical background (origins, key figures, ownership, visitors, controversies); beliefs and practices related to the site.</li>
        <li>A 3&ndash;4 minute group narrative addressing: what connects these sites; how they fit together; shared practices, beliefs, histories, cultures, and challenges; what travelers can expect to gain from this pilgrimage.</li>
        <li>Slides must also include: a labeled map of all sites; a transportation plan and recommended visiting order; a full trip budget; an itinerary (days per site, travel time to/from Greenville); a guide to proper religious observance/dress; local customs and manners; recommended foods tied to the culture(s).</li>
      </ol>
    </div>
    <h4 class="block-title" style="font-size:13px; margin-top:0.12in;" id="pilgrimage-rubric">Grading Rubric &mdash; worth 15% of your overall course grade</h4>
    <div class="prose" style="font-size:10.6px; line-height:1.48;">
      <ul>
        <li><strong>Individual site, slides and presentation (7.5%)</strong> &mdash; Demonstrates strong research preparation and effectively addresses several of the guiding questions. Clearly organized slides that are presented well. Stayed within the recommended time limits (not more than 1 minute over or 30 seconds under).</li>
        <li><strong>Group narrative slides and presentation (5%)</strong> &mdash; Demonstrates strong research preparation and effectively addresses all of the guiding questions and checklist items above. Clearly organized, well presented, within recommended time limits.</li>
        <li><strong>Peer Evaluation (2.5%)</strong></li>
      </ul>
      <p><strong>A note about group work:</strong> Effectively working in groups is one of the most essential skills you will need to be successful in the world, regardless of your chosen profession or path. How you divide the shared aspects of this project is up to your group; regular communication is key. Group members will evaluate each other, and any egregious labor gap identified may affect the project grade of the non/low-contributing group member(s).</p>
    </div>
  </div>
</div>
""")

# ---------------- PROJECTS: INTERFAITH ----------------
pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.28in;">
    <div class="sec-title" id="interfaith" style="font-size:20px;">Interfaith Dialogue Simulation</div>
    <div class="prose" style="font-size:10.6px; line-height:1.48;">
      <p><strong>Objective:</strong> To engage in an in-class insightful and appreciative dialogue simulating representatives from different faith traditions on various topics. To (temporarily) inhabit other worldviews and to practice developing and asking illuminating questions about people&rsquo;s faith.</p>
      <p><strong>Format:</strong> These dialogues take place across two class sessions (see the <a href="#schedule">Weekly Schedule</a>). You must attend both days, even the day you are not scheduled to present. Each group has three pairs of students, each representing Islam, Buddhism, or a chosen Indigenous tradition. Each group is assigned one discussion topic.</p>
      <p><strong>Flow (15 minutes per group):</strong> Opening Statements (6 min total &mdash; one student per pair gives a 2-minute statement); Dialogue (9 min total &mdash; remaining students ask and answer questions); a take-home reflective writing assignment (RRJ #26 or #27) follows.</p>
      <p><strong>Preparation:</strong> Research your assigned faith tradition&rsquo;s perspective using reliable academic sources; prepare a concise opening statement; develop 2 thoughtful questions for the other faith representatives; a notecard may be used for reference but should not be read from directly.</p>
    </div>
    <h4 class="block-title" style="font-size:13px; margin-top:0.1in;" id="interfaith-rubric">Grading Rubric &mdash; worth 10% of your overall course grade</h4>
    <div class="prose" style="font-size:10.6px; line-height:1.46;">
      <ul>
        <li>Quality/clarity of opening statement; relevance/insight of questions; thoughtfulness of responses (5%)</li>
        <li>Natural/responsive delivery style (3%)</li>
        <li>Respectful engagement in dialogue (2%)</li>
      </ul>
      <p><strong>Important:</strong> This is not a debate to prove one faith superior to others. Focus on understanding and respectfully representing your assigned tradition; engage in dialogue to deepen mutual understanding.</p>
    </div>
    <h4 class="block-title" style="font-size:13px; margin-top:0.08in;">Interfaith Dialogue Topics</h4>
    <ol class="prose" style="font-size:10.2px; line-height:1.4;">
      <li><strong>Concept of the Divine</strong> &mdash; nature of the divine/ultimate reality, and how it shapes believers&rsquo; relationship to it.</li>
      <li><strong>Human Nature and Purpose</strong> &mdash; is humanity inherently good, evil, or mixed; what is life&rsquo;s ultimate goal.</li>
      <li><strong>Suffering and Liberation</strong> &mdash; why suffering exists; prescribed paths to overcome it.</li>
      <li><strong>Ethics and Morality</strong> &mdash; key ethical principles guiding right and wrong.</li>
      <li><strong>Rituals and Practices</strong> &mdash; role of ritual/ceremony in connecting to the divine and marking life transitions.</li>
      <li><strong>Gender</strong> &mdash; conceptions of gender, its origin, and roles beyond the female-male binary.</li>
    </ol>
  </div>
</div>
""")

# ---------------- POLICIES ----------------
accessibility = item("Commitment to an Inclusive and Accessible Learning Environment",
  '<p>In the spirit of Universal Design for Learning, I will strive to provide an environment that is equitable and conducive to achievement and learning for all students. I recognize and value the many perspectives students bring to the classroom. Many factors&mdash;social identities, visible and invisible disabilities, family circumstances, physical location, mental health, access to the internet&mdash;all influence the experiences that every individual can have in this course. I am committed to building an environment to support your learning. I ask that we all be respectful of diverse opinions and of all class members, regardless of personal attribute, and that we all use inclusive language in written and oral work. I encourage persons with Student Office for Accessibility Resources (SOAR) accommodations or other needs that may impact your performance to meet with me promptly to make a plan for the semester.</p>')

absences = item("Policies on Excused Absences and Late Submissions",
  '<p>Excused absences include a documented illness or quarantine, personal reason or life event that has been documented by the Office of the Associate Academic Dean, participation in an official university event (varsity athletics, academic conferences, etc), or a religious observance. In order for an absence to be excused for a predetermined event (sports competition, religious holiday, etc), you must have provided a minimum of 48-hours notice. Additionally, any assignments due on the date of the excused absence must be turned in on time and are subject to the same late submission policy.</p>'
  '<p>Students with more than 2 unexcused absences cannot earn higher than a B in the class. More than 3 unexcused absences, no higher than a C. More than 4 unexcused absences, no higher than a D.</p>'
  '<p>Per university policy in the Furman Catalog, first year students missing more than 6 classes and all other students missing more than 9 classes whether excused or unexcused will be dropped from the class with a grade of an F.</p>'
  '<p>Late submissions following excused absences must be submitted by the new due date agreed upon by the student and Dr. Montrose. Otherwise late submissions of assignments may be accepted for partial credit depending on the circumstances. If you are struggling to submit something on time, it is always better to reach out to Dr. Montrose to request an extension ahead of the deadline, rather than after the deadline to maximize your chances of leniency!</p>')

pronoun = item("Name/Pronoun Use",
  '<p>I am committed to an environment that affirms people of all gender expressions and gender identities. I will gladly honor the name or gender pronouns that are correct for you. I will never require you to disclose this information, as I view it as your choice to share if and when you desire. If you choose to share this information, please advise me early in the semester so that I may make appropriate changes to my records.</p>')

integrity = item("Statement on Academic Integrity",
  '<p>Per <a href="https://policies.furman.edu//view.php?policy=584">Section 121.5 of Furman&rsquo;s University Policy</a>, &ldquo;All forms of academic misconduct including cheating, plagiarism, misrepresentation, and unacceptable collaboration are violations of Furman&rsquo;s academic integrity standard. Examples and explanations may be found elsewhere in official university documents (e.g., The Student Handbook and the academic integrity portion of the Furman University website).&rdquo;</p>'
  '<p>Please note: Students who are suspected of submitting writing produced in any part by an AI system will be subjected to review by the Academic Discipline Committee. For more information on Generative Artificial Intelligence use in this class, see the Generative Artificial Intelligence (GAI) policy below.</p>'
  '<p>It is always better to get a zero on an assignment rather than submitting something that violates the university&rsquo;s academic integrity policy which usually results in far worse consequences.</p>')

recordings = item("Course Activity Recordings",
  '<p>Furman University prohibits the recording of classes by students without obtaining prior, written permission of the instructor, except in cases where Furman permits a qualified student with a documented disability to record classes as a reasonable accommodation. Students are advised of this policy in the Student Handbook. Under no circumstances should recorded classes be used in any way that denigrates and/or decontextualizes the instructor or any student whose class remarks are recorded. Unauthorized dissemination of any recorded classroom proceedings, including distribution for compensation, is strictly prohibited. The improper sharing of recorded material by students or others may constitute a violation of U.S. copyright law and is a violation of campus policy.</p>')

ai_policy = item("Generative Artificial Intelligence (GAI)",
  '<p>Certain assignments in this course will permit or even encourage the use of generative artificial intelligence (GAI) tools such as ChatGPT. GAI is a subset of AI that utilizes machine learning models to create new, original content, such as images, text, or music, based on patterns and structures learned from existing data. However, the default policy is that such use is disallowed unless otherwise stated and that any such use will involve specific and explicitly communicated guidelines. As is indicated in the University academic integrity policy, use of GAI must be appropriately acknowledged and cited as you would any other source. By submitting assignments in this class, you pledge to affirm that they are your own work and you attribute use of any tools and sources. Violations of this policy will be considered academic misconduct.</p>'
  '<p>It is your responsibility to assess the validity and applicability of any GAI output that is submitted; you bear the final responsibility. You should be aware that all GAI tools have a tendency to make up incorrect facts and fake citations or confidently reassert factual errors, that code generation models have a tendency to produce inaccurate outputs, and that image generation models can occasionally come up with highly offensive products. You will be responsible for any inaccurate, biased, offensive, or otherwise unethical content you submit regardless of whether it originally comes from you or a GAI tool. Please also note that different classes at Furman may implement different GAI policies, and it is your responsibility to conform to expectations for each course.</p>')

nondiscrim = item("Nondiscrimination Policy and Sexual Misconduct",
  '<p>Furman University and its faculty are committed to supporting our students and seeking an environment that is free of bias, discrimination, and harassment. Furman does not unlawfully discriminate on the basis of race, color, national origin, sex, sexual orientation, gender identity, pregnancy, disability, age, religion, veteran status, or any other characteristic or status protected by applicable local, state, or federal law in admission, treatment, or access to, or employment in, its programs and activities.</p>'
  '<p>If you have encountered any form of discrimination or harassment, including sexual misconduct (e.g. sexual assault, sexual harassment or gender-based harassment, sexual exploitation or intimidation, stalking, intimate partner violence), we encourage you to report this to the institution. If you wish to report such an incident of misconduct, you may contact Furman&rsquo;s Title IX Coordinator, Melissa Nichols (Trone Center, Suite 215; Melissa.nichols@furman.edu; 864.294.2221).</p>'
  '<p>If you would like to speak with someone who can advise you but maintain complete confidentiality, you can talk with a counselor, a professional in the Student Health Center, or someone in the Office of Spiritual Life. If you speak with a faculty member, understand that as a mandated reporter of the University, the faculty member MUST report to the University&rsquo;s Title IX Coordinator what you share to help ensure that your safety and welfare are being addressed, consistent with the requirements of the law. However, unless there is an ongoing safety risk to you or to the Furman community, you will determine whether the university initiates any formal process. You are entitled to supportive measures (such as a no contact order or academic accommodations) regardless of whether you decide to initiate a formal process.</p>'
  '<p>Additional information about Furman&rsquo;s Sexual Misconduct Policy, how to report sexual misconduct, and your rights can be found at the Furman Title IX webpage at <a href="https://www.furman.edu/titleix">www.furman.edu/titleix</a>. You do not have to go through the experience alone.</p>')

pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.32in;">
    <div class="sec-title" id="policies">Course Policies</div>
    <div class="sec-kicker">Please read these carefully &mdash; they explain how the class runs day to day.</div>
    {absences}
    {integrity}
  </div>
</div>
""")

pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.32in;">
    {recordings}
    {ai_policy}
  </div>
</div>
""")

pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.32in;">
    {accessibility}
    {pronoun}
    {nondiscrim}
  </div>
</div>
""")

# ---------------- RUBRICS ----------------
pages.append(f"""
<div class="page">
  {RUNHEAD}
  <div class="pad" style="margin-top:0.2in;">
    <div class="sec-title" id="rubrics" style="font-size:22px;">Engagement &amp; RRJ Rubrics</div>
    <div class="sec-kicker" style="margin-bottom:0.1in;">General rubrics that apply across the semester. The Pilgrimage Project and Interfaith Dialogue Simulation have their own rubrics on the Projects pages.</div>
    <h4 class="block-title" style="margin-bottom:0.06in;">Engagement Rubric</h4>
    <p class="prose" style="font-size:10.5px; margin:0 0 0.08in;">Each class, your engagement will be assessed using the following scale:</p>
    <div class="cols3" style="font-size:10px;">
      <div class="prose">
        <h4 class="block-title" style="font-size:13px;">A-level</h4>
        <ul style="font-size:9.6px; line-height:1.3;">
          <li>Prepared to ask and answer questions, in writing or orally, based on assigned readings;</li>
          <li>Prepared with any required assignments;</li>
          <li>Focused on classroom discussions and activities (i.e., not using technology unless it aids in classroom discussion or activities, not conducting side conversations, not engaging in behaviors that disrupt the focus of others);</li>
          <li>Fully engaged in all in-class activities;</li>
          <li>Fully attentive when others are speaking; and</li>
          <li>Fully attentive to your own contributions, which includes&hellip;
            <ul style="font-size:9.6px; line-height:1.3;">
              <li>giving others the space and time to contribute;</li>
              <li>understanding that others come to our classroom with different experiences than your own; and</li>
              <li>being open to learning, including learning from your own mistakes.</li>
            </ul>
          </li>
        </ul>
      </div>
      <div class="prose">
        <h4 class="block-title" style="font-size:13px;">B-level</h4>
        <ul style="font-size:9.6px; line-height:1.3;">
          <li>Mostly prepared to ask and answer questions, in writing or orally, based on assigned readings;</li>
          <li>Prepared with any required assignments;</li>
          <li>Mostly focused on classroom discussions and activities (i.e., not using technology unless it aids in classroom discussion or activities, not conducting side conversations, not engaging in behaviors that disrupt the focus of others);</li>
          <li>Mostly engaged in all in-class activities;</li>
          <li>Mostly attentive when others are speaking; and</li>
          <li>Mostly attentive to your own contributions, which includes&hellip;
            <ul style="font-size:9.6px; line-height:1.3;">
              <li>giving others the space and time to contribute;</li>
              <li>understanding that others come to our classroom with different experiences than your own; and</li>
              <li>being open to learning, including learning from your own mistakes.</li>
            </ul>
          </li>
        </ul>
      </div>
      <div class="prose">
        <h4 class="block-title" style="font-size:13px;">C&ndash;D level</h4>
        <ul style="font-size:9.6px; line-height:1.3;">
          <li>Arrived more than 5 minutes late and/or left before the end of class;</li>
          <li>Not prepared to ask and answer questions, in writing or orally, based on assigned readings;</li>
          <li>Not prepared with some or any required assignments;</li>
          <li>Not focused on classroom discussions and activities (i.e., using technology in ways other than for use in classroom discussion or activities, conducting side conversations, engaging in behaviors that disrupt the focus of others);</li>
          <li>Not engaged in all in-class activities;</li>
          <li>Not attentive when others are speaking; OR</li>
          <li>Not attentive to your own contributions, which includes&hellip;
            <ul style="font-size:9.6px; line-height:1.3;">
              <li>Not giving others the space and time to contribute;</li>
              <li>Not understanding that others come to our classroom with different experiences than your own; and</li>
              <li>Not being open to learning, including learning from your own mistakes.</li>
            </ul>
          </li>
        </ul>
      </div>
    </div>

    <h4 class="block-title" style="margin-top:0.12in;" id="rrj-rubric">Reading and Reflection Journal (RRJ) Rubric</h4>
    <p class="prose" style="font-size:10.5px; margin:0 0 0.08in;">Scores each RRJ entry selected for quality grading, out of 10 points total.</p>
    <table class="weights" style="font-size:9.8px;">
      <thead><tr><th>Element</th><th>Aspects</th><th class="num">Points</th></tr></thead>
      <tbody>
        <tr><td>1. Comprehension</td><td>Demonstrates clear understanding of the assigned readings; accurately represents key concepts and ideas</td><td class="num">0&ndash;2</td></tr>
        <tr><td>2. Analysis</td><td>Goes beyond summary to provide insightful analysis; applies relevant analytical frameworks when appropriate</td><td class="num">0&ndash;2</td></tr>
        <tr><td>3. Depth of Reflection</td><td>Engages in meaningful personal reflection; connects ideas to own experiences or perspectives</td><td class="num">0&ndash;1</td></tr>
        <tr><td>4. Creativity</td><td>Responds imaginatively to creative prompts; demonstrates original thinking</td><td class="num">0&ndash;1</td></tr>
        <tr><td>5. Critical Thinking</td><td>Evaluates ideas critically; considers multiple perspectives</td><td class="num">0&ndash;1</td></tr>
        <tr><td>6. Connection-Making</td><td>Links concepts across different readings or topics; identifies broader implications or applications</td><td class="num">0&ndash;1</td></tr>
        <tr><td>7. Intellectual Curiosity</td><td>Raises thought-provoking questions; explores ideas beyond the immediate scope of the prompt</td><td class="num">0&ndash;1</td></tr>
        <tr><td>8. Evidence of Preparation</td><td>References specific details from assigned readings; shows thorough engagement with course materials</td><td class="num">0&ndash;1</td></tr>
        <tr><td><strong>Total</strong></td><td></td><td class="num"><strong>/10</strong></td></tr>
      </tbody>
    </table>
  </div>
</div>
""")

with open(OUT, "w") as f:
    f.write(HEAD)
    f.write("\n".join(pages))
    f.write("</body></html>")

print("wrote", OUT, "pages so far:", len(pages))
