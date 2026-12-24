#!/usr/bin/env python3
"""Builds the Opportunity Marketplace from one source.

  python3 opportunity-marketplace/tools/build.py

Pages written
  opportunity-marketplace/                      the marketplace, with its two portals and volunteering
  opportunity-marketplace/superinterns/<role>/  32 internships (Sales keeps its address, sales-internship/)
  opportunity-marketplace/superfellow/<role>/   32 fellowships
  opportunity-marketplace/volunteer/            volunteer options

Edit roles_*.py, fellows.py, volunteers.py, apps.py, form.html, page.css, page.js or finder.js, then run it again.
Share pictures: python3 share.py. Checks: node test.cjs (needs jsdom)
"""
import csv, html, json, sys
from pathlib import Path
T = Path(__file__).resolve().parent; HOME = T.parent; ROOT = HOME.parent
sys.path.insert(0, str(T)); sys.dont_write_bytecode = True
import apps, fellows, volunteers, roles_functions_domains, roles_streams, roles_sectors
BASE = 'https://nbnayak88.github.io/learning-township/'
MAIL = 'connect@successlabsacademy.com'
JOIN = 'https://hub.successlabsacademy.com/web/checkout/694af8798dd872a219700dd3'
CSS, JS, FIND, FORM = ((T/n).read_text(encoding='utf-8') for n in ('page.css','page.js','finder.js','form.html'))
GROUPS = [('function','Business functions','You help run and grow SuccessLabs Academy itself.','You guide work that runs and grows SuccessLabs Academy itself.'),
 ('domain','Enterprise domains','You study the work of one department, such as HR or finance, as it exists in any industry.','You bring experience to one department, such as HR or finance, in any industry.'),
 ('stream','Architecture streams','You learn a design discipline, such as data or security, that applies to any department or industry.','You move into a design discipline, such as data or security, with the experience you have.'),
 ('sector','Industry sectors','You study how one industry earns, works and is regulated. The list follows the 11 GICS sectors.','You guide work in an industry you know, or carry your skills into a new one. The list follows the 11 GICS sectors.')]
ROLES = roles_functions_domains.R + roles_streams.R + roles_sectors.R
SECT = {r['Sector']: r for r in csv.DictReader(open(ROOT/'industry-intelligence/data/sectors.csv', encoding='utf-8'))}
for r in ROLES:
    r.setdefault('title', 'Business AI ' + r['name'] + ' Intern'); r['ftitle'] = r['title'].replace(' Intern', ' Fellow')
    r.setdefault('mode', 'Set per project'); r.setdefault('duration', 'Set per project')
BY = {r['slug']: r for r in ROLES}; F = fellows.F; V = volunteers.V
N, NV = len(ROLES), len(V)
VOLS = [dict(zip(('slug','name','theme','time','who','what','do','done'), v)) for v in V]
e = lambda s: html.escape(s, quote=False).replace("'", '’')
a = lambda s: html.escape(s.replace("'", '’'), quote=True)
ul = lambda xs, c='dots': f'<ul class="{c}">' + ''.join(f'<li>{e(x)}</li>' for x in xs) + '</ul>'

# Site paths from the repository root; rel() turns them into relative links.
P_HOME, P_INT, P_FEL, P_VOL, P_AST = 'opportunity-marketplace/', 'opportunity-marketplace/superinterns/', 'opportunity-marketplace/superfellow/', 'opportunity-marketplace/volunteer/', 'opportunity-marketplace/assets/'
def ipath(s): return 'sales-internship/' if s=='sales' else P_INT+s+'/'
def fpath(s): return P_FEL+s+'/'
def rel(frm, to):
    f=[x for x in frm.split('/') if x]; t=[x for x in to.split('/') if x]; i=0
    while i<len(f) and i<len(t) and f[i]==t[i]: i+=1
    out='../'*(len(f)-i)+'/'.join(t[i:]); return (out + ('/' if to.endswith('/') and t[i:] else '')) or './'

