"""Product descriptions, specification notes and unique category questions."""

CONDITION = 'Condition, warranty and availability are confirmed when you enquire.'

DETAILS = {
    'smartphones': {
        'meta':'Wholesale smartphones UK | 217 Direct',
        'description':'Compare wholesale smartphones by model, storage and network status. Ask 217 Direct for trade prices, availability and details for your shortlist.',
        'h1':'Compare wholesale *smartphones* for your range',
        'intro':'Planning a handset order? Compare models, storage options and network requirements, then ask for trade prices for the quantities you need.',
        'examples':(
            ('Models and variants','List the brand, model and version where it matters. Include a product reference if you have one.'),
            ('Storage and connectivity','Specify the storage capacity and any network or SIM requirements.'),
            ('Buying details','Ask what comes with each handset and confirm condition, warranty and availability with your enquiry.')),
        'matrix':(
            ('Phone repair shops','Specify the exact model and the features that matter for a replacement handset.'),
            ('Independent retailers','Outline price bands and which models your buyers usually ask to compare.'),
            ('Online sellers','Ask for precise model references and variant details for your listings.'),
            ('Team buyers','Check network compatibility and the device features needed for work.')),
        'faqs':(
            ('How do I ask about a specific smartphone variant?','Include the model name, storage capacity and preferred colour. Add an exact model number if your order depends on it.'),
            ('Can I ask for phones with a particular network status?','Yes. State the network and SIM requirements when you enquire. Ask for those details against the specific handset you are considering.'),
            ('Which handset condition and warranty apply?',CONDITION),
            ('Can I request different storage capacities together?','You can request a mix. List each capacity with its approximate quantity so you can compare the options separately.')),
    },
    'laptops-macbooks': {
        'meta':'Wholesale laptops and MacBooks UK | 217 Direct',
        'description':'Compare wholesale laptops and MacBooks by screen size, processor, memory and storage. Request trade prices for your shortlist from 217 Direct.',
        'h1':'Source wholesale *laptops* and MacBooks',
        'intro':'Buying for resale or a team? Compare laptops and MacBooks by workload, screen size, memory and storage so you can request prices for a practical shortlist.',
        'examples':(
            ('Size and workload','Specify screen size, portability and any software your buyers need to run.'),
            ('Memory and storage','List the processor family, RAM and storage you need or the minimum you can accept.'),
            ('Keyboard and included items','Ask about keyboard layout and what is included with each device.')),
        'matrix':(
            ('Office teams','Provide the task, device count and minimum specifications for a rollout.'),
            ('Resellers','Name the models or generations and price bands you want to compare.'),
            ('Online sellers','Ask for model and keyboard references you can use in listings.'),
            ('Mixed orders','Group each model by quantity and distinguish essential specifications from preferences.')),
        'faqs':(
            ('Can laptops and MacBooks go on one enquiry?','Yes. Provide separate lines for each model or specification and add the quantity you intend to compare.'),
            ('How should I describe a MacBook requirement?','The model family, screen size, chip generation, memory and storage help distinguish similar configurations.'),
            ('Can I enquire without an exact laptop model?', 'Yes. Give the intended workload, required screen size, RAM and storage, and identify the requirements you can be flexible about.'),
            ('How do I check laptop condition and warranty?',CONDITION),
            ('Can I ask whether a specific keyboard layout is available?','Include the layout, such as UK English, with your required model and specification. Confirm the exact layout with your enquiry.')),
    },
    'tablets': {
        'meta':'Wholesale tablets UK | 217 Direct',
        'description':'Compare wholesale tablets by screen size, operating system, storage and connectivity. Ask 217 Direct for trade prices for the tablets your business needs.',
        'h1':'Find wholesale *tablets* for the job',
        'intro':'Buying tablets for a counter, a team or resale? Narrow your list by screen size, operating system, storage and connectivity before you request prices.',
        'examples':(
            ('Screen and software','Set out the screen size, operating system and applications that matter.'),
            ('Connectivity','Specify Wi-Fi or cellular connectivity and the storage capacity your buyers need.'),
            ('Input and use','Say whether the buyer needs stylus support, a specific app or compatibility with an existing setup.')),
        'matrix':(
            ('Retailers','Compare screen sizes, connectivity and quantities for your range.'),
            ('Business buyers','List the apps, connectivity and rollout priorities for your team.'),
            ('Counter and display use','Explain how the tablet will be used and any connection or mounting needs.'),
            ('Precise model requests','Add the generation, storage and network reference if known.')),
        'faqs':(
            ('How do I request Wi-Fi or cellular tablets?', 'Write the connection type against each line of your buying list. For cellular devices, include the network or SIM requirements you need to check.'),
            ('Can I specify stylus support?', 'Yes. Include the tablet model and the stylus compatibility you require. Ask which items are included with the device.'),
            ('What should I include for a team tablet rollout?', 'List the number of devices, software requirements, connection type and screen size. Include your target date so fulfilment can be discussed.'),
            ('How do I check tablet condition and warranty?',CONDITION)),
    },
    'smart-watches': {
        'meta':'Wholesale smart watches UK | 217 Direct',
        'description':'Compare wholesale smart watches by phone compatibility, size, connectivity and features. Request a trade price list for your order from 217 Direct.',
        'h1':'Compare wholesale *smart watches*',
        'intro':'Buying watches for different phones and buyers? Compare compatible operating systems, sizes and connectivity before you request trade prices.',
        'examples':(
            ('Phone compatibility','Tell us which operating systems the watches need to pair with.'),
            ('Size and fit','Include the watch size or fit preferences important to your customers.'),
            ('Features and connectivity','Ask about GPS, Bluetooth, cellular options and the specific features your buyers need.')),
        'matrix':(
            ('Online sellers','Ask for exact variant and size information for your product listings.'),
            ('Independent retailers','Identify the phone platforms and features your customers ask for.'),
            ('Mixed model orders','Set out requested quantities against each size or connectivity option.'),
            ('Business buyers','Specify compatibility with existing devices and the intended use.')),
        'faqs':(
            ('How do I check which phones a watch supports?', 'Send the watch model and the phone operating system or model it needs to pair with. Request confirmation for that combination.'),
            ('What watch size should I put on the buying list?', 'If a model is available in more than one size, list the size and quantity on separate lines. Include any fit or band preferences.'),
            ('Can I enquire about cellular watches?', 'Yes. Include the connectivity you need and check the exact model and network requirements before agreeing an order.'),
            ('Are watch condition and warranty shown online?',CONDITION)),
    },
    'gaming-consoles-controllers': {
        'meta':'Wholesale gaming consoles UK | 217 Direct',
        'description':'Compare wholesale gaming consoles and controllers by platform, edition and compatibility. Request trade prices and order details from 217 Direct.',
        'h1':'Source wholesale *gaming* devices',
        'intro':'Buying consoles or controllers for a particular platform? Get your edition, storage and compatibility requirements in order before you ask for trade prices.',
        'examples':(
            ('Console platform and edition','Specify the console generation, disc or digital edition and storage capacity.'),
            ('Controllers and compatibility','Give the platform and controller type, including wired or wireless operation if relevant.'),
            ('Items in the box','Ask what is included with the model and which reference identifies the device.')),
        'matrix':(
            ('Game and electronics retailers','Build your list by platform and estimated quantities.'),
            ('Online sellers','Confirm product references, included items and the console edition for your listings.'),
            ('Controller orders','Group controllers by supported model, connection and format.'),
            ('Mixed platform lists','Keep each platform and edition on its own line to make comparisons easier.')),
        'faqs':(
            ('What details should I include for a console?', 'Name the platform, generation and edition. Include storage capacity and whether you need a disc drive.'),
            ('Can I order controllers separately?', 'Ask for controller options separately or alongside consoles. Include compatible platforms and whether you need wired or wireless controllers.'),
            ('Can I request console or battery documentation?', 'Console and battery information is available on request. Include the model and the documentation you need when you enquire.'),
            ('What condition and warranty apply to gaming devices?',CONDITION)),
    },
    'camera-drones': {
        'meta':'Wholesale camera drones UK | 217 Direct',
        'description':'Compare wholesale camera drones by model, camera features and included kit. Ask 217 Direct for trade prices and product information for your buying list.',
        'h1':'Compare wholesale *camera drones*',
        'intro':'Choosing drones for resale or a project? List the camera features, model references and kit contents you need so you can compare trade options.',
        'examples':(
            ('Camera requirements','State the image or video features that matter for the intended use.'),
            ('Model and kit contents','Specify the drone model, controller and any included items you need to check.'),
            ('Product information','Drone and battery information is available on request. Ask about the specific model in your enquiry.')),
        'matrix':(
            ('Retail buyers','Compare model and kit differences so you can decide which options fit your range.'),
            ('Online sellers','Ask for precise model identifiers and included items for your listings.'),
            ('Business users','Describe the use and important camera features before you choose a shortlist.'),
            ('Document requirements','Include relevant product or battery documentation needs in your buying list.')),
        'faqs':(
            ('Can I ask what comes with a camera drone?', 'Yes. Name the model and ask which controller and other items are included with the offered kit.'),
            ('Can I request drone and battery information?', 'Drone and battery information is available on request. Share the model or model family and the document or detail you need.'),
            ('How can I compare two camera drone models?', 'Put each model on its own line. List the features and included items that matter so you can review the differences alongside trade prices.'),
            ('How do I check drone condition and warranty?',CONDITION)),
    },
    'headphones': {
        'meta':'Wholesale headphones UK | 217 Direct',
        'description':'Compare wholesale headphones by fit, connection, microphone and listening features. Request a trade price list from 217 Direct for your buying shortlist.',
        'h1':'Find wholesale *headphones* for your buyers',
        'intro':'Building a headphone range or buying for a team? Compare over-ear, on-ear and in-ear formats, then specify the connection and features buyers need.',
        'examples':(
            ('Fit and format','Compare over-ear, on-ear or in-ear formats for the intended use.'),
            ('Connection','State whether a wired or wireless connection matters and which devices need to connect.'),
            ('Listening and calls','Include microphone and noise-cancelling requirements where they influence the order.')),
        'matrix':(
            ('Retailers','Plan the formats your buyers compare and the price bands you want to cover.'),
            ('Teams and offices','Prioritise call compatibility and microphone requirements.'),
            ('Online sellers','Request model references, colours and included items for product listings.'),
            ('Mixed format orders','List quantities by fit and connection type to compare options separately.')),
        'faqs':(
            ('Can I ask for over-ear and in-ear options together?', 'Yes. List each format and any feature requirements on separate lines, along with approximate quantities.'),
            ('What should I specify for headphones used on calls?', 'Include the device or platform, the required connection and any microphone or noise-cancelling preferences.'),
            ('Can I check noise cancelling for a particular model?', 'Include the exact model where possible and ask about its noise-cancelling and microphone features in the enquiry.'),
            ('Are headphone condition and warranty confirmed?',CONDITION)),
    },
    'gadgets-other-electronics': {
        'meta':'Wholesale gadgets UK | 217 Direct',
        'description':'Source wholesale gadgets and other electronics for specific buyers and uses. Compare device features and request trade prices from 217 Direct.',
        'h1':'Find wholesale *gadgets* for a clear purpose',
        'intro':'Looking for small electronics outside a single category? Describe what the device needs to do, who will use it and the quantities you want to compare.',
        'examples':(
            ('Portable devices','Ask about compact devices such as portable speakers and the connection or format you need.'),
            ('A buying use or model','Describe its intended use, or provide a model reference if you already know it.'),
            ('Range and budget','Give approximate quantities, a price band and any features that influence your buying decision.')),
        'matrix':(
            ('Stores and market traders','Describe your selling space, likely buyer and the product size you can display.'),
            ('Online sellers','Ask for clear model references, compatibility and packaging details.'),
            ('Business buyers','Specify the function, device requirements and how many units you need.'),
            ('Mixed electronics lists','Separate each device requirement so options can be compared on the same basis.')),
        'faqs':(
            ('Can I enquire without a gadget model number?', 'Yes. Describe the intended use, approximate price band and features you need. Add the number of units you want to compare.'),
            ('Can I ask about portable speakers?', 'Yes. Specify the connection, intended use and approximate size you are looking for. Include any exact models you want to compare.'),
            ('How do I ask about a device outside the listed ranges?', 'Include the product name or function and your quantity in an enquiry. The available options can be discussed against those details.'),
            ('Where can I check gadget condition and warranty?',CONDITION)),
    },
}

HUB_FAQS = (
    ('Does 217 Direct list trade prices online?','Trade prices are available on request. Specify your categories and approximate quantities when you request a price list.'),
    ('Can a buying list cover several categories?','Yes. Group your list by category and put the model, variant and quantity on separate lines.'),
    ('How do I compare models when specifications vary?','Include the specifications that affect your buying decision, such as the laptop memory, tablet connectivity or console edition.'),
    ('When are condition, warranty and availability confirmed?',CONDITION),
    ('Can I arrange delivery or collection?','Discuss delivery or collection while agreeing the order. Confirm the address, arrangements and any charges before proceeding.'),
)
