# -*- coding: utf-8 -*-
"""Builds the portfolio site and the CV pages in every language.

Run:  python build.py
Writes ../index.html, ../<lang>/index.html and ../cv/cv_<lang>.html.
The CV PDFs are printed from the cv_<lang>.html pages by make_pdfs.ps1.
"""
import os
from html import escape as e

from content_en_fr import EN, FR
from content_de_it_es import DE, IT, ES

LANGS = [EN, FR, DE, IT, ES]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LINKEDIN = "https://www.linkedin.com/in/sanath-kumar-691747225"
GITHUB = "https://lnkd.in/gMrfEbyp"
PDF_NAME = "Sanath_Kumar_Ravikumar_CV_{}.pdf"
# Visitor counter: the site code chosen at goatcounter.com (empty = no counter).
GOATCOUNTER = "rsk-sys"
COUNTER = ('<script data-goatcounter="https://%s.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' % GOATCOUNTER) if GOATCOUNTER else ""

missing = [(L["code"], k) for L in LANGS for k in EN if k not in L]
extra = [(L["code"], k) for L in LANGS for k in L if k not in EN]
assert not missing and not extra, (missing, extra)

CSS = r"""
:root{--bg:#0b0d11;--bg2:#11141a;--card:#151920;--line:#232936;--text:#e9ecf2;--mute:#98a2b3;
--red:#e0342b;--amber:#f0a020;--green:#36b37e;--head:Bahnschrift,"DIN Alternate","Roboto Condensed","Segoe UI",system-ui,sans-serif;
--body:"Segoe UI",system-ui,-apple-system,Roboto,Helvetica,Arial,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:76px}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 var(--body);-webkit-font-smoothing:antialiased}
img,video{max-width:100%;display:block}a{color:inherit}
.wrap{max-width:1160px;margin:0 auto;padding:0 24px}
h1,h2,h3{font-family:var(--head);line-height:1.12;margin:0;letter-spacing:.2px}
/* nav */
.nav{position:fixed;inset:0 0 auto 0;z-index:50;transition:background .3s,border-color .3s;border-bottom:1px solid transparent}
.nav.solid{background:rgba(11,13,17,.86);backdrop-filter:blur(12px);border-color:var(--line)}
.nav .wrap{display:flex;align-items:center;gap:20px;height:64px}
.brand{display:flex;align-items:center;gap:10px;font:600 17px var(--head);text-decoration:none;margin-right:auto;white-space:nowrap}
.mark{width:30px;height:30px;border-radius:7px;background:linear-gradient(135deg,var(--red),#8f1d17);display:grid;place-items:center;font:700 13px var(--head);letter-spacing:.5px}
.links{display:flex;gap:22px}.links a{text-decoration:none;color:var(--mute);font-size:14.5px;transition:color .2s}.links a:hover{color:var(--text)}
.langs{display:flex;gap:2px;padding:3px;border:1px solid var(--line);border-radius:999px;background:rgba(21,25,32,.7)}
.langs a{font:600 12px var(--head);letter-spacing:.8px;text-decoration:none;color:var(--mute);padding:5px 9px;border-radius:999px}
.langs a:hover{color:var(--text)}.langs a.on{background:var(--red);color:#fff}
/* hero */
.hero{position:relative;min-height:92vh;display:flex;align-items:flex-end;padding:140px 0 150px;overflow:hidden}
.hero-bg{position:absolute;inset:0;background-size:cover;background-position:center 40%;transform:scale(1.04)}
.hero::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(11,13,17,.96) 0%,rgba(11,13,17,.78) 45%,rgba(11,13,17,.25) 100%),linear-gradient(0deg,var(--bg) 0%,rgba(11,13,17,0) 38%)}
.hero .wrap{position:relative;z-index:2;width:100%}
.tag{display:inline-flex;align-items:center;gap:10px;padding:7px 14px;border:1px solid rgba(54,179,126,.4);border-radius:999px;background:rgba(54,179,126,.1);color:#bfe9d6;font-size:13.5px}
.dot{width:8px;height:8px;border-radius:50%;background:var(--green);box-shadow:0 0 0 0 rgba(54,179,126,.7);animation:pulse 2s infinite}
@keyframes pulse{70%{box-shadow:0 0 0 9px rgba(54,179,126,0)}100%{box-shadow:0 0 0 0 rgba(54,179,126,0)}}
h1{font-size:clamp(38px,6.4vw,78px);font-weight:700;max-width:13ch;margin:22px 0 20px;text-wrap:balance}
h1 em{font-style:normal;color:var(--red)}
.lead{max-width:60ch;color:#c9d0db;font-size:clamp(16px,1.5vw,18.5px)}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.btn{display:inline-flex;align-items:center;gap:9px;padding:12px 20px;border-radius:10px;border:1px solid var(--line);background:rgba(21,25,32,.75);text-decoration:none;font-weight:600;font-size:15px;transition:transform .15s,border-color .2s,background .2s}
.btn:hover{transform:translateY(-2px);border-color:#3a4354}
.btn.pri{background:var(--red);border-color:var(--red);color:#fff}.btn.pri:hover{background:#f04439}
.btn svg{width:17px;height:17px;flex:none}
.trace{position:absolute;left:0;right:0;bottom:0;z-index:1;width:100%;height:120px;opacity:.55}
.trace path{fill:none;stroke:var(--red);stroke-width:1.6;stroke-dasharray:2600;stroke-dashoffset:2600;animation:draw 3.2s .3s ease-out forwards}
.trace path.b{stroke:var(--amber);opacity:.6;animation-delay:.7s}
@keyframes draw{to{stroke-dashoffset:0}}
/* stats */
.stats{position:relative;z-index:3;margin-top:-84px;display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.stat{background:var(--card);padding:24px 22px}
.stat b{display:block;font:700 clamp(28px,3.4vw,40px)/1 var(--head);font-variant-numeric:tabular-nums}
.stat:nth-child(1) b{color:var(--red)}.stat:nth-child(2) b{color:var(--amber)}.stat:nth-child(4) b{color:var(--green)}
.stat span{display:block;margin-top:9px;color:var(--mute);font-size:13.5px;line-height:1.45}
/* sections */
section{padding:96px 0}section.alt{background:var(--bg2);border-block:1px solid var(--line)}
.kick{display:flex;align-items:center;gap:12px;font:600 12.5px var(--head);letter-spacing:2.4px;text-transform:uppercase;color:var(--red)}
.kick i{font-style:normal;color:var(--mute)}.kick::after{content:"";height:1px;width:56px;background:var(--red);opacity:.6}
h2{font-size:clamp(28px,3.6vw,44px);margin:14px 0 14px;max-width:24ch;text-wrap:balance}
.sub{color:var(--mute);max-width:66ch;font-size:17px;margin:0 0 38px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:26px;transition:transform .2s,border-color .2s,box-shadow .2s}
.card:hover{transform:translateY(-3px);border-color:#35405a;box-shadow:0 18px 40px rgba(0,0,0,.35)}
.card h3{font-size:20px;margin-bottom:12px}.card p{margin:0 0 10px;color:#c3cad6;font-size:15.2px}.card p:last-child{margin-bottom:0}
ul.tick{list-style:none;padding:0;margin:0}ul.tick li{position:relative;padding-left:22px;margin-bottom:9px;color:#c3cad6;font-size:15.2px}
ul.tick li::before{content:"";position:absolute;left:0;top:.62em;width:10px;height:2px;background:var(--red)}
.g2{display:grid;grid-template-columns:1.15fr 1fr;gap:22px}.gcol{display:grid;gap:22px;align-content:start}
.media{border-radius:16px;overflow:hidden;border:1px solid var(--line);background:#000}
.media video{width:100%;aspect-ratio:16/9;object-fit:cover}
figure{margin:0}figcaption{color:var(--mute);font-size:13.5px;padding:10px 4px 0}
.card.warn{border-left:3px solid var(--amber)}.card.ok{border-left:3px solid var(--green)}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:22px}
.shots img{border-radius:12px;border:1px solid var(--line);aspect-ratio:16/9;object-fit:cover;width:100%;cursor:zoom-in;transition:transform .25s,border-color .2s}
.shots img:hover{transform:scale(1.02);border-color:#4a566e}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.chip{font:600 12px var(--head);letter-spacing:.6px;padding:5px 10px;border-radius:6px;background:#1c222d;border:1px solid var(--line);color:#b9c2d0}
/* projects */
.proj{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.proj .card{padding:0;overflow:hidden;display:flex;flex-direction:column}
.proj .body{padding:24px 26px 26px}
.proj .top{aspect-ratio:16/8;background:#0d1016;border-bottom:1px solid var(--line);overflow:hidden}
.proj .top img{width:100%;height:100%;object-fit:cover;cursor:zoom-in;transition:transform .4s}.proj .card:hover .top img{transform:scale(1.04)}
.nums{display:grid;grid-template-columns:repeat(3,1fr);height:100%;background:linear-gradient(135deg,#171c26,#0d1016)}
.proj .top.n{aspect-ratio:auto}
.nums div{padding:30px 18px;display:flex;flex-direction:column;justify-content:flex-start;border-right:1px solid var(--line)}.nums div:last-child{border:0}
.nums b{font:700 clamp(22px,2.6vw,32px)/1 var(--head);color:var(--amber);font-variant-numeric:tabular-nums}.nums span{color:var(--mute);font-size:12.5px;line-height:1.4;margin-top:8px}
.plink{display:inline-flex;gap:7px;align-items:center;margin-top:8px;color:var(--red);font-weight:600;text-decoration:none;font-size:15px}.plink:hover{text-decoration:underline}
.mini{display:grid;grid-template-columns:repeat(2,1fr);gap:22px;margin-top:22px}
.ptag{display:inline-block;font:600 11.5px var(--head);letter-spacing:1px;text-transform:uppercase;color:var(--amber);margin-bottom:10px}
/* timeline */
.cols{display:grid;grid-template-columns:1fr 1fr;gap:48px}
.tl{position:relative;padding-left:26px;border-left:1px solid var(--line)}
.tl .it{position:relative;padding-bottom:26px}.tl .it:last-child{padding-bottom:0}
.tl .it::before{content:"";position:absolute;left:-32px;top:7px;width:11px;height:11px;border-radius:50%;background:var(--bg);border:2px solid var(--red)}
.tl h3{font-size:18px}.tl .w{color:var(--amber);font-size:13.5px;margin:4px 0 8px}.tl p{margin:0;color:#c3cad6;font-size:15px}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
/* contact */
.cta{position:relative;text-align:center;padding:64px 28px;border-radius:22px;border:1px solid var(--line);background:radial-gradient(900px 300px at 50% 0%,rgba(224,52,43,.22),transparent 70%),var(--card);overflow:hidden}
.cta h2{margin-inline:auto;max-width:22ch}.cta .sub{margin-inline:auto}.cta .btns{justify-content:center;margin-top:8px}
footer{padding:34px 0 48px;color:#6f7a8c;font-size:12.5px;line-height:1.6}
footer .wrap{display:flex;gap:24px;justify-content:space-between;flex-wrap:wrap}footer p{margin:0;max-width:80ch}
/* reveal + lightbox */
.js .rv{opacity:0;transform:translateY(18px);transition:opacity .6s ease,transform .6s ease}.js .rv.in{opacity:1;transform:none}
.lb{position:fixed;inset:0;z-index:99;background:rgba(5,6,8,.93);display:none;place-items:center;padding:24px;cursor:zoom-out}.lb.on{display:grid}
.lb img{max-width:100%;max-height:100%;border-radius:10px}
@media (max-width:900px){.links{display:none}.g2,.proj,.mini,.cols,.g3{grid-template-columns:1fr}.stats{grid-template-columns:1fr 1fr}.shots{grid-template-columns:1fr}
section{padding:68px 0}.hero{min-height:auto;padding:120px 0 130px}.hero::before{background:linear-gradient(0deg,var(--bg) 0%,rgba(11,13,17,.82) 45%,rgba(11,13,17,.7) 100%)}.cols{gap:40px}}
@media (max-width:480px){.brand span{display:none}.langs a{padding:5px 7px}.wrap{padding:0 18px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.js .rv{opacity:1;transform:none}.trace path{stroke-dashoffset:0}}
"""