class Page:
    """Shared frame: head, header, footer, scripts."""
    def __init__(s, path, title, desc, share, topic, nav, cta):
        s.path, s.title, s.o = path, title, []
        s.logo = rel(path, P_AST+'sla-logo-160.png')
        url, img = BASE+path, (BASE+path+'share.png' if share is None else BASE+P_AST+'share/'+share+'.jpg')
        links = ''.join(f'<a href="{h}">{e(t)}</a>' for t,h in nav)
        s.o.append(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | SuccessLabs Academy</title>
<meta name="description" content="{a(desc)}">
<meta name="sla-cta" content="off">
<meta name="sla-ai-topic" content="{a(topic)}">
<meta name="theme-color" content="#0B0B0B">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{a(title)}">
<meta property="og:description" content="{a(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{s.logo}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Comfortaa:wght@500;600;700&display=swap" rel="stylesheet">
<style>
{CSS}</style>
</head>
<body>
<a class="skip" href="{cta[1]}">{e('Skip to: '+cta[0])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="{rel(path,P_HOME)}" aria-label="SuccessLabs Academy, Opportunity Marketplace"><img src="{s.logo}" width="56" height="56" alt=""><span>SuccessLabs<br>Academy</span></a>
    <nav aria-label="Main">{links}</nav>
    <a class="btn sm" href="{cta[1]}">{e(cta[0])}</a>
  </div>
</header>
<main id="start">
''')
    def add(s, x): s.o.append(x)
    def hero(s, status, h1, hot, role, say, right, buttons):
        s.add(f'''<section class="hero dark">
  <div class="wrap grid">
    <div>
      <p class="status">{e(status)}</p>
      <h1>{e(h1)} <span class="hot">{e(hot)}</span>{f'<span class="role">{e(role)}</span>' if role else ''}</h1>
      <p class="say">{e(say)}</p>
      <div class="row">{''.join(f'<a class="btn{" line" if i else ""}" href="{h}">{e(t)}</a>' for i,(t,h) in enumerate(buttons))}</div>
    </div>
    {right}
  </div>
</section>
''')
    def end(s, line, js, data=None, share=False):
        btn = '<button class="btn sm" type="button" id="share">Share this page</button>\n    <span class="sr" id="shareMsg" aria-live="polite"></span>' if share else ''
        d = '<script type="application/json" id="role-data">'+json.dumps(data, ensure_ascii=False).replace('<','\\u003c')+'</script>\n' if data else ''
        s.add(f'''</main>

<footer>
  <div class="wrap">
    <img src="{s.logo}" width="96" height="96" alt="SuccessLabs Academy" loading="lazy">
    <p>SuccessLabs Academy empowers mid-career business and technology professionals to transition into Business Technology with an architecture lens. {e(line)} Email <a href="mailto:{MAIL}">{MAIL}</a>.</p>
    {btn}
  </div>
</footer>
{d}<script>
{js}</script>
<script src="https://nbnayak88.github.io/learning-township/assets/success-ai.js" defer></script>
</body>
</html>
''')
        out = ROOT/s.path; out.mkdir(parents=True, exist_ok=True)
        (out/'index.html').write_text(''.join(s.o), encoding='utf-8')

BIG = lambda p: f'<img class="big" src="{rel(p,P_AST+"sla-logo-512.png")}" width="300" height="300" alt="SuccessLabs Academy">'
PASS = '<div class="pass" data-pass></div>'
def notice(first, rest): return f'<div class="pay"><div class="wrap"><b>{e(first)}</b> {rest}</div></div>\n'
def facts(xs): return '<section class="facts" aria-label="Key facts">\n  <div class="wrap"><dl>'+''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in xs)+'</dl></div>\n</section>\n'

def interest(title, who, areas_label, others, q, which='which role you want'):
    o = f'<div class="f"><label for="other">I would also consider (optional)</label><select id="other"><option value="">None</option>{others}</select></div>' if others else ''
    return (FORM.replace('@@JOIN@@',JOIN).replace('@@WHICH@@',which).replace('@@TITLE@@',e(title)).replace('@@WHO@@',''.join(f'<option>{e(x)}</option>' for x in who))
        .replace('@@AREAS@@',e(areas_label)).replace('@@OTHER@@',o).replace('@@Q@@',e(q)))
def data(p, kind, slug, title, portal, q, pick, label, note):
    return dict(to=MAIL, kind=kind, slug=slug, role=title, portal=portal, q=q.replace("'",'’'), logo=p.logo, pick=pick, pickLabel=label, note=note)

def portfolio(groups, lead):
    n = sum(len(l) for _,_,l in groups)
    btn = f'<button type="button" data-pf="all" aria-pressed="true">All {n}</button>' + ''.join(f'<button type="button" data-pf="{k}" aria-pressed="false">{e(t)}</button>' for k,t,_ in groups)
    body = ''.join(f'\n      <div class="pfg" data-g="{k}"><h3>{e(t)}</h3><ul>' + ''.join(f'<li><b>{e(x)}</b><span>{e(y)}</span></li>' for x,y in l) + '</ul></div>' for k,t,l in groups)
    return f'''
    <div id="portfolio">
    <h2>Our application portfolio</h2>
    <p class="lead">{e(lead.format(n=n))}</p>
    <div class="pff" role="group" aria-label="Filter tools by type of work">{btn}</div>
    <p class="sr" id="pfn" aria-live="polite"></p>{body}
    </div>'''

def pay(kind, extra=None):
    left = extra or ('What this page doesn’t promise', ['A role that is open now','A monthly payment','A minimum amount','A job afterwards'])
    ask = ['What must the project deliver, and by when?','Who judges the result, and how?','What is paid, and when?','What happens if the project changes or stops?']
    return f'''
<section class="sec reward dark" id="pay">
  <div class="wrap">
    <h2>Paid for outcomes, project by project</h2>
    <p class="lead">This {kind} is outcome and performance based. Pay belongs to a project and depends on what you deliver on it. It is not a salary or a monthly stipend.</p>
    <div class="two">
      <div><h3>{e(left[0])}</h3>{ul(left[1])}</div>
      <div><h3>Agree these before a project starts</h3>{ul(ask)}</div>
    </div>
  </div>
</section>
'''
def projects(xs, lead='These examples show the kind of project the role could include. They aren’t confirmed or open projects.', rule=''):
    r = f'\n    <p class="rule"><b>The rule that matters most here</b>{e(rule)}</p>' if rule else ''
    return f'''
<section class="sec tools" id="projects">
  <div class="wrap">
    <h2>Sample projects</h2>
    <p class="lead">{e(lead)}</p>
    <ul class="proj" style="--p:{len(xs)}">{''.join(f'<li><h3>{e(t)}</h3><p>{e(b)}</p><p class="end"><b>You end with</b>{e(x)}</p></li>' for t,b,x in xs)}</ul>{r}
  </div>
</section>
'''

def intern(r):
    slug, title = r['slug'], r['title']; path = ipath(slug); fn = r['group']=='function'
    L = lambda t: rel(path, t)
    p = Page(path, title, f"{title}: a potential internship at SuccessLabs Academy. {r['short']} Outcome-based pay per project, no monthly payment, no CV needed to express interest.",
        None if slug=='sales' else 'intern-'+slug, title+' (potential internship)',
        [('The work','#work'),('Projects','#projects'),('Pay','#pay'),('SuperInterns',L(P_INT)),('SuperFellow',L(P_FEL))], ('Express interest','#interest'))
    p.hero('SuperInterns: potential opportunity', *r['h1'], title, r['say'], PASS, [('Express your interest','#interest'),('Join the free Global Talent Pool','#interest')][:1]+[('All internships',L(P_INT))])
    p.add(facts([('Area',r['area_label']),('Mode',r['mode']),('Duration',r['duration']),('Pay','Outcome based, per project')]))
    p.add(notice('This is a potential opportunity, not a confirmed opening.','Express your interest by joining our free Global Talent Pool, and we can contact you when a project fits. Pay is per project and depends on outcomes. There is no monthly payment. <a href="#pay">See how pay works</a>'))
    n = {5:'Five',7:'Seven'}[len(r['areas'])]
    p.add(f'''
<section class="sec" id="work">
  <div class="wrap">
    <h2>What you could work on</h2>
    <p class="lead">{n} areas make up the role. Open each one, and mark the areas that interest you. They’ll be added to your message.</p>
    <div class="areas" id="areas">''')
    for i,(t,b,ai) in enumerate(r['areas']):
        tip = f'<p class="ai"><b>Where AI helps</b>{e(ai)}</p>' if ai else ''
        p.add(f'''
      <h3><button type="button" aria-expanded="{'true' if i==0 else 'false'}" aria-controls="a{i}">{e(t)}</button></h3>
      <div class="area" id="a{i}" data-area="{a(t)}"{'' if i==0 else ' hidden'}><h4>{e(t)}</h4><div class="cols">{ul(b)}</div>{tip}</div>''')
    p.add('\n    </div>'+(f'<p class="lead">{e(r["also"])}</p>' if r.get('also') else '')+'\n  </div>\n</section>\n')
    if r['group']=='sector':
        s = SECT[r['name']]
        p.add(f'''
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <h2>The sector from start to finish</h2>
    <p class="lead">{e(s['What it covers'])}</p>
    <ol class="chain">{''.join(f'<li>{e(x.strip().replace("&","and"))}</li>' for x in s['Value chain'].split('→'))}</ol>
  </div>
</section>
''')
    p.add(projects(r['projects'], rule=r['rule']))
    p.add(f'''
<section class="sec">
  <div class="wrap">
    <h2>Tools you could work with</h2>
    <dl class="tbl">{''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in r['tools'])}</dl>''')
    if slug=='sales': p.add(portfolio(apps.SALES, 'These {n} apps are part of the SuccessLabs Academy toolkit. Pick a type of work to see what we use for it. The ones you use will depend on the project.'))
    if slug=='operations': p.add(portfolio(apps.OPS, 'These {n} tools are the SuccessLabs Academy toolkit. Pick a type of work to see what we use for it. The ones you use will depend on the project.'))
    if fn: right=(r.get('measured_title','How success is measured'), ul(r['measured']))
    elif r['group']=='domain': right=('Subjects in this domain', ul(r['series'],'dots subj')+f'<p style="margin-top:18px"><a href="{L(r["academy"])}">Explore the {e(r["name"])} academy</a></p>')
    elif r['group']=='stream': right=('What you may build', ul(r['build']))
    else:
        s=SECT[r['name']]; right=('How the sector measures itself', ul([x.strip() for x in s['KPIs'].split(';')])+'<p style="margin-top:22px;font-weight:700">Limits you’ll learn to respect</p>'+ul([x.strip() for x in s['Constraints'].split(';')]))
    link = f'<p style="margin-top:18px"><a href="{L("industry-intelligence/")}">{e(r["link"][0])}</a>. {e(r["link"][2])}</p>' if r.get('link') else ''
    p.add(f'''
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap two">
    <div><h2>What you can learn</h2>{ul(r['learn'])}{link}</div>
    <div><h2>{e(right[0])}</h2>{right[1]}</div>
  </div>
</section>
''')
    p.add(pay('internship', ('What rewards can include',['Performance-based incentives','Revenue share','Sales commissions','Referral incentives','Performance bonuses','Scholarships and learning credits','Premium program access','Certification, mentorship and leadership opportunities']) if slug=='sales' else None))
    p.add(f'''
<section class="sec" id="path">
  <div class="wrap">
    <h2>Where the role can lead</h2>
    <p class="lead">A direction to grow in, not a promised promotion.</p>
    <ol class="stairs" style="--n:{len(r['path'])}">{''.join(f'<li style="--i:{i}">'+('<em>You start here</em>' if i==0 else '')+f'<b>{e(t)}</b><span>{e(d)}</span></li>' for i,(t,d) in enumerate(r['path']))}</ol>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap two">
    <div>
      <h2>Who it suits</h2>
      {ul(r['who'])}{f'<p style="margin-top:18px;font-weight:700">{e(r["whonote"])}</p>' if r['whonote'] else ''}
    </div>
    <div>
      <h2>Check yourself</h2>
      <p class="lead" style="margin-top:10px;font-size:16px">Tick what describes you. This is only for you and isn’t part of your message.</p>
      <div class="fit" id="fit">{''.join(f'<label class="ck"><input type="checkbox"><span>{e(x)}</span></label>' for x in r['fit'])}
        <p id="fitOut" aria-live="polite" hidden></p>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="similar" style="padding-top:0">
  <div class="wrap">
    <h2>Easily confused with</h2>
    <ul class="vs">{''.join(f'<li><a href="{L(ipath(s))}">{e(BY[s]["title"])}</a><span>{e(t)}</span></li>' for s,t in r['vs'])}<li><a href="{L(fpath(slug))}">{e(r['ftitle'])}</a><span>The fellowship for experienced people who are restarting or changing career.</span></li></ul>
  </div>
</section>
''')
    who = ['Student','Fresh graduate','MBA aspirant','Sales enthusiast','Digital marketing learner','Career transitioner'] if slug=='sales' else ['Student','Fresh graduate','Early in my career','Career changer','Freelancer or consultant']
    others = ''.join(f'<optgroup label="{g[1]}">'+''.join(f'<option>{e(x["title"])}</option>' for x in ROLES if x['group']==g[0] and x is not r)+'</optgroup>' for g in GROUPS)
    p.add(interest(title, who, 'Areas that interest you (optional)', others, r['q']))
    p.end('Questions about this role?', JS, data(p,'intern',slug,title,'SuperInterns',r['q'],'Areas chosen','Areas that interest me','No CV is attached at this stage. I am asking about a potential opportunity with pay per project.'), True)

def fellow(r):
    slug, title, f = r['slug'], r['ftitle'], F[r['slug']]; path = fpath(slug); L = lambda t: rel(path, t)
    p = Page(path, title, f"{title}: a potential fellowship for experienced people who want to restart or change career. {f['short']} Outcome-based pay per project, no CV needed to express interest.",
        'fellow-'+slug, title+' (potential fellowship)', [('Starting point','#you'),('What you’d lead','#lead'),('Pay','#pay'),('SuperFellow',L(P_FEL)),('SuperInterns',L(P_INT))], ('Express interest','#interest'))
    p.hero('SuperFellow: potential opportunity', *f['h1'], title, f['say'], PASS, [('Express your interest','#interest'),('All fellowships',L(P_FEL))])
    p.add(facts([('Area',r['area_label']),('For','Experienced people restarting or changing career'),('Duration','Set per project'),('Pay','Outcome based, per project')]))
    p.add(notice('This is a potential opportunity, not a confirmed opening.','Express your interest by joining our free Global Talent Pool, and we can contact you when a project fits. Pay is per project and depends on outcomes. There is no monthly payment. <a href="#pay">See how pay works</a>'))
    p.add(f'''
<section class="sec" id="you">
  <div class="wrap">
    <h2>Where are you starting from?</h2>
    <p class="lead">Choose one, and it’ll be added to your message.</p>
    <div class="toggle" role="group" aria-label="Your starting point"><button type="button" data-start="restart" aria-pressed="false">I’m restarting after a break</button><button type="button" data-start="switch" aria-pressed="false">I’m changing career</button></div>
    <div data-for="restart"><h3 style="margin-top:34px;font-size:22px">What may have changed while you were away</h3>{ul(f['restart'],'dots changed')}</div>
    <div data-for="switch"><h3 style="margin-top:34px;font-size:22px">What you could bring with you</h3>
    <dl class="carry">{''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in f['switch'])}</dl><p style="margin-top:14px;color:var(--mute)">These are examples. Other backgrounds are welcome.</p></div>
  </div>
