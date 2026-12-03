"""Render the five static pages from one portfolio and shared page components."""
from html import escape
from pathlib import Path
from urllib.parse import quote

DIST = Path(__file__).resolve().parent / 'dist'
FACEBOOK = 'https://www.facebook.com/lucyprohair/'
LOOKS = [
    ('autumn-colour', 'Warm chestnut', 'Colour', 'Warm chestnut through the lengths with a soft bend at the ends.', 'Chestnut hair with softly curled ends'),
    ('blended-blonde', 'Blended blonde', 'Colour', 'A brighter blonde through the lengths, with a softer root for the grow-out.', 'Blended blonde waves with a soft root'),
    ('layered-extensions', 'Seamless length', 'Extensions', 'Remi Cachet Ultratips add length and volume. The layers are shaped to sit with the natural hair.', 'Long, softly layered blonde extensions'),
    ('brunette-ribbons', 'Brunette ribbons', 'Colour', 'Lighter ribbons through a deeper brunette, with movement around the face.', 'Dimensional brunette with light ribbons and loose waves'),
    ('brunette-blowout', 'Brunette blowout', 'Styling', 'Rich brunette colour with a round, bouncy finish through the ends.', 'Brunette hair styled into a bouncy blowout'),
    ('face-frame', 'Face-framing blonde', 'Extensions', 'A brighter face frame and 20-inch Ultratips for length and fullness.', 'Long blonde extensions with brighter face-framing pieces'),
    ('glossy-blonde', 'Glossy blonde', 'Styling', 'A smooth finish that lets the blonde tones catch the light from root to tip.', 'Long blonde hair with a glossy finish, seen from behind'),
    ('tone-and-texture', 'Dimensional bronde', 'Colour', 'Fine strands of light break up a cool brunette base.', 'Cool bronde hair with lighter pieces around the face'),
    ('bridal-waves', 'Bridal waves', 'Styling', 'Dark, polished waves with a gentle sweep through the lengths.', 'Long dark bridal hair styled in glossy waves'),
]
SERVICES = [
    ('colour', 'Balayage & colour', 'blended-blonde', 'Soft roots, brighter lengths and colour placed around the face.', 'Tell Lucy how light you’d like to go, what colour you have now and how often you like to visit the salon. Together you can choose where to place the light and how softly you want it to grow out.', 'Blended blonde'),
    ('extensions', 'Hair extensions', 'layered-extensions', 'A little more fullness, extra length or a blend of both.', 'Bring a photo of the length or volume you have in mind. A consultation gives Lucy a chance to see your own hair and discuss the shade, placement, maintenance and cut that suit it.', 'Seamless length'),
    ('styling', 'Cut & finish', 'brunette-blowout', 'Face-framing shapes, rounded layers and a bouncy finish.', 'How you wear your hair between visits matters. Talk through your everyday routine, where you like your layers to fall and whether you prefer a polished or more relaxed finish.', 'Brunette blowout'),
]
NAV = [('lookbook','Lookbook'),('services','Services'),('studio','Meet Lucy'),('consultation','Consultation')]
FILENAMES = {'home':'index.html', **{slug:slug+'.html' for slug,_ in NAV}}

def wa(message):
    return 'https://wa.me/447739998653?text=' + quote(message, safe='')

def button(text, href, kind='ink', external=False):
    attrs = ' target="_blank" rel="noopener"' if external else ''
    return f'<a class="btn {kind}" href="{escape(href, quote=True)}"{attrs}>{text}</a>'

def photo(slug, alt, css='', eager=False):
    return f'<img class="{css}" src="assets/{slug}.webp" alt="{escape(alt,quote=True)}" decoding="async" loading="{"eager" if eager else "lazy"}">'

def brand():
    return '<span class="brand-mark" aria-hidden="true"><span class="letters">LW</span><span class="signature">Hair Artist</span></span>'

def navlinks(active, include_contact=True):
    choices = [('home', 'Home')] + NAV if include_contact else NAV[:-1]
    return ''.join(f'<a href="{FILENAMES[slug]}"'+(' aria-current="page"' if active==slug else '')+f'>{name}</a>' for slug,name in choices)

