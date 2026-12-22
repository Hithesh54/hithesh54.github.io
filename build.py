"""Generate the static portfolio. Run from anywhere with Python 3.9+."""
import csv, re, os
from html import escape as e
from pathlib import Path
from urllib.parse import quote
os.chdir(Path(__file__).resolve().parent)

def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def page(path, title, content, base=""):
    nav = ''.join(f'<a href="{base}{url}">{name}</a>' for url,name in [
        ("index.html","Home"),("classes.html","Classes"),
        ("projects.html","Projects"),("docs.html","Documents")])
    Path(path).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · Hithesh Gopal Rengan</title>
<link rel="stylesheet" href="{base}portfolio.css"></head>
<body><header><nav><a class="brand" href="{base}index.html">HGR<span>.</span></a>
<div>{nav}</div><a class="email" href="mailto:hithesh.gopal@gmail.com">Contact <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a></nav></header>
<main>{content}</main>
<footer>Hithesh Gopal Rengan <a href="https://github.com/Hithesh54">GitHub <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>
<a href="https://www.linkedin.com/in/hithesh-gopal-rengan/">LinkedIn <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>
<a href="mailto:hithesh.gopal@gmail.com">Email <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a></footer></body></html>''',encoding="utf-8")

badges = ''
for cert in rows('credentials.csv'):
    image = Path('assets/badges') / cert['image']
    if not image.is_file(): raise ValueError(image)
    url = cert['verification'].strip()
    if url and not url.startswith('https://'): raise ValueError(url)
    label = f'<img alt="" src="{quote(str(image))}"><strong>{e(cert["name"])}</strong>'
    badges += f'<a href="{e(url)}">{label} <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>' if url else f'<div>{label}</div>'

hero = f'''<section class="badges" aria-label="Certifications">{badges}</section>
<section class="hero"><div><small>University of Washington · Seattle</small>
<h1>Hithesh Gopal Rengan</h1>
<p> I am an aspiring GRC professional with experience applying prescriptive analytics, technology, and systems thinking to real world problems. My background combines strong data analysis and policy writing skills focusing on communicating complex data into clear and actionable insights. In the age of AI, I excel at augmenting judgement with AI, not replacing it. I am most proficient in Python, R, SQL, and PowerBI. I am also experienced at using the MERN (MongoDB, Express, React, and Node) stack for front to back web development. Through academic and consulting-style projects, I have evaluated organization's data governance policies and the security implications of new technologies such as QR code facilitated commerce. Finally, I am keen to the growing separation between technological capabilities and regulatory capacity. I am most interested in risk or compliance analyst roles.</p>
<a class="button" href="#work">Selected projects <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a> <a href="classes.html">Browse classes →</a></div>
<img src="assets/images/WebsitePP.jpg" alt="Hithesh Gopal Rengan"></section>'''

Path('courses').mkdir(exist_ok=True)
groups = {'Graduate':[], 'Undergraduate':[]}
seen = set()
allowed = {'.pdf','.pptx','.docx','.ipynb','.zip','.csv','.txt','.xlsx','.png','.jpg'}
for course in rows('courses.csv'):
    level,code,title = (course[key].strip() for key in ('level','code','title'))
    slug = re.sub('[^a-z0-9]+','-',code.lower()).strip('-')
    if not slug or slug in seen or not title: raise ValueError(code)
    seen.add(slug)
    folder = Path('assets/documents') / slug
    folder.mkdir(parents=True,exist_ok=True)
    files = sorted((p for p in folder.iterdir() if p.is_file() and not p.is_symlink()
                    and not p.name.startswith('.') and p.suffix.lower() in allowed),
                   key=lambda p:p.name.lower())
    links = ''
    for p in files:
        label = p.stem.replace('_',' ').replace('-',' ')
        links += f'<a class="file" href="../{quote(p.as_posix())}">{e(label)} <small>{p.suffix[1:].upper()} <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></small></a>'
    count = len(files)
    if not links: links = '<p>No assignments published yet.</p>'
    dest = f'courses/{slug}.html'
    page(dest,code,f'''<article><a href="../classes.html">← All classes</a>
    <small>{level} · {e(code)}</small><h1>{e(title)}</h1>
    <h2>Assignments ({count})</h2>{links}</article>''','../')
    groups[level].append(f'''<a class="card" data-count="{count}" href="{dest}">
    <small>{e(code)} <span><svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></span></small><strong>{e(title)}</strong>
    <div>{count} assignment{"s" if count!=1 else ""}</div></a>''')

catalog = f'''<section id="courses"><small>Academic archive</small><h1>Coursework</h1>
<div class="tools"><input type="search" aria-label="Search classes" placeholder="Search by course code or title">
<select aria-label="Degree level"><option>All levels</option><option>Graduate</option><option>Undergraduate</option></select>
<label><input type="checkbox"> With assignments</label></div>
<p role="status">{len(seen)} classes</p>'''
degrees = {'Graduate':'MS in Information Management · Cybersecurity and Data Science',
           'Undergraduate':'BA in Political Science · Minors in Computer Science and Software Engineering and Data Science'}
for level,cards in groups.items():
    catalog += f'<section data-level="{level}"><h3>{level}</h3><p>{degrees[level]}</p><div class="grid">{"".join(cards)}</div></section>'
catalog += '</section><script src="filter.js"></script>'
featured = [
    ("Graduate", "MS in Information Management", "2025 – 2027 (expected)", "Data Science and Cybersecurity", [
        ("imt-558","IMT 558","Leading and Managing Enterprise Information Security"),
        ("imt-559","IMT 559","Emerging Trends in Cybersecurity"),
        ("imt-598","IMT 598","Cloud Computing with Artificial Intelligence"),
        ("imt-573","IMT 573","Data Science I")]),
    ("Undergraduate", "BA in Political Science", "2020 – 2024", "Minors in Computer Science and Software Engineering and Data Science", [
        ("css-310","CSS 310","Information Assurance and Cybersecurity"),
        ("css-342","CSS 342","Data Structures and Algorithms in C++"),
        ("css-360","CSS 360","Software Engineering"),
        ("cse-414","CSE 414","Database Systems"),
        ("q-sci-381","Q SCI 381","Probability and Statistics in R"),
        ("imt-555","IMT 555","Cybersecurity Functions")])]
education = ''
for level,degree,dates,focus,items in featured:
    links = ''.join(f'<li><a href="courses/{key}.html"><b>{code}</b>{e(name)}</a></li>' for key,code,name in items if key in seen)
    education += f'''<section class="panel"><small>{level} · {dates}</small>
    <h3>{degree}</h3><p>{focus}</p><h4>Key coursework</h4><ul>{links}</ul></section>'''
home = f'''<section class="block"><div class="heading"><div><small>University of Washington · Seattle</small>
<h2>Education</h2></div><a href="classes.html">View all {len(seen)} classes →</a></div>
<div class="pair">{education}</div></section>
<section class="block" id="work"><div class="heading"><h2>Notable projects</h2><a href="projects.html">All projects →</a></div>
<div class="grid">
<section class="panel"><small>Application security</small><h3>HusKey Manager</h3><p>I secured a password manager against SQL injection and unsafe uploads, then wrote ten regression tests to check the fixes.</p><a href="courses/imt-555.html">IMT 555 assignments →</a></section>
<section class="panel"><small>AWS hackathon finalist</small><h3>CodeAI</h3><p>My team built a tutoring platform with Amazon Bedrock that adapts lessons to each learner. We reached the finals of the AWS Breaking Barriers Hackathon.</p></section>
<section class="panel"><small>Governance and risk</small><h3>Healthcare risk assessment</h3><p>I identified over 20 risks in a simulated healthcare platform and used the six NIST CSF 2.0 functions to prioritize fixes.</p></section></div></section>'''
page('index.html','Portfolio',hero+home)

page('classes.html','Classes',catalog)
page('projects.html','Projects','''<article><small>Selected work</small><h1>Projects</h1>
<h2>HusKey Manager</h2><p>I hardened a password manager against SQL injection and cross-site scripting, restricted uploads and wrote ten automated regression tests. All ten passed.</p>
<a href="courses/imt-555.html">IMT 555 coursework <svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12"><path d="M2 10L10 2M2 2H10V10" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></a>
<h2>CodeAI</h2><p>My team built an adaptive tutoring platform with Amazon Bedrock Guardrails and Aurora PostgreSQL. We reached the finals at the AWS Breaking Barriers Hackathon.</p>
<h2>Healthcare risk assessment</h2><p>I mapped more than 20 risks across the six NIST CSF 2.0 functions and prioritized remediation for a simulated healthcare data platform.</p>
<h2>Other work</h2><p>Vendor risk assessment · Third-party risk assessment · NFL analytics · Human rights essay</p></article>''')
documents = ''
for filename,title,note in [('resume','Résumé','Education, experience and technical skills'),('transcript','Unofficial UW transcript','Student ID and birth-date field redacted')]:
    pdf = f'assets/documents/{filename}.pdf'
    if Path(pdf).is_file():
        documents += f'''<section class="document" id="{filename}">
        <div class="heading"><div><h2>{title}</h2><p>{note}</p></div>
        <div class="actions"><a href="{pdf}" target="_blank" rel="noopener">Open PDF</a><a href="{pdf}" download>Download</a></div></div>
        <iframe loading="lazy" title="{title}" src="{pdf}#view=FitH"></iframe></section>'''
page('docs.html','Documents',f'''<section class="documents"><h1>Documents</h1>
<div class="actions"><a href="#resume">Résumé ↓</a><a href="#transcript">Unofficial transcript ↓</a></div>{documents}</section>''')
print(f'Generated {len(seen)} classes. Review all public files before publishing.')
