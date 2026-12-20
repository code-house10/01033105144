# -*- coding: utf-8 -*-
# يولّد كل صفحات الهبوط: python3 _tools/build_pages.py
import json, os, html
from content import PAGES, P1, P2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = "https://dream-transporteg.com/wp-content/uploads/"
LOGO = U + "elementor/thumbs/dream-qmyftelfmo228jgt74eg2oqhsm6e6z7jceck385fis.png"
ICON = U + "2024/04/cropped-cropped-dream-270x270.png"
FLOGO = U + "2024/04/cropped-dream-400x361.png"
HERO = U + "2024/04/banner-1-dream.png"
BANNERS = [U+"2024/04/banner-1-dream.png", U+"2024/04/banner-dream-2.png", U+"2024/04/banner-dream-3.png"]
TESTI = [("بشمهندس / محمود عبده","فعلا تجربة محترمة مع اشخاص وشركة محترمة شكرآ جميع",U+"2024/04/428518242_2430442293814770_7524083918273982917_n-400x398.jpg"),("سارة احمد","شركة متعاونه وعملية النقل بصراحه كانت ممتازة كنت بخاف من فكرة النقل والله بس مع شركة دريم كانت تجربة حلوه جدآ",U+"2024/04/WhatsApp-Image-2024-04-23-at-5.37.58-PM-395x400.jpeg"),("ا/عبد الرحمن الخضراوي","بصراحة شركة في منتهي الاحترافيه والتعاون وفعلا فيه امانه لكل الفريق",U+"2024/04/324416642_3321444348173158_5219612485031173877_n-400x395.jpg"),("د/ مي السعيد","بصراحة عندي خوف هستيري ان حاجه تتخدش او تتكسر ونبهت علي جميع العمال بصراحه كانو في غاية التفاهم كان عندهم حرص جدآ علي كل محتويات النقل",U+"2023/08/Doctor-400x400.webp")]
SERV = [
 ("تغليف الاثاث", "نحرص على حماية أثاثك بأقصى درجات العناية. باستخدام مواد التغليف عالية الجودة، نقوم بتغليف كل قطعة بعناية لضمان وصولها بحالة ممتازة إلى وجهتها الجديدة.", U+"elementor/thumbs/WhatsApp-Image-2024-04-17-at-9.43.01-PM-qmylu65la9818p0wj5613upqioi37xrmascnxhep8k.jpeg"),
 ("فك وتركيب الاثاث", "يعتبر فك وتركيب الأثاث مهمة معقدة تتطلب خبرة ودقة. فريقنا المتخصص يضمن فك وتركيب أثاثك بكفاءة وسرعة، دون التسبب في أي ضرر.", U+"elementor/thumbs/WhatsApp-Image-2024-04-17-at-9.43.02-PM-qmylu3c2pr469v4zzly5edfcqivzkugfaee7hnivr8.jpeg"),
 ("ونش رفع الاثاث", "بفضل قدرة ونش دريم لرفع الاثاث على الوصول إلى الأماكن الضيقة والمرتفعة، يمكنه نقل الأثاث بكفاءة إلى الأدوار العليا حتى في المباني ذات الهياكل القديمة والمحدودة.", U+"elementor/thumbs/WhatsApp-Image-2024-04-17-at-9.43.03-PM-qmyltxp1kqwgc7d6wjidzeul67nsanu19mhalzr8sk.jpeg"),
 ("نقل الاثاث", "سيارات مجهزة لدينا مجموعة متنوعة من عربيات النقل المجهزة خصيصًا لنقل الأثاث بأمان وسهولة. بغض النظر عن حجم الحمولة، فإننا نضمن وصول أثاثك بأمان إلى وجهته الجديدة.", U+"elementor/thumbs/WhatsApp-Image-2024-04-17-at-9.43.02-PM-2-qmylu0ik590bb193g2q9ow4yyd9vxr58a0fr1tn29w.jpeg"),
]
GAL = [U+p for p in ["2023/08/WhatsApp-Image-2024-04-17-at-9.43.01-PM.jpeg","2024/04/WhatsApp-Image-2024-04-17-at-9.43.02-PM-2.jpeg","2024/04/WhatsApp-Image-2024-04-17-at-9.43.03-PM.jpeg","2024/04/WhatsApp-Image-2024-04-17-at-9.43.02-PM.jpeg","2024/04/416836193_781905913979461_5371053177916834673_n.jpg","2024/04/416843097_781905943979458_7460198382839631892_n.jpg","2024/04/WhatsApp-Image-2024-04-17-at-9.43.01-PM.jpeg","2024/04/416843131_781905873979465_8967887826440529548_n.jpg","2024/04/416995908_781905830646136_3222376770505019170_n.jpg","2024/04/416574870_781905793979473_2860939041748282461_n.jpg","2024/04/416855799_781905717312814_1059979732726189334_n.jpg"]]
MAP = "https://maps.google.com/maps?q=15%20%D8%B9%D8%A8%D8%AF%D9%87%20%D8%A8%D8%A7%D8%B4%D8%A7%20%D8%A7%D9%84%D8%B9%D8%A8%D8%A7%D8%B3%D9%8A%D8%A9&t=m&z=17&output=embed&iwloc=near"
PH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
e = html.escape
def tel(n, loc="inline", cls=""):
    return f'<a href="tel:+2{n}" class="num {cls}" data-loc="{loc}">{n}</a>'


