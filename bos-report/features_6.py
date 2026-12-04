# Master feature inventory, part 6: public tools, content, support, advertising, integrations, AI, administration.
from featlib import F

# ------------------------------------------------------------ public tools ---
F("TLS-01", "tls", "Invoice generator", "VPD", ["tool_inv", "faq"],
  "A public form collects business name, logo, address, phone and email; customer name, email and billing address; invoice number, issue date and due date; line items with description, quantity and rate; tax rate; payment instructions; notes; footer; and an authorised signature line.",
  "Let anyone produce a professional invoice without an account.",
  "Many small businesses have no invoicing tool at all; this is a free entry point.",
  "Open the generator, complete the fields, choose Download PDF or Print.",
  "A browser; no account.")
F("TLS-02", "tls", "Receipt generator", "VPD", ["tool_rcp", "img_receipt"],
  "The receipt tool offers Sales receipt and Service receipt types, with the same business and customer fields plus receipt number, payment date, products sold, tax rate, payment method, payment reference and payment details.",
  "Produce proof of payment for a cash or transfer sale.",
  "A receipt is the document a customer asks for after paying.",
  "Open the generator, choose the type, complete the fields, download or print.")
F("TLS-03", "tls", "Quotation generator", "VPD", ["tool_quo"],
  "The quotation tool adds quotation number, issue date, valid-until date, job or project title, job site address, scope of work, estimated schedule, labour and materials items, deposit and payment terms and a client acceptance line.",
  "Produce a priced offer for a job.",
  "Service and contract work starts with a quotation.",
  "Open the generator, complete the fields, download or print.")
F("TLS-04", "tls", "In-browser processing", "VPD", ["tool_inv", "tool_rcp", "tool_quo"],
  "The tools state that the document is processed in the browser.",
  "Avoid sending a stranger's business data to a server for a one-off document.",
  "Reduces the privacy cost of trying the tool.",
  "The browser renders the document and the user downloads it.",
  notes="The claim was not independently verified by inspecting network traffic.")
F("TLS-05", "tls", "PDF download and print", "VPD", ["tool_inv", "tool_rcp", "tool_quo"],
  "Each generator offers Download PDF and Print.",
  "Give the user a portable document.",
  "The document must be sendable to a customer.",
  "Choose Download PDF or Print.")
F("TLS-06", "tls", "No account required", "VPD", ["faq", "tool_inv"],
  "The FAQ states that the public invoice, receipt and quotation generators work without an account and that no card is needed.",
  "Remove every barrier to the first document.",
  "A user can see the quality of the output before registering.",
  "Open the tool and use it.")
F("TLS-07", "tls", "Advertisement slots", "VPD", ["tool_inv", "tool_rcp", "tool_quo", "cached"],
  "The tool pages carry advertisement slots.",
  "Monetise the free tools.",
  "Free tools attract search traffic that can be monetised.",
  "Rendered automatically on the tool pages.",
  notes="Cached text of an earlier version of the receipt tool page claimed 'Join thousands of Nigerian businesses using BosApp's free receipt generator', a marketing statement that was not present on the live page.")
F("TLS-08", "tls", "Income-tracking landing page", "VO", ["tool_income"],
  "An older landing page describes income tracking, expense management, visual reports and 'Smart Insights - Get actionable financial recommendations'. Both calls to action link to /nx-admin rather than the login page.",
  "Present the business-records proposition.",
  "It is a marketing page for the dashboard's record-keeping.",
  "The page links to the admin route, which redirects a signed-out visitor to sign-in.",
  notes="The page still points at the admin route, which suggests it predates the current login flow and has not been updated.")
F("TLS-09", "tls", "Saving tool output to an account", "NF", ["tool_inv", "tool_rcp", "tool_quo", "faq"],
  "No way to save a generated document into a BosApp account, or to import it later, is described.",
  notes="The tools are standalone; a user who registers later cannot bring the documents with them.")