</section>

<section class="sec reward dark" id="lead">
  <div class="wrap">
    <h2>What you could take the lead on</h2>
    <p class="lead">Interns learn the tasks. Fellows bring judgment, guide others and own an outcome.</p>
    <ol class="flow">{''.join(f'<li><b>{e(x)}</b></li>' for x in f['lead'])}</ol>
  </div>
</section>
''')
    p.add(projects(f['projects'], rule=r['rule']))
    p.add(pay('fellowship'))
    near = [s for s,_ in r['vs']]
    p.add(f'''
<section class="sec" id="similar">
  <div class="wrap">
    <h2>Look at these too</h2>
    <ul class="vs">{''.join(f'<li><a href="{L(fpath(s))}">{e(BY[s]["ftitle"])}</a><span>{e(F[s]["short"])}</span></li>' for s in near)}<li><a href="{L(ipath(slug))}">{e(r['title'])}</a><span>The internship on the same subject, with its work areas, tools and learning in detail.</span></li></ul>
  </div>
</section>
''')
    # the four leadership topics are the areas a fellow can mark
    others = ''.join(f'<optgroup label="{g[1]}">'+''.join(f'<option>{e(x["ftitle"])}</option>' for x in ROLES if x['group']==g[0] and x is not r)+'</optgroup>' for g in GROUPS)
    p.add('<div hidden>'+''.join(f'<span data-area="{a(x)}"></span>' for x in f['lead'])+'</div>\n')
    p.add(interest(title, ['Returning after a career break','Moving to a new field','Between roles','Retired and still curious','Freelancer or consultant'], 'What you would like to lead (optional)', others, f['q']))
    p.end('Questions about this fellowship?', JS, data(p,'fellow',slug,title,'SuperFellow',f['q'],'Topics chosen','I would like to lead','No CV is attached at this stage. I am asking about a potential opportunity with pay per project.'), True)

def vol_links(path, who):
    xs=[v for v in VOLS if v['who'] in who]
    return f'''