TRUCK='<svg viewBox="0 0 640 512" aria-hidden="true"><path d="M48 0C21.5 0 0 21.5 0 48v320c0 26.5 21.5 48 48 48h16c0 53 43 96 96 96s96-43 96-96h128c0 53 43 96 96 96s96-43 96-96h32c17.7 0 32-14.3 32-32s-14.3-32-32-32V237.3c0-17-6.7-33.3-18.7-45.3L512 114.7c-12-12-28.3-18.7-45.3-18.7H416V48c0-26.5-21.5-48-48-48H48zm368 160h50.7l77.3 77.3V256H416v-96zM160 464a48 48 0 1 1 0-96 48 48 0 1 1 0 96zm368-48a48 48 0 1 1-96 0 48 48 0 1 1 96 0z"/></svg>'
PIN='<svg viewBox="0 0 384 512"><path d="M172 501C27 291 0 269 0 192 0 86 86 0 192 0s192 86 192 192c0 77-27 99-172 309a24 24 0 0 1-40 0zm20-229a80 80 0 1 0 0-160 80 80 0 0 0 0 160z"/></svg>'
PHS='<svg viewBox="0 0 24 24"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
FB='<svg viewBox="0 0 320 512"><path d="M279 288l14-93h-89v-60c0-25 12-50 52-50h41V6S260 0 225 0c-73 0-121 44-121 125v70H23v93h81v224h100V288z"/></svg>'

def page(p):
    kw = p["kw"]
    secs = ""
    for i,(h2, paras, lst) in enumerate(p["sections"]):
        secs += f"<h2>{e(h2)}</h2>" + "".join(f"<p>{e(x)}</p>" for x in paras)
        if lst: secs += "<ul>" + "".join(f"<li>{e(x)}</li>" for x in lst) + "</ul>"
        if i == 0:
            secs += f'<div class="inl"><strong>احجز {e(kw)} الآن واعرف السعر في مكالمة</strong><a class="b-white" href="tel:+2{P1}" data-loc="article"><span class="num">{P1}</span></a></div>'
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q,a in p["faq"])
    areas = "".join(f'<a href="{x["slug"] if x["slug"]!="index.html" else "./"}"{" class=on" if x is p else ""}>{e(x["kw"])}</a>' for x in PAGES)
    serv = "".join(f'<div><img class="ci" src="{img}" alt="{e(t)} - {e(kw)}" width="227" height="227" loading="lazy"><p>{e(d)}</p><a class="b-navy" href="tel:+2{P1}" data-loc="service">{e(t)}</a></div>' for t,d,img in SERV)
    testi = "".join(f'<div><img src="{img}" alt="{e(n)}" width="200" height="200" loading="lazy"><h3>{e(n)}</h3><p>{e(t)}</p></div>' for n,t,img in TESTI)
    gal = "".join(f'<img src="{g}" alt="{e(kw)} - دريم صورة {i+1}" width="300" height="190" loading="lazy">' for i,g in enumerate(GAL))
    slides = "".join(f'<div class="sl" style="background-image:url(\'{b}\')"></div>' for b in BANNERS)
    schema = [{
      "@context":"https://schema.org","@type":"MovingCompany","name":"دريم لنقل وتغليف الاثاث","image":LOGO,
      "telephone":["+2"+P1,"+2"+P2],"address":{"@type":"PostalAddress","streetAddress":"15 عبده باشا، العباسية","addressLocality":"القاهرة","addressCountry":"EG"},
      "areaServed":p.get("area","القاهرة والجيزة"),"sameAs":["https://www.facebook.com/dreamtransporteg"],
      "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":kw}}]},
     {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]}]
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-MFK7NZD5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:locale" content="ar_EG">
<meta property="og:title" content="{e(p["title"])}"><meta property="og:description" content="{e(p["desc"])}"><meta property="og:image" content="{HERO}">
<link rel="icon" href="{ICON}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://dream-transporteg.com">
<link rel="preload" as="image" href="{HERO}" fetchpriority="high">
<link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<header class="site"><div class="wrap">
 <a class="logo" href="./"><img src="{LOGO}" alt="دريم لنقل وتغليف الاثاث" width="120" height="98"></a>
 <nav class="menu"><a class="on" href="./">الرئيسية</a><a href="#about">من نحن</a><a href="#services">خدماتنا</a><a href="tel:+2{P2}" data-loc="menu">اتصل بنا</a></nav>
 <a class="hdr-call" href="tel:+2{P1}" data-loc="header">احجز نقلتك الان {TRUCK}</a>