# ----------------------------------------------------------------- content ---
F("CNT-01", "cnt", "User guide", "VPD", ["guide"],
  "A single-page guide with thirteen sections: getting started, dashboard, invoices, receipts, clients, products and services, storefront, SMS, points, profile and settings, reports, debt and credit, and storefront management.",
  "Document the product for merchants.",
  "Self-service documentation reduces support load.",
  "Open /guide and read or search the sections.",
  notes="The guide is the most detailed public source on the product and is the basis for much of this report. It has no screenshots in the extracted text and no version date.")
F("CNT-02", "cnt", "Academy", "VPD", ["academy"],
  "The academy page offers self-guided resources with no course enrolment and links to the guide, the invoice tool and the blog.",
  "Provide learning resources.",
  "New merchants need to learn the product and basic business skills.",
  "Open /academy and follow the links.",
  notes="There are no courses, lessons, quizzes or certificates; it is a links page.")
F("CNT-03", "cnt", "Blog", "VPD", ["blog", "sitemap"],
  "Nineteen posts are published in six categories (Business Tips, Business Growth & Strategy, Marketing, Digital Marketing, Business Operations, Business Ideas), dated from November 2025 to November 2026.",
  "Attract search traffic and teach business skills.",
  "Content marketing is a low-cost acquisition channel.",
  "Open /blog and choose a post.",
  notes="The sitemap lists nineteen posts; the blog index showed the same set.")
F("CNT-04", "cnt", "View counts", "VO", ["blog", "cached"],
  "Each post shows a view count. On the access date they ranged from 0 (a provision-store guide) to 1,323 (a WhatsApp marketing guide).",
  "Show popularity.",
  "Social proof and editorial feedback.",
  "Displayed on each post card.",
  notes="The counter is live: a cached copy of one post showed 187 views where the live page showed 321. The counts are low in absolute terms and indicate a modest readership.")
F("CNT-05", "cnt", "Single author", "VO", ["blog"],
  "Every post is attributed to Iniobong Ekot.",
  "Not applicable — an observation about the content operation.",
  "Not applicable.",
  "Not applicable.",
  notes="The same name appears in the sample receipt as the customer and in third-party company records for the developer (see Section 2). A single-author blog is a capacity signal for the content programme.")
F("CNT-06", "cnt", "Marketing resources", "VPD", ["marketing"],
  "A page of general marketing advice: better photos, clear prices, one link, and the blog.",
  "Help merchants market themselves.",
  "Merchants often ask how to get customers.",
  "Open /marketing-resources.",
  notes="No campaign tools, templates or calendars are provided; it is advice only.")
F("CNT-07", "cnt", "FAQ", "VPD", ["faq"],
  "The FAQ answers questions on the free tools, card requirements, store sharing on WhatsApp, delivery, payments, and how to get help.",
  "Answer the most common pre-purchase questions.",
  "Reduces repetitive support enquiries.",
  "Open /faq.")
F("CNT-08", "cnt", "Mentorship, funding, forums and events", "MC", ["terms", "academy"],
  "The terms of service list access to mentorship, learning programs, funding opportunities, community forums and events among the services. The public site shows an academy links page and no forum, mentorship, funding or events section.",
  "Offer a community and growth services layer.",
  "A stated but unevidenced part of the service promise.",
  "Not applicable — no such section was found.",
  notes="The terms describe services that the site does not evidence. A merchant relying on the terms would find no forum or funding programme. This is a gap between the contract and the product.")
F("CNT-09", "cnt", "Help centre", "VPD", ["support", "faq"],
  "A help page lists the support channels: phone, WhatsApp and email.",
  "Give users a single place to find support.",
  "Users need to know how to reach a human.",
  "Open /support.")
F("CNT-10", "cnt", "In-app contextual help", "NF", ["guide", "img_dash"],
  "No tooltips, guided tours, onboarding checklist or contextual help inside the dashboard is described.",
  notes="The profile-completion reward (ACC-12) is the only onboarding mechanism documented.")

