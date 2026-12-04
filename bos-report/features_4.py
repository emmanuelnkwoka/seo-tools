# Master feature inventory, part 4: business page, directory, marketplace, SMS, points, reports.
from featlib import F

# ------------------------------------------------------- public business page ---
F("BPG-01", "bpg", "Profile sections", "VO", ["bpage_sentral", "bpage_nex"],
  "A business page has About, Services, Products, Gallery and Reviews sections with a navigation bar for them.",
  "Give each business a public profile in one page.",
  "A business without a website still needs a place to describe what it does.",
  "Complete the profile and catalogue; the page is generated at /business/<slug>.")
F("BPG-02", "bpg", "Call, visit and share actions", "VO", ["bpage_sentral", "bpage_nex"],
  "The page has Visit Store, Call Now (a telephone link) and Share buttons.",
  "Convert a visitor into a contact or a shopper.",
  "Direct contact is how most Nigerian small-business sales start.",
  "Choose Call Now to dial the business number, Visit Store to open the storefront, or Share.")
F("BPG-03", "bpg", "Services list", "VO", ["bpage_sentral"],
  "The page lists services with one-line descriptions; the sample IT business showed six.",
  "Describe what the business offers beyond products.",
  "Service businesses need to state capabilities rather than list stock.",
  "Add services to the profile; they appear in the Services section.",
  notes="On the second sample page the section read 'No services listed yet', which shows that services are optional.")
F("BPG-04", "bpg", "Products list", "VO", ["bpage_sentral", "bpage_nex"],
  "The page lists products with prices; the second sample showed long specification text for each item.",
  "Show the catalogue on the profile as well as in the store.",
  "Visitors who land on the profile can see what is sold without opening the store.",
  "Products in the catalogue appear automatically.",
  notes="On the IT business page the single product ('Hair braid wig') did not match the business's services, which suggests the profile and catalogue are not curated together.")
F("BPG-05", "bpg", "Photo gallery", "VO", ["bpage_sentral"],
  "A Gallery section exists; the sample page showed 'No photos available yet.'",
  "Show the premises, team or work.",
  "Photos build trust for service businesses.",
  "Not documented. The sample does not show how photos are added.",
  notes="Both sample pages had an empty gallery.")
F("BPG-06", "bpg", "Customer reviews", "VO", ["bpage_sentral"],
  "A Reviews section shows a star breakdown from 5 to 1, a review count, a 'Write a Review' action and 'No reviews yet. Be the first to review!' when empty.",
  "Let customers vouch for the business.",
  "Reviews are a primary trust signal for an unknown business.",
  "A visitor chooses Write a Review and submits a rating and comment.",
  notes="The sample profile had 0 reviews. Whether reviews are verified, moderated, tied to a real order or open to anyone is not documented.")
F("BPG-07", "bpg", "Opening hours", "VO", ["bpage_sentral"],
  "An Opening Hours section exists; the sample showed 'Business hours not provided yet.'",
  "Tell customers when the business is open.",
  "Reduces wasted visits and calls outside hours.",
  "Not documented.",
  notes="The field exists but neither sample had hours set.")
F("BPG-08", "bpg", "Location and directions", "VO", ["bpage_sentral"],
  "A Location section with a Get Directions link is shown, with the address in the contact block.",
  "Help customers find the premises.",
  "Physical visits depend on clear directions.",
  "Enter the address in the profile; the page shows it with a directions link.",
  notes="The map provider and the accuracy of the pin were not verified.")
F("BPG-09", "bpg", "Contact details", "VO", ["bpage_sentral", "bpage_nex"],
  "The page shows the address, a telephone link and an email link.",
  "Make the business reachable.",
  "Customers need a direct route to ask questions.",
  "Enter contact details in the profile.",
  notes="The sample IT page used the developer's own support email and phone.")
F("BPG-10", "bpg", "BosApp promotional banner", "VO", ["bpage_sentral", "bpage_nex"],
  "Every business page carries a banner: 'Grow Your Business with BosApp! Create Invoices/Receipt, Track Expenses & Income, Generate Report, Send Bulk SMS - Signup for Free'.",
  "Turn directory traffic into registrations.",
  "The directory is a customer-acquisition channel for the platform.",
  "Displayed automatically on every profile.",
  notes="The merchant cannot remove or replace the banner.")
