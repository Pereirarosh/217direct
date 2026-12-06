"""Shared HTML components used by the static renderer."""

from html import escape
import json
import re
from pathlib import Path
from urllib.parse import urlencode
from structure import *

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://217direct.co.uk'
ADDRESS = '350 Staines Road, Feltham, United Kingdom, TW14 8DA'
COMPANY_NUMBER = '17420745'
COMPANY_REGISTER = 'https://find-and-update.company-information.service.gov.uk/company/' + COMPANY_NUMBER
PHONE = '07346 814352'
TEL = 'tel:+447346814352'
SCHEMA_TEL = '+44 7346 814352'
WHATSAPP = 'https://wa.me/447346814352'
EMAIL = 'info@217direct.co.uk'
MAILTO = 'mailto:' + EMAIL
DIRECTIONS = 'https://www.google.com/maps/dir/?' + urlencode({'api': '1', 'destination': ADDRESS})
MAP_EMBED = 'https://www.google.com/maps?' + urlencode({'q': ADDRESS, 'output': 'embed'})
IMAGE_ROOT = '/assets/images/'
IMAGES = json.loads((ROOT / 'src/image-manifest.json').read_text())
ICONS = {
    'arrow': 'M4 12h15m-6-6 6 6-6 6',
    'down': 'm6 9 6 6 6-6',
    'phone': 'M6.6 3H4.3A1.3 1.3 0 0 0 3 4.5 19 19 0 0 0 19.5 21a1.3 1.3 0 0 0 1.5-1.3v-2.3l-5-1.9-2 2a13 13 0 0 1-7.5-7.5l2-2L6.6 3Z',
    'chat': 'M20 11.5a8 8 0 0 1-11.7 7.1L4 20l1.4-4.3A8 8 0 1 1 20 11.5Z M9 10h6m-6 3h4',
    'menu': 'M4 7h16M4 12h16M4 17h16',
    'box': 'm3 7 9-4 9 4v10l-9 4-9-4Zm0 0 9 4 9-4m-9 4v10M7 5l9 4',
    'plus': 'M12 5v14M5 12h14',
    'check': 'm5 12 4 4L19 6',
    'pin': 'M19 10c0 5-7 10-7 10S5 15 5 10a7 7 0 1 1 14 0Zm-7 2a2 2 0 1 0 0-4 2 2 0 0 0 0 4Z',
    'mail': 'M3 5h18v14H3z M3 6l9 7 9-7',
    'x': 'm6 6 12 12M18 6 6 18',
}
BARS = '<span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>'


def e(value):
    return escape(str(value), quote=True)


def icon(name, size=20, css=''):
    return f'<svg class="{css}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICONS[name]}"/></svg>'


def title(text):
    """The editorial asterisks delimit the single serif accent."""
    parts = text.split('*')
    return e(parts[0]) if len(parts) == 1 else e(parts[0]) + f'<em class="accent">{e(parts[1])}</em>' + e(parts[2])


def eyebrow(text):
    return f'<p class="eyebrow">{e(text)}</p>'


def button(text, href, style='primary', css='', labelled=''):
    label = f' aria-label="{e(labelled)}"' if labelled else ''
    return f'<a class="button button--{style} {css}" href="{e(href)}"{label}>{e(text)}{BARS}</a>'


def textlink(label, url):
    return f'<a class="text-link" href="{e(url)}">{e(label)}</a>'


def actions(*items):
    return '<div class="actions">' + ''.join(button(*item) for item in items) + '</div>'


def paragraph(text, motion=True):
    return f'<p{" class=appear data-motion" if motion else ""}>{e(text)}</p>'


def heading(tag, text, motion=True):
    parts = text.split('*')
    formatted = []
    for index,part in enumerate(parts):
        words = ''.join(f'<span class="word">{e(token)}</span>' if token.strip() else token
                        for token in re.split(r'(\s+)',part))
        formatted.append(f'<em class="accent">{words}</em>' if index==1 else words)
    return f'<{tag}{" data-motion" if motion else ""}>{"".join(formatted)}</{tag}>'


