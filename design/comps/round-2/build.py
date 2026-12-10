#!/usr/bin/env python3
"""Builds the three home page comp layouts (self-contained HTML + ./assets) from the content doc's home page copy.
Copy is verbatim from "HHPage.com Rebuild - Revised Copy" with "Hand Held Page" in place of "HHpage"."""
import re, shutil, pathlib

ROOT = pathlib.Path('(set ROOT to this folder)')
OUT = ROOT / 'out'
REPO = pathlib.Path('/home/claude/hhpage-site')
(OUT / 'assets').mkdir(parents=True, exist_ok=True)
for f in ['apex-home.jpg', 'hoffman-home.jpg', 'mindful-home.jpg', 'apex-logo.png', 'hoffman-logo.png', 'mindful-logo.png']:
    shutil.copy(REPO / 'public/images/work' / f, OUT / 'assets' / f)

PHONE = '(832) 409-0868'
TEL = 'tel:+18324090868'

# ---------- content (verbatim from the doc) ----------
H1 = 'Digital Marketing and Advertising Agency'
TAG = 'We know the work. And we know what works.'
LEDE = 'At Hand Held Page, we combine experienced marketing minds, data-informed decisions, and thoughtful execution to help your business reach the right audience and turn attention into action.'
STATS = [('100+', 'Practices served'), ('15 Years', 'Digital marketing experience'), ('Nationwide Reach', 'Based in Houston, TX')]
ADV = dict(k='The Hand Held Page Advantage', h='One agency for the strategy, the website, and the campaign.', l='It takes the right people making all the right pieces work together.', items=[
    ('Brilliantly Simple Strategy', "You don't need to be a marketing expert. That's our job. We build data-informed strategies around your business goals and make sure you understand the thinking behind every move."),
    ('Every Dollar Justified', 'Less throwing ideas at the wall. More knowing where to aim. We use data, smart targeting, and continuous optimization to put your marketing resources where they matter most.'),
    ('Specialists With Range', 'Creative minds, technical know-how, and years of hands-on experience. Our specialists know their craft and how to make it work alongside everything else.')])
SVC = dict(k='Our Services', h='Digital strategy you can see, click, and measure.', l='From getting found to getting results, we make every digital touchpoint count.', items=[
    ('Website Hosting', 'Keep your website fast, secure, and current with managed hosting and ongoing maintenance.', '/services/website-hosting/'),
    ('Website Development', 'Get a custom website designed around your business and built to bring in inquiries.', '/services/web-design-development/'),
    ('Google Advertising', 'Bring in qualified inquiries through paid search campaigns built around your market.', '/services/paid-search/'),
    ('Meta Advertising', 'Introduce your business to new audiences through paid social campaigns.', '/services/meta-advertising/'),
    ('SEO and Content Marketing', 'Attract inquiries for the services you want to grow with search-optimized content.', '/services/seo/'),
    ('Reputation Management', 'Make it easy for clients to leave a review and for prospective clients to find it.', '/services/review-management/'),
    ('Media Production', 'Give your brand a face and a voice with original photography and video.', '/services/media-production/'),
    ('Business Listing Management', 'Turn local searches into calls and visits with accurate map and directory listings.', '/services/listing-management/'),
    ('Website Accessibility for Healthcare Practices', 'Give patients more ways to read about care and reach your team through an accessible website.', '/services/accessible-web-design/')])
RES = dict(k='Client Results', h='Be the brand your competitors bring up in meetings.', items=[
    dict(id='hoffman', client='Hoffman Orthodontics', viz='hoffman/organic-traffic.svg', stat='80 visits a month from unpaid search. A year later, 731.',
         body='We rebuilt Hoffman’s website around the two things families search for together: the treatment they want and the city they live in. Search became the practice’s biggest source of website traffic.', href='/work/hoffman-orthodontics/'),
    dict(id='apex', client='Apex Pulmonary Consultants', viz='apex/keyword-rankings.svg', stat='Google’s first page in 2 cities within 8 months of launch.',
         body='Patients could find Apex before they knew its name. We built the homepage around “pulmonologist in Flower Mound” and gave services like lung testing and sleep care their own pages.', href='/work/apex-pulmonary/'),
    dict(id='mindful', client='Mindful Pediatric Dentistry & Orthodontics', viz='mindful/built-to-rank.svg', stat='26 new-patient forms online. 51 calls from Google. All in October.',
         body='From emergency dental care to braces, we gave each service its own page for McKinney families. Parents could ask about care through the website or call the office straight from Mindful’s updated Google listing.', href='/work/mindful-pediatric-dentistry/')])
BIZ = dict(k='Businesses We Serve', h='Marketing is our business. Yours is our focus.',
           p="Patients to care for. A team counting on you. Plenty to manage before marketing even makes the list. We help dental, orthodontic, and medical practices take marketing off their plates, from building the right strategy to putting it into action. You focus on running your practice. We'll handle the marketing.",
           links=[('Dental Practices', '/industries/dental/', 'mindful', 'Home page of the Mindful Pediatric Dentistry & Orthodontics website'),
                  ('Orthodontic Practices', '/industries/orthodontic/', 'hoffman', 'Home page of the Hoffman Orthodontics website'),
                  ('Medical Practices', '/industries/medical/', 'apex', 'Home page of the Apex Pulmonary Consultants website')])
FAQ = [
    ('How does your pricing work?', "We keep pricing straightforward. Website projects have a fixed quote upfront, and ongoing services have a set monthly fee. If something falls outside the agreed scope, we'll discuss the additional work and its cost with you before getting started. No surprise charges or unnecessary upsells."),
    ('Do you require long-term contracts?', "Our ongoing marketing services are available on a month-to-month basis. We also offer optional commitments that can reduce or waive certain website development or advertising setup fees. We'll explain the available options and their terms before you decide what's right for your business."),
    ('Who will we actually work with?', "You'll work directly with the people handling your marketing. No account manager acting as a middleman. You can meet the team on our <a href=\"/about/\">About page</a>."),
    ('Do you only work with healthcare practices?', "Healthcare is our specialty, not our limit. We work primarily with dental, orthodontic, and medical practices, where we've built years of industry experience. We also partner with businesses outside healthcare when we're confident we can bring the right expertise to the table"),
    ('Where are you located?', "We're based in Houston, Texas, and work with businesses across the United States. Our support hours are Monday through Friday, 8 a.m. to 5 p.m. Central Time.")]
CTA = dict(h='Big plans for your business? Put us to work.', p="Tell us what you're working toward, what's getting in the way, or what you think your marketing could be doing better. We'll talk through where we can help and what makes sense for your business.", b="Let's Talk")
NAV = [('Services', '/services/'), ('Industries', '/industries/'), ('How we work', '/how-we-work/'), ('Work', '/work/'), ('About', '/about/'), ('Blog', '/blog/')]
TEAM = [('Jacob Forbis', 'Owner'), ('Steven Lynch', 'Director of Operations'), ('Shervin Kalina', 'Founder and Advisor')]

# ---------- shared pieces ----------
ICON = dict(
    phone='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25c1.1.37 2.3.57 3.6.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg>',
    cal='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2v3M17 2v3M3.5 9h17M5 4.5h14A1.5 1.5 0 0 1 20.5 6v13A1.5 1.5 0 0 1 19 20.5H5A1.5 1.5 0 0 1 3.5 19V6A1.5 1.5 0 0 1 5 4.5z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
    arrow='<svg class="ic ic--arrow" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    menu='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
)
# Logo mark redrawn as vector from the supplied 300px PNG (orange disc, white H block). Wordmark set in Jost as a stand-in.
MARK = '<svg class="logo__mark" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="50" fill="#F26F21"/><g fill="#fff"><rect x="29.5" y="21" width="15.3" height="58"/><rect x="44.6" y="45" width="11.7" height="14.8"/><rect x="56.1" y="41.6" width="14.4" height="37.4"/><rect x="56.1" y="21" width="14.4" height="16"/></g></svg>'
LOGO = f'<a class="logo" href="/" aria-label="Hand Held Page home">{MARK}<span class="logo__word" aria-hidden="true">hhpage</span></a>'