F("BPG-11", "bpg", "Default 4.0 rating on directory cards", "VO", ["directory", "bpage_sentral"],
  "Every directory card shows a 4.0 rating, while the profile behind it shows 0 reviews.",
  "Not established. The value appears to be a display default rather than an average.",
  "A rating that is not an average can mislead shoppers.",
  "Rendered automatically.",
  notes="This is a presentation defect: a business with no reviews appears to have a four-star rating. It should not be read as evidence of customer satisfaction.")
F("BPG-12", "bpg", "Business slug and address", "VPD", ["guide", "sitemap"],
  "The public address is /business/<slug>, and the guide refers to it as /business/[slug]. Slugs are listed in the sitemap with last-modified dates.",
  "Give each business a stable, readable address.",
  "Stable addresses can be shared, printed and indexed.",
  "The slug is created during business setup.",
  notes="The sitemap shows about 100 business pages with modification dates from March to December 2026.")
F("BPG-13", "bpg", "Add Your Business entry point", "PV", ["cached", "register"],
  "Cached text of an earlier blog page shows an 'Add Your Business' call to action. The current registration flow creates a business in step 2.",
  "Recruit businesses into the directory.",
  "Directory supply depends on merchant sign-up.",
  "Register and complete business setup; the profile is created.",
  conf="Medium",
  notes="The cached text is from an earlier version of the site; the live pages link to registration instead.")

# ---------------------------------------------------------------- directory ---
F("DIR-01", "dir", "Business listing", "VPD", ["directory"],
  "The directory lists businesses and reported 111 businesses, showing 12 at a time.",
  "Give shoppers a place to discover local businesses.",
  "Discovery is the first step for a business that has no traffic of its own.",
  "Open /business-directory; browse the cards and open a profile.")
F("DIR-02", "dir", "City filter", "VPD", ["directory"],
  "A location filter offers Lagos, Abuja, Port Harcourt, Kano, Ibadan, Enugu, Benin City, Aba, Jos and Ilorin.",
  "Narrow the list to a city.",
  "Shoppers look for businesses near them.",
  "Choose a city; the list updates.",
  notes="The filter list is fixed to ten cities; other cities are not offered as filters.")
F("DIR-03", "dir", "Sorting", "VPD", ["directory"],
  "Sort options are Newest, Name (A-Z), Rating and Popular.",
  "Order the list by a useful criterion.",
  "New businesses and well-rated businesses should be easy to find.",
  "Choose a sort option.",
  notes="'Rating' sorts on the same default 4.0 value (BPG-11), so it may not order meaningfully. How 'Popular' is calculated is not documented.")
F("DIR-04", "dir", "Pagination", "VPD", ["directory"],
  "The list shows 12 businesses and a Load More control adds 12 at a time.",
  "Keep the page fast while allowing access to the full list.",
  "A single page with 111 cards would be slow on mobile data.",
  "Choose Load More to reveal the next 12.")
F("DIR-05", "dir", "Category label", "VO", ["directory", "bpage_nex"],
  "Cards show a category such as Retail Store, Fashion Products, Restaurant, Food & Beverages, General Business / Merchandise, Graphic Designers, Educational Services or Cleaning & Janitor Services.",
  "Tell the visitor what kind of business it is.",
  "Helps a visitor scan a mixed list.",
  "Set the category during business setup.")
F("DIR-06", "dir", "Directory search", "NF", ["directory"],
  "No search box was observed on the directory page; only the city filter and sorting.",
  notes="A text search would help a visitor find a specific business by name.")
F("DIR-07", "dir", "Verified or claimed listings", "NF", ["directory", "bpage_sentral", "advertise"],
  "No verification badge, claim process or business-registration check is described for directory listings.",
  notes="The Sentral IT Solutions profile's company description contains a registration number that conflicts with third-party records (see Section 2), which shows that profile text is not verified.")