def heading_row(label, name, intro):
    return f'<div class="heading-row"><div>{eyebrow(label)}{heading("h2", name)}</div>{paragraph(intro)}</div>'


def picture(key, kind='media', *, caption=None, hero=False, frame=False, first=False):
    record = IMAGES[key]
    variant = 'interior_' if kind == 'interior' and 'interior_desktop' in record else ''
    desktop = record[variant + 'desktop']
    mobile = record[variant + 'mobile']
    sizes = {
        'hero': '(min-width: 810px) 390px, min(360px, 100vw - 58px)',
        'card': '(min-width: 1024px) 32vw, (min-width: 810px) 50vw, calc(100vw - 80px)',
        'category': '(min-width: 1024px) 24vw, (min-width: 810px) 50vw, calc(100vw - 80px)',
        'square': '(min-width: 810px) 33vw, calc(100vw - 84px)',
        'interior': '(min-width: 810px) 355px, calc(100vw - 40px)',
        'media': '(min-width: 810px) 46vw, calc(100vw - 40px)',
    }[kind]
    main_src = IMAGE_ROOT + desktop['file']
    responsive = f'{main_src} {desktop["width"]}w'
    if 'desktop_small' in record:
        small = record['desktop_small']
        responsive = f'{IMAGE_ROOT + small["file"]} {small["width"]}w, ' + responsive
    caption = record['caption'] if caption is None else caption
    note = '<figcaption>Illustrative photograph</figcaption>' if caption else ''
    image_flags = 'fetchpriority="high"' if hero else 'loading="lazy"'
    attributes = f' data-preview-frame="{e(key)}" aria-hidden="{str(not first).lower()}"' if frame else ''
    return (f'<figure class="photo photo--{kind}"{attributes}><picture>'
            f'<source media="(max-width: 809px)" type="image/webp" width="{mobile["width"]}" height="{mobile["height"]}" srcset="{IMAGE_ROOT + mobile["file"]} {mobile["width"]}w" sizes="{sizes}">'
            f'<img src="{main_src}" srcset="{responsive}" sizes="{sizes}" width="{desktop["width"]}" height="{desktop["height"]}" '
            f'alt="{e(record["alt"])}" {image_flags} decoding="async"></picture>{note}</figure>')


def logo():
    return '<a class="brand" href="/" aria-label="217 Direct homepage"><img src="/assets/brand/logo-reversed.svg" width="193" height="48" alt=""></a>'


def navlink(url, label, current):
    selection = ' aria-current="page"' if current == url else ''
    return f'<a href="{e(url)}"{selection}>{e(label)}</a>'


def navigation(current):
    category_links = [(WHOLESALE, 'Browse all wholesale ranges')]
    category_links += [(category_url(slug), name) for slug, name, *_ in CATEGORIES]
    dropdown = ''.join(f'<li>{navlink(url, name, current)}</li>' for url, name in category_links)
    items = ((WHO, 'Who we supply'), (PROCESS, 'How it works'), (AREAS, 'Areas'), (ABOUT, 'About'), (CONTACT, 'Contact'))
    links = ''.join(navlink(url, label, current) for url, label in items)
    return f'<details><summary>Wholesale {icon("down", 14, "chevron")}</summary><ul class="nav-menu">{dropdown}</ul></details>{links}'


def header(current):
    items = navigation(current)
    mobile = items + navlink(TRADE, 'Apply for a trade account', current)
    return (f'<a class="skip" href="#main">Skip to content</a><header class="site-header dark" id="top">'
            f'<div class="shell header-inner">{logo()}<nav class="nav-main" aria-label="Main navigation">{items}</nav>'
            f'{button("Apply for a trade account", TRADE, "white", "desktop-action")}<details class="mobile-menu">'
            f'<summary aria-label="Menu">{icon("menu", 22)}</summary><nav class="mobile-nav" aria-label="Mobile navigation">{mobile}</nav></details>'
            f'</div></header><nav class="mobile-bar" aria-label="Quick contact">'
            f'<a href="{TEL}">{icon("phone", 18)}Call</a><a href="{WHATSAPP}">{icon("chat", 18)}WhatsApp</a>'
            f'<a href="{TRADE}">{icon("box", 18)}Trade account</a></nav>')


