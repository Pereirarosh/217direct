"""Trade, audience, ordering and company pages."""

from components import *

PRICE = TRADE+'?intent=price-list#trade-form'

TRADE_FAQS = (
    ('Can I ask for prices before applying?','Yes. Select “Request a price list” and add the categories and approximate quantities you want to compare.'),
    ('What is useful in a first trade enquiry?','Include your business name, postcode, a contact email and the products you want to buy. Add exact model references when they affect your order.'),
    ('Can a sole trader enquire?','Sole traders can use the form to describe how they buy or resell electronics. Account eligibility and terms are discussed with your enquiry.'),
    ('Can I ask about minimum orders or payment terms?','Yes. Ask about minimum quantities and payment arrangements for the products you want to buy. Confirm the applicable terms before you order.'),
)

AUDIENCE_FAQS = (
    ('Can I enquire if I buy for my own business?', 'Yes. Describe how the devices will be used, the number you need and any software or compatibility requirements.'),
    ('How can an online seller check listing details?', 'Ask for exact model references, variants, condition and packaging details for the devices you want to list.'),
    ('What should a repair shop include?', 'Add the device model and the features needed for your repair or replacement work, then list estimated quantities.'),
    ('Can one business enquiry cover several buying needs?', 'Yes. Split the enquiry into groups and list the category, model and quantity for each use.'),
)

PROCESS_FAQS = (
    ('What if I do not know the model number?', 'Describe the category, intended use and specifications that matter. Add the model reference later if you identify the exact item.'),
    ('When do I find out the trade price?', 'Request prices for your shortlist and approximate quantities. Confirm the applicable prices and terms before agreeing an order.'),
    ('Can I choose collection instead of delivery?', 'Ask about collection when discussing the order. Confirm the arrangements before travelling.'),
    ('How do I change a quantity?', 'Contact 217 Direct with the product reference and revised quantity. Ask whether the change affects price, availability or fulfilment.'),
)

AREA_FAQS = (
    ('Where is 217 Direct based?', 'The listed business address is 350 Staines Road, Feltham, United Kingdom, TW14 8DA.'),
    ('Can I visit the Feltham address?', 'Contact us to arrange any visit or collection before travelling.'),
    ('Can I enquire from Hounslow or another West London postcode?', 'Yes. Include the postcode and your requirements so delivery or collection arrangements can be discussed.'),
    ('Can I ask about delivery further away?', 'Send your delivery postcode with your buying list. Delivery options, costs and timing are discussed when you enquire.'),
)

CONTACT_FAQS = (
    ('How do I ask about an existing order?', 'Include your order reference and the issue or change you want to discuss. Use your original email thread if you have one.'),
    ('Which form should I use for trade prices?', 'Use the Trade account page and select “Request a price list”. Add product specifications and approximate quantities.'),
    ('Can I call to agree a collection?', 'Yes. Call 07346 814352 to ask about arrangements before travelling to the listed business address.'),
    ('What should I send for a product question?', 'Send the model or category, your intended use and the specification that you need us to clarify.'),
)

REQUIREMENTS = (
    ('Product requirements','Name the range and add models, specifications or compatibility needs where they affect the order.'),
    ('Approximate quantities','List likely quantities by model. Estimates give the discussion a starting point.'),
    ('The commercial details','Ask about trade prices, condition, warranty, packaging and any minimums relevant to your buying list.'),
    ('Your delivery postcode','Provide the postcode and flag any date, access or collection considerations.'),
)

def trade_content(page, labels):
    return ''.join((
        art_hero(page,labels,pattern='nodes'),
        f'<section class="section section--light" id="trade-form"><div class="shell">{heading_row("Trade application","Send your buying *list*","Choose an account application, price list or both. Include your business details and the products you intend to compare.")}'
        f'{form_panel("trade","application",REQUIREMENTS[:3])}</div></section>',
        benefits('Trade buying','What a trade account is *for*',
                 'Use this route to discuss electronics you want to buy for resale, for your work or for your team.',
                 (('For resale','List the ranges you sell and the variants you want to compare.'),
                  ('For business use','Include the job, device count and features needed for your team.'),
                  ('For a price request','Start with estimated quantities and the models you have in mind.'),
                  ('For repeat enquiries','Explain the quantities or product requirements you expect to review over time.'))),
        roadmap('After you send','What happens *next*',
                'Your details provide the starting point for discussing a trade account or pricing.',
                steps=(('Review the buying list','The enquiry describes your business, product needs and likely volumes.',None),
                       ('Discuss your options','Use the review to confirm prices, condition, warranty and availability.',None),
                       ('Agree the next step','Confirm account or order details and discuss payment and fulfilment.',None))),
        faqs_section(page.faqs),
        cta('Trade contact','Talk through your *shortlist*','Call or email if a model, quantity or specification needs explaining.',
            ('Call 217 Direct',TEL),('Email trade enquiries',MAILTO,'secondary')),
    ))