def header(active):
    return f'''<header class="header {'interior-header' if active!='home' else ''}"><div class="bar wrap">
    <a class="brand" href="index.html" aria-label="LW Hair Artist home">{brand()}</a>
    <nav class="main-nav" aria-label="Main navigation">{navlinks(active,False)}</nav>
    <div class="header-actions"><a class="header-book" href="consultation.html" aria-label="Book a consultation"><span class="book-wide">Book a consultation</span><span class="book-compact">Consultation</span></a><button class="menu-button" aria-haspopup="dialog" aria-expanded="false" aria-controls="site-menu">Menu</button></div></div></header>
    <dialog id="site-menu" aria-label="Site menu"><div class="drawer-head"><a class="brand" href="index.html" aria-label="LW Hair Artist home">{brand()}</a><button data-close aria-label="Close menu">Close</button></div><nav aria-label="All pages">{navlinks(active)}</nav><a class="small-link" target="_blank" rel="noopener" href="{FACEBOOK}">Facebook</a></dialog>'''

def footer(active):
    return f'''<footer id="visit"><div class="wrap"><div class="footer-main"><div><p class="kicker">East Kilbride, Scotland</p><h2>Let’s talk hair.</h2><p>Bring a favourite look or tell Lucy what you’d like to change.</p>{button('Start a consultation','consultation.html','cream')}</div><div class="footer-lists"><nav aria-label="Footer navigation">{navlinks(active)}</nav><div><a href="tel:+447739998653">07739 998653</a><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a></div></div></div><div class="footer-base"><a href="index.html" class="brand" aria-label="LW Hair Artist home">{brand()}</a><a href="#top">Back to top</a></div></div></footer>'''

def look_card(look):
    slug,title,category,desc,alt=look
    href=wa(f'Hi Lucy, I love the {title.lower()} look from your website. Could we chat about whether it would work for my hair?')
    safe_title=escape(title,quote=True)
    return f'''<article class="look-card" data-slug="{slug}" data-category="{category}" data-description="{escape(desc,quote=True)}">
    <a class="card-link" href="{href}" target="_blank" rel="noopener" aria-label="View {safe_title}"><div class="card-image">{photo(slug,alt)}<span class="card-hint" aria-hidden="true">View look</span></div><div class="card-copy"><span class="card-category">{category}</span><h3>{safe_title}</h3></div></a></article>'''

def look_dialog():
    return '''<dialog id="look-detail" aria-labelledby="detail-title"><button class="close-detail" data-close aria-label="Close look">Close</button><div class="dialog-layout"><div class="detail-image"><img id="detail-photo" alt=""><div class="photo-switch" id="compare-switch" role="group" aria-label="Compare blonde transformation" hidden><button data-stage="before" aria-pressed="false">Before</button><button data-stage="after" aria-pressed="true">After</button></div></div><div class="detail-text"><p id="detail-category" class="kicker"></p><h2 id="detail-title"></h2><p id="detail-description"></p><a class="btn ink" id="detail-enquiry" target="_blank" rel="noopener">Ask about this look</a></div></div></dialog>'''

def marquee():
    items=['Balayage','Hair extensions','Lived-in colour','Blowouts','Face framing','Bridal waves']
    group='<div class="marquee-group">'+''.join('<span>'+a+'</span>' for a in items)+'</div>'
    return f'<div class="marquee"><span class="sr">{", ".join(items)}</span><div class="marquee-track" aria-hidden="true">{group*4}</div></div>'

def transformation():
    return f'''<section class="transformation space"><div class="wrap split"><div class="feature-copy"><p class="kicker">Colour transformation</p><h2>A brighter<br>blonde.</h2><p>Lucy kept the root soft and brought the light through the lengths. See where the colour started and how it looked after the finish.</p>{button('Ask about this blonde',wa('Hi Lucy, I love the blended blonde transformation. Could we discuss a similar look for my hair?'),'ink',True)}</div>
    <div class="transformation-images"><figure class="before">{photo('blended-blonde-before','The darker blonde starting colour before the appointment')}<figcaption>Before</figcaption></figure><figure class="after">{photo('blended-blonde','The brighter, softly blended blonde after the colour and finish')}<figcaption>After</figcaption></figure></div></div></section>'''