# ----------------------------------------------------------------- support ---
F("SUP-01", "sup", "Phone support", "VPD", ["support", "contact", "pricing"],
  "Support is available by phone on +234 703 549 0311, which is also the number on the Play listing and the developer's own website.",
  "Give users a voice channel.",
  "Many users prefer to call when money or records are involved.",
  "Call the number during the stated availability.",
  notes="The number is the developer's general business line, not a dedicated product support line.")
F("SUP-02", "sup", "WhatsApp support", "VPD", ["support", "contact", "guide"],
  "Support is available on WhatsApp at +234 701 833 8771, for messages and calls.",
  "Meet users in the channel they already use.",
  "WhatsApp is the default communication channel for Nigerian small businesses.",
  "Message or call the WhatsApp number.")
F("SUP-03", "sup", "Email support", "VPD", ["support", "contact", "privacy"],
  "Support is available at support@bosapp.ng, with info@bosapp.ng for general enquiries. The Play listing uses support@websentral.net.",
  "Provide a written channel for detailed issues.",
  "Some issues need a written trail.",
  "Email the address and wait for a reply.",
  notes="Two different support addresses are published in different places; the store listing uses the parent company's domain.")
F("SUP-04", "sup", "Contact form", "VPD", ["contact"],
  "A form collects name, phone, email, subject and message.",
  "Route enquiries into a structured queue.",
  "A form is easier to triage than a phone call.",
  "Open /contact, complete the fields and submit.",
  notes="No ticket number, acknowledgement time or tracking is described.")
F("SUP-05", "sup", "Response-time caveat", "VPD", ["support", "faq"],
  "The help centre states: 'Response times may vary. We do not promise round-the-clock or instant support.'",
  "Set expectations.",
  "Avoids commitments the team cannot meet.",
  "Not applicable.",
  notes="An honest statement, and an unusual one. It also means there is no service-level commitment for support.")
F("SUP-06", "sup", "Support hours", "NF", ["support", "contact", "terms"],
  "No support hours, days or time zone are published.",
  notes="The developer's own website advertises 24/7 support for its IT services, which is a different business and should not be read as a BosApp commitment.")
F("SUP-07", "sup", "Service-level agreement", "NF", ["terms", "support", "faq"],
  "The terms contain no SLA, uptime commitment, availability target or support-hours clause.",
  notes="For a product that holds business records, the absence of an availability commitment is material.")
F("SUP-08", "sup", "Status page", "NF", ["sitemap", "support", "pricingsrc"],
  "No status page or incident history was found in the sitemap, the footer links or the support page.",
  notes="A status page is the standard way to communicate outages.")
F("SUP-09", "sup", "Support widget", "VO", ["pricingsrc"],
  "The site footer shows a 'Need a hand getting started?' prompt, which appears to be a support widget.",
  "Offer help at the moment of need.",
  "Reduces friction for new users.",
  "Open the prompt in the footer.",
  notes="The widget's behaviour (chat, callback or link) was not observed.")
F("SUP-10", "sup", "Ticket tracking", "NF", ["support", "contact"],
  "No ticket number, case history or in-app support inbox is described.",
  notes="Users cannot check the status of a request without contacting support again.")

# ------------------------------------------------------------- advertising ---
F("ADS-01", "ads", "AdSense on public pages", "VO", ["pricingsrc", "privacy"],
  "The page head carries a google-adsense-account meta tag (ca-pub-1035756445491922), and the privacy notice names Google AdSense as an optional advertising tool.",
  "Monetise public traffic.",
  "Advertising is a revenue line independent of subscriptions.",
  "Ads are rendered on public pages after consent.")
F("ADS-02", "ads", "Advertisement slot in vendor storefronts", "VO", ["img_store"],
  "The official storefront screenshot shows an ADVERTISEMENT slot inside the product grid.",
  "Monetise merchant storefront traffic.",
  "The platform earns from traffic that the merchant generated.",
  "Rendered automatically in the grid.",
  notes="Whether merchants can remove the slot, and whether it appears on every storefront, was not established. This is a point a merchant should raise before signing up.")