def audience_hub(page, labels):
    return ''.join((
        art_hero(page,labels,pattern='grid'),
        f'<section class="section"><div class="shell">{heading_row("Trade buyers","Find your buying *route*","Compare the requirements of repair shops, stores, market traders, online sellers and teams buying for their own work.")}{audience_cards()}</div></section>',
        matrix('First enquiry','What to include *first*','Use these four details to describe what you need with enough precision to compare options.',REQUIREMENTS),
        faqs_section(page.faqs),
        cta('Trade enquiries','Plan your next *buy*','Browse the categories and send the shortlist that fits the way you buy and sell.',
            ('Browse wholesale ranges',WHOLESALE),('Apply for an account',TRADE,'secondary')),
    ))


def audience_detail(page, labels):
    slug=page.url.strip('/').rsplit('/',1)[1]
    _,group,photo,tag,description,recommended=next(a for a in AUDIENCES if a[0]==slug)
    options={entry[0]:(entry[1],entry[3]) for entry in CATEGORIES}
    cards=''.join(f'<article class="card"><h3>{e(options[s][0])}</h3><p>{e(options[s][1])}</p>{textlink("Explore "+options[s][0].lower(),category_url(s))}</article>' for s in recommended)
    return ''.join((
        art_hero(page,labels,pattern='nodes'),
        split_section('Buying requirements',tag,description,photo,points=REQUIREMENTS[:3],link=('Ask about trade prices',PRICE)),
        f'<section class="section section--light"><div class="shell">{heading_row("Suggested categories","Browse relevant *electronics*","Use these ranges as a starting point. You can add other categories to the same trade enquiry.")}<div class="cards cards--2">{cards}</div></div></section>',
        cta('Buying list','Get trade prices for your *plans*','Send a list of the devices and quantities that fit your buying needs.',
            ('Request a price list',PRICE),('Explore buyer types',WHO,'secondary')),
    ))


def process_content(page, labels):
    return ''.join((
        art_hero(page,labels,pattern='circles'),
        roadmap('Four buying steps','Agree your order *details*','Work through the product, price and fulfilment details in order.',images=True),
        split_section('Fulfilment','Delivery or *collection*',
                      'Share your postcode and ask about delivery or collection while you agree the order. Confirm the arrangements and any charges before proceeding.',
                      'west-london',reverse=True,points=(('Delivery','Check the address, timing and charges with the order.'),
                      ('Collection','Confirm the location and agreed arrangements before travelling.')),
                      link=('Read delivery and returns',DELIVERY)),
        faqs_section(page.faqs),
        cta('Next order','Start with your *buying list*','Send the models, categories and quantities you want to compare.',
            ('Request a price list',PRICE),('Contact 217 Direct',CONTACT,'secondary')),
    ))


def areas_content(page, labels):
    return ''.join((
        art_hero(page,labels,pattern='nodes'),
        split_section('Feltham · TW14','Enquire from *Feltham*',
                      '217 Direct Ltd is based in Feltham. Share what you need and ask about local fulfilment or collection while you agree your order.',
                      'warehouse',extra=map_card()),
        split_section('Hounslow','Plan a *Hounslow* order',
                      'Buying for a shop, worksite or office in Hounslow? Send your postcode and shortlist so you can discuss product choices and fulfilment together.',
                      'delivery-van',reverse=True,link=('Discuss delivery and collection',DELIVERY)),
        split_section('West London','Buy across *West London*',
                      'Compare electronics for resale or business use across West London. Use one enquiry for several product categories and agree the arrangements for your postcode.',
                      'west-london',link=('See the electronics ranges',WHOLESALE)),
        faqs_section(page.faqs,'Local enquiries','Find us and plan *fulfilment*'),
        cta('West London enquiries','Discuss an order from *Feltham*','Call, message or send your postcode with the products you need.',
            ('Call 217 Direct',TEL),('WhatsApp 217 Direct',WHATSAPP,'secondary')),
    ))