def home():
    slides=[LOOKS[0],LOOKS[1],LOOKS[2]]
    frames=''.join(f'<div class="hero-frame {"active" if i==0 else ""}" data-title="{item[1]}" data-type="{item[2]}">{photo(item[0],item[4],eager=i==0)}</div>' for i,item in enumerate(slides))
    carousel=''.join(look_card(look) for look in LOOKS)
    service_cards=''.join(f'''<a class="service-teaser" href="services.html#{slug}">{photo(pic,name)}<div><h3>{escape(name)}</h3><p>{escape(short)}</p></div></a>''' for slug,name,pic,short,_,__ in SERVICES)
    return f'''<section class="hero" id="home"><div class="hero-scene" aria-hidden="true"><div class="studio-back"></div>{frames}<div class="hero-shade"></div></div>
    <div class="wrap hero-body"><div class="hero-copy"><p class="kicker">Hair studio in East Kilbride</p><h1><span class="hero-lw">LW</span> <span class="hero-name">Hair Artist</span></h1><p class="hero-text">Lived-in colour, seamless extensions and a cut that feels like you. Hair by Lucy.</p><div class="actions">{button('Explore the looks','#lookbook','cream')}{button('Ask Lucy','consultation.html','smoke')}</div></div></div>
    <div class="hero-caption wrap" aria-hidden="true"><span id="slide-name">{slides[0][1]}</span><span id="slide-category">{slides[0][2]}</span></div></section>
    {marquee()}
    <section class="lookbook-feature space" id="lookbook"><div class="wrap section-head"><div><p class="kicker">Lucy’s portfolio</p><h2>The lookbook</h2></div><a class="btn tint" href="lookbook.html">Full lookbook</a></div>
    <div class="rail" tabindex="0" role="region" aria-label="Scrolling hair portfolio"><div class="rail-track"><div class="rail-set">{carousel}</div></div></div></section>
    {transformation()}
    <section id="services" class="space services-home"><div class="wrap"><div class="section-head"><div><p class="kicker">At the studio</p><h2>Services</h2></div>{button('Explore services','services.html','tint')}</div><div class="service-cards">{service_cards}</div></div></section>
    <section class="studio-home space" id="lucy"><div class="wrap split studio-home-inner"><div class="studio-photo">{photo('studio-session','Lucy at work during a shoot in the studio')}</div><div class="feature-copy"><p class="kicker">Behind the chair</p><h2>Meet Lucy</h2><p>Soft blends, a bright face frame, extensions that sit naturally. Those are the details you’ll spot in Lucy’s work.</p>{button('Inside the studio','studio.html','ink')}</div></div></section>{look_dialog()}'''

def intro(kicker,heading,desc):
    return f'<div class="page-intro wrap"><div><p class="kicker">{kicker}</p><h1>{heading}</h1></div><p class="intro-copy">{desc}</p></div>'

def lookbook():
    filters=''.join(f'<button data-filter="{n}" aria-pressed="{str(i==0).lower()}">{n}</button>' for i,n in enumerate(['All looks','Colour','Extensions','Styling']))
    cards=''.join(look_card(look) for look in LOOKS)
    return f'''{intro('The portfolio','The lookbook','Real hair from Lucy’s chair. Choose a photo to see the finish up close and ask about the look.')}
    <section class="gallery-page wrap" aria-label="Portfolio"><div class="filters" role="group" aria-label="Filter looks">{filters}</div><span class="sr" id="gallery-count" role="status"></span><div class="portfolio-grid">{cards}</div></section>{transformation()}{look_dialog()}'''

def services():
    rows=''
    for slug,title,image,short,desc,look in SERVICES:
        rows+=f'''<section class="service-row" id="{slug}"><figure>{photo(image,look+' from Lucy’s portfolio')}</figure><div class="feature-copy"><h2>{escape(title)}</h2><p class="service-lede">{escape(short)}</p><p>{desc}</p>{button('Ask about '+escape(title.lower()),'consultation.html?service='+slug)}</div></section>'''
    return f'''{intro('The service menu','Services','Choose the kind of appointment you have in mind. Lucy can help narrow down the details at your consultation.')}<div class="wrap service-editorial">{rows}</div>'''

def studio():
    return f'''{intro('Behind the chair','Meet Lucy','A look inside LW Hair Artist, the East Kilbride studio behind the colour, extensions and styling in this portfolio.')}
    <section class="studio-story wrap"><figure class="studio-main-photo">{photo('studio-session','Lucy styling a client’s hair in front of the studio mirror',eager=True)}</figure><div class="feature-copy"><p class="kicker">In the chair</p><h2>It starts with<br>a conversation.</h2><p>A favourite photo gives Lucy a starting point. The next questions are about your own hair, how you like to wear it and how much upkeep fits into your week.</p><p>If there’s a look in the portfolio you keep coming back to, you can send it straight to Lucy.</p>{button('Explore Lucy’s work','lookbook.html')}</div></section>
    <section class="studio-notes space"><div class="wrap"><div class="section-head"><div><p class="kicker">The studio</p><h2>Inside LW</h2></div></div><div class="studio-gallery"><figure>{photo('studio-sign','LW Hair Artist lettering inside the salon')}<figcaption>LW Hair Artist, East Kilbride</figcaption></figure><figure>{photo('interior-styling','The styling chair, mirror and tools at the salon')}<figcaption>At the styling station</figcaption></figure></div></div></section>'''