def ancestors(url):
    parts = url.strip('/').split('/')
    return ['/'] + ['/' + '/'.join(parts[:idx]) + '/' for idx in range(1, len(parts))] if url != '/' else []


def breadcrumbs(page, labels):
    if page.url == '/':
        return ''
    links = ''.join(f'<li>{navlink(url, labels[url], page.url)}</li>' for url in ancestors(page.url))
    return f'<nav aria-label="Breadcrumb" class="breadcrumbs shell"><ol>{links}<li aria-current="page">{e(page.label)}</li></ol></nav>'


def cookie_controls():
    return ('''
<div class="cookie-banner" role="region" aria-label="Cookie choices" hidden><div><strong>Your cookie choices</strong>
<p>Allow optional analytics? <a href="/cookie-policy/">Cookie policy</a></p></div>
<div class="cookie-actions">
<button class="button button--secondary" type="button" data-cookie="rejected">Reject</button>
<button class="button button--primary" type="button" data-cookie="accepted">Accept</button>
<button class="button button--secondary" type="button" data-cookie="manage">Manage</button>
</div></div>
<dialog class="cookie-dialog" aria-labelledby="cookie-heading">
<h2 id="cookie-heading">Cookie settings</h2><p>We save your choice on this device. Optional analytics loads only after you accept, where configured.</p>
<div class="cookie-actions">
<button class="button button--secondary" type="button" data-cookie="rejected">Reject optional</button>
<button class="button button--primary" type="button" data-cookie="accepted">Accept optional</button>
</div><form method="dialog" class="close-details"><button class="button button--secondary" type="submit">Close</button></form>
</dialog>''')


def footer(current):
    columns = (
        ('Explore', [(WHOLESALE, 'Wholesale'), (TRADE, 'Trade account'), (WHO, 'Who we supply'), (PROCESS, 'How it works'), (AREAS, 'Areas we serve'), (ABOUT, 'About'), (CONTACT, 'Contact'), (GUIDES, 'Guides'), (FAQ, 'FAQs')]),
        ('Categories', [(category_url(slug), name) for slug, name, *_ in CATEGORIES]),
        ('Legal', [(PRIVACY, 'Privacy policy'), (COOKIES, 'Cookie policy'), (TERMS, 'Terms and conditions'), (DELIVERY, 'Delivery and returns'), (ACCESS, 'Accessibility')]),
    )
    lists = []
    for name, links in columns:
        items = ''.join(f'<li>{navlink(url, label, current)}</li>' for url, label in links)
        lists.append(f'<div><h2>{name}</h2><ul>{items}</ul></div>')
    return (f'<footer class="site-footer dark"><div class="shell"><div class="footer-grid">'
            f'<div class="footer-brand">{logo()}<p>Wholesale electronics enquiries from Feltham, West London.</p>'
            f'<address class="footer-contact">{e(ADDRESS)}<br><a href="{TEL}">{PHONE}</a><br><a href="{MAILTO}">{EMAIL}</a></address>'
            f'<p class="small">Registered in England and Wales · <a href="{COMPANY_REGISTER}">Company no. {COMPANY_NUMBER}</a></p></div>'
            f'{"".join(lists)}</div><div class="wordmark" data-motion aria-hidden="true"><span>217 Direct.</span></div>'
            f'<div class="footer-row"><span>© 217 Direct Ltd · UK private limited company</span><div class="footer-links">'
            '<a href="/cookie-policy/#cookie-settings" data-cookie="manage">Cookie settings</a><a href="#top">Back to top ↑</a>'
            f'</div></div></div></footer>{cookie_controls()}')


