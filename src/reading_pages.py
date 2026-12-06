"""Help, policy, guide and utility pages with in-page navigation."""

from components import *
from core_pages import PRICE, PROCESS_FAQS, AREA_FAQS, TRADE_FAQS

GENERAL_FAQS = (
    ('How do I get trade prices?', 'Use the trade account form or contact 217 Direct directly. List the categories, approximate quantities and any exact models you want to compare.'),
    ('Can I ask about more than one product category?', 'Yes. Put the model, specification and quantity for each category on separate lines in your enquiry.'),
    ('Where can I confirm availability or warranty?', 'Condition, warranty and availability are confirmed when you enquire. Ask for the information applicable to each product on your list.'),
    PROCESS_FAQS[2], AREA_FAQS[0], TRADE_FAQS[3],
)

SECTIONS = {
    DELIVERY: (
        ('arrangements','Agree delivery or collection',(
            'Include a delivery postcode with your enquiry. Confirm the location, expected timing, charges and any handling requirements before you place an order.',
            'For collection, confirm the location and arrangements before travelling. Bring the order reference if one has been provided.')),
        ('receiving','Check what arrives',(
            'Match the items and quantities against the order you agreed. Keep the original packaging and order records while any discrepancy is discussed.',
            'Contact us if anything arrives damaged, appears incorrect or is missing. Include the order reference, affected items and a description of the issue.')),
        ('returns','Discuss a return',(
            'Ask about the return process that applies to your order. Get confirmation on what to send, where to send it and which documents to include before returning goods.',
            'Condition, warranty and availability are confirmed when you enquire. Ask for the applicable return and warranty terms before agreeing to buy.')),
    ),
    PRIVACY: (
        ('who','Who handles your information',(
            '217 Direct Ltd, 350 Staines Road, Feltham, United Kingdom, TW14 8DA, handles the personal information you provide in a trade or contact enquiry. Email info@217direct.co.uk for privacy questions.',)),
        ('information','What you share with us',(
            'You may share your name, business name, contact details, postcode and buying requirements. If you contact us about an order, your message may include an order reference and correspondence about that order.',
            'Our hosting provider may process technical information, such as IP addresses and request logs, to deliver and maintain the website. Optional analytics depends on your cookie choice where configured.')),
        ('use','How information is used',(
            'We use enquiry details to respond, discuss an order or trade account and keep a record of the conversation. Where applicable, we use information to take requested steps before a contract, fulfil an order or manage our business relationship.',
            'Vercel hosts the website. When we use Resend to deliver form submissions, Resend processes the information you enter so we can receive and respond to your enquiry.',
            'We keep enquiry details for as long as reasonably needed to handle the enquiry and meet applicable record-keeping obligations. Contact us if you want to ask about a specific enquiry.')),
        ('rights','Your rights and contact options',(
            'Depending on the circumstances, you may ask to access, correct, erase, restrict or receive a copy of personal information, or object to some uses. Email info@217direct.co.uk to make a request.',
            'You can raise a concern with the Information Commissioner’s Office. Use the Cookie policy to manage optional analytics.')),
    ),
    COOKIES: (
        ('cookie-settings','Change your cookie settings',(
            'Use Cookie settings to accept or reject optional analytics. Your choice is saved in this browser. You can revisit it from the footer or clear it in your browser settings.',)),
        ('essential','Remembering your choice',(
            'The site stores your cookie choice so it can respect that preference when you return. Essential technical storage may also be used to operate the site.',)),
        ('analytics','Optional analytics',(
            'If analytics is configured, it starts only after you accept optional analytics. If you reject it, the site still provides its catalogue, contact links and enquiry forms.',
            'Loading a Google map is a separate action. Google receives a request when you choose Load map. You can use the written address or directions link instead.')),
    ),
    TERMS: (
        ('site','Using the website',(
            '217 Direct Ltd provides information to help you compare wholesale electronics and prepare a trade enquiry. Product examples describe types of devices you can ask about.',
            'Images illustrating trade activity may show representative settings. Ask us for the specific model, condition, included items and warranty relevant to your order.')),
        ('enquiries','Enquiries and orders',(
            'A price-list request, contact enquiry or trade account application starts a discussion. Agree the product, quantity, price, payment terms and fulfilment arrangements before you proceed with an order.',
            'Ask for any documentation, warranty or return terms you need to review. Confirm those details against the specific products and terms you agree.')),
        ('company','Company information',(
            f'217 Direct Ltd is registered in England and Wales under company number {COMPANY_NUMBER}. The registered office is {ADDRESS}.',
            'Contact info@217direct.co.uk for questions about this website or the terms for an enquiry.')),
    ),
    ACCESS: (
        ('using','Using this website',(
            'We aim to make it straightforward to browse electronics, move through the main navigation and find contact options with a keyboard or assistive technology.',
            'Use the skip link to move to page content. Your device’s reduced-motion preference limits visual motion. Use your browser controls to zoom or increase text size.')),
        ('contact','Ask for another way to enquire',(
            'If part of the website is difficult to use, call 07346 814352 or email info@217direct.co.uk. Include the page and the task you were trying to complete.',
            'You can ask about products, delivery, collection or a trade account by phone or email.')),
    ),
}