def consultation():
    services_opts=''.join(f'<option value="{slug}">{escape(name)}</option>' for slug,name,*_ in SERVICES)
    looks_opts=''.join(f'<option value="{slug}">{title}</option>' for slug,title,*_ in LOOKS)
    fallback=wa('Hi Lucy, I’d love to arrange a hair consultation. Could we chat?')
    questions=[('What should I send?', 'A photo of your current hair and one inspiration photo give Lucy a good starting point. You can attach them in WhatsApp.'),
        ('Can I ask about the price?', 'Yes. Tell Lucy which service or look you have in mind so she can discuss the options and quote for your hair.'),
        ('How do I choose a date?', 'Send your preferred days when you message. Lucy can check availability and confirm the appointment directly with you.')]
    faqs=''.join(f'<details><summary>{q}<span aria-hidden="true">+</span></summary><p>{a}</p></details>' for q,a in questions)
    return f'''{intro('Appointments','Consultation','Start a conversation with Lucy about your hair. Choose a service or a favourite look to include in your WhatsApp message.')}
    <section class="wrap enquiry-layout" aria-label="Prepare a consultation"><form id="enquiry" action="https://wa.me/447739998653" method="get" target="_blank" rel="noopener"><input type="hidden" name="text" value="Hi Lucy, I’d love to arrange a hair consultation. Could we chat?"><h2>Your hair enquiry</h2><label for="topic">What are you interested in?</label><select id="topic"><option value="">Help me choose</option>{services_opts}</select><label for="favourite">Favourite look <span>(optional)</span></label><select id="favourite"><option value="">Choose a look</option>{looks_opts}</select><label for="note">Anything you’d like Lucy to know? <span>(optional)</span></label><textarea id="note" maxlength="650" rows="3" placeholder="Your current colour, ideal length or a day that suits you"></textarea><button class="btn ink" type="submit">Continue to WhatsApp</button><noscript><p><a href="{fallback}">Message Lucy directly on WhatsApp</a></p></noscript></form><aside class="enquiry-aside">{photo('interior-styling','The styling station at LW Hair Artist')}<div><p class="kicker">Contact Lucy</p><h3>LW Hair Artist</h3><p>East Kilbride, Scotland</p><a href="tel:+447739998653">07739 998653</a></div></aside></section>
    <section class="faq space"><div class="wrap split"><div><p class="kicker">Before your visit</p><h2>Questions</h2></div><div class="questions">{faqs}</div></div></section>'''

PAGES = [
    ('home', 'LW Hair Artist | Colour & Extensions by Lucy', 'Explore Lucy’s balayage, colour and extensions in East Kilbride.', home),
    ('lookbook','The Lookbook | LW Hair Artist','Browse hair looks by colour, extensions and styling.',lookbook),
    ('services','Services | LW Hair Artist','Explore balayage, colour, extensions, cuts and finishes from Lucy.',services),
    ('studio','Meet Lucy | LW Hair Artist','Meet Lucy and look inside the East Kilbride studio.',studio),
    ('consultation','Consultation | LW Hair Artist','Choose a service or a favourite look and ask Lucy on WhatsApp.',consultation),
]
for slug,title,description,render in PAGES:
    preload='<link rel="preload" as="image" href="assets/autumn-colour.webp">' if slug=='home' else ''
    document=f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#241c16"><title>{escape(title)}</title><meta name="description" content="{escape(description,quote=True)}"><link rel="icon" href="assets/icon.svg"><link rel="preload" as="font" type="font/woff2" href="assets/poppins.woff2" crossorigin>{preload}<link rel="stylesheet" href="style.css?v=3"><script defer src="site.js?v=2"></script></head><body id="top" class="page-{slug}"><a class="skip" href="#main">Skip to content</a>{header(slug)}<main id="main">{render()}</main>{footer(slug)}</body></html>'''
    (DIST/FILENAMES[slug]).write_text(document,encoding='utf-8')