F("DIR-08", "dir", "Paid placement and ranking", "PV", ["advertise", "cached"],
  "The advertise page says placements are sold by conversation and that registered businesses are not an audience or reach guarantee. Cached text of an earlier page shows a 'Premium Listing' promotion.",
  "Sell visibility to businesses.",
  "Paid placement is a revenue line for the platform.",
  "Contact BosApp to discuss a placement; format, availability and cost are confirmed before commitment.",
  conf="Medium",
  notes="Whether paid placements affect directory order or search results is not documented.")

# -------------------------------------------------------------- marketplace ---
F("MKT-01", "mkt", "Cross-vendor product listing", "VPD", ["market"],
  "The marketplace listed 440 products from 51 vendors on the access date.",
  "Aggregate products from many vendors in one browsable place.",
  "Shoppers can discover small vendors they would not find individually.",
  "Open /marketplace; browse products and open a product or store.")
F("MKT-02", "mkt", "Goods and Services tabs", "VPD", ["market"],
  "The marketplace has Goods and Services tabs.",
  "Separate physical products from services.",
  "Service listings do not have a price or cart in the same way products do.",
  "Choose a tab to switch the listing.")
F("MKT-03", "mkt", "Sorting", "VPD", ["market"],
  "Sort options are Random (Discover), Newest First, Price Low to High, Price High to Low and Name A to Z.",
  "Order products by price, recency or name.",
  "Price sorting is the most used control in a multi-vendor listing.",
  "Choose a sort option.")
F("MKT-04", "mkt", "Search", "VPD", ["market"],
  "A search box filters the marketplace.",
  "Find a product by keyword across vendors.",
  "Shoppers usually arrive with a product in mind.",
  "Type a keyword; the listing filters.")
F("MKT-05", "mkt", "Product cards with vendor links", "VPD", ["market"],
  "Cards show the category, a featured badge where applicable, the naira price, the vendor name, a link to the product page on the vendor's subdomain and a Visit Store link.",
  "Send the shopper to the vendor's own store to buy.",
  "Keeps the transaction with the vendor while the marketplace provides discovery.",
  "Choose a product to open its page on the vendor subdomain, or choose Visit Store.")
F("MKT-06", "mkt", "Seller-responsibility notice", "VPD", ["market"],
  "A notice tells buyers to confirm stock, delivery fees, timing and payment arrangements directly with the store before paying.",
  "Make clear that the platform does not stand behind the transaction.",
  "Reduces disputes by setting expectations before payment.",
  "Displayed on the marketplace page.",
  notes="This is an explicit disclaimer: BosApp is not the seller, does not hold funds and does not guarantee fulfilment.")
F("MKT-07", "mkt", "Featured products", "VPD", ["market", "prod_pcm"],
  "Some cards carry a Featured badge.",
  "Highlight selected products.",
  "Featured placement can drive sales for the chosen vendor.",
  "Not documented.",
  notes="Whether the badge is paid, manual or automatic is unknown (see PRD-10).")
F("MKT-08", "mkt", "Marketplace cart or checkout", "NF", ["market", "faq"],
  "No cart, checkout or payment on the marketplace itself is described. Each product links to the vendor's own store.",
  notes="There is no cross-vendor basket, which is normal for a directory-style marketplace but limits multi-vendor orders.")
F("MKT-09", "mkt", "Vendor onboarding to the marketplace", "NF", ["market", "guide", "faq"],
  "No setting, opt-in or approval process for listing products in the marketplace is described.",
  notes="It is unclear whether marketplace listing is automatic for every storefront or curated.")
F("MKT-10", "mkt", "Marketplace commission", "NF", ["market", "pricing", "terms"],
  "No commission, transaction fee or revenue share on marketplace sales is described.",
  notes="The pricing page lists only subscription charges and third-party provider fees.")

# --------------------------------------------------------------- bulk SMS ---
F("SMS-01", "sms", "Message type", "VPD", ["guide"],
  "A message is typed as Promotional or Transactional.",
  "Separate marketing messages from service messages.",
  "Different rules and expectations apply to each type.",
  "Open SMS, choose the type, then compose.")
F("SMS-02", "sms", "Sender ID", "VPD", ["guide", "bulksms"],
  "A sender ID can be requested and is shown in the dashboard once approved; a default sender ID is available otherwise.",
  "Show the merchant's own name as the sender.",
  "Recipients are more likely to open a message from a name they recognise.",
  "Request a sender ID in the dashboard; approval is shown there.",
  "The SMS provider (Termii) and the mobile networks.",
  notes="Approval depends on the provider and networks; the criteria and typical wait are not documented.")