GUIDE_SECTIONS = {
    'buying-wholesale-smartphones': (
        ('model','Confirm the model and variant',(
            'Start with exact models your buyers ask for. Add storage, colour preferences and any network or SIM requirements so a price request covers the right variants.',
            'Keep acceptable alternatives on a separate line. This helps you see which options match the original buying request.')),
        ('compare','Compare the buying details',(
            'Ask what is included with the handset and clarify any product or packaging details relevant to your range. Confirm condition, warranty and availability against each model.',
            'List quantities and any price bands you use. Compare suitable options alongside prices and the applicable terms.')),
        ('send','Send a clear smartphone enquiry',(
            'Group the models, capacity and quantity on separate lines. Include your delivery postcode and any timing requirements you need to discuss.',
            'If you need price information before deciding, request a price list for your shortlist.')),
    ),
    'comparing-wholesale-laptops': (
        ('workload','Describe the expected workload',(
            'Write down the software and tasks the laptop needs to support. Note the screen size, portability and keyboard layout that matter to the buyer.',)),
        ('models','Compare configurations',(
            'Compare processor family, RAM and storage. For MacBooks, include the model family and chip generation if you need a particular configuration.',
            'Identify the minimum requirements and preferences separately. This shows where you can compare an alternative specification.')),
        ('terms','Confirm what comes with each laptop',(
            'Ask about included items, condition and warranty against the exact model. Review quantities, availability and terms before you decide what to buy.',
            'Group laptops and MacBooks on separate lines if you want to compare them in one enquiry.')),
    ),
    'buying-wholesale-gaming': (
        ('platform','Start with the gaming platform',(
            'List the platform, generation and console edition you need. State whether your buyers require a disc drive or a digital-only model.',)),
        ('controllers','Check controller compatibility',(
            'Put controllers on their own line. Include the platform, supported model and connection format you need to check.',
            'If you request consoles and controllers together, include the quantity you need for each so you can compare prices on the same basis.')),
        ('order','Confirm the kit and order terms',(
            'Check what is included, the storage capacity and the product reference. Ask which console or battery documents can be supplied for the model you are buying.',
            'Before you agree to buy, confirm condition, warranty and availability for each item on your list.')),
    ),
}