F("ADS-03", "ads", "Consent gating", "VPD", ["privacy", "home"],
  "Advertising trackers from Google and Meta run only after the user accepts, and are excluded from account, administrative, checkout, payment-verification and privacy-request pages.",
  "Keep advertising tracking within consent.",
  "Consent is required for optional tracking.",
  "The consent banner offers Reject optional, Accept optional and Preferences.")
F("ADS-04", "ads", "Advertising placements", "VPD", ["advertise"],
  "The advertise page sells placements by conversation: format, availability and cost are confirmed before commitment. It states that registered businesses are not an audience or reach guarantee.",
  "Sell advertising directly.",
  "Direct advertising is a higher-margin revenue line than programmatic ads.",
  "Contact BosApp; the team confirms format, availability and cost.")
F("ADS-05", "ads", "Premium listing", "PV", ["cached"],
  "Cached text of an earlier blog page shows a 'PREMIUM LISTING - Boost Your Business Visibility' promotion with a call to action.",
  "Sell enhanced visibility to businesses.",
  "A paid listing is a natural directory revenue line.",
  "Not documented on the live site.",
  conf="Low",
  notes="Only the cached text of an earlier site version shows this; the live advertise page does not mention a premium listing.")
F("ADS-06", "ads", "Revenue share with vendors", "NF", ["advertise", "terms", "pricing"],
  "No revenue share, commission or payment to vendors for advertising shown on their storefronts is described.",
  notes="Merchants generate the traffic that the platform monetises through the storefront advertisement slot.")

# ------------------------------------------------------------ integrations ---
F("INT-01", "int", "Public API", "NF", ["robots", "pricingsrc", "guide", "subproc"],
  "No public API documentation, developer portal, API key management or endpoint reference was found. An /api/ path exists and is disallowed in robots.txt.",
  "Let other systems read and write BosApp data.",
  "An API is what makes a platform extensible and embeddable.",
  "Not applicable.",
  notes="The absence of a documented API is the main reason the product cannot be integrated into an existing business stack.")
F("INT-02", "int", "Webhooks", "NF", ["guide", "subproc", "pricingsrc"],
  "No webhook or event subscription is described.",
  notes="Without webhooks, an external system cannot react to a new order, invoice or payment.")
F("INT-03", "int", "App marketplace", "NF", ["guide", "features", "sitemap"],
  "No third-party app directory, add-on store or extension mechanism is described.",
  notes="Loyverse, Shopify, HubSpot and Odoo all operate app marketplaces.")
F("INT-04", "int", "Accounting integrations", "NF", ["guide", "features", "subproc"],
  "No connection to an accounting package, tax platform or accountant access is described.",
  notes="Report export to Excel (RPT-07) is the only documented route to an accountant.")
F("INT-05", "int", "Logistics integrations", "NF", ["faq", "guide", "features", "subproc"],
  "No courier, delivery or logistics integration is described. The FAQ states that delivery is not handled and must be arranged with the seller.",
  notes="Bumpa describes logistics API integrations (Shipbubble, FEZ) in its support material.")
F("INT-06", "int", "Payment gateway integrations", "PV", ["faq", "privacy", "subproc"],
  "Paystack and Flutterwave are named as providers for configured payment and billing flows, and Paystack is named for points purchases. No integration list, supported methods or setup guide was found.",
  "Connect the platform to Nigerian payment providers.",
  "Online payment is expected by a growing share of customers.",
  "Not documented.",
  conf="Medium")
F("INT-07", "int", "SMS gateway", "VPD", ["subproc", "privacy"],
  "Termii is named as the SMS provider for recipients, message content and delivery information.",
  "Send SMS through a Nigerian gateway.",
  "Local gateways understand local routing and sender-ID rules.",
  "Configured by the platform, not by the merchant.")