def art_hero(page, labels, *, home=False, image=None, compact=False, pattern='circles'):
    crumbs = breadcrumbs(page, labels)
    styles = (' hero--home' if home else ' hero--interior') + (' hero--compact' if compact else '')
    info = f'<div class="hero-copy">{eyebrow(page.eyebrow)}{heading("h1", page.h1, False)}{paragraph(page.intro,False)}{actions(*page.actions)}</div>'
    if home:
        chips = ''.join(f'<a class="chip" href="{category_url(slug)}">{e(name)}</a>' for slug, name in (('smartphones','Smartphones'),('laptops-macbooks','Laptops'),('headphones','Headphones')))
        art = (f'<div class="hero-art">{picture("trade-counter-hero", "hero", hero=True)}'
               f'<div class="hero-glass"><p>Browse the ranges</p><div class="chips">{chips}</div></div>'
               f'<div class="hero-note">{button("Apply for a trade account", TRADE, "white")}</div></div>')
        pillar_copy = ('Trade pricing on request','One enquiry for many categories','Based in Feltham, West London')
        pillars = '<ol class="pillars shell">' + ''.join(f'<li><span>{i:02}</span>{e(label)}</li>' for i, label in enumerate(pillar_copy, 1)) + '</ol>'
    else:
        art = f'<div class="hero-card-image">{picture(image, "interior", hero=True)}</div>' if image else ''
        pillars = ''
    layout = 'hero-grid' if art else ''
    return f'<section class="hero dark hero--{pattern}{styles}">{crumbs}<div class="shell {layout}">{info}{art}</div>{pillars}</section>'


def split_section(label, name, intro, image, *, reverse=False, points=(), link=None, extra='', dark=False, light=False):
    copy = heading('h2', name) + paragraph(intro)
    if points:
        items = ''.join(f'<li><strong>{e(label)}</strong><p>{e(text)}</p></li>' for label, text in points)
        copy += f'<ul class="principles rule-reveal" data-motion>{items}</ul>'
    if link:
        copy += f'<div class="actions">{textlink(*link)}</div>'
    theme = ' dark inset panel-enter' if dark else ' section--light' if light else ''
    layout = 'split--reverse' if reverse else ''
    return (f'<section class="section{theme}"{" data-motion" if dark else ""}><div class="shell split {layout}">'
            f'<div class="media-col media-reveal" data-motion>{picture(image)}</div><div class="copy-col">'
            f'{eyebrow(label)}{copy}{extra}</div></div></section>')


def benefits(label, name, intro, entries):
    rows = ''.join(f'<li><span class="number">{i:02}</span><div><h3>{e(title_)}</h3><p>{e(copy)}</p></div></li>' for i, (title_,copy) in enumerate(entries,1))
    return (f'<section class="section"><div class="shell panel split"><div>{eyebrow(label)}{heading("h2", name)}'
            f'<div class="copy-col">{paragraph(intro)}</div><div class="actions">{textlink("See how ordering works", PROCESS)}</div></div>'
            f'<ol class="number-list">{rows}</ol></div></section>')


def matrix(label, name, intro, entries):
    quadrant = '<span class="quadrant" aria-hidden="true"><i></i><i></i><i></i><i></i></span>'
    cards = ''.join(f'<article class="card"><div class="matrix-top"><span>{i:02}</span>{quadrant}</div><h3>{e(label)}</h3><p>{e(copy)}</p></article>'
                    for i,(label,copy) in enumerate(entries,1))
    return (f'<section class="section section--light"><div class="shell">{heading_row(label,name,intro)}'
            f'<div class="matrix cards cards--2" data-motion>{cards}</div></div></section>')


def roadmap(label, name, intro, steps=STEPS, images=False, step_link=None):
    cards = []
    for i, (title_, description, photo) in enumerate(steps, 1):
        img = picture(photo,'card') if images and photo else ''
        cards.append(f'<article class="road-step" data-step="{i}"><span class="step-node" aria-hidden="true"></span>'
                     f'{img}<span class="number" aria-hidden="true">{i:02}</span><h3>{e(title_)}</h3><p>{e(description)}</p></article>')
    link_html = f'<div class="actions">{textlink(*step_link)}</div>' if step_link else ''
    return (f'<section class="section"><div class="shell roadmap dark panel-enter" data-motion>{heading_row(label,name,intro)}'
            f'<div class="roadmap-grid" data-motion data-length="{len(steps)}">{"".join(cards)}</div>{link_html}</div></section>')