def reading_content(page, labels):
    is_guide = page.url.startswith(GUIDES) and page.url != GUIDES
    slug = page.url.strip('/').rsplit('/',1)[-1]
    blocks = GUIDE_SECTIONS[slug] if is_guide else SECTIONS.get(page.url,())
    items = [(section_id, headline) for section_id,headline,_ in blocks]
    if page.faqs:
        items.append(('answers','Frequently asked questions'))
    if page.url == GUIDES:
        items.append(('buying-guides','Buying guide library'))
    nav = ''.join(f'<li><a href="#{section_id}">{e(headline)}</a></li>' for section_id,headline in items)
    toc=f'<nav aria-label="On this page" class="reading-nav"><strong>On this page</strong><ul>{nav}</ul></nav>'
    content = []
    for section_id,headline,body in blocks:
        copy=''.join(paragraph(p) for p in body)
        if section_id=='cookie-settings':
            copy+='<a href="#cookie-settings" data-cookie="manage" class="text-link">Open cookie settings</a>'
        if page.url==PRIVACY and section_id=='rights':
            copy+='<p><a href="https://ico.org.uk/make-a-complaint/">Contact the Information Commissioner’s Office</a></p>'
        content.append(f'<section id="{section_id}">{eyebrow(page.label)}{heading("h2",headline)}{copy}</section>')
    if page.faqs:
        content.append(f'<section id="answers">{eyebrow("Help")}{heading("h2","Frequently asked *questions*")}{accordion(page.faqs)}</section>')
    if page.url==GUIDES:
        content.append(f'<section id="buying-guides">{eyebrow("Buying guides")}{heading("h2","Buying guide *library*")}{guides_cards()}</section>')
    if is_guide:
        matched = {'buying-wholesale-smartphones':'smartphones','comparing-wholesale-laptops':'laptops-macbooks','buying-wholesale-gaming':'gaming-consoles-controllers'}
        content.append(f'<div class="actions">{textlink("Explore the category",category_url(matched[slug]))} {textlink("Browse all guides",GUIDES)}</div>')
    return ''.join((
        art_hero(page,labels,compact=True,pattern='grid'),
        f'<div class="section"><div class="shell reading">{toc}<div class="reading-copy">{"".join(content)}</div></div></div>',
        cta('Questions about your order','Speak to our *team*','Call or email 217 Direct if you need help finding the right information.',
            ('Contact 217 Direct',CONTACT),('Browse the ranges',WHOLESALE,'secondary')),
    ))


def utility_content(page, labels):
    return ''.join((art_hero(page,labels,compact=True,pattern='nodes'),
        cta('217 Direct','Find your next *step*','Browse the wholesale ranges or contact 217 Direct for help.',
            ('Browse wholesale ranges',WHOLESALE),('Contact 217 Direct',CONTACT,'secondary'))))


def confirmation_content(page, labels):
    return (f'<section id="enquiry-confirmation" class="confirmation shell" aria-labelledby="confirmation-title">'
            f'<div class="confirmation-panel"><p class="confirmation-status">{icon("check",22)} {e(page.eyebrow)}</p>'
            f'<h1 id="confirmation-title" tabindex="-1">{e(page.h1)}</h1>'
            f'<p class="confirmation-message">{e(page.intro)}</p>'
            f'{actions(*page.actions)}</div></section>')


