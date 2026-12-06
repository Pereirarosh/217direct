"""Build the existing 217 Direct static site with shared catalogue components."""

from dataclasses import dataclass
from pathlib import Path

from xml.etree.ElementTree import Element, SubElement, tostring
import json
import os
import re
import sys
from components import *

sys.path.insert(0, str(ROOT))
from content import home

OUT = Path(os.getenv('SITE_OUTPUT', ROOT/'public'))
PREVIEW = os.getenv('SITE_MODE', 'preview') != 'production'
OG_IMAGE = '/assets/images/217-direct-og.webp'


@dataclass
class Page:
    url: str
    label: str
    title: str
    description: str
    eyebrow: str
    h1: str
    intro: str
    actions: tuple
    render: object
    schema_type: str = 'WebPage'
    faqs: tuple = ()
    noindex: bool = False


def home_content(page, labels):
    values = ''.join(f'<span>{e(name)}</span>' for _,name,*_ in CATEGORIES)
    ticker = (f'<div class="ticker" aria-hidden="true"><div class="ticker-track">{values}</div>'
              f'<div class="ticker-track">{values}</div></div>')
    compare = '''
<div class="cards cards--2">
<article class="card card--tint"><h3>A scattered buying list</h3><ul class="compare-list">
<li><span aria-hidden="true">×</span> Broad product names without model references</li>
<li><span aria-hidden="true">×</span> Quantities and deadlines left unstated</li>
<li><span aria-hidden="true">×</span> Specification and terms to clarify later</li></ul></article>
<article class="card card--navy dark"><h3>A clear enquiry with 217 Direct</h3><ul class="compare-list">
<li><span aria-hidden="true">✓</span> Products grouped by category and model</li>
<li><span aria-hidden="true">✓</span> Approximate quantities and buying timescale</li>
<li><span aria-hidden="true">✓</span> Details to confirm before ordering</li></ul></article>
</div>'''
    reasons = ''.join(f'<li><span>{icon("check",18)}</span><div><strong>{e(name)}</strong><p>{e(copy)}</p></div></li>'
                      for name,copy in home.REASONS)
    return ''.join((
        art_hero(page, labels, home=True),
        ticker,
        split_section('A straightforward buying route','Choose, compare, *order*',
                      'Start with the devices your buyers need. Make a shortlist, compare the details that affect the order and ask for trade prices for the quantities you have in mind.',
                      'handover',points=home.PRINCIPLES,link=('Browse the ranges', WHOLESALE)),
        benefits('Why buy this way','Plan a more *focused* order',
                 'A structured enquiry gives you a clearer basis for comparing products and terms before you decide what to buy.',home.BENEFITS),
        f'<section class="section"><div class="shell">{heading_row("Wholesale catalogue","Find your next *range*","Start with a category to see what to compare. You can combine devices from several categories in a single enquiry.")}{category_picker()}</div></section>',
        matrix('Enquiry checklist','How we handle your *enquiry*',
               'A few precise details help you get from a shortlist to an order decision.',home.MATRIX),
        f'<section class="section"><div class="shell">{heading_row("Who we supply","Buy for your kind of *business*","Choose the route that reflects how you buy, resell or use electronics, then explore the categories relevant to your work.")}{audience_cards()}</div></section>',
        roadmap('Order roadmap','From shortlist to *delivery*','Use these four steps to decide what to buy and agree how to receive it.',step_link=('Read the full buying process',PROCESS)),
        (f'<section class="section"><div class="shell roadmap dark panel-enter split" data-motion>'
         f'<div class="media-col media-reveal" data-motion>{picture("warehouse")}</div><div class="copy-col">'
         f'{eyebrow("Working with 217 Direct")}{heading("h2","Keep the buying details *clear*")}'
         f'<ul class="reason-list">{reasons}</ul><div class="actions">{textlink("Talk about a buying list",CONTACT)}</div></div></div></section>'),
        f'<section class="section"><div class="shell">{heading_row("Before you enquire","Make your buying list *actionable*","Give your next trade enquiry enough detail to compare products, quantities and terms on the same basis.")}{compare}</div></section>',
        f'<section class="section section--light"><div class="shell">{heading_row("Buying guides","Research your next *purchase*","Use a category checklist to work out which specifications and commercial details to ask for.")}{guides_cards()}</div></section>',
        faqs_section(home.FAQS),
        cta('Trade enquiries','Get prices for your *shortlist*',
            'Share the models, quantities and requirements you have in mind to request a price list or discuss a trade account.',
            ('Request a price list',TRADE+'?intent=price-list#trade-form'),('Call 217 Direct',TEL,'secondary')),
    ))


HOME = Page('/', 'Home', 'Wholesale Electronics for Trade Buyers | 217 Direct',
            'Browse eight wholesale electronics ranges from 217 Direct in Feltham. Compare models, request a trade price list or apply for an account for your business.',
            'Trade electronics · Feltham, West London','Restock with electronics your customers *ask for*',
            home.INTRO,(('Browse wholesale ranges',WHOLESALE),('Request a price list',TRADE+'?intent=price-list#trade-form','secondary')),
            home_content, 'WebPage', home.FAQS)