def about_content(page, labels):
    matrix_content=(
        ('Start with the requirement','Use the products, specifications and quantities you need as the starting point.'),
        ('Compare like for like','Clarify models, variants and included items before comparing terms.'),
        ('Agree the terms','Discuss price, condition, warranty and payment against the order.'),
        ('Agree how to receive it','Confirm delivery or collection arrangements for the agreed order.'))
    company=(f'<dl><div><dt>Legal name</dt><dd>217 Direct Ltd</dd></div><div><dt>Director</dt><dd>Reuben Rosh Pereira</dd></div>'
             f'<div><dt>Listed business address</dt><dd>{e(ADDRESS)}</dd></div><div><dt>Company number and VAT status</dt><dd>Confirmed on request</dd></div></dl>')
    return ''.join((
        art_hero(page,labels,pattern='grid'),
        split_section('About the business','Our *story*',
                      '217 Direct Ltd is a UK private limited company based in Feltham, West London. Its trade enquiry route covers electronics for independent retailers, online sellers, repair shops and business buyers.',
                      'warehouse',points=(('Illustrative imagery','Trade scenes on this website illustrate the buying process and do not depict confirmed 217 Direct premises, staff or customers.'),),
                      link=('Browse the wholesale catalogue',WHOLESALE)),
        f'<section class="section"><div class="shell">{heading_row("Our purpose","Buy with clearer *product details*","Start with the models and requirements that matter to your business, then compare the details before you proceed.")}<div class="cards cards--2">'
        '<article class="card card--tint"><h3>What we do</h3><p>We take trade enquiries for smartphones, laptops, tablets, smart watches, gaming devices, camera drones, headphones and other electronics.</p></article>'
        '<article class="card card--navy dark"><h3>What we aim for</h3><p>We aim to make it straightforward to share a buying list, ask the right questions and agree the details before you order.</p></article></div></div></section>',
        matrix('Our approach','How we *work*','These are the details we ask buyers to consider when they plan an electronics order.',matrix_content),
        f'<section class="section"><div class="shell panel split"><div>{eyebrow("Company information")}{heading("h2","217 Direct *Ltd*")}'
        f'<p>UK private limited company based in Feltham.</p>{textlink("Contact the company",CONTACT)}</div><div class="company-details">{company}</div></div></section>',
        cta('Trade buying','Discuss what you need to *buy*','Send your buying list or speak to us about the next order you are planning.',
            ('Request a price list',PRICE),('Contact 217 Direct',CONTACT,'secondary')),
    ))


def contact_content(page, labels):
    methods=(('phone','Call 217 Direct',f'<a href="{TEL}">{PHONE}</a>'),
             ('mail','Email 217 Direct',f'<a href="{MAILTO}">{EMAIL}</a>'),
             ('pin','Business address',f'<address>{e(ADDRESS)}</address>'))
    cards=''.join(f'<article class="card"><span class="round-icon">{icon(symbol)}</span><h3>{name}</h3>{detail}</article>' for symbol,name,detail in methods)
    return ''.join((
        art_hero(page,labels,pattern='circles'),
        f'<section class="section"><div class="shell">{heading_row("Contact details","Choose how to *reach us*","Call, email or use the enquiry form. Reference the model or order if you already know which one your question concerns.")}'
        f'<div class="cards contact-cards">{cards}</div>{map_card()}</div></section>',
        f'<section class="section section--light" id="contact-form"><div class="shell">{heading_row("Send an enquiry","Ask about your *order*","State the product, quantity or order reference so we can understand what you want to check.")}'
        f'{form_panel("contact","adviser",(("An existing order","Add your order reference if you have one."),("A product question","Name the model or use and put the key specification first."),("Trade prices","Use the trade account page for a price list or application.")))}</div></section>',
        split_section('Visiting and collection','Arrange a *collection*',
                      'If you plan to visit or collect goods, first agree the location and arrangements with 217 Direct. Use the listed Feltham address to plan your route once confirmed.',
                      'handover',reverse=True,link=('Find the Feltham address',AREAS)),
        faqs_section(page.faqs,'Contact questions','Get the right *answer*'),
        cta('Speak to us','Talk through your *order*','Call or message with the products you want to compare or a question about an enquiry.',
            ('Call 217 Direct',TEL),('WhatsApp 217 Direct',WHATSAPP,'secondary')),
    ))


