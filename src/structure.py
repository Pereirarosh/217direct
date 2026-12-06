"""Routes, shared catalogue taxonomy and trade workflow."""

WHOLESALE = '/wholesale/'
TRADE = '/trade-account/'
CONTACT = '/contact/'
WHO = '/who-we-supply/'
AREAS = '/areas-we-serve/'
PROCESS = '/how-it-works/'
ABOUT = '/about/'
GUIDES = '/guides/'
FAQ = '/faq/'
DELIVERY = '/delivery-and-returns/'
PRIVACY = '/privacy-policy/'
COOKIES = '/cookie-policy/'
TERMS = '/terms-and-conditions/'
ACCESS = '/accessibility-statement/'

CATEGORIES = (
    ('smartphones', 'Smartphones', 'smartphones', 'Match models, storage and network status.'),
    ('laptops-macbooks', 'Laptops and MacBooks', 'laptops', 'Compare screen size, memory and storage.'),
    ('tablets', 'Tablets', 'tablets', 'Choose a screen size and connectivity.'),
    ('smart-watches', 'Smart watches', 'smart-watches', 'Check phone compatibility and sizing.'),
    ('gaming-consoles-controllers', 'Gaming consoles and controllers', 'gaming', 'Specify the platform, edition and controller type.'),
    ('camera-drones', 'Camera drones', 'camera-drones', 'Confirm the model and what the kit includes.'),
    ('headphones', 'Headphones', 'headphones', 'Compare fit, connection and features.'),
    ('gadgets-other-electronics', 'Gadgets and other electronics', 'portable-speaker', 'Source devices for a specific use or price band.'),
)

AUDIENCES = (
    ('phone-repair-shops','Repair shops','smartphones','Model-specific devices and replacements','Ask about handset model, network status and features that matter when replacing a device.',('smartphones','tablets')),
    ('convenience-stores-market-traders','Stores and market traders','prepared-parcels','Stock for your selling space','Compare quantities and product types for your stall or shop before choosing a buying list.',('headphones','gadgets-other-electronics')),
    ('online-sellers','Online sellers','online-seller','Details for clearer listings','Ask about exact variants, included items and packaging so you can plan listings.',('smart-watches','gaming-consoles-controllers')),
    ('businesses-offices','Businesses','business-buyer','Devices for a team or project','Share the required specifications, quantity and rollout needs for your team.',('laptops-macbooks','tablets')),
)

STEPS = (
    ('Share your buying list','Send categories, model numbers, approximate quantities and your preferred timescale.','application'),
    ('Compare the options','Review suitable models and confirm the specification, condition and availability you need.','buyer-check'),
    ('Agree your order','Confirm quantities, trade prices, warranty, payment terms and fulfilment before proceeding.','stock-shelves'),
    ('Plan delivery or collection','Agree the address or collection arrangements and check how the order will be handed over.','delivery-van'),
)

GUIDE_DATA = (
    ('buying-wholesale-smartphones','A smartphone buying checklist','Smartphones','smartphones','3 min read','Compare network status, storage and model variants before you request trade prices.'),
    ('comparing-wholesale-laptops','Compare laptops for trade','Laptops','laptops','3 min read','Build a shortlist around workload, memory, storage and the devices you need to replace.'),
    ('buying-wholesale-gaming','Plan a gaming buying list','Gaming','gaming','3 min read','Match the platform, console edition and controller compatibility to your buyers.'),
)

def category_url(slug):
    return WHOLESALE + slug + '/'

def audience_url(slug):
    return WHO + slug + '/'

def guide_url(slug):
    return GUIDES + slug + '/'
