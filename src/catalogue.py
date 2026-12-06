"""Wholesale hub and category page rendering."""

from components import *
from content.categories import DETAILS, HUB_FAQS


def wholesale_content(page, labels):
    cards = ''.join(f'<article class="card">{picture(photo,"category")}<h3>{e(name)}</h3><p>{e(copy)}</p>'
                    f'{textlink("Explore "+name.lower(),category_url(slug))}</article>' for slug,name,photo,copy in CATEGORIES)
    return ''.join((
        art_hero(page,labels,image='trade-counter-hero',pattern='grid'),
        f'<section class="section" id="ranges"><div class="shell">{heading_row("The ranges","Compare eight electronics *categories*","Open a category for examples, buying details and questions to ask about specific models.")}<div class="cards cards--4">{cards}</div></div></section>',
        split_section('Mixed category enquiries','Mix categories in one *order*',
                      'Combine enquiries for several product types. Put each model or description on a separate line so the details and quantities can be reviewed together.',
                      'warehouse',reverse=True,points=(
                          ('Name the models','Use a model number where a version or specification matters.'),
                          ('State approximate quantities','Give estimates while you build a shortlist.'),
                          ('Include the delivery postcode','Share any time or handling requirements when you enquire.')),
                      link=('Send a mixed buying list',TRADE+'#trade-form')),
        roadmap('Order roadmap','Agree the details before you *buy*',
                'Use these steps to compare the right products and agree the terms for your order.',steps=(STEPS[0],STEPS[1],STEPS[2])),
        faqs_section(page.faqs),
        cta('Trade prices','Price your next *order*',
            'Send your shortlist and buying details, or ask a question before you apply for a trade account.',
            ('Request a price list',TRADE+'?intent=price-list#trade-form'),('Contact 217 Direct',CONTACT,'secondary')),
    ))


def category_content(page, labels):
    slug=page.url.strip('/').rsplit('/',1)[1]
    info=DETAILS[slug]
    _,name,photo,_=next(entry for entry in CATEGORIES if entry[0]==slug)
    article=split_section('Range details','Build your *shortlist*',
                          f'Use these specifications to compare {name.lower()} for your business. Condition, warranty and availability are confirmed when you enquire.',
                          photo,points=info['examples'],link=('Request a trade price list',TRADE+'?intent=price-list#trade-form'))
    steps=(
        ('List the products',f'Name the {name.lower()} you want to compare, with features and estimated quantities that matter.',None),
        ('Confirm the details','Ask for trade prices and confirm specifications, condition, warranty and availability.',None),
        ('Agree the order','Review prices, payment and delivery or collection arrangements before you proceed.',None),
    )
    return ''.join((
        art_hero(page,labels,pattern=('grid','nodes','circles')[list(DETAILS).index(slug)%3]),
        article,
        matrix('Trade buying','Match the range to your *buyers*',
               'Use the buying context to decide what to include in your enquiry.',info['matrix']),
        roadmap('Trade ordering','From buying list to *order*','Agree each detail against the products on your shortlist.',steps=steps),
        faqs_section(page.faqs),
        cta('Trade enquiry','Ask for prices and *details*',
            'Include models, requirements and likely quantities so you can make an informed trade buying decision.',
            ('Request a price list',TRADE+'?intent=price-list#trade-form'),('Browse all categories',WHOLESALE,'secondary')),
    ))


def catalogue_pages(Page):
    yield Page(WHOLESALE,'Wholesale','Wholesale electronics UK | 217 Direct',
               'Browse wholesale electronics with 217 Direct in Feltham. Compare smartphones, laptops, gaming and five more ranges, then request prices or a trade account.',
               'Wholesale electronics · UK trade','Wholesale electronics for your *next order*',
               'Need to restock several types of electronics? Compare the ranges and send one enquiry for the models, quantities and details you want to price.',
               (('Browse the categories','#ranges'),('Request a price list',TRADE+'?intent=price-list#trade-form','secondary')),
               wholesale_content,'CollectionPage',HUB_FAQS)
    for slug,name,_,_ in CATEGORIES:
        info=DETAILS[slug]
        yield Page(category_url(slug),name,info['meta'],info['description'],'Wholesale catalogue',info['h1'],info['intro'],
                   (('Request a price list',TRADE+'?intent=price-list#trade-form'),('Call 217 Direct',TEL,'secondary')),
                   category_content,'CollectionPage',info['faqs'])