F("SMS-03", "sms", "Recipients", "VPD", ["guide", "bulksms"],
  "Recipients can be chosen from the workspace clients or entered as comma-separated numbers.",
  "Send to saved customers or to numbers collected elsewhere.",
  "Avoids retyping numbers and allows one-off lists.",
  "Select clients or paste numbers into the recipient field.",
  "Client records (CLI-01).",
  notes="No saved group or segment is described (CLI-08).")
F("SMS-04", "sms", "Message units", "VPD", ["guide"],
  "One SMS unit covers 160 characters; longer messages use multiple units.",
  "Explain the cost of a message before it is sent.",
  "Prevents surprise deductions for long messages.",
  "Compose the message; the unit count is calculated.",
  notes="Concatenated-message billing rules depend on the provider and are not detailed.")
F("SMS-05", "sms", "Cost preview", "VPD", ["guide", "bulksms"],
  "The send screen reviews the points cost before sending. One SMS unit costs 10 points, and 10 points equal NGN10.",
  "Show the exact cost of a send.",
  "Lets the merchant shorten a message or reduce recipients to fit the balance.",
  "Compose, review the estimated units and cost, then send.")
F("SMS-06", "sms", "Send history and delivery status", "VPD", ["guide"],
  "The history shows total messages, recipients, success and failure rates, per-recipient delivery status and points deducted.",
  "Prove what was sent, to whom, and whether it arrived.",
  "Supports follow-up and dispute resolution.",
  "Open the SMS history and inspect a send.",
  "Delivery reports from the SMS provider.")
F("SMS-07", "sms", "Templates", "VPD", ["bulksms"],
  "The bulk SMS page mentions templates.",
  "Reuse common messages.",
  "Saves time and keeps wording consistent.",
  "Not documented in the guide. The product page mentions templates without detail.",
  notes="Whether templates support placeholders is unknown (SMS-12).")
F("SMS-08", "sms", "Opt-in requirement", "VPD", ["bulksms", "privacy"],
  "The product page and the privacy notice require that promotional messages go only to recipients who have agreed to receive them.",
  "Comply with consent rules for marketing messages.",
  "Protects recipients and the merchant's sender reputation.",
  "The merchant is responsible for sending only to opted-in recipients.",
  notes="No per-client consent field is documented (CLI-14).")
F("SMS-09", "sms", "Delivery dependency", "VPD", ["bulksms"],
  "The product page states that delivery depends on the provider and the recipient network.",
  "Set realistic expectations for delivery.",
  "Not every message will arrive, especially to numbers on a different network or out of coverage.",
  "After sending, check the delivery status in the history.",
  notes="No delivery guarantee or retry policy is documented.")
F("SMS-10", "sms", "Plan SMS allowance", "VPD", ["pricing", "pricingjs"],
  "The plan table lists a monthly SMS allowance: 0 on Free, 5 on Starter, 20 on Business and unlimited on Enterprise.",
  "Bundle a small amount of messaging with each plan.",
  "Gives new merchants a way to try SMS without buying points.",
  "The allowance is shown in the plan table.",
  notes="The guide describes SMS as points-based (10 points per unit) and does not mention a monthly allowance. How the allowance and points interact is unresolved (see Section 17).")
F("SMS-11", "sms", "Scheduled sends", "NF", ["guide", "bulksms"],
  "No scheduling of a message for a future date or time is described.",
  notes="Relevant for holiday and payday campaigns.")
F("SMS-12", "sms", "Personalisation", "NF", ["guide", "bulksms"],
  "No merge fields (name, balance, due date) are described. The homepage example shows a message with a first name, but it is labelled illustrative.",
  notes="Personalised reminders are the main use of transactional SMS.")
F("SMS-13", "sms", "Two-way SMS inbox", "NF", ["guide", "bulksms", "features"],
  "No inbox for replies is described. The homepage example says 'Reply to ask about available sizes', but no reply handling is documented.",
  notes="Replies would go to the merchant's ordinary phone or SIM, not into BosApp.")