def schema(page, labels):
    site_id, org_id = SITE+'/#website', SITE+'/#organisation'
    url = SITE+page.url
    address = {'@type':'PostalAddress','streetAddress':'350 Staines Road','addressLocality':'Feltham','postalCode':'TW14 8DA','addressCountry':'GB'}
    entity = {'@type':page.schema_type,'@id':url+'#page','url':url,'name':page.h1.replace('*',''),
              'description':page.description,'inLanguage':'en-GB','isPartOf':{'@id':site_id},'publisher':{'@id':org_id}}
    graph = [entity,{'@type':'WebSite','@id':site_id,'url':SITE+'/','name':'217 Direct','inLanguage':'en-GB','publisher':{'@id':org_id}},
             {'@type':'Organization','@id':org_id,'name':'217 Direct Ltd','url':SITE+'/','email':EMAIL,'telephone':SCHEMA_TEL,
              'identifier':{'@type':'PropertyValue','propertyID':'Companies House','value':COMPANY_NUMBER},
              'sameAs':[COMPANY_REGISTER],
              'logo':SITE+'/assets/brand/icon-512.png','image':SITE+OG_IMAGE,'address':address}]
    if page.url in ('/',AREAS,CONTACT,ABOUT):
        graph.append({'@type':'LocalBusiness','@id':SITE+'/#feltham','name':'217 Direct Ltd','url':SITE+'/',
                      'image':SITE+OG_IMAGE,'telephone':SCHEMA_TEL,'email':EMAIL,'address':address,'parentOrganization':{'@id':org_id}})
    if page.url != '/':
        entity['breadcrumb']={'@id':url+'#breadcrumbs'}
        graph.append({'@type':'BreadcrumbList','@id':url+'#breadcrumbs','itemListElement':[
            {'@type':'ListItem','position':i,'name':labels[url_],'item':SITE+url_} for i,url_ in enumerate(ancestors(page.url)+[page.url],1)]})
    if page.url == WHOLESALE:
        entity['mainEntity']={'@type':'ItemList','itemListElement':[
            {'@type':'ListItem','position':i,'name':name,'url':SITE+category_url(slug)} for i,(slug,name,*_) in enumerate(CATEGORIES,1)]}
    if page.url.startswith(WHOLESALE) and page.url != WHOLESALE:
        entity['mainEntity']={'@type':'Service','name':page.label+' wholesale enquiries','provider':{'@id':org_id},
                              'areaServed':{'@type':'Country','name':'United Kingdom'},'url':url}
    if page.faqs:
        graph.append({'@type':'FAQPage','@id':url+'#faq','url':url,'mainEntity':[
            {'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in page.faqs]})
    return {'@context':'https://schema.org','@graph':graph}


def encode_page(page, labels):
    url=SITE+page.url
    noindex='<meta name="robots" content="noindex, follow">' if PREVIEW or page.noindex else ''
    ga_id=os.getenv('GA_MEASUREMENT_ID','')
    analytics=f'<meta name="analytics-id" content="{e(ga_id)}">' if re.fullmatch(r'G-[A-Z0-9]+',ga_id) else ''
    ld=json.dumps(schema(page,labels),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(page.title)}</title><meta name="description" content="{e(page.description)}">
<link rel="canonical" href="{url}">{noindex}{analytics}<meta name="theme-color" content="#0b1f3a">
<meta property="og:locale" content="en_GB"><meta property="og:site_name" content="217 Direct"><meta property="og:type" content="{("article" if page.schema_type=="Article" else "website")}">
<meta property="og:title" content="{e(page.title)}"><meta property="og:description" content="{e(page.description)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE+OG_IMAGE}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="A parcel being handed over at an illustrative trade counter">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/brand/favicon.svg" type="image/svg+xml"><link rel="alternate icon" href="/assets/brand/favicon.ico">
<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/instrument-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-serif-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.min.css">
<script defer src="/assets/js/lenis-1.3.17.min.js"></script><script defer src="/assets/js/site.min.js"></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(page.url)}
<main id="main" tabindex="-1">{page.render(page,labels)}</main>
{footer(page.url)}
</body>
</html>
'''


def build(pages):
    labels = {page.url: page.label for page in pages}
    assert len(labels)==len(pages),'Duplicate page URL'
    for page in pages:
        assert len(page.title)<60 and 140<=len(page.description)<=155,(page.url,len(page.title),len(page.description))
        target = OUT / (page.url.strip('/')+'/index.html').lstrip('/')
        target.parent.mkdir(parents=True,exist_ok=True)
        output=encode_page(page,labels)
        target.write_text(output)
        if page.url=='/404/':
            (OUT/'404.html').write_text(output)
    urls=Element('urlset',{'xmlns':'http://www.sitemaps.org/schemas/sitemap/0.9'})
    for page in pages:
        if not page.noindex:
            SubElement(SubElement(urls,'url'),'loc').text=SITE+page.url
    (OUT/'sitemap.xml').write_bytes(tostring(urls,encoding='utf-8',xml_declaration=True)+b'\n')
    (OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+SITE+'/sitemap.xml\n')
    config = json.loads((ROOT/'src/vercel-template.json').read_text())
    if PREVIEW:
        config['headers'].append({'source':'/(.*)','headers':[{'key':'X-Robots-Tag','value':'noindex, follow'}]})
    else:
        config['headers'].append({'source':'/(.*)','has':[{'type':'host','value':'(.*)\\.vercel\\.app'}],
                                 'headers':[{'key':'X-Robots-Tag','value':'noindex, follow'}]})
    Path(os.getenv('SITE_CONFIG',ROOT/'vercel.json')).write_text(json.dumps(config,indent=2)+'\n')
    print(f'Built {len(pages)} page routes and {sum(not page.noindex for page in pages)} sitemap URLs.')


if __name__=='__main__':
    from catalogue import catalogue_pages
    from core_pages import core_pages
    from reading_pages import reading_pages
    build([HOME, *catalogue_pages(Page), *core_pages(Page), *reading_pages(Page)])