F("INT-08", "int", "Email provider", "VPD", ["subproc", "privacy"],
  "Resend is named as the provider for transactional and permitted marketing emails.",
  "Send account and notification email.",
  "Reliable email delivery is needed for password resets and confirmations.",
  "Configured by the platform.")
F("INT-09", "int", "Media storage", "VO", ["subproc", "store_nex", "prod_solar"],
  "Cloudinary is named as the media provider, and product and banner images are served from a Cloudinary account whose folder names are bosapp/products, store-banners, store-logos, smeportal and ictmasterclass.",
  "Store and deliver product images at scale.",
  "Images are heavy; a CDN keeps storefronts fast.",
  "Configured by the platform.",
  notes="The older folder names (smeportal, ictmasterclass) show that the platform evolved from earlier products.")
F("INT-10", "int", "AI provider", "VPD", ["subproc", "privacy"],
  "OpenAI is named as the provider that receives business or product descriptions submitted to AI copy tools.",
  "Generate marketing copy for merchants.",
  "Writing product descriptions is a barrier for many merchants.",
  "The merchant requests the feature; the description is sent to the provider.",
  notes="See AI-01 for the feature itself.")
F("INT-11", "int", "Advertising trackers", "VPD", ["privacy", "pricingsrc"],
  "Google AdSense and Meta Pixel are named as optional advertising tools that run only after consent.",
  "Measure and serve advertising.",
  "Advertising needs tracking to be measured.",
  "Loaded after consent.")
F("INT-12", "int", "Hosting", "VO", ["pricingsrc", "subproc"],
  "The page source carries a Vercel deployment identifier (dpl_8GSpY3qj9QLQLJ2TDjQYKJ9FAvc5). The subprocessors page says hosting, database, backups and support access involve providers whose identities must be confirmed against the active deployment.",
  "Host the application.",
  "Hosting choice affects availability, latency and data location.",
  "Configured by the platform.",
  notes="The vendor does not name its hosting or database provider in its public list, even though the page source points to Vercel. This is a transparency gap.")
F("INT-13", "int", "Web analytics", "VO", ["pricingsrc"],
  "The page source loads a Vercel Analytics module.",
  "Measure site usage.",
  "Product decisions need usage data.",
  "Configured by the platform.",
  notes="No merchant-facing analytics are described (STF-27).")
F("INT-14", "int", "Report export", "VPD", ["guide"],
  "Reports export to PDF and Excel.",
  "Move data out for external use.",
  "The only documented bulk data exit.",
  "Choose the export action in a report.")
F("INT-15", "int", "Data import", "NF", ["guide", "features", "faq"],
  "No import of clients, products, invoices or opening balances from a file or another system is described.",
  notes="This makes migration into BosApp a manual, item-by-item task.")
F("INT-16", "int", "Automation connectors", "NF", ["guide", "features", "sitemap"],
  "No connection to automation services such as Zapier or Make is described.",
  notes="See Section 15 for the automation assessment.")

# ---------------------------------------------------------------------- AI ---
F("AI-01", "ai", "AI copy generation", "PV", ["privacy", "subproc"],
  "The privacy notice states that business or product descriptions are sent to OpenAI when the AI copy feature is requested. The subprocessors page repeats this. No screen, menu item or workflow for the feature is documented in the guide.",
  "Generate a business or product description from a short prompt.",
  "Writing descriptions is the most common bottleneck when listing products.",
  "Not documented. The privacy notice implies a request action in the product.",
  conf="Medium",
  notes="The data flow is documented; the user interface is not. A merchant should assume that description text leaves the platform when this feature is used.")
F("AI-02", "ai", "AI in reports or insights", "NF", ["guide", "features", "privacy"],
  "No AI-generated insight, forecast, anomaly detection or natural-language query is described in the reporting or dashboard documentation.",
  notes="The 'Smart Insights' claim on the income landing page is the only adjacent statement (AI-04).")
F("AI-03", "ai", "Customer-facing AI assistant", "NF", ["guide", "features", "play", "store_nex"],
  "No chatbot, virtual assistant or AI reply suggestion for customer conversations is described.",
  notes="Tidio and Smartsupp are built around this capability.")