F("SMS-14", "sms", "WhatsApp Business messaging", "NF", ["guide", "faq", "privacy", "subproc"],
  "No WhatsApp Business API, template message or broadcast is described. WhatsApp appears only as a sharing and ordering channel through the merchant's own account.",
  notes="No WhatsApp provider is named in the subprocessors list.")
F("SMS-15", "sms", "Email campaigns", "NF", ["guide", "features", "subproc"],
  "No merchant-facing email campaign or mailing list tool is described. Resend is named as the provider for transactional and permitted marketing emails, which is a platform function.",
  notes="A merchant cannot send a bulk email to clients from the documented product.")
F("SMS-16", "sms", "Live chat or in-app messaging", "NF", ["guide", "features", "play", "store_nex"],
  "No chat widget, live chat or in-app conversation with customers is described on the storefront or in the dashboard.",
  notes="Tidio and Smartsupp exist precisely for this (see Section 21).")
F("SMS-17", "sms", "Push notifications", "NF", ["guide", "play", "features"],
  "No push notification to the merchant or to shoppers is described.",
  notes="Not mentioned in the Play listing or the release notes.")

# ------------------------------------------------------------------ points ---
F("PTS-01", "pts", "Points as internal currency", "VPD", ["guide"],
  "One point equals NGN1. The guide gives conversions: 1,000 points = NGN1,000 = 100 SMS units; 5,000 = NGN5,000 = 500; 10,000 = NGN10,000 = 1,000.",
  "Give the platform a single prepaid balance for metered services.",
  "Avoids separate payment flows for SMS and storefront activation.",
  "The balance is shown in the top navigation and can be hovered for the conversion.")
F("PTS-02", "pts", "Welcome bonus", "VPD", ["guide"],
  "New accounts receive 1,000 points (NGN1,000, or 100 SMS units) for reaching 80 percent profile completion.",
  "Let a new merchant try metered services without paying.",
  "Removes the barrier of a zero balance at the start.",
  "Complete the profile to 80 percent; the bonus is credited.",
  "Profile completion (ACC-12).")
F("PTS-03", "pts", "Purchase points", "VPD", ["guide"],
  "Points are purchased from the Points page through Paystack.",
  "Top up the wallet.",
  "Keeps metered services prepaid, which avoids credit risk for the platform.",
  "Open Points, choose Purchase, pick an amount and pay through Paystack.")
F("PTS-04", "pts", "Spend points", "VPD", ["guide"],
  "Points are spent on SMS (10 points per unit) and on the first storefront activation (1,000 points).",
  "Meter the two services that cost the platform money or create a public presence.",
  "Aligns usage with cost.",
  "The cost is shown before the spend is confirmed.")
F("PTS-05", "pts", "Balance in the navigation", "VPD", ["guide"],
  "The points balance and SMS-unit equivalent are shown in the top navigation.",
  "Keep the balance visible.",
  "Prevents failed sends and surprise deductions.",
  "Visible after sign-in from any screen.")
F("PTS-06", "pts", "Points history", "VPD", ["guide"],
  "The Points page has a Purchase section with a history.",
  "Show how the balance was funded and spent.",
  "Supports reconciliation of the wallet.",
  "Open Points and review the history.",
  notes="Whether the history shows spends as well as purchases is not stated.")
F("PTS-07", "pts", "Conversion display", "VPD", ["guide"],
  "Hovering over the balance shows the naira and SMS-unit conversion.",
  "Translate points into familiar units.",
  "Makes the cost of an action understandable before it is taken.",
  "Hover over the balance in the navigation.")
F("PTS-08", "pts", "Points expiry", "NF", ["guide", "terms"],
  "No expiry rule for points is described in the guide or the terms.",
  notes="An expiry rule would be a material term for a prepaid balance.")
F("PTS-09", "pts", "Points transfer", "NF", ["guide"],
  "No transfer of points between accounts is described.")
F("PTS-10", "pts", "Points refund", "NF", ["guide", "terms", "faq"],
  "No refund of purchased points is described, and the terms contain no refund clause.",
  notes="Points are a prepaid balance; the absence of a stated refund rule is a commercial risk for the merchant.")