JS = r"""
document.documentElement.classList.add('js');
addEventListener('DOMContentLoaded',function(){
var n=document.querySelector('.nav');function s(){n.classList.toggle('solid',scrollY>30)}s();addEventListener('scroll',s,{passive:true});
var els=document.querySelectorAll('.rv');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.08});els.forEach(function(x){io.observe(x)})}
else els.forEach(function(x){x.classList.add('in')});
setTimeout(function(){els.forEach(function(x){x.classList.add('in')})},2500);
var lb=document.querySelector('.lb'),li=lb.querySelector('img');
document.querySelectorAll('img[data-zoom]').forEach(function(i){i.addEventListener('click',function(){li.src=i.src;li.alt=i.alt;lb.classList.add('on')})});
lb.addEventListener('click',function(){lb.classList.remove('on')});addEventListener('keydown',function(k){if(k.key==='Escape')lb.classList.remove('on')});
});
"""

IC_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12m0 0l-5-5m5 5l5-5M4 21h16"/></svg>'
IC_IN = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 110 5 2.5 2.5 0 010-5zM3 9.75h4v11H3v-11zm6.5 0h3.8v1.6h.06c.53-.95 1.83-1.95 3.77-1.95 4.03 0 4.87 2.5 4.87 5.9v5.45h-4v-4.83c0-1.15-.02-2.63-1.7-2.63-1.7 0-1.96 1.25-1.96 2.55v4.91h-4v-11z"/></svg>'
IC_AR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14m0 0l-6-6m6 6l-6 6"/></svg>'