</div></header>

<section class="hero" aria-label="{e(kw)}">{slides}
 <div class="btns"><a class="b-red" href="tel:+2{P1}" data-loc="hero">احجز نقلك اونلاين</a><a class="b-red" href="tel:+2{P2}" data-loc="hero2">اتصل بنا</a></div>
</section>

<section class="intro" id="about"><div class="wrap">
 <h1>{e(p["h1"])}</h1>
 <span class="ph">اتصل الان <a href="tel:+2{P1}" data-loc="intro">+2{P1}</a></span>
 <p>{e(p["lead"])} بنقدم افضل خدمة نقل وتغليف الاثاث بالقاهرة والجيزة من خلال متخصصين وعمالة فنية مدربة لفك وتركيب الاثاث - عربيات مجهزة ومخصصة للنقل - أوناش هيدروليك لرفع الأثاث للأدوار العالية - متخصصين في التغليف الشامل لجميع اغراض ومحتويات المنزل او الشركات</p>
 <a class="b-white" href="tel:+2{P1}" data-loc="intro-btn">احجز نقلتك اونلاين</a>
</div></section>

<section class="sec" id="services"><div class="wrap">
 <h2 class="ttl">خدماتنا</h2>
 <div class="serv">{serv}</div>
</div></section>

<section class="pinkcta"><div class="wrap">
 <h2>عاوز {e(kw)} بأمان وسعر معقول؟</h2>
 <a class="b-or" href="tel:+2{P1}" data-loc="pink">اتصل بنا</a>
 <a class="big" href="tel:+2{P1}" data-loc="pink-num">+2{P1}</a>
</div></section>

<section class="sec"><div class="wrap"><article class="article">{secs}</article></div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
 <h2 class="ttl">آراء العملاء</h2>
 <div class="testi">{testi}</div>
</div></section>

<section style="padding-bottom:50px"><div class="wrap"><div class="gal">{gal}</div></div></section>

<section class="sec" style="background:var(--pink)"><div class="wrap faq">
 <h2 class="ttl">أسئلة شائعة عن {e(kw)}</h2>
 {faq}
</div></section>

<section class="sec"><div class="wrap">
 <h2 class="ttl">مناطق وخدمات نقل العفش</h2>
 <nav class="areas">{areas}</nav>
</div></section>

<footer><div class="wrap g">
 <div class="fl"><img src="{FLOGO}" alt="دريم" width="150" height="135" loading="lazy">
  <h4>بتدور علي سعر معقول<br>انقل اثاث بيتك مع دريم علي طول</h4>
  <p>متخصصين في نقل الأثاث - عمالة مدربة - عربيات مجهزة ومخصصة للنقل وفك والتركيب - أوناش هيدروليك لرفع الأثاث - متخصصين في التغليف الشامل</p></div>
 <div><iframe src="{MAP}" title="موقع دريم على الخريطة" loading="lazy"></iframe></div>
 <div class="ct"><h3>اتصل بنا</h3><ul>
  <li>{PIN} 15 عبده باشا , العباسية</li>
  <li>{PHS} <a href="tel:+2{P1}" data-loc="footer" class="num">{P1}</a></li>
  <li>{PHS} <a href="tel:+2{P2}" data-loc="footer" class="num">{P2}</a></li></ul></div>
</div>
<div class="copy"><div class="wrap"><span>© 2023. جميع الحقوق محفوظة.</span><a class="fb" href="https://www.facebook.com/dreamtransporteg" target="_blank" rel="noopener" aria-label="Facebook">{FB}</a></div></div>
</footer>

<a class="float-call" href="tel:+2{P1}" data-loc="floating" aria-label="اتصل بدريم {P1}">
 <span class="ic">{PH}</span><span><small>اتصل الآن</small><b>{P1}</b></span>
</a>
<script src="assets/reviews.js" defer></script>
<script src="assets/main.js" defer></script>
</body>
</html>"""

for p in PAGES:
    with open(os.path.join(ROOT, p["slug"]), "w", encoding="utf-8") as f: f.write(page(p))
    print("✔", p["slug"], "←", p["kw"])