def core_pages(Page):
    specs=(
        (TRADE,'Trade account','Apply for a UK Electronics Trade Account | 217 Direct',
         'Request trade prices, apply for a 217 Direct trade account, or do both in one enquiry. Share your business details and the electronics you want to buy.',
         'Trade account and pricing','Get *trade prices* for the electronics you need',
         'Want prices for a specific range? Request a price list, apply for a trade account or include both in one enquiry. Start with your models and approximate quantities.',
         (('Start your trade enquiry','#trade-form'),('Browse the ranges',WHOLESALE,'secondary')),trade_content,'WebPage',TRADE_FAQS),
        (WHO,'Who we supply','Electronics for UK Trade Buyers | 217 Direct',
         'Find wholesale electronics for repair shops, stores, market traders, online sellers and business buyers. See what to include in your 217 Direct enquiry.',
         'Who we supply','Electronics for the way you *buy and sell*',
         'Buying for a shop, marketplace, online listing or team? Find the route that fits your business and see what to include in an enquiry.',
         (('Browse wholesale ranges',WHOLESALE),('Request trade prices',PRICE,'secondary')),audience_hub,'CollectionPage',AUDIENCE_FAQS),
        (PROCESS,'How it works','How Wholesale Electronics Ordering Works | 217 Direct',
         'Plan a wholesale trade order with 217 Direct, from your first buying list through prices, terms and fulfilment. Learn what to agree before you order.',
         'The trade buying process','From enquiry to delivery, *step by step*',
         'Move from a shortlist to a clear order decision. See what to include, which details to compare and how to agree delivery or collection.',
         (('Start an enquiry',TRADE+'#trade-form'),('Delivery and returns',DELIVERY,'secondary')),process_content,'WebPage',PROCESS_FAQS),
        (AREAS,'Areas we serve','Wholesale Electronics in West London | 217 Direct',
         'Contact 217 Direct in Feltham for wholesale electronics enquiries from Hounslow and West London. Find the address and discuss delivery or collection.',
         'Feltham · Hounslow · West London','Electronics wholesale from *West London*',
         'Buying electronics in Feltham, Hounslow or West London? Share your shortlist and postcode to discuss what you need and how to receive your order.',
         (('Call 217 Direct',TEL),('View delivery information',DELIVERY,'secondary')),areas_content,'WebPage',AREA_FAQS),
        (ABOUT,'About','About 217 Direct Ltd | Feltham Electronics Wholesale',
         'Learn how 217 Direct Ltd, a Feltham-based UK private limited company, handles wholesale electronics enquiries, what to include and how to get in touch.',
         'About 217 Direct Ltd','A supplier built around what you *need to buy*',
         'You need the right devices and the details to compare them. 217 Direct Ltd helps trade buyers discuss models, quantities and terms from its Feltham base.',
         (('See the wholesale ranges',WHOLESALE),('Talk to 217 Direct',CONTACT,'secondary')),about_content,'AboutPage',()),
        (CONTACT,'Contact','Contact 217 Direct | Trade Electronics Enquiries',
         'Call, WhatsApp or email 217 Direct in Feltham to discuss wholesale electronics, product details or an order. Find our listed address or send an enquiry.',
         'Contact 217 Direct','Talk to us about *your order*',
         'Need to check a model, a trade enquiry or an existing order? Contact 217 Direct with the details you want to confirm.',
         (('Call 07346 814352',TEL),('Send an enquiry','#contact-form','secondary')),contact_content,'ContactPage',CONTACT_FAQS),
    )
    for spec in specs:
        yield Page(*spec)
    buyer_details={
        'phone-repair-shops':('Wholesale electronics for UK repair shops | 217 Direct','Compare wholesale smartphones and tablets for repair and replacement work. Share device requirements and request trade prices from 217 Direct in Feltham.','Source electronics for *repair work*'),
        'convenience-stores-market-traders':('Electronics for Shops and Market Traders | 217 Direct','Compare wholesale headphones, gadgets and other electronics for independent shops and market traders. Request trade prices from 217 Direct for your range.','Build a range for your *store or stall*'),
        'online-sellers':('Wholesale Electronics for Online Sellers | 217 Direct','Compare wholesale electronics with the model, variant and packaging details you need for online listings. Request trade prices from 217 Direct in Feltham.','Buy electronics for clearer *listings*'),
        'businesses-offices':('Wholesale Electronics for UK Businesses | 217 Direct','Discuss laptops, tablets and other electronics for your office, team or project. Compare buying requirements and request trade prices from 217 Direct.','Source devices for your *team*'),
    }
    for slug,group,_,_,description,_ in AUDIENCES:
        meta,desc,h1=buyer_details[slug]
        yield Page(audience_url(slug),group,meta,desc,'Who we supply',h1,description,
                   (('Request a price list',PRICE),('Browse all wholesale ranges',WHOLESALE,'secondary')),audience_detail)