<section class="sec tools" id="volunteering">
  <div class="wrap">
    <h2>Or start by volunteering</h2>
    <p class="lead">Volunteering is unpaid. You receive a certificate of completion when you finish what we agreed. These {len(xs)} options suit you best.</p>
    <p class="quick">{''.join(f'<a href="{rel(path,P_VOL)}#{v["slug"]}">{e(v["name"])}</a>' for v in xs)}</p>
  </div>
</section>
'''
NONE = '<p id="none" class="note" hidden>Nothing matches that search. Try a broader word, or <button class="link" type="button" id="reset">show everything</button>.</p>'
def keys(*x): return a(' '.join(x).lower())
def eoi_steps(dark=True):
    return f'''<ol class="flow"><li><b>Choose</b><span>Open an opportunity and see whether it fits.</span></li><li><b>Join the pool</b><span>Join the free Global Talent Pool. No CV is needed.</span></li><li><b>Tell us</b><span>Send the short message the page writes for you, so we know what interests you.</span></li><li><b>Wait for a match</b><span>We can contact you when a project fits. A reply depends on the projects available.</span></li></ol>'''

def portal(kind):
    fel = kind=='fellow'; path = P_FEL if fel else P_INT; L = lambda t: rel(path,t)
    name, title = ('SuperFellow','SuperFellow: Business AI fellowships') if fel else ('SuperInterns','SuperInterns: Business AI internships')
    p = Page(path, title, (f'{N} potential Business AI fellowships for experienced people who want to restart or change career.' if fel else f'{N} potential Business AI internships across business functions, enterprise domains, architecture streams and industry sectors.')+' Outcome-based pay per project. No CV needed to express interest.',
        'superfellow' if fel else 'superinterns', title+' (potential opportunities)', [('Find a role','#roles'),('How it works','#how'),('Volunteering','#volunteering'),('SuperInterns' if fel else 'SuperFellow',L(P_INT if fel else P_FEL)),('Marketplace',L(P_HOME))], ('Find a role','#roles'))
    if fel: p.hero('Potential opportunities','SuperFellow.','Your next chapter counts too.','Business AI fellowships for experienced people', f'For people who are restarting after a break or changing career. {N} fellowships, each built around what you already know and what has changed.', BIG(path), [('Find your fellowship','#roles'),('How it works','#how')])
    else: p.hero('Potential opportunities','SuperInterns.','Choose what you want to be good at.','Business AI internships', f'A business function, a department, an architecture discipline or an industry. Each of the {N} internships has its own work, sample projects and questions.', BIG(path), [('Find your internship','#roles'),('How it works','#how')])
    p.add(notice('These are potential opportunities, and they aren’t all open now.','Express your interest by joining our free Global Talent Pool, and we can contact you when a project fits. Pay is per project and depends on outcomes. There is no monthly payment.'))
    cnt = {g[0]: sum(r['group']==g[0] for r in ROLES) for g in GROUPS}
    p.add(f'''