def viz(path, uid):
    s = (REPO / 'src/assets/viz' / path).read_text().strip()
    return s.replace('aria-labelledby="t d"', f'aria-labelledby="t-{uid} d-{uid}"').replace('<title id="t">', f'<title id="t-{uid}">').replace('<desc id="d">', f'<desc id="d-{uid}">')

def silhouette(cls=''):
    return f'<svg class="sil {cls}" viewBox="0 0 120 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="120" height="150" fill="var(--sil-bg)"/><circle cx="60" cy="54" r="24" fill="var(--sil-fg)"/><path d="M12 150c2-34 22-52 48-52s46 18 48 52z" fill="var(--sil-fg)"/></svg>'

def header():
    nav = ''.join(f'<li><a href="{h}">{l}</a></li>' for l, h in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="top">
  <div class="mbar" role="group" aria-label="Call or book">
    <a class="mbar__btn mbar__btn--call" href="{TEL}" aria-label="Call {PHONE}">{ICON['phone']}<span class="mbar__num">{PHONE}</span><span class="mbar__short">Call</span></a>
    <a class="mbar__btn mbar__btn--book" href="/book/">{ICON['cal']}<span>Book a strategy call</span></a>
  </div>
  <header class="hdr"><div class="wrap hdr__in">
    {LOGO}
    <nav class="nav" id="nav" aria-label="Main"><ul>{nav}</ul></nav>
    <a class="hdr__phone" href="{TEL}">{ICON['phone']}<span>{PHONE}</span></a>
    <a class="btn btn--primary hdr__cta" href="/book/">Book a strategy call</a>
    <button class="hdr__menu" type="button" aria-expanded="false" aria-controls="nav">{ICON['menu']}<span>Menu</span></button>
  </div></header>
</div>'''

def footer():
    nav = ''.join(f'<li><a href="{h}">{l}</a></li>' for l, h in NAV + [('Support', '/support/'), ('Contact', '/contact/'), ('Privacy policy', '/privacy-policy/')])
    return f'''<footer class="ftr"><div class="wrap ftr__in">
  <div class="ftr__brand">{LOGO}<p>Based in Houston, TX, serving businesses nationwide.</p><p><a href="{TEL}">{PHONE}</a></p></div>
  <nav aria-label="Footer"><ul class="ftr__nav">{nav}</ul></nav>
  <p class="ftr__legal">© 2026 hhpage Inc. Hand Held Page.</p>
</div></footer>'''

def faq_html():
    return ''.join(f'<details class="faq"><summary><span>{q}</span></summary><div class="faq__a"><p>{a}</p></div></details>' for q, a in FAQ)

def head(title, fonts, css):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex">
<script>(function(){{var h=location.hash;if(/dark/.test(h))document.documentElement.dataset.theme='dark';else if(/light/.test(h))document.documentElement.dataset.theme='light';}})();</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&family=Jost:wght@500&display=swap">
<style>{BASE_CSS}{css}</style></head><body>'''

TAIL = '''<script>
(function(){var b=document.querySelector('.hdr__menu'),n=document.getElementById('nav');if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('is-open');b.setAttribute('aria-expanded',o?'true':'false');});}
document.querySelectorAll('form[data-comp]').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();var s=f.querySelector('.form__note');if(s)s.textContent='Comp only: the live form posts to the existing GoHighLevel workflow.';});});})();
</script></body></html>'''

BASE_CSS = r'''
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:120px}
:root{color-scheme:light;
 --paper:#F4F6FB;--surface:#FFFFFF;--ink:#131B2F;--muted:#535E74;--line:#DCE2EE;--line-strong:#75819A;
 --brand:#F26F21;--on-brand:#131B2F;--brand-text:#A8480E;--link:#2C56A3;
 --navy:#131B2F;--on-navy:#FFFFFF;--on-navy-muted:#D5DCEA;--navy-line:#3A4664;--navy-surface:#1C2640;--brand-on-navy:#FF8E52;
 --focus:#2C56A3;--blue-soft:#E5ECF8;
 --sil-bg:#26314D;--sil-fg:#3D4A6B;
 --wrap:1240px;--gut:clamp(1.15rem,4vw,2.5rem)}
:root[data-theme="dark"]{color-scheme:dark;
 --paper:#0D1220;--surface:#151C2D;--ink:#E9EEF8;--muted:#A3AEC4;--line:#28324A;--line-strong:#7482A0;
 --brand:#FF7F3F;--on-brand:#1A0E05;--brand-text:#FF9A66;--link:#93B2EE;
 --navy:#070B16;--on-navy:#FFFFFF;--on-navy-muted:#D5DCEA;--navy-line:#2E3955;--navy-surface:#131A2B;--brand-on-navy:#FF8E52;
 --focus:#93B2EE;--blue-soft:#1A2640;--sil-bg:#1A2236;--sil-fg:#2C3854}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){color-scheme:dark;
 --paper:#0D1220;--surface:#151C2D;--ink:#E9EEF8;--muted:#A3AEC4;--line:#28324A;--line-strong:#7482A0;
 --brand:#FF7F3F;--on-brand:#1A0E05;--brand-text:#FF9A66;--link:#93B2EE;
 --navy:#070B16;--on-navy:#FFFFFF;--on-navy-muted:#D5DCEA;--navy-line:#2E3955;--navy-surface:#131A2B;--brand-on-navy:#FF8E52;
 --focus:#93B2EE;--blue-soft:#1A2640;--sil-bg:#1A2236;--sil-fg:#2C3854}}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--f-body);font-size:1.0625rem;line-height:1.55;-webkit-font-smoothing:antialiased}
@media (max-width:719px){body{font-size:1rem}}
img,svg{max-width:100%;display:block}
h1,h2,h3,p,ul,dl,dd,figure{margin:0}ul{padding:0;list-style:none}
h1,h2,h3{font-family:var(--f-display);text-wrap:balance;line-height:1.08}
p{text-wrap:pretty}
a{color:var(--link)}
p a,.faq__a a{text-decoration:underline;text-underline-offset:.18em}
:focus-visible{outline:3px solid var(--focus);outline-offset:3px;border-radius:2px}
.on-navy :focus-visible,.ftr :focus-visible{outline-color:#fff}
.wrap{width:100%;max-width:calc(var(--wrap) + 2*var(--gut));margin-inline:auto;padding-inline:var(--gut)}
.skip{position:absolute;left:-999px;top:0;z-index:100;background:var(--surface);color:var(--ink);padding:.75rem 1rem;font-weight:600}
.skip:focus{left:.5rem;top:.5rem}
.ic{width:1.15em;height:1.15em;flex:none}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.55rem;min-height:48px;padding:.7rem 1.35rem;border:2px solid transparent;font-family:var(--f-body);font-weight:700;font-size:1rem;line-height:1.2;text-decoration:none;cursor:pointer;border-radius:var(--r-btn,6px)}
.btn--primary{background:var(--brand);color:var(--on-brand)}
.btn--primary:hover{filter:brightness(1.07)}
.btn--ink{background:var(--navy);color:var(--on-navy)}
.btn--ink:hover{background:#000}
.btn--lg{min-height:56px;padding:.9rem 1.7rem;font-size:1.0625rem}
.kicker{font-family:var(--f-body);font-weight:700;font-size:1rem;color:var(--brand-text);margin-bottom:.7rem}
.on-navy .kicker{color:var(--brand-on-navy)}
.lede{font-size:1.2rem;color:var(--muted);max-width:56ch}
.on-navy{background:var(--navy);color:var(--on-navy)}
.on-navy .lede,.on-navy .muted{color:var(--on-navy-muted)}
.more{display:inline-flex;align-items:center;gap:.4rem;font-weight:700;text-decoration:underline;text-underline-offset:.2em;min-height:44px}
.on-navy a.more,.on-navy .svc a{color:var(--on-navy)}
.ic--arrow{width:1em;height:1em}
/* top: mobile CTA bar + header, sticky together */
.top{position:sticky;top:0;z-index:50}
.mbar{display:none}
.hdr{background:var(--hdr-bg,var(--surface));color:var(--hdr-ink,var(--ink));border-bottom:1px solid var(--hdr-line,var(--line))}
.hdr__in{display:flex;align-items:center;gap:1.5rem;min-height:76px}
.logo{display:inline-flex;align-items:center;gap:.6rem;text-decoration:none;color:inherit;flex:none;min-height:44px}
.logo__mark{width:40px;height:40px}
.logo__word{font-family:"Jost","Century Gothic","Avenir Next",sans-serif;font-weight:500;font-size:1.85rem;letter-spacing:-.01em;line-height:1;padding-bottom:.12em}
.nav{margin-left:auto}
.nav ul{display:flex;gap:.25rem}
.nav a{display:flex;align-items:center;min-height:44px;padding:0 .8rem;color:inherit;text-decoration:none;font-weight:600;font-size:1rem}
.nav a:hover{text-decoration:underline;text-underline-offset:.3em;text-decoration-thickness:2px}
.hdr__phone{display:inline-flex;align-items:center;gap:.45rem;min-height:44px;color:inherit;text-decoration:none;font-weight:700;white-space:nowrap}
.hdr__phone:hover span{text-decoration:underline}
.hdr__menu{display:none;align-items:center;gap:.5rem;min-height:44px;padding:0 .9rem;background:none;border:2px solid currentColor;color:inherit;font:inherit;font-weight:700;border-radius:var(--r-btn,6px);cursor:pointer;margin-left:auto}
@media (max-width:1179px){
 .hdr__in{flex-wrap:wrap;gap:.75rem 1rem}
 .nav{display:none;order:9;flex-basis:100%;margin:0;padding-bottom:.75rem}
 .nav.is-open{display:block}
 .nav ul{flex-direction:column;gap:0}
 .nav a{min-height:48px;border-top:1px solid var(--hdr-line,var(--line));padding:0 .25rem}
 .hdr__phone{margin-left:auto}
 .hdr__menu{display:inline-flex;margin-left:0}}
@media (max-width:719px){
 .mbar{display:grid;grid-template-columns:1fr 1fr}
 .mbar__btn{display:flex;align-items:center;justify-content:center;gap:.45rem;min-height:48px;padding:0 .5rem;font-weight:700;font-size:.9375rem;text-decoration:none;white-space:nowrap}
 .mbar__btn--call{background:var(--navy);color:#fff;border-bottom:1px solid var(--navy-line)}
 .mbar__btn--book{background:var(--brand);color:var(--on-brand)}
 .mbar__short{display:none}
 .hdr__in{min-height:54px;flex-wrap:wrap}
 .hdr__phone,.hdr__cta{display:none}
 .hdr__menu{margin-left:auto}
 .logo__mark{width:34px;height:34px}.logo__word{font-size:1.55rem}
 html{scroll-padding-top:112px}}
@media (max-width:379px){.mbar__num{display:none}.mbar__short{display:inline}.mbar__btn{font-size:.875rem}}
/* FAQ */
.faq{border-top:1px solid var(--line)}
.faq:last-child{border-bottom:1px solid var(--line)}
.faq summary{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-height:64px;padding:.9rem 0;cursor:pointer;list-style:none;font-family:var(--f-display);font-weight:var(--faq-w,700);font-size:1.2rem;line-height:1.25}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";flex:none;width:14px;height:14px;border-right:2.5px solid currentColor;border-bottom:2.5px solid currentColor;transform:rotate(45deg) translate(-3px,-3px)}
.faq[open] summary::after{transform:rotate(-135deg) translate(-3px,-3px)}
.faq__a{padding:0 0 1.4rem;max-width:68ch;color:var(--muted)}
/* charts (existing case-study SVGs) */
.viz{background:var(--surface);border:1px solid var(--line);overflow:hidden}
.hh-viz{display:block;width:100%;height:auto;--v-ink:var(--ink);--v-muted:var(--muted);--v-line:var(--line);--v-blue:var(--link);--v-blue-soft:var(--blue-soft);--v-accent:var(--brand-text);--v-accent-ink:var(--surface);--v-surface:var(--surface);
 --v-t1:#1B3A72;--v-t2:#2C56A3;--v-t3:#6D90D1;--v-t4:#B7C9EB;--v-t-ink-dark:var(--surface);--v-t-ink-light:var(--ink)}
.hh-viz text{font-family:var(--f-body);fill:var(--v-ink)}
.hh-viz .eyebrow{font-size:12px;font-weight:600;fill:var(--v-muted)}
.hh-viz .hero{font-family:var(--f-display);font-size:44px;font-weight:700}
.hh-viz .hero-sub{font-size:15px;fill:var(--v-muted)}
.hh-viz .axis{font-size:11px;fill:var(--v-muted)}
.hh-viz .lbl{font-size:13px;font-weight:600}.hh-viz .lbl-m{font-size:12px;fill:var(--v-muted)}
.hh-viz .gridline{stroke:var(--v-line);stroke-width:1}.hh-viz .src{font-size:10px;fill:var(--v-muted)}
/* footer */
.ftr{background:var(--navy);color:var(--on-navy-muted);padding:3.5rem 0 2rem;font-size:1rem}
.ftr a{color:#fff}
.ftr__in{display:grid;gap:2rem}
.ftr__brand{display:grid;gap:.5rem;color:#fff}.ftr__brand p{color:var(--on-navy-muted)}
.ftr__nav{display:flex;flex-wrap:wrap;gap:.25rem 1.5rem}
.ftr__nav a{display:inline-flex;align-items:center;min-height:44px;text-decoration:none;font-weight:600}
.ftr__nav a:hover{text-decoration:underline}
.ftr__legal{border-top:1px solid var(--navy-line);padding-top:1.25rem;font-size:.9375rem}
@media (min-width:900px){.ftr__in{grid-template-columns:1fr 1.4fr}.ftr__legal{grid-column:1/-1}}
.ph{display:grid;place-items:center;text-align:center;border:2px dashed var(--line-strong);color:var(--muted);font-size:.875rem;font-weight:600;padding:.5rem;line-height:1.2}
.sec{padding:clamp(3.5rem,7vw,6.5rem) 0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
'''

def logos_strip():
    real = [('hoffman', 'Hoffman Orthodontics'), ('apex', 'Apex Pulmonary Consultants'), ('mindful', 'Mindful Pediatric Dentistry & Orthodontics')]
    li = ''.join(f'<li class="lg"><img src="assets/{i}-logo.png" alt="{n} logo" loading="lazy"></li>' for i, n in real)
    li += '<li class="lg lg--ph"><span class="ph">Client logo placeholder</span></li>' * 2
    return f'<ul class="logos" aria-label="Clients">{li}</ul>'

def stats(cls='stats'):
    return f'<dl class="{cls}">' + ''.join(f'<div class="stat"><dt>{v}</dt><dd>{l}</dd></div>' for v, l in STATS) + '</dl>'

def tag_lines():
    a, b = 'We know the work.', 'And we know what works.'
    return a, b

# ======================================================================
# COMP 1: "The work" — photo-led with client site screenshots. Bricolage Grotesque + Figtree.
# ======================================================================
def comp1(combined=False):
    css = r'''
:root{--f-display:"Bricolage Grotesque","Segoe UI",Arial,sans-serif;--f-body:"Figtree",system-ui,"Segoe UI",sans-serif;--r-btn:6px;
 --hdr-bg:var(--navy);--hdr-ink:#fff;--hdr-line:var(--navy-line)}
h2{font-size:clamp(1.9rem,1.2rem + 2.6vw,3.1rem);font-weight:700;letter-spacing:-.02em;max-width:18ch}
h3{font-size:1.3rem;font-weight:700;letter-spacing:-.01em}
.hero{padding:clamp(2.5rem,5vw,4.5rem) 0 clamp(6rem,9vw,8rem)}
.hero__in{display:grid;gap:2.5rem;align-items:center}
.hero h1{font-family:var(--f-body);font-size:1.0625rem;font-weight:700;color:var(--brand-on-navy);letter-spacing:0;margin-bottom:1rem}
.hero__tag{font-family:var(--f-display);font-weight:800;font-size:clamp(2.5rem,1.2rem + 5.2vw,5rem);line-height:.98;letter-spacing:-.035em;margin-bottom:1.5rem}
.hero__tag span{display:block}
.hero__lede{font-size:1.2rem;color:var(--on-navy-muted);max-width:44ch;margin-bottom:2rem}
.hero__act{display:flex;flex-wrap:wrap;align-items:center;gap:1rem 1.5rem}
.hero__phone{display:inline-flex;align-items:center;gap:.5rem;min-height:48px;color:#fff;font-weight:700;text-decoration:none}
.hero__phone:hover span{text-decoration:underline}
.shots{display:grid;gap:0}
.shot{background:var(--navy-surface);border:1px solid var(--navy-line);width:76%;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.shot + .shot{margin-top:-9%}
.shot:nth-child(2){margin-left:12%}.shot:nth-child(3){margin-left:24%}
.shot__bar{display:flex;align-items:center;gap:6px;height:30px;padding:0 10px;border-bottom:1px solid var(--navy-line)}
.shot__bar i{width:8px;height:8px;border-radius:50%;background:var(--navy-line)}
.shot__bar span{margin-left:8px;font-size:.875rem;color:var(--on-navy-muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.shot img{width:100%;aspect-ratio:1568/680;object-fit:cover}
@media (min-width:960px){.hero__in{grid-template-columns:1.02fr .98fr;gap:3.5rem}}
@media (max-width:719px){.hero{padding-bottom:5.5rem}.hero__lede{font-size:1.0625rem}.hero__act .btn{width:100%}.hero__phone{display:none}}
.proof{margin-top:-4.25rem;position:relative}
.stats{display:grid;grid-template-columns:repeat(3,1fr);background:var(--surface);border:1px solid var(--line);box-shadow:0 10px 30px rgba(19,27,47,.10)}
.stat{padding:1.6rem clamp(1rem,3vw,2.25rem)}
.stat + .stat{border-left:1px solid var(--line)}
.stat dt{font-family:var(--f-display);font-weight:800;font-size:clamp(1.5rem,1rem + 2vw,2.5rem);letter-spacing:-.03em;line-height:1.05}
.stat dd{margin:.35rem 0 0;color:var(--muted);font-weight:600}
@media (max-width:719px){.stats{grid-template-columns:1fr}.stat + .stat{border-left:0;border-top:1px solid var(--line)}.stat{padding:1.1rem 1.25rem;display:flex;align-items:baseline;justify-content:space-between;gap:1rem}.stat dd{margin:0;text-align:right}}
.logos{display:grid;grid-template-columns:repeat(5,1fr);gap:1rem;margin-top:2rem;align-items:stretch}
.lg{display:grid;place-items:center;height:84px;padding:.9rem 1.1rem;background:#fff;border:1px solid var(--line)}
.lg img{max-height:52px;width:auto;max-width:100%;object-fit:contain}
.lg--ph{padding:.4rem;background:transparent}.lg--ph .ph{width:100%;height:100%}
@media (max-width:899px){.logos{grid-template-columns:repeat(3,1fr)}.lg--ph{display:none}}
.adv__in{display:grid;gap:2.5rem}
.adv__list{display:grid}
.adv__item{display:grid;gap:.6rem;padding:1.6rem 0;border-top:2px solid var(--ink)}
.adv__item p{color:var(--muted);max-width:60ch}
@media (min-width:960px){.adv__in{grid-template-columns:.9fr 1.1fr;gap:5rem}.adv__item{grid-template-columns:15rem 1fr;gap:2rem}}
.svc-sec{background:var(--surface);border-block:1px solid var(--line)}
.sec-head{display:grid;gap:.9rem;margin-bottom:2.75rem}
.svc-grid{display:grid;gap:0 2.5rem}
.svc{padding:1.35rem 0;border-top:1px solid var(--line)}
.svc h3{font-size:1.2rem}
.svc a{color:var(--ink);text-decoration:none;display:inline-flex;align-items:baseline;gap:.5rem;min-height:32px}
.svc a:hover{text-decoration:underline;text-underline-offset:.2em}
.svc a .ic{color:var(--brand-text);align-self:center}
.svc p{color:var(--muted);margin-top:.35rem;font-size:1rem}
@media (min-width:720px){.svc-grid{grid-template-columns:repeat(2,1fr)}}
@media (min-width:1024px){.svc-grid{grid-template-columns:repeat(3,1fr)}.svc{padding:1.6rem 0 1.9rem;border-top:2px solid var(--ink)}}
.res-grid{display:grid;gap:2.5rem}
.res{display:grid;gap:.8rem;align-content:start}
.res__client{font-weight:700;color:var(--brand-on-navy);margin-top:.6rem}
.res h3{font-size:1.45rem;line-height:1.15}
.res p{color:var(--on-navy-muted)}
.res-more{margin-top:2.5rem}
@media (min-width:1024px){.res-grid{grid-template-columns:repeat(3,1fr);gap:2rem}}
.biz__in{display:grid;gap:2.5rem;align-items:center}
.biz p:not(.kicker){color:var(--muted);max-width:58ch;margin-top:1.2rem;font-size:1.125rem}
.biz__links{display:grid;gap:.9rem}
.biz__links a{display:grid;grid-template-columns:132px 1fr auto;align-items:center;gap:1.1rem;padding:.6rem 1.1rem .6rem .6rem;background:var(--surface);border:1px solid var(--line);color:var(--ink);text-decoration:none;font-family:var(--f-display);font-weight:700;font-size:1.3rem}
.biz__links a:hover{border-color:var(--ink)}
.biz__links img{width:132px;height:76px;object-fit:cover;object-position:left top}
.biz__links .ic{color:var(--brand-text)}
@media (min-width:960px){.biz__in{grid-template-columns:1.1fr .9fr;gap:5rem}}
@media (max-width:479px){.biz__links a{grid-template-columns:88px 1fr auto;font-size:1.1rem}.biz__links img{width:88px;height:60px}}
.faq-sec{background:var(--surface);border-top:1px solid var(--line)}
.faq__in{display:grid;gap:2rem}
@media (min-width:960px){.faq__in{grid-template-columns:.8fr 1.2fr;gap:5rem}}
.cta{background:var(--brand);color:var(--on-brand)}
.cta__in{display:grid;gap:1.75rem;align-items:end}
.cta h2{max-width:16ch;font-size:clamp(2.1rem,1.2rem + 3.4vw,3.8rem);font-weight:800}
.cta p{max-width:54ch;font-size:1.125rem;font-weight:500}
.cta :focus-visible{outline-color:var(--on-brand)}
@media (min-width:960px){.cta__in{grid-template-columns:1.1fr .9fr;gap:4rem}}
'''
    a, b = tag_lines()
    shots = ''.join(f'<figure class="shot" style="margin-block-end:0"><div class="shot__bar" aria-hidden="true"><i></i><i></i><i></i><span>{u}</span></div><img src="assets/{i}-home.jpg" alt="{alt}"></figure>'
                    for i, u, alt in [('hoffman', 'hoffmanortho.com', 'Home page of the Hoffman Orthodontics website, built by Hand Held Page'), ('apex', 'apexpulmonary.org', 'Home page of the Apex Pulmonary Consultants website, built by Hand Held Page'), ('mindful', 'mymindfuldentist.com', 'Home page of the Mindful Pediatric Dentistry & Orthodontics website, built by Hand Held Page')])
    shots = shots.replace('<figure class="shot" style="margin-block-end:0">', '<figure class="shot">')
    ADV_HTML = f'''<section class="sec adv"><div class="wrap adv__in">
  <div><p class="kicker">{ADV['k']}</p><h2>{ADV['h']}</h2><p class="lede" style="margin-top:1.1rem">{ADV['l']}</p></div>
  <div class="adv__list">{''.join(f'<div class="adv__item"><h3>{t}</h3><p>{p}</p></div>' for t, p in ADV['items'])}</div>
</div></section>'''
    RES_HTML = f'''<section class="sec on-navy"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{RES['k']}</p><h2 style="max-width:22ch">{RES['h']}</h2></div>
  <div class="res-grid">{''.join(f'<article class="res"><div class="viz">{viz(r["viz"], r["id"])}</div><p class="res__client">{r["client"]}</p><h3>{r["stat"]}</h3><p>{r["body"]}</p><a class="more" href="{r["href"]}" aria-label="Read the {r["client"]} case study">Read the case study {ICON["arrow"]}</a></article>' for r in RES['items'])}</div>
  <p class="res-more"><a class="more" href="/work/">See all our work {ICON['arrow']}</a></p>
</div></section>'''
    if combined:
        css += """
.advc-grid{display:grid;gap:2.25rem}
.advc{padding-top:1.4rem;border-top:3px solid var(--brand)}
.advc h3{margin-bottom:.7rem;font-size:1.4rem}
.advc p{color:var(--muted)}
@media (min-width:900px){.advc-grid{grid-template-columns:repeat(3,1fr);gap:3rem}}
.resc-grid{display:grid;gap:1.5rem}
.resc{background:var(--surface);color:var(--ink);display:grid;align-content:start}
.resc .viz{border:0;border-bottom:1px solid var(--line)}
.resc__body{display:grid;gap:.75rem;padding:1.5rem}
.resc__client{font-weight:700;color:var(--brand-text)}
.resc h3{font-size:1.35rem;line-height:1.15}
.resc p.b{color:var(--muted)}
.resc a.more{color:var(--link)}
.resc :focus-visible{outline-color:var(--focus)}
@media (min-width:1024px){.resc-grid{grid-template-columns:repeat(3,1fr)}}
"""
        ADV_HTML = f"""<section class="sec"><div class="wrap">
  <div class="sec-head" style="margin-bottom:3rem"><p class="kicker" style="margin:0">{ADV['k']}</p><h2 style="max-width:24ch">{ADV['h']}</h2><p class="lede">{ADV['l']}</p></div>
  <div class="advc-grid">{''.join(f'<div class="advc"><h3>{t}</h3><p>{p}</p></div>' for t, p in ADV['items'])}</div>
</div></section>"""
        RES_HTML = f"""<section class="sec on-navy"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{RES['k']}</p><h2 style="max-width:22ch">{RES['h']}</h2></div>
  <div class="resc-grid">{''.join(f'<article class="resc"><div class="viz">{viz(r["viz"], r["id"])}</div><div class="resc__body"><p class="resc__client">{r["client"]}</p><h3>{r["stat"]}</h3><p class="b">{r["body"]}</p><a class="more" href="{r["href"]}" aria-label="Read the {r["client"]} case study">Read the case study {ICON["arrow"]}</a></div></article>' for r in RES['items'])}</div>
  <p class="res-more"><a class="more" href="/work/">See all our work {ICON['arrow']}</a></p>
</div></section>"""
    body = f'''{header()}
<main id="main">
<section class="hero on-navy"><div class="wrap hero__in">
  <div>
    <h1>{H1}</h1>
    <p class="hero__tag"><span>{a}</span><span>{b}</span></p>
    <p class="hero__lede">{LEDE}</p>
    <div class="hero__act"><a class="btn btn--primary btn--lg" href="/book/">Book a strategy call</a><a class="hero__phone" href="{TEL}">{ICON['phone']}<span>{PHONE}</span></a></div>
  </div>
  <div class="shots">{shots}</div>
</div></section>
<section class="proof" aria-label="Hand Held Page at a glance"><div class="wrap">{stats()}{logos_strip()}</div></section>
{ADV_HTML}
<section class="sec svc-sec"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{SVC['k']}</p><h2 style="max-width:20ch">{SVC['h']}</h2><p class="lede">{SVC['l']}</p></div>
  <div class="svc-grid">{''.join(f'<div class="svc"><h3><a href="{h}">{t} {ICON["arrow"]}</a></h3><p>{p}</p></div>' for t, p, h in SVC['items'])}</div>
</div></section>
{RES_HTML}
<section class="sec biz"><div class="wrap biz__in">
  <div><p class="kicker">{BIZ['k']}</p><h2>{BIZ['h']}</h2><p>{BIZ['p']}</p></div>
  <ul class="biz__links">{''.join(f'<li><a href="{h}"><img src="assets/{i}-home.jpg" alt="{alt}" loading="lazy"><span>{t}</span>{ICON["arrow"]}</a></li>' for t, h, i, alt in BIZ['links'])}</ul>
</div></section>
<section class="sec faq-sec"><div class="wrap faq__in"><h2>Frequently Asked Questions</h2><div>{faq_html()}</div></div></section>
<section class="sec cta"><div class="wrap cta__in"><h2>{CTA['h']}</h2><div><p>{CTA['p']}</p><p style="margin-top:1.5rem"><a class="btn btn--ink btn--lg" href="/contact/">{CTA['b']}</a></p></div></div></section>
</main>
{footer()}'''
    return head(('Comp 4: Combined' if combined else 'Comp 1: The work')+' | Hand Held Page', 'family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&family=Figtree:wght@400;500;600;700', css) + body + TAIL

# ======================================================================
# COMP 2: "The people" — photo-led with the team (placeholders). Fraunces + Public Sans. Warm Local leaning.
# ======================================================================
def comp2():
    css = r'''
:root{--f-display:"Fraunces","Iowan Old Style",Georgia,serif;--f-body:"Public Sans",system-ui,"Segoe UI",sans-serif;--r-btn:999px;--faq-w:600}
h1,h2,h3{font-weight:600;letter-spacing:-.015em}
h2{font-size:clamp(2rem,1.2rem + 2.9vw,3.4rem);max-width:20ch}
h3{font-size:1.45rem}
.hero{position:relative;overflow:hidden;padding:clamp(3rem,6vw,5.5rem) 0 0}
.hero__in{display:grid;gap:2.5rem;align-items:end}
.hero h1{font-size:clamp(2.6rem,1.3rem + 5.2vw,5.4rem);line-height:.98;letter-spacing:-.03em;max-width:12ch;margin-bottom:1.6rem}
.hero__tag{font-family:var(--f-body);font-weight:700;font-size:clamp(1.25rem,1rem + 1vw,1.7rem);line-height:1.25;margin-bottom:1rem}
.mark{position:relative;white-space:nowrap}
.mark svg{position:absolute;left:-.18em;right:-.3em;top:-.3em;width:calc(100% + .48em);height:calc(100% + .6em);overflow:visible;pointer-events:none}
.hero__lede{font-size:1.15rem;color:var(--on-navy-muted);max-width:46ch;margin-bottom:2rem}
.hero__act{display:flex;flex-wrap:wrap;align-items:center;gap:1rem 1.5rem;padding-bottom:clamp(2.5rem,5vw,4.5rem)}
.hero__phone{display:inline-flex;align-items:center;gap:.5rem;min-height:48px;color:#fff;font-weight:700;text-decoration:none}
.team{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(.5rem,1.5vw,1rem);align-items:end;position:relative}
.team__p{display:grid}
.team__p .sil{width:100%;height:auto;border-radius:140px 140px 0 0}
.team__p:nth-child(2) .sil{margin-top:-12%}
.team__p figcaption{position:absolute;bottom:.8rem;font-size:.875rem;line-height:1.25;color:#fff;background:rgba(7,11,22,.82);padding:.35rem .6rem;margin-left:.5rem;max-width:calc(33.3% - 1.2rem)}
.team__p figcaption b{display:block}
.team__note{position:absolute;top:-2.1rem;right:0;font-size:.875rem;font-weight:600;color:var(--on-navy-muted);border:1px dashed var(--on-navy-muted);padding:.2rem .6rem}
@media (min-width:980px){.hero__in{grid-template-columns:1fr 1fr;gap:3rem}.team__p .sil{aspect-ratio:120/190;object-fit:cover}}
@media (max-width:719px){.hero__act .btn{width:100%}.hero__phone{display:none}.team__p figcaption{font-size:.875rem;padding:.2rem .35rem;margin-left:.2rem}.team__p figcaption span{display:none}}
.statrow{border-top:1px solid var(--navy-line)}
.stats{display:grid;grid-template-columns:repeat(3,1fr)}
.stat{padding:1.5rem 0}
.stat + .stat{padding-left:clamp(1rem,3vw,2.5rem);border-left:1px solid var(--navy-line)}
.stat dt{font-family:var(--f-display);font-weight:600;font-size:clamp(1.5rem,1rem + 2vw,2.4rem);line-height:1.05;letter-spacing:-.02em}
.stat dd{margin:.3rem 0 0;color:var(--on-navy-muted);font-size:1rem}
@media (max-width:719px){.stats{grid-template-columns:1fr}.stat{padding:1rem 0;display:flex;justify-content:space-between;align-items:baseline;gap:1rem}.stat + .stat{padding-left:0;border-left:0;border-top:1px solid var(--navy-line)}.stat dd{margin:0;text-align:right}}
.logoband{background:var(--surface);border-bottom:1px solid var(--line);padding:1.75rem 0}
.logos{display:grid;grid-template-columns:repeat(5,1fr);gap:1.25rem;align-items:center}
.lg{display:grid;place-items:center;height:72px;padding:.6rem 1rem;background:#fff;border-radius:10px}
.lg img{max-height:52px;width:auto;max-width:100%;object-fit:contain}
.lg--ph{background:transparent;padding:.2rem}.lg--ph .ph{width:100%;height:100%;border-radius:10px}
@media (max-width:899px){.logos{grid-template-columns:repeat(3,1fr)}.lg--ph{display:none}}
.sec-head{display:grid;gap:1rem;margin-bottom:3rem}
.adv-grid{display:grid;gap:2.25rem}
.adv__item{padding-top:1.4rem;border-top:3px solid var(--brand)}
.adv__item h3{margin-bottom:.7rem}
.adv__item p{color:var(--muted)}
@media (min-width:900px){.adv-grid{grid-template-columns:repeat(3,1fr);gap:3rem}}
.svc-grid{display:grid;gap:0 3rem}
.svc{padding:1.3rem 0;border-top:1px solid var(--navy-line)}
.svc h3{font-size:1.3rem}
.svc a{text-decoration:underline;text-decoration-color:var(--brand-on-navy);text-decoration-thickness:2px;text-underline-offset:.22em;display:inline-block;padding:.2rem 0}
.svc p{color:var(--on-navy-muted);margin-top:.3rem;font-size:1rem}
@media (min-width:720px){.svc-grid{grid-template-columns:repeat(2,1fr)}}
@media (min-width:1024px){.svc-grid{grid-template-columns:repeat(3,1fr)}}
.res-sec{background:var(--surface)}
.res{display:grid;gap:1.5rem;align-items:center;padding:2.5rem 0;border-top:1px solid var(--line)}
.res .viz{border-radius:14px}
.res__client{font-weight:700;color:var(--brand-text);margin-bottom:.6rem}
.res h3{font-size:clamp(1.6rem,1.1rem + 1.6vw,2.3rem);line-height:1.12;margin-bottom:1rem;max-width:20ch}
.res p.b{color:var(--muted);max-width:52ch;margin-bottom:.75rem}
@media (min-width:900px){.res{grid-template-columns:1fr 1fr;gap:4rem}.res:nth-child(even) .viz{order:2}}
.biz__top{display:grid;gap:1.5rem;margin-bottom:2.5rem}
.biz__top p:not(.kicker){color:var(--muted);font-size:1.125rem;max-width:60ch}
@media (min-width:960px){.biz__top{grid-template-columns:1fr 1fr;gap:4rem;align-items:end}}
.biz__links{display:grid;gap:1rem}
.biz__links a{display:flex;align-items:center;justify-content:space-between;gap:1rem;min-height:72px;padding:1rem 1.6rem;border:2px solid var(--ink);border-radius:14px;color:var(--ink);text-decoration:none;font-family:var(--f-display);font-weight:600;font-size:1.35rem}
.biz__links a:hover{background:var(--ink);color:var(--paper)}
@media (min-width:900px){.biz__links{grid-template-columns:repeat(3,1fr)}}
.faq-sec{background:var(--surface);border-top:1px solid var(--line)}
.faq__in{display:grid;gap:2rem}
@media (min-width:960px){.faq__in{grid-template-columns:.8fr 1.2fr;gap:5rem}}
.cta{position:relative;overflow:hidden;padding-bottom:0}
.cta__in{display:grid;gap:2rem;align-items:end}
.cta h2{font-size:clamp(2.2rem,1.3rem + 3.4vw,4rem);max-width:15ch;margin-bottom:1.25rem}
.cta p{color:var(--on-navy-muted);max-width:52ch;font-size:1.125rem}
.cta__txt{padding-bottom:clamp(3rem,6vw,5.5rem)}
.cta .team{max-width:420px;justify-self:end;width:100%}
@media (min-width:960px){.cta__in{grid-template-columns:1.3fr .7fr}}
@media (max-width:959px){.cta .team{display:none}}
'''
    scribble = '<svg viewBox="0 0 200 70" preserveAspectRatio="none" aria-hidden="true"><path d="M14 38C10 16 58 6 108 7c46 1 82 10 80 30-2 19-44 28-94 27C50 63 12 56 9 40c-2-11 12-22 40-28" fill="none" stroke="#FF8E52" stroke-width="3" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
    team = lambda cap=True: '<div class="team">' + ('<span class="team__note">Team photo placeholder</span>' if cap else '') + ''.join(
        f'<figure class="team__p" style="margin:0">{silhouette()}' + (f'<figcaption><b>{n}</b><span>{r}</span></figcaption>' if cap else '') + '</figure>' for n, r in TEAM) + '</div>'
    body = f'''{header()}
<main id="main">
<section class="hero on-navy"><div class="wrap">
  <div class="hero__in">
    <div>
      <h1>{H1}</h1>
      <p class="hero__tag">We know the work. And we know <span class="mark">what works.{scribble}</span></p>
      <p class="hero__lede">{LEDE}</p>
      <div class="hero__act"><a class="btn btn--primary btn--lg" href="/book/">Book a strategy call</a><a class="hero__phone" href="{TEL}">{ICON['phone']}<span>{PHONE}</span></a></div>
    </div>
    {team()}
  </div>
  <div class="statrow">{stats()}</div>
</div></section>
<section class="logoband" aria-label="Clients"><div class="wrap">{logos_strip()}</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{ADV['k']}</p><h2 style="max-width:24ch">{ADV['h']}</h2><p class="lede">{ADV['l']}</p></div>
  <div class="adv-grid">{''.join(f'<div class="adv__item"><h3>{t}</h3><p>{p}</p></div>' for t, p in ADV['items'])}</div>
</div></section>
<section class="sec on-navy"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{SVC['k']}</p><h2>{SVC['h']}</h2><p class="lede">{SVC['l']}</p></div>
  <div class="svc-grid">{''.join(f'<div class="svc"><h3><a href="{h}">{t}</a></h3><p>{p}</p></div>' for t, p, h in SVC['items'])}</div>
</div></section>
<section class="sec res-sec"><div class="wrap">
  <div class="sec-head" style="margin-bottom:2rem"><p class="kicker" style="margin:0">{RES['k']}</p><h2 style="max-width:22ch">{RES['h']}</h2></div>
  {''.join(f'<article class="res"><div class="viz">{viz(r["viz"], r["id"])}</div><div><p class="res__client">{r["client"]}</p><h3>{r["stat"]}</h3><p class="b">{r["body"]}</p><a class="more" href="{r["href"]}" aria-label="Read the {r["client"]} case study">Read the case study {ICON["arrow"]}</a></div></article>' for r in RES['items'])}
  <p style="border-top:1px solid var(--line);padding-top:1.5rem"><a class="more" href="/work/">See all our work {ICON['arrow']}</a></p>
</div></section>
<section class="sec"><div class="wrap">
  <div class="biz__top"><div><p class="kicker">{BIZ['k']}</p><h2>{BIZ['h']}</h2></div><p>{BIZ['p']}</p></div>
  <ul class="biz__links">{''.join(f'<li><a href="{h}"><span>{t}</span>{ICON["arrow"]}</a></li>' for t, h, i, alt in BIZ['links'])}</ul>
</div></section>
<section class="sec faq-sec"><div class="wrap faq__in"><h2>Frequently Asked Questions</h2><div>{faq_html()}</div></div></section>
<section class="sec cta on-navy"><div class="wrap cta__in"><div class="cta__txt"><h2>{CTA['h']}</h2><p>{CTA['p']}</p><p style="margin-top:1.75rem"><a class="btn btn--primary btn--lg" href="/contact/">{CTA['b']}</a></p></div>{team(False)}</div></section>
</main>
{footer()}'''
    return head('Comp 2: The people | Hand Held Page', 'family=Fraunces:opsz,wght@9..144,600&family=Public+Sans:wght@400;600;700', css) + body + TAIL

# ======================================================================
# COMP 3: "The line" — no photo, type-led, booking form in the hero. Archivo (wide heavy display, normal body).
# ======================================================================
def comp3():
    css = r'''
:root{--f-display:"Archivo","Arial Black","Segoe UI",sans-serif;--f-body:"Archivo","Segoe UI",Arial,sans-serif;--r-btn:0;--hdr-bg:var(--paper)}
h1,h2,h3,.hero__tag,.stat dt{font-stretch:125%;font-variation-settings:"wdth" 125}
h2{font-size:clamp(1.8rem,1rem + 3vw,3.3rem);font-weight:800;letter-spacing:-.02em;line-height:1.02;max-width:17ch}
h3{font-size:1.2rem;font-weight:800;letter-spacing:-.005em;line-height:1.15}
.hero{background:var(--brand);color:var(--on-brand);padding:clamp(2.5rem,5vw,4.5rem) 0 clamp(3rem,6vw,5rem)}
.hero :focus-visible{outline-color:var(--on-brand)}
.hero__in{display:grid;gap:2.5rem;align-items:start}
.hero h1{font-family:var(--f-body);font-stretch:100%;font-variation-settings:"wdth" 100;font-size:1.0625rem;font-weight:700;margin-bottom:1.1rem}
.hero__tag{font-family:var(--f-display);font-weight:800;font-size:clamp(2.35rem,.9rem + 5.6vw,5.6rem);line-height:.94;letter-spacing:-.035em;margin-bottom:1.75rem}
.hero__tag span{display:block}
.hero__lede{font-size:1.2rem;font-weight:500;max-width:46ch;margin-bottom:1.5rem}
.hero__phone{display:inline-flex;align-items:center;gap:.5rem;min-height:48px;color:var(--on-brand);font-weight:800;text-decoration:underline;text-underline-offset:.2em}
.hero__jump{display:none}
.form{background:var(--navy);color:#fff;padding:clamp(1.4rem,3vw,2.25rem)}
.form h2{font-size:1.5rem;max-width:none;margin-bottom:1.25rem;color:#fff}
.form__grid{display:grid;gap:.9rem}
.field label{display:block;font-weight:600;font-size:.9375rem;margin-bottom:.3rem}
.field input{width:100%;min-height:48px;padding:.55rem .8rem;font:inherit;font-size:1rem;color:#fff;background:var(--navy-surface);border:1.5px solid #8A97B4;border-radius:0}
.field input::placeholder{color:#B9C3D8}
.field input:focus-visible{outline:3px solid #fff;outline-offset:2px}
.form .btn{width:100%;margin-top:1.25rem}
.form :focus-visible{outline-color:#fff}
.form__note{margin-top:.7rem;font-size:.875rem;color:var(--on-navy-muted);min-height:1.2em}
@media (min-width:1000px){.hero__in{grid-template-columns:1.25fr .75fr;gap:4rem}.form__grid{grid-template-columns:1fr}}
@media (max-width:999px){.hero__jump{display:inline-flex;margin-right:1rem}}
@media (max-width:719px){.hero__jump{display:flex;margin:0 0 .5rem}.hero__lede{font-size:1.0625rem}}
.statband .stats{display:grid;grid-template-columns:repeat(3,1fr)}
.statband{padding:0}
.stat{padding:2.2rem 0}
.stat + .stat{padding-left:clamp(1rem,3vw,2.5rem);border-left:1px solid var(--navy-line)}
.stat dt{font-family:var(--f-display);font-weight:800;font-size:clamp(1.35rem,.8rem + 2.2vw,2.6rem);letter-spacing:-.03em;line-height:1}
.stat dd{margin:.5rem 0 0;color:var(--on-navy-muted)}
@media (max-width:719px){.statband .stats{grid-template-columns:1fr}.stat{padding:1rem 0;display:flex;justify-content:space-between;align-items:baseline;gap:1rem}.stat + .stat{padding-left:0;border-left:0;border-top:1px solid var(--navy-line)}.stat dd{margin:0;text-align:right}}
.sec-head{display:grid;gap:1rem;margin-bottom:2.75rem}
.adv__row{display:grid;gap:.6rem;padding:1.75rem 0;border-top:3px solid var(--ink)}
.adv__row:last-child{border-bottom:3px solid var(--ink)}
.adv__row h3{font-size:clamp(1.3rem,1rem + 1.2vw,1.9rem)}
.adv__row p{color:var(--muted);max-width:62ch;font-size:1.125rem}
@media (min-width:900px){.adv__row{grid-template-columns:.8fr 1.2fr;gap:3rem;align-items:baseline}}
.svc-sec{background:var(--surface);border-block:1px solid var(--line)}
.svc-list{display:grid;gap:0 4rem}
.svc{display:grid;gap:.3rem;padding:1.15rem 0;border-top:1px solid var(--line)}
.svc a{color:var(--ink);text-decoration:none;display:inline-flex;align-items:center;gap:.6rem;min-height:32px}
.svc a:hover{text-decoration:underline;text-underline-offset:.2em;text-decoration-thickness:2px}
.svc a .ic{color:var(--brand-text)}
.svc p{color:var(--muted);font-size:1rem}
@media (min-width:860px){.svc-list{grid-template-columns:1fr 1fr}}
.res-grid{display:grid;gap:1.5rem}
.res{background:var(--surface);color:var(--ink);display:grid;align-content:start}
.res .viz{border:0;border-bottom:1px solid var(--line)}
.res__body{display:grid;gap:.75rem;padding:1.5rem}
.res__client{font-weight:700;color:var(--brand-text)}
.res h3{font-size:1.3rem;line-height:1.15}
.res p.b{color:var(--muted)}
.res a.more{color:var(--link)}
.res-more{margin-top:2rem}
.hh-viz .hero{font-family:var(--f-body);font-stretch:100%;font-variation-settings:"wdth" 100;font-weight:800}
@media (min-width:1024px){.res-grid{grid-template-columns:repeat(3,1fr)}}
.biz__top{display:grid;gap:1.25rem;margin-bottom:2.25rem}
.biz__top p:not(.kicker){color:var(--muted);font-size:1.125rem;max-width:62ch}
.biz__links a{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding:1.1rem 0;border-top:3px solid var(--ink);color:var(--ink);text-decoration:none;font-family:var(--f-display);font-stretch:125%;font-variation-settings:"wdth" 125;font-weight:800;font-size:clamp(1.5rem,.8rem + 3.4vw,3.2rem);letter-spacing:-.03em;line-height:1.05}
.biz__links li:last-child a{border-bottom:3px solid var(--ink)}
.biz__links a:hover{color:var(--brand-text)}
.biz__links .ic{width:.8em;height:.8em;color:var(--brand-text)}
.faq-sec{background:var(--surface);border-top:1px solid var(--line)}
.faq__in{display:grid;gap:2rem}
.faq summary{font-stretch:100%;font-variation-settings:"wdth" 100}
@media (min-width:960px){.faq__in{grid-template-columns:.8fr 1.2fr;gap:5rem}}
.cta h2{font-size:clamp(2.1rem,1rem + 4.6vw,4.8rem);max-width:14ch;margin-bottom:1.5rem}
.cta p{color:var(--on-navy-muted);max-width:56ch;font-size:1.125rem}
'''
    a, b = tag_lines()
    fields = [('name', 'Name', 'text', 'name', ''), ('practice', 'Practice name', 'text', 'organization', ''), ('email', 'Email', 'email', 'email', ''), ('phone', 'Phone', 'tel', 'tel', ''), ('specialty', 'Specialty', 'text', 'off', 'e.g. Orthodontics')]
    form = ''.join(f'<div class="field"><label for="f-{i}">{l}</label><input id="f-{i}" name="{i}" type="{t}" autocomplete="{ac}"' + (f' placeholder="{ph}"' if ph else '') + ' required></div>' for i, l, t, ac, ph in fields)
    body = f'''{header()}
<main id="main">
<section class="hero"><div class="wrap hero__in">
  <div>
    <h1>{H1}</h1>
    <p class="hero__tag"><span>{a}</span><span>{b}</span></p>
    <p class="hero__lede">{LEDE}</p>
    <p><a class="btn btn--ink btn--lg hero__jump" href="#strategy-call">Book a strategy call</a><a class="hero__phone" href="{TEL}">{ICON['phone']}<span>{PHONE}</span></a></p>
  </div>
  <form class="form" id="strategy-call" data-comp novalidate>
    <h2>Request a strategy call</h2>
    <div class="form__grid">{form}</div>
    <button class="btn btn--primary btn--lg" type="submit">Book a strategy call</button>
    <p class="form__note" role="status"></p>
  </form>
</div></section>
<section class="statband on-navy" aria-label="Hand Held Page at a glance"><div class="wrap">{stats()}</div></section>
<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{ADV['k']}</p><h2 style="max-width:22ch">{ADV['h']}</h2><p class="lede">{ADV['l']}</p></div>
  {''.join(f'<div class="adv__row"><h3>{t}</h3><p>{p}</p></div>' for t, p in ADV['items'])}
</div></section>
<section class="sec svc-sec"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{SVC['k']}</p><h2 style="max-width:20ch">{SVC['h']}</h2><p class="lede">{SVC['l']}</p></div>
  <div class="svc-list">{''.join(f'<div class="svc"><h3><a href="{h}">{t} {ICON["arrow"]}</a></h3><p>{p}</p></div>' for t, p, h in SVC['items'])}</div>
</div></section>
<section class="sec on-navy"><div class="wrap">
  <div class="sec-head"><p class="kicker" style="margin:0">{RES['k']}</p><h2 style="max-width:20ch">{RES['h']}</h2></div>
  <div class="res-grid">{''.join(f'<article class="res"><div class="viz">{viz(r["viz"], r["id"])}</div><div class="res__body"><p class="res__client">{r["client"]}</p><h3>{r["stat"]}</h3><p class="b">{r["body"]}</p><a class="more" href="{r["href"]}" aria-label="Read the {r["client"]} case study">Read the case study {ICON["arrow"]}</a></div></article>' for r in RES['items'])}</div>
  <p class="res-more"><a class="more" href="/work/">See all our work {ICON['arrow']}</a></p>
</div></section>
<section class="sec"><div class="wrap">
  <div class="biz__top"><p class="kicker" style="margin:0">{BIZ['k']}</p><h2 style="max-width:20ch">{BIZ['h']}</h2><p>{BIZ['p']}</p></div>
  <ul class="biz__links">{''.join(f'<li><a href="{h}"><span>{t}</span>{ICON["arrow"]}</a></li>' for t, h, i, alt in BIZ['links'])}</ul>
</div></section>
<section class="sec faq-sec"><div class="wrap faq__in"><h2>Frequently Asked Questions</h2><div>{faq_html()}</div></div></section>
<section class="sec cta on-navy"><div class="wrap"><h2>{CTA['h']}</h2><p>{CTA['p']}</p><p style="margin-top:1.75rem"><a class="btn btn--primary btn--lg" href="/contact/">{CTA['b']}</a></p></div></section>
</main>
{footer()}'''
    return head('Comp 3: The line | Hand Held Page', 'family=Archivo:wdth,wght@100,400;100,500;100,600;100,700;100,800;125,800', css) + body + TAIL

for name, fn in [('comp-1.html', comp1), ('comp-2.html', comp2), ('comp-3.html', comp3), ('comp-4.html', lambda: comp1(True))]:
    (OUT / name).write_text(fn())
    print(name, len((OUT / name).read_text()) // 1024, 'KB')