def href(code, cur):
    """Link from the page of language `cur` to the page of language `code`."""
    up = "" if cur == "en" else "../"
    return up + ("index.html" if code == "en" else code + "/index.html")


def site(L):
    c = L["code"]
    r = "" if c == "en" else "../"
    a = r + "assets/"
    cv = r + "cv/" + PDF_NAME.format(c.upper())
    t = lambda k: e(L[k])
    li = lambda items: "".join("<li>%s</li>" % e(x) for x in items)
    langs = "".join('<a href="%s" hreflang="%s" lang="%s" title="%s"%s>%s</a>' % (
        href(x["code"], c), x["code"], x["code"], e(x["name"]),
        ' class="on" aria-current="true"' if x["code"] == c else "", x["code"].upper()) for x in LANGS)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s">' % (x["code"], href(x["code"], c)) for x in LANGS)
    nums = lambda p: '<div class="nums">' + "".join(
        "<div><b>%s</b><span>%s</span></div>" % (t(p + "_n%dv" % i), t(p + "_n%d" % i)) for i in (1, 2, 3)) + "</div>"
    it = lambda h, w, p="": '<div class="it"><h3>%s</h3><div class="w">%s</div>%s</div>' % (
        t(h), t(w), "<p>%s</p>" % t(p) if p else "")
    return f"""<!doctype html>
<html lang="{c}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t('title')}</title>
<meta name="description" content="{t('desc')}">
<meta property="og:title" content="{t('title')}">
<meta property="og:description" content="{t('desc')}">
<meta property="og:image" content="{a}gtrig-chase.jpg">
<meta name="theme-color" content="#0b0d11">
{alts}
<style>{CSS}</style>
<script>{JS}</script>
</head>
<body>
<header class="nav"><div class="wrap">
<a class="brand" href="#top"><i class="mark">SK</i><span>Sanath Kumar</span></a>
<nav class="links"><a href="#gtrig">GTRig</a><a href="#projects">{t('nav_projects')}</a><a href="#experience">{t('nav_exp')}</a><a href="#skills">{t('nav_skills')}</a><a href="#contact">{t('nav_contact')}</a></nav>
<div class="langs" aria-label="Language">{langs}</div>
</div></header>

<div class="hero" id="top">
<div class="hero-bg" style="background-image:url('{a}gtrig-chase.jpg')"></div>
<svg class="trace" viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0 92 L70 90 L130 40 L210 34 L250 78 L300 84 L360 30 L470 22 L500 70 L540 96 L600 60 L700 26 L790 20 L820 74 L870 88 L930 48 L1040 30 L1080 82 L1130 90 L1200 44"/><path class="b" d="M0 104 L120 104 L135 70 L205 70 L215 104 L350 104 L362 76 L462 76 L474 104 L690 104 L702 72 L782 72 L794 104 L920 104 L932 78 L1032 78 L1044 104 L1200 104"/></svg>
<div class="wrap">
<span class="tag"><i class="dot"></i>{t('tag')}</span>
<h1>{L['h1']}</h1>
<p class="lead">{t('lead')}</p>
<div class="btns">
<a class="btn pri" href="#gtrig">{t('btn_flag')}{IC_AR}</a>
<a class="btn" href="{cv}" download data-goatcounter-click="cv-download-{c}" data-goatcounter-title="CV download ({c.upper()})">{IC_DL}{t('btn_cv')}</a>
<a class="btn" href="{LINKEDIN}" target="_blank" rel="noopener">{IC_IN}LinkedIn</a>
</div>
</div>
</div>

<div class="wrap"><div class="stats">
<div class="stat"><b>{t('s1v')}</b><span>{t('s1')}</span></div>
<div class="stat"><b>{t('s2v')}</b><span>{t('s2')}</span></div>
<div class="stat"><b>{t('s3v')}</b><span>{t('s3')}</span></div>
<div class="stat"><b>{t('s4v')}</b><span>{t('s4')}</span></div>
</div></div>

<section id="gtrig"><div class="wrap">
<div class="kick rv"><i>01</i>{t('g_kicker')}</div>
<h2 class="rv">{t('g_h2')}</h2>
<p class="sub rv">{t('g_lead')}</p>
<div class="g2">
<div class="gcol">
<figure class="rv"><div class="media"><video src="{a}gtrig-lap.mp4" poster="{a}gtrig-chase.jpg" controls muted loop playsinline preload="metadata"></video></div><figcaption>{t('vid_cap')}</figcaption></figure>
<div class="card rv"><h3>{t('g_opt_h')}</h3><p>{t('g_opt_p')}</p></div>
</div>
<div class="gcol">
<div class="card rv"><h3>{t('g_does_h')}</h3><ul class="tick">{li(L['g_does'])}</ul></div>
<div class="card ok rv"><h3>{t('g_check_h')}</h3><ul class="tick">{li(L['g_check'])}</ul></div>
<div class="card warn rv"><h3>{t('g_lim_h')}</h3><p>{t('g_lim_p')}</p></div>
</div>
</div>
<div class="shots">
<figure class="rv"><img data-zoom loading="lazy" src="{a}gtrig-cockpit.jpg" alt="{t('cap1')}"><figcaption>{t('cap1')}</figcaption></figure>
<figure class="rv"><img data-zoom loading="lazy" src="{a}gtrig-setup.jpg" alt="{t('cap2')}"><figcaption>{t('cap2')}</figcaption></figure>
<figure class="rv"><img data-zoom loading="lazy" src="{a}gtrig-optimiser.jpg" alt="{t('cap3')}"><figcaption>{t('cap3')}</figcaption></figure>
</div>
<div class="chips rv"><span class="chip">C++</span><span class="chip">Unreal Engine 5</span><span class="chip">Python</span><span class="chip">NSGA-II</span><span class="chip">MoTeC i2</span><span class="chip">Magic Formula</span></div>
</div></section>

<section id="projects" class="alt"><div class="wrap">
<div class="kick rv"><i>02</i>{t('p_kicker')}</div>
<h2 class="rv">{t('p_h2')}</h2>
<div class="proj" style="margin-top:34px">
<article class="card rv"><div class="top n">{nums('vd')}</div><div class="body"><h3>{t('vd_h')}</h3><p>{t('vd_p1')}</p><p>{t('vd_p2')}</p>
<a class="plink" href="{GITHUB}" target="_blank" rel="noopener">{t('vd_link')} &rarr;</a>
<div class="chips"><span class="chip">Python</span><span class="chip">MATLAB</span><span class="chip">Lap-time simulation</span></div></div></article>
<article class="card rv"><div class="top"><img data-zoom loading="lazy" src="{a}pacejka-fy.jpg" alt="{t('pj_h')}"></div><div class="body"><h3>{t('pj_h')}</h3><p>{t('pj_p1')}</p><p>{t('pj_p2')}</p>
<div class="chips"><span class="chip">Python</span><span class="chip">SciPy</span><span class="chip">MF 5.2 / 6.1</span></div></div></article>
<article class="card rv"><div class="top"><img data-zoom loading="lazy" src="{a}f4-dashboard.jpg" alt="{t('f4_h')}"></div><div class="body"><h3>{t('f4_h')}</h3><p>{t('f4_p1')}</p><p>{t('f4_p2')}</p>
<div class="chips"><span class="chip">MATLAB</span><span class="chip">FIA F4</span><span class="chip">{t('f4_team')}</span></div></div></article>
<article class="card rv"><div class="top n">{nums('lm')}</div><div class="body"><h3>{t('lm_h')}</h3><p>{t('lm_p1')}</p><p>{t('lm_p2')}</p>
<div class="chips"><span class="chip">Power BI</span><span class="chip">Porsche 992 GT3 Cup</span></div></div></article>
</div>
<div class="mini">
<article class="card rv"><span class="ptag">{t('th_tag')}</span><h3>{t('th_h')}</h3><p>{t('th_p')}</p></article>
<article class="card rv"><span class="ptag">{t('qc_tag')}</span><h3>{t('qc_h')}</h3><p>{t('qc_p')}</p></article>
</div>
</div></section>

<section id="experience"><div class="wrap">
<div class="kick rv"><i>03</i>{t('e_kicker')}</div>
<h2 class="rv">{t('e_h2')}</h2>
<div class="cols" style="margin-top:34px">
<div class="tl rv">{it('ffsa_h','ffsa_w','ffsa_p')}{it('ax_h','ax_w','ax_p')}{it('am_h','am_w','am_p')}{it('pat_h','cert_w','pat_p').replace(t('cert_w'),'2023')}</div>
<div class="tl rv">{it('ed1_h','ed1_w')}{it('ed2_h','ed2_w')}{it('ed3_h','ed3_w')}{it('cert_h','cert_w')}</div>
</div>
</div></section>

<section id="skills" class="alt"><div class="wrap">
<div class="kick rv"><i>04</i>{t('k_kicker')}</div>
<h2 class="rv">{t('k_h2')}</h2>
<div class="g3" style="margin-top:34px">
<div class="card rv"><h3>{t('k1_h')}</h3><p>{t('k1_p')}</p></div>
<div class="card rv"><h3>{t('k2_h')}</h3><p>{t('k2_p')}</p></div>
<div class="card rv"><h3>{t('k3_h')}</h3><p>{t('k3_p')}</p></div>
</div>
</div></section>

<section id="contact"><div class="wrap">
<div class="cta rv">
<div class="kick" style="justify-content:center"><i>05</i>{t('c_kicker')}</div>
<h2>{t('c_h2')}</h2>
<p class="sub">{t('c_lead')}</p>
<div class="btns">
<a class="btn pri" href="{LINKEDIN}" target="_blank" rel="noopener">{IC_IN}{t('c_btn')}</a>
<a class="btn" href="{cv}" download data-goatcounter-click="cv-download-{c}" data-goatcounter-title="CV download ({c.upper()})">{IC_DL}{t('btn_cv')}</a>
</div>
</div>
</div></section>

<footer><div class="wrap"><p>&copy; 2026 Sanath Kumar Ravikumar</p><p>{t('foot_credit')}</p></div></footer>
<div class="lb" aria-hidden="true"><img alt=""></div>
{COUNTER}</body>
</html>
"""