<section class="sec" id="roles">
  <div class="wrap">
    <h2>Find your {'fellowship' if fel else 'internship'}</h2>
    <div class="find">
      <label for="q">Search by subject, {'background' if fel else 'tool'} or industry</label>
      <input type="text" id="q" autocomplete="off" placeholder="{'Try teaching, bank, nursing or cloud' if fel else 'Try payroll, cloud, hospital or design'}">
      <div class="pff" role="group" aria-label="Show a group">
        <button type="button" data-g="all" aria-pressed="true">All {N}</button>{''.join(f'<button type="button" data-g="{g[0]}" aria-pressed="false">{g[1]} ({cnt[g[0]]})</button>' for g in GROUPS)}</div>
      <p id="count" aria-live="polite"></p>
    </div>''')
    for g in GROUPS:
        p.add(f'\n    <section class="grp" data-group="{g[0]}" aria-labelledby="g-{g[0]}">\n      <h3 id="g-{g[0]}">{g[1]}</h3><p>{g[3 if fel else 2]}</p>\n      <ul>')
        for r in ROLES:
            if r['group']!=g[0]: continue
            f=F[r['slug']]
            if fel: k,t,s,h=keys(r['ftitle'],r['kw'],f['short'],f['say'],*[x[0] for x in f['switch']]),r['ftitle'],f['short'],fpath(r['slug'])
            else: k,t,s,h=keys(r['title'],r['kw'],r['short'],*[x[0] for x in r['areas']],*[x[1] for x in r['tools']]),r['title'],r['short'],ipath(r['slug'])
            p.add(f'<li data-k="{k}"><a href="{L(h)}"><b>{e(t)}</b><span>{e(s)}</span></a></li>')
        p.add('</ul>\n    </section>')
    p.add(f'\n    {NONE}\n  </div>\n</section>\n')
    if fel: p.add('''