F("AI-04", "ai", "Smart Insights", "MC", ["tool_income"],
  "An older landing page promises 'Smart Insights - Get actionable financial recommendations'. No recommendation feature is described anywhere else, and the page's own calls to action lead to the sign-in route.",
  "Turn records into recommendations.",
  "A stated benefit that is not evidenced.",
  "Not applicable.",
  notes="Treated as a marketing claim: the page is a landing page, not product documentation, and no supporting description exists.")

# ---------------------------------------------------------- administration ---
F("ADM-01", "adm", "Vendor admin route /nx-admin", "IA", ["robots", "tool_income"],
  "robots.txt disallows /nx-admin, and the income landing page links to it. The route is presumably the signed-in application. It was not requested.",
  "Host the merchant application.",
  "Not applicable.",
  "Not applicable.",
  notes="INACCESSIBLE by research rule: the path is disallowed for crawlers and requires authentication. Nothing in this report is based on its contents.")
F("ADM-02", "adm", "Vendor admin route /bk-admin", "IA", ["robots"],
  "robots.txt disallows /bk-admin. Its purpose is not stated publicly; the name suggests a back-office or administrative console. It was not requested.",
  "Not established.",
  "Not applicable.",
  "Not applicable.",
  notes="INACCESSIBLE by research rule. The existence of a second administrative route is noted because it is relevant to the platform's operational maturity.")
F("ADM-03", "adm", "API route /api/", "IA", ["robots", "pricingjs"],
  "robots.txt disallows /api/. The pricing page's own script calls /api/subscriptions/plans. The route was not requested.",
  "Serve the application's data to its own front end.",
  "Not applicable.",
  "Not applicable.",
  notes="INACCESSIBLE by research rule. The plan data shape was read from the public page script instead.")
F("ADM-04", "adm", "Tenant restrictions", "VPD", ["privacy", "dpa"],
  "The privacy notice and the data-processing terms both state that BosApp applies tenant restrictions so that one business cannot see another's data.",
  "Isolate each merchant's data.",
  "Multi-tenant isolation is the core security property of a business platform.",
  "Applied by the platform.",
  notes="A stated control; no independent verification is published (PRV-10).")
F("ADM-05", "adm", "Support access controls", "PV", ["subproc"],
  "The subprocessors page says that hosting, database, backups and support access involve service providers whose entities and agreements must be confirmed.",
  "Limit and audit staff access to merchant data.",
  "Support staff often need access to customer data; that access must be controlled.",
  "Not documented.",
  conf="Low",
  notes="No support-access policy, logging or approval process is published.")
F("ADM-06", "adm", "Vendor onboarding review", "NF", ["register", "terms", "market", "directory"],
  "No review, approval or verification of businesses at sign-up is described. Registration creates a business in two steps.",
  "Keep fraudulent or prohibited businesses off the platform.",
  "A marketplace and directory need trust controls.",
  "Not documented.",
  notes="The terms allow suspension or termination without prior notice (ADM-08), which is the only stated control.")
F("ADM-07", "adm", "Content moderation", "NF", ["market", "directory", "terms"],
  "No moderation process for product listings, business profiles or reviews is described.",
  "Keep listings lawful and accurate.",
  "Unmoderated listings create legal and trust risk.",
  "Not documented.",
  notes="The sample product listings contained copied marketplace text and third-party-format SKUs, which suggests that content is not reviewed for originality.")
F("ADM-08", "adm", "Account suspension and termination", "VPD", ["terms"],
  "The terms state that BosApp may suspend or terminate an account without prior notice or liability, for any reason whatsoever.",
  "Give the platform broad enforcement powers.",
  "Protects the vendor but leaves merchants with no notice or appeal process.",
  "Applied by the platform.",
  notes="No appeal route, cure period or data-return process after termination is described in the terms; the data-processing terms address return or deletion on termination in general terms.")