def reading_pages(Page):
    info=(
        (DELIVERY,'Delivery and returns','Wholesale Delivery and Returns | 217 Direct','Check what to agree for wholesale delivery, collection and returns with 217 Direct. Find the details to share about an order or delivery issue.','Agree *delivery and returns* before you buy','Find the details to confirm for delivery, collection and returns when you discuss a wholesale order.','WebPage'),
        (FAQ,'Frequently asked questions','Trade Electronics FAQs | 217 Direct','Find answers about wholesale electronics, trade prices, accounts, pre-order checks and collection. Contact 217 Direct for help with a specific enquiry.','Get answers before you *order*','Find out what to include in an enquiry and which details to confirm before you order.','WebPage'),
        (GUIDES,'Guides','Wholesale Electronics Buying Guides | 217 Direct','Read 217 Direct buying guides for wholesale smartphones, laptops and gaming consoles. Compare specifications and prepare a trade enquiry for your business.','Plan your next *electronics order*','Use a buying checklist to compare products and ask for the details your customers or team need.','CollectionPage'),
        (PRIVACY,'Privacy policy','Privacy Policy | 217 Direct Ltd','Read how 217 Direct Ltd handles personal details from trade and contact enquiries, why we use this information and how to ask about your privacy rights.','How we use your *information*','See what information 217 Direct uses when you visit the website or get in touch about an enquiry or order.','WebPage'),
        (COOKIES,'Cookie policy','Cookie Settings and Policy | 217 Direct Ltd','Learn how 217 Direct remembers cookie preferences and handles optional analytics. Use the cookie settings to accept, reject or change your choice.','Manage your *cookie choices*','Choose how this browser handles optional analytics on the 217 Direct website.','WebPage'),
        (TERMS,'Terms and conditions','Website Terms and Conditions | 217 Direct Ltd','Read the 217 Direct Ltd website terms and learn which product, pricing, payment and fulfilment details to agree when you place a trade electronics order.','Read our website *terms*','Find out how to use the site and which details to agree before placing a wholesale order.','WebPage'),
        (ACCESS,'Accessibility','Accessibility Statement | 217 Direct Ltd','Find accessibility features on the 217 Direct website and contact us to report a problem or ask for another way to make a wholesale electronics enquiry.','Get help using this *website*','Use the accessibility features on this website or contact us if any part of your buying journey is hard to use.','WebPage'),
    )
    for url,label,meta,desc,h1,intro,type_ in info:
        actions_=(('Cookie settings','#cookie-settings'),('Privacy policy',PRIVACY,'secondary')) if url==COOKIES else (('Contact 217 Direct',CONTACT),)
        yield Page(url,label,meta,desc,label,h1,intro,actions_,reading_content,type_,GENERAL_FAQS if url==FAQ else ())
    guides={
        'buying-wholesale-smartphones':('Wholesale Smartphone Buying Checklist | 217 Direct','Build a wholesale smartphone shortlist by model, storage and network needs. See which details to confirm before requesting trade prices from 217 Direct.','Compare wholesale *smartphones* with a checklist'),
        'comparing-wholesale-laptops':('Wholesale Laptop Buying Guide | 217 Direct','Compare wholesale laptops and MacBooks using workload, memory, storage and model details. Prepare a trade buying list for an enquiry with 217 Direct.','Build a wholesale *laptop* shortlist'),
        'buying-wholesale-gaming':('Wholesale Gaming Buying Guide | 217 Direct','Prepare a buying list for wholesale consoles and controllers. Check platform, edition, contents and compatibility before you request trade prices from us.','Plan a wholesale *gaming* range'),
    }
    for slug,label,tag,_,_,intro in GUIDE_DATA:
        meta,desc,h1=guides[slug]
        yield Page(guide_url(slug),label,meta,desc,tag+' guide',h1,intro,(('Request a price list',PRICE),('View all guides',GUIDES,'secondary')),reading_content,'Article')
    yield Page('/thank-you/','Thank you','Enquiry Sent | 217 Direct',
               'Your enquiry has been sent to 217 Direct. We’ll respond using the contact details you provided. You can continue browsing our wholesale electronics ranges.',
               'Enquiry sent','Thank you for your enquiry',
               'Your enquiry has been sent to 217 Direct. We’ll respond using the contact details you provided.',
               (('Browse wholesale ranges',WHOLESALE),('Back to home','/','secondary')),confirmation_content,noindex=True)
    yield Page('/404/','Page not found','Page Not Found | 217 Direct',
               'The page you were looking for could not be found. Browse the current 217 Direct wholesale electronics catalogue or get help with a trade enquiry and order.',
               'Page unavailable','Find your way back to the *catalogue*',
               'This address is unavailable. Open the wholesale catalogue to find the current electronics ranges.',
               (('Browse wholesale ranges',WHOLESALE),('Back to Home','/','secondary')),utility_content,noindex=True)