<section class="sec" style="padding-top:0">
  <div class="wrap">
    <h2>How a fellowship could run</h2>
    <p class="lead">A pattern to plan with. Each project sets its own dates and hours.</p>
    <ol class="flow"><li><b>Refresh</b><span>Catch up on what changed in the field and in AI.</span></li><li><b>Observe</b><span>Follow one project and meet the people in it.</span></li><li><b>Lead</b><span>Own one outcome and guide interns along the way.</span></li><li><b>Show</b><span>Present the result and decide on your next step.</span></li></ol>
  </div>
</section>
''')
    p.add(f'''
<section class="sec reward dark" id="how">
  <div class="wrap">
    <h2>How expressing interest works</h2>
    <p class="lead">It works like registering early for a new building before it goes on sale. It’s free, and it doesn’t commit you or us.</p>
    {eoi_steps()}
    <div class="two">
      <div><h3>Pay</h3>{ul(['Outcome and performance based','Agreed per project','No monthly salary or stipend','No promise of a job afterwards'])}</div>
      <div><h3>Not decided yet?</h3><p>You can join the pool first and choose later.</p><div class="row" style="margin-top:18px"><a class="btn" href="{JOIN}" target="_blank" rel="noopener">Join the Global Talent Pool</a></div></div>
    </div>
  </div>
</section>
''')
    p.add(vol_links(path, 'fb' if fel else 'ib'))
    p.end(f'Questions about {name}?', FIND)

def volunteer():
    path = P_VOL; L = lambda t: rel(path,t); title='Volunteer with SuccessLabs Academy'
    p = Page(path, title, f'{NV} unpaid volunteer options at SuccessLabs Academy, one-time, weekly or as a short project, each with a certificate of completion.', 'volunteer', 'Volunteer opportunities',
        [('Options','#options'),('Certificate','#certificate'),('SuperInterns',L(P_INT)),('SuperFellow',L(P_FEL)),('Marketplace',L(P_HOME))], ('Express interest','#interest'))
    p.hero('Potential volunteer opportunities','Give a little time.','Leave something useful.','', f'{NV} ways to help learners and communities, from one hour to a short project. Volunteering is unpaid, and you receive a certificate of completion.', PASS, [('See the options','#options'),('Express your interest','#interest')])
    p.add(notice('Volunteering is unpaid.','There is no fee to take part and no payment, stipend or promise of a paid role. These are potential opportunities, and they aren’t all open now.'))
    p.add(f'''