def accordion(faqs, *, open_first=False):
    rows = ''.join(f'<details name="trade-faq"{(" open" if i==0 and open_first else "")}><summary><span>{e(q)}</span>'
                  f'<span class="round-icon">{icon("plus",16)}</span></summary><div class="answer"><p>{e(a)}</p></div></details>'
                  for i,(q,a) in enumerate(faqs))
    return f'<div class="accordion">{rows}</div>'


def faqs_section(faqs, label='Questions', name='Answers before you *order*', intro='Check the details that affect your enquiry and what to agree before you buy.'):
    return (f'<section class="section"><div class="shell faq-layout"><div class="faq-title">{eyebrow(label)}{heading("h2", name)}'
            f'{paragraph(intro)}{textlink("Contact our team", CONTACT)}</div>{accordion(faqs)}</div></section>')


def cta(label, name, intro, *buttons):
    return (f'<section class="shell cta-card dark panel-enter" data-motion>{eyebrow(label)}{heading("h2", name)}'
            f'{paragraph(intro)}{actions(*buttons)}</section>')


def category_picker():
    rows, frames = [], []
    for i, (slug, name, photo, outcome) in enumerate(CATEGORIES,1):
        mobile = f'<div class="category-inline-image">{picture(photo, "category", caption=False)}</div>'
        rows.append(f'<li><a data-category="{i}" data-title="{e(name)}" data-preview-copy="{e(outcome)}" '
                    f'data-active="{str(i==1).lower()}" href="{category_url(slug)}"><span class="small" aria-hidden="true">{i:02}</span>'
                    f'<span><strong>{e(name)}</strong><small>{e(outcome)}</small></span><span class="round-icon">{icon("arrow",15)}</span>{mobile}</a></li>')
        frames.append(picture(photo, frame=True, first=i==1))
    slug, name, _, outcome = CATEGORIES[0]
    first_link = button('Explore', category_url(slug), labelled='Explore '+name)
    return (f'<div class="category-layout" data-category-preview><ol class="category-rows">{"".join(rows)}</ol>'
            f'<div class="category-preview"><div class="preview-stack">{"".join(frames)}</div>'
            f'<div class="preview-meta"><div><span class="chip" data-preview-tag>{e(name)}</span><p data-preview-copy>{e(outcome)}</p></div>'
            f'{first_link.replace(" href=", " data-preview-link href=", 1)}</div></div></div>')


def audience_cards():
    cards = []
    for slug, group, photo, label, intro, recommended in AUDIENCES:
        category = {entry[0]: entry[1] for entry in CATEGORIES}
        links = ' · '.join(f'<a href="{category_url(s)}">{e(category[s])}</a>' for s in recommended)
        cards.append(f'<article class="card">{picture(photo, "card")}<span class="chip">{e(group)}</span>'
                     f'<h3>{e(label)}</h3><p>{e(intro)}</p><p><strong>Browse</strong> {links}</p>{textlink("Read more about "+group.lower(), audience_url(slug))}</article>')
    return '<div class="cards cards--2">' + ''.join(cards) + '</div>'


def guides_cards():
    return '<div class="cards">' + ''.join(
        f'<article class="card">{picture(photo,"card")}<span class="chip">{e(tag)} · {e(duration)}</span><h3>{e(name)}</h3>'
        f'<p>{e(intro)}</p>{textlink("Read "+name.lower(),guide_url(slug))}</article>'
        for slug,name,tag,photo,duration,intro in GUIDE_DATA) + '</div>'


def map_card():
    return (f'<div class="card map-card"><h3>Find the Feltham address</h3><p>{e(ADDRESS)}</p>'
            f'<div class="actions"><button class="button button--secondary" type="button" data-map="{e(MAP_EMBED)}" hidden>Load map</button>'
            f'{textlink("Get directions", DIRECTIONS)}</div></div>')