CV_CSS = r"""
@page{size:A4;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font:8.45pt/1.34 "Segoe UI",Calibri,Arial,sans-serif;color:#1b1f27;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;padding:10.5mm 13mm 9mm;overflow:hidden;position:relative}
.page::before{content:"";position:absolute;left:0;top:0;bottom:0;width:3.2mm;background:#c8281f}
header{display:flex;justify-content:space-between;align-items:flex-end;gap:10mm;border-bottom:1.2pt solid #1b1f27;padding-bottom:2.4mm}
h1{font:700 21pt/1 Bahnschrift,"Segoe UI",sans-serif;margin:0;letter-spacing:.3pt}
.role{color:#c8281f;font:600 9.6pt Bahnschrift,"Segoe UI",sans-serif;margin-top:1.6mm;letter-spacing:.3pt}
.meta{text-align:right;font-size:8.2pt;color:#3c4452;line-height:1.45}.meta a{color:#1b1f27;text-decoration:none;font-weight:600}
h2{font:700 8.6pt Bahnschrift,"Segoe UI",sans-serif;letter-spacing:1.3pt;text-transform:uppercase;color:#c8281f;margin:3.1mm 0 1.3mm;display:flex;align-items:center;gap:2.5mm}
h2::after{content:"";flex:1;height:.5pt;background:#c9ced8}
p{margin:0}
.row{display:flex;justify-content:space-between;gap:6mm;font-weight:600}.row span:last-child{white-space:nowrap;font-weight:400;color:#3c4452}
.subl{color:#566070;font-style:italic}
ul{margin:.6mm 0 0;padding:0;list-style:none}li{position:relative;padding-left:3.4mm;margin-bottom:.75mm}
li::before{content:"";position:absolute;left:0;top:1.75mm;width:1.5mm;height:.45mm;background:#c8281f}
b{font-weight:600}.blk{margin-bottom:1.4mm}
.kv{display:grid;grid-template-columns:23mm 1fr;gap:.5mm 3mm}.kv b{color:#1b1f27}
"""