<section class="sec" id="options">
  <div class="wrap">
    <h2>Choose how you’d like to help</h2>
    <p class="lead">Add as many as you like. They’ll be added to your message.</p>
    <div class="pff" role="group" aria-label="Filter by theme"><button type="button" data-pf="all" aria-pressed="true">All {NV}</button>{''.join(f'<button type="button" data-pf="{k}" aria-pressed="false">{e(t)}</button>' for k,t in volunteers.THEMES)}</div>
    <p class="sr" id="pfn" aria-live="polite"></p>''')
    WHO = {'i':'Good first step','f':'For experienced people','b':'Open to everyone'}
    for k,t in volunteers.THEMES:
        p.add(f'\n    <div class="pfg" data-g="{k}"><h3>{e(t)}</h3><ul class="vol">')
        for v in VOLS:
            if v['theme']==k: p.add(f'<li id="{v["slug"]}" data-area="{a(v["name"])}"><h4>{e(v["name"])}</h4><p class="meta">{volunteers.TIMES[v["time"]]}. {WHO[v["who"]]}.</p><p>{e(v["what"])}</p>{ul(v["do"])}<p class="cert"><b>Certificate after:</b> {e(v["done"][0].lower()+v["done"][1:])}</p></li>')
        p.add('</ul></div>')
    p.add(f'''
  </div>
</section>

<section class="sec reward dark" id="certificate">
  <div class="wrap">
    <h2>Your certificate of completion</h2>
    <p class="lead">You receive it when you finish the activity we agreed on.</p>
    <div class="two">
      <div><h3>What it confirms</h3>{ul(['Your name and the activity','That you completed what was agreed'])}</div>
      <div><h3>What it isn’t</h3>{ul(['A professional certification','An academic credit','A payment or a job offer'])}</div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap two">
    <div><h2>What we ask of volunteers</h2>{ul(['Tell us early if you can’t continue','Keep what learners share private','Ask before you use someone’s photo, voice or story','Use AI openly and check its work'])}</div>
    <div><h2>Working with children</h2><p class="lead" style="font-size:16px">Any activity for school students goes through the school or a partner organization, with their adults present. Volunteers don’t contact children directly.</p></div>
  </div>
</section>
''')
    q='What would you like to change for someone else?'
    p.add(interest(title, ['Student','Working professional','Between roles or on a break','Retired','Part of a nonprofit or school'], 'Volunteer options you like', '', q, 'how you want to help'))
    p.end('Questions about volunteering?', JS, data(p,'volunteer','all','Volunteer with SuccessLabs Academy','Volunteering',q,'Options chosen','I would like to help as','I understand that volunteering is unpaid and that these are potential opportunities.'), True)

def home():
    path = P_HOME; L = lambda t: rel(path,t); title='Opportunity Marketplace'
    p = Page(path, title, f'One place for potential opportunities at SuccessLabs Academy: {N} SuperInterns internships, {N} SuperFellow fellowships and {NV} volunteer options. Free to join, no CV needed.', 'marketplace', 'Opportunity Marketplace: internships, fellowships and volunteering',
        [('SuperInterns',L(P_INT)),('SuperFellow',L(P_FEL)),('Volunteer',L(P_VOL)),('How it works','#how')], ('Find an opportunity','#find'))
    p.hero('Potential opportunities','Opportunity Marketplace.','Start. Restart. Give back.','', 'Internships for people who are starting out, fellowships for experienced people who want a new chapter, and volunteering for anyone with a little time.', BIG(path), [('Find an opportunity','#find'),('How it works','#how')])
    p.add(notice('These are potential opportunities, and they aren’t all open now.','Joining our free Global Talent Pool is the first step for all of them. No CV is needed at this stage.'))
    p.add(f'''
<section class="sec" id="portals">
  <div class="wrap">
    <h2>Which door is yours?</h2>
    <div class="doors">
      <div class="door"><h3>SuperInterns</h3><p class="for">I’m starting out</p><p>{N} Business AI internships for students, graduates and people early in their career.</p>{ul(['Learn the work, step by step','Try real kinds of projects','Paid per project, based on outcomes'])}<a class="btn" href="{L(P_INT)}">Open SuperInterns</a></div>
      <div class="door"><h3>SuperFellow</h3><p class="for">I have experience and want to restart or change career</p><p>{N} Business AI fellowships that begin with what you already know.</p>{ul(['Bring judgment and guide others','See what changed in your field','Paid per project, based on outcomes'])}<a class="btn" href="{L(P_FEL)}">Open SuperFellow</a></div>
    </div>
    <div class="third"><div><h3>Volunteer</h3><p>{NV} ways to help, from one hour to a short project. Unpaid, with a certificate of completion.</p></div><a class="btn" href="{L(P_VOL)}">See volunteer options</a></div>
  </div>