def field(name,label,kind='text',required=True,options=(),full=False,attrs='',choice_label=''):
    label = e(label)
    req = ' required' if required else ''
    wide = ' field--full' if full else ''
    props = f'id="{name}" name="{name}" aria-describedby="{name}-error"{req}'
    if options:
        values = ''.join(f'<option value="{e(value)}">{e(text)}</option>' for value,text in options)
        input_html = f'<select {props}><option value="">{e(choice_label)}</option>{values}</select>'
    elif kind == 'textarea':
        input_html = f'<textarea {props} {attrs}></textarea>'
    else:
        input_html = f'<input type="{kind}" {props} {attrs}>'
    return f'<div class="field{wide}"><label for="{name}">{label}</label>{input_html}<span class="field-error" id="{name}-error" data-error-for="{name}"></span></div>'


def enquiry_form(kind):
    trade = kind == 'trade'
    content = field('name','Your name',attrs='autocomplete="name" minlength="2" maxlength="100"')
    if trade:
        content += field('business','Business name',attrs='autocomplete="organization" minlength="2" maxlength="140"')
        types = ('Repair shop','Shop or market trader','Online seller','Business or office','Other trade buyer')
        content += field('type','Business type',options=tuple((t,t) for t in types),choice_label='Select your business type')
        content += field('purpose','What do you need?',options=(('account','Apply for a trade account'),('price-list','Request a price list'),('both','Account and price list')),choice_label='Select an enquiry type')
    content += field('email','Email address','email',attrs='autocomplete="email" maxlength="254"')
    content += field('phone','Telephone number' + ('' if trade else ' (optional)'),'tel',required=trade,attrs='autocomplete="tel" minlength="7" maxlength="35"')
    if trade:
        content += field('postcode','Business postcode',attrs='autocomplete="postal-code" maxlength="12"')
        content += field('spend','Estimated monthly spend (optional)',required=False,options=(('under-250','Under £250'),('250-999','£250 to £999'),('1000-4999','£1,000 to £4,999'),('5000-plus','£5,000 or more'),('unsure','Still deciding')),choice_label='Prefer not to say')
    content += field('message','What would you like to buy?' if trade else 'How can we help?', 'textarea', full=True,attrs='minlength="10" maxlength="3000"')
    return (f'<form class="form-card" method="post" action="/api/enquiry/" data-enquiry><input type="hidden" name="kind" value="{kind}">'
            '<input type="hidden" name="started"><div class="honeypot" aria-hidden="true"><label for="website">Leave this field empty</label>'
            '<input id="website" name="website" tabindex="-1" autocomplete="off"></div>'
            f'<p class="form-notice" role="status" data-form-unavailable hidden>We can’t receive online enquiries right now. '
            f'Call <a href="{TEL}">{PHONE}</a> or <a href="{WHATSAPP}">message us on WhatsApp</a>.</p>'
            '<p class="small">Fields are required unless marked optional.</p>'
            f'<div class="fields">{content}</div><div class="consent-field"><input id="consent" name="consent" type="checkbox" value="yes" required aria-describedby="consent-error">'
            f'<label for="consent">I have read the <a href="{PRIVACY}">privacy policy</a> and understand how my details are used to respond.</label></div>'
            '<span class="field-error" id="consent-error" data-error-for="consent"></span>'
            f'<div class="actions"><button class="button button--primary form-submit" type="submit"><span data-submit-label>Send {"trade enquiry" if trade else "enquiry"}</span>{BARS}</button></div>'
            '<p class="form-result result--error" role="alert" tabindex="-1" data-form-result hidden></p></form>')


def form_panel(kind, image, entries):
    items = ''.join(f'<li><span>{icon("check",17)}</span><div><strong>{e(name)}</strong><p>{e(text)}</p></div></li>' for name,text in entries)
    return (f'<div class="form-layout">{enquiry_form(kind)}<div class="form-aside dark">{picture(image,"square")}'
            f'<h3>Before you send</h3><ul class="reason-list">{items}</ul><address>'
            f'<a href="{TEL}">{PHONE}</a><br><a href="{MAILTO}">{EMAIL}</a></address></div></div>')