def cv(L):
    t = lambda k: e(L[k])
    key = "".join("<li><b>%s:</b> %s</li>" % (e(a), e(b)) for a, b in L["cv_key"])
    other = "".join("<li><b>%s:</b> %s</li>" % (e(a), e(b)) for a, b in L["cv_other"])
    edu = "".join('<div class="blk"><div class="row"><span>%s</span><span>%s</span></div>%s</div>' % (
        e(a), e(d), '<p class="subl">%s</p>' % e(s) if s else "") for a, d, s in L["cv_edu"])
    exp = "".join('<div class="blk"><div class="row"><span>%s</span><span>%s</span></div><p class="subl">%s</p><p>%s</p></div>' % (
        e(a), e(d), e(s), e(p)) for a, d, s, p in L["cv_exp"])
    sk = "".join("<b>%s</b><span>%s</span>" % (e(a), e(b)) for a, b in L["cv_skills"])
    return f"""<!doctype html>
<html lang="{L['code']}"><head><meta charset="utf-8"><title>Sanath Kumar Ravikumar - CV ({L['code'].upper()})</title>
<style>{CV_CSS}</style></head><body><div class="page">
<header><div><h1>Sanath Kumar Ravikumar</h1><div class="role">{t('cv_role')}</div></div>
<div class="meta">{t('cv_loc')}<br><a href="{LINKEDIN}">linkedin.com/in/sanath-kumar-691747225</a></div></header>
<h2>{t('cv_sec_profile')}</h2><p>{t('cv_profile')}</p>
<h2>{t('cv_sec_key')}</h2><ul>{key}</ul>
<h2>{t('cv_sec_other')}</h2><ul>{other}</ul>
<h2>{t('cv_sec_edu')}</h2>{edu}
<h2>{t('cv_sec_exp')}</h2>{exp}
<h2>{t('cv_sec_skills')}</h2><div class="kv">{sk}</div>
</div></body></html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", os.path.relpath(path, ROOT))


for L in LANGS:
    c = L["code"]
    write(os.path.join(ROOT, "index.html") if c == "en" else os.path.join(ROOT, c, "index.html"), site(L))
    write(os.path.join(ROOT, "cv", "cv_%s.html" % c), cv(L))