# ----------------------------------------------------------------- reports ---
F("RPT-01", "rpt", "Revenue report", "VPD", ["guide"],
  "The revenue report shows total income, invoiced amounts and received payments.",
  "Separate what was billed from what was collected.",
  "Shows the gap between invoicing and cash.",
  "Open Reports, choose Revenue, set the date range, and review.")
F("RPT-02", "rpt", "Expense report", "VPD", ["guide"],
  "The expense report breaks expenses down by category.",
  "Show where money goes.",
  "Identifies cost categories that can be reduced.",
  "Open Reports, choose Expense, set the date range, and review.")
F("RPT-03", "rpt", "Client report", "VPD", ["guide"],
  "The client report ranks top clients by revenue and transaction count.",
  "Identify the most valuable customers.",
  "Supports retention and account management.",
  "Open Reports, choose Client, and review the ranking.")
F("RPT-04", "rpt", "Product performance report", "VPD", ["guide"],
  "The product performance report shows best sellers.",
  "Identify which products drive sales.",
  "Supports stocking and merchandising decisions.",
  "Open Reports, choose Product Performance, and review.",
  notes="Because no cost of goods is recorded (INV-09), 'best seller' is by revenue or units, not by margin.")
F("RPT-05", "rpt", "Outstanding invoices report", "VPD", ["guide"],
  "The outstanding invoices report shows unpaid and aged receivables.",
  "See everything owed and how old it is.",
  "Focuses collection effort.",
  "Open Reports, choose Outstanding Invoices, and review.")
F("RPT-06", "rpt", "Date range filters", "VPD", ["guide"],
  "Reports have date range filters.",
  "Scope a report to a period.",
  "Makes figures comparable across periods.",
  "Set the range in the report.")
F("RPT-07", "rpt", "Export to PDF and Excel", "VPD", ["guide"],
  "Reports can be exported to PDF and Excel.",
  "Take data out of the platform for an accountant or a meeting.",
  "Reduces lock-in and supports external analysis.",
  "Choose the export action in a report.",
  notes="This is the only documented bulk data export (see ACC-25).")
F("RPT-08", "rpt", "Charts and graphs", "VPD", ["guide"],
  "Reports include visual charts and graphs.",
  "Make trends visible at a glance.",
  "A chart is faster to read than a table of figures.",
  "Open a report; charts are displayed with the data.")
F("RPT-09", "rpt", "Compare periods", "VPD", ["guide"],
  "Reports can compare periods.",
  "Show change over time.",
  "Answers 'are we doing better than last month?'",
  "Choose the comparison option in a report.",
  notes="Which periods can be compared, and whether the comparison is shown as a chart or a table, is not documented.")
F("RPT-10", "rpt", "Profit and loss statement", "NF", ["guide", "img_dash", "records"],
  "No profit and loss statement is described. The dashboard profit figure is revenue minus expenses.",
  notes="A P&L with cost of goods, gross margin and operating expenses is the basic management report.")
F("RPT-11", "rpt", "Balance sheet and cash flow", "NF", ["guide", "features"],
  "No balance sheet, cash-flow statement or trial balance is described.",
  notes="BosApp is not an accounting system; Zoho Books and Odoo provide these.")
F("RPT-12", "rpt", "Tax summary", "NF", ["guide", "features"],
  "No VAT return, tax summary or tax report is described, although a VAT rate is applied to invoices.",
  notes="A VAT summary is needed for filing; the merchant must calculate it from invoices.")
F("RPT-13", "rpt", "Scheduled reports", "NF", ["guide"],
  "No automatic sending of a report by email on a schedule is described.")
F("RPT-14", "rpt", "Custom report builder", "NF", ["guide"],
  "No custom report, saved view or field selection is described. The report set is fixed at five families.")
F("RPT-15", "rpt", "Live dashboards and alerts", "NF", ["guide", "img_dash"],
  "No real-time dashboard, threshold alert or exception notification is described.",
  notes="The dashboard is a static summary in the published screenshot.")
F("RPT-16", "rpt", "Funnel, cohort or retention analytics", "NF", ["guide"],
  "No conversion funnel, cohort, repeat-purchase or retention analysis is described.",
  notes="The client report ranks by revenue and count, which is not retention analysis.")