</section>

<section class="sec tools" id="find">
  <div class="wrap">
    <h2>Search all {2*N+NV} opportunities</h2>
    <div class="find">
      <label for="q">What are you good at, or curious about?</label>
      <input type="text" id="q" autocomplete="off" placeholder="Try payroll, teaching, energy, design or translation">
      <p id="count" aria-live="polite"></p>
    </div>
    <div id="results" hidden>''')
    for k,t in (('i','SuperInterns'),('f','SuperFellow'),('v','Volunteer')):
        p.add(f'\n    <section class="grp" data-group="{k}"><h3>{t}</h3><ul>')
        if k=='v':
            for v in VOLS: p.add(f'<li data-k="{keys(v["name"],v["what"],dict(volunteers.THEMES)[v["theme"]],"volunteer",*v["do"])}"><a href="{L(P_VOL)}#{v["slug"]}"><b>{e(v["name"])}</b><span>{e(v["what"])}</span></a></li>')
        else:
            for r in ROLES:
                f=F[r['slug']]
                if k=='i': p.add(f'<li data-k="{keys(r["title"],r["kw"],r["short"],*[x[0] for x in r["areas"]])}"><a href="{L(ipath(r["slug"]))}"><b>{e(r["title"])}</b><span>{e(r["short"])}</span></a></li>')
                else: p.add(f'<li data-k="{keys(r["ftitle"],r["kw"],f["short"],f["say"],*[x[0] for x in f["switch"]])}"><a href="{L(fpath(r["slug"]))}"><b>{e(r["ftitle"])}</b><span>{e(f["short"])}</span></a></li>')
        p.add('</ul></section>')
    rows=[('For','Students, graduates and early career','Experienced people restarting or changing career','Anyone, students and professionals'),
     ('What you do','Learn the work and deliver parts of a project','Lead an outcome and guide interns','Help with one agreed activity'),
     ('Pay','Per project, based on outcomes','Per project, based on outcomes','Unpaid'),
     ('Recognition','Agreed per project','Agreed per project','Certificate of completion'),
     ('First step','Join the Global Talent Pool','Join the Global Talent Pool','Join the Global Talent Pool')]
    p.add(f'''
    </div>
    {NONE}
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <h2>Compare the three</h2>
    <div class="scroll" tabindex="0" role="region" aria-label="Comparison table"><table class="cmp"><thead><tr><td></td><th scope="col">SuperInterns</th><th scope="col">SuperFellow</th><th scope="col">Volunteer</th></tr></thead><tbody>{''.join(f'<tr><th scope="row">{e(x[0])}</th>'+''.join(f'<td>{e(y)}</td>' for y in x[1:])+'</tr>' for x in rows)}</tbody></table></div>
  </div>
</section>

<section class="sec reward dark" id="how">
  <div class="wrap">
    <h2>How expressing interest works</h2>
    <p class="lead">It works like registering early for a new building before it goes on sale. It’s free, and it doesn’t commit you or us.</p>
    {eoi_steps()}
    <div class="row" style="margin-top:34px"><a class="btn" href="{JOIN}" target="_blank" rel="noopener">Join the Global Talent Pool</a></div>
    <p style="margin-top:16px;font-size:14px;max-width:64ch">The sign-up opens in a new tab under the title “Join our Mission to Reimagine the Future of Careers”. It asks for your name, email, phone and agreement to the platform’s terms.</p>
  </div>
</section>
''')
    p.end('Questions about these opportunities?', FIND)

for r in ROLES: intern(r); fellow(r)
portal('intern'); portal('fellow'); volunteer(); home()
json.dump([dict(id='intern-'+r['slug'], h1=r['h1'], t=r['title'], s='Potential internship') for r in ROLES]+[dict(id='fellow-'+r['slug'], h1=F[r['slug']]['h1'], t=r['ftitle'], s='Potential fellowship') for r in ROLES]
 +[dict(id='marketplace',h1=['Opportunity','Marketplace'],t='Internships, fellowships and volunteering',s='Free to join, no CV needed'),dict(id='superinterns',h1=['SuperInterns','Choose what you want to be good at.'],t=f'{N} potential Business AI internships',s='Paid per project'),dict(id='superfellow',h1=['SuperFellow','Your next chapter counts too.'],t=f'{N} potential Business AI fellowships',s='Paid per project'),dict(id='volunteer',h1=['Give a little time.','Leave something useful.'],t=f'{NV} volunteer options',s='Certificate of completion')],
 open(T/'share.json','w',encoding='utf-8'), ensure_ascii=False, indent=0)
print(2*N+4, 'pages written')
