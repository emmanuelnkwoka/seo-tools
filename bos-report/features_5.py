# Master feature inventory, part 5: staff, subscription, privacy, mobile.
from featlib import F

# -------------------------------------------------------------- staff / HR ---
F("HR-01", "hr", "User seats", "VPD", ["pricing", "pricingjs"],
  "Plans allow 1 user (Free), 1 (Starter), 2 (Business) and unlimited users (Enterprise).",
  "Scale access with the subscription.",
  "A growing team needs more than one sign-in.",
  "The seat limit is shown in the plan table.",
  notes="How additional users are invited, and whether they share one login or have their own, is not documented.")
F("HR-02", "hr", "Team features", "PV", ["operations"],
  "The business-operations page tells the merchant to review user allowances and team features before adding staff to the plan.",
  "Signal that the platform can support more than one person.",
  "A team needs shared access to clients, products and documents.",
  "Not documented. No team screen, invitation flow or member list is described.",
  conf="Low",
  notes="This sentence is the only public reference to team capability.")
F("HR-03", "hr", "Payroll tools", "PV", ["pricing", "pricingjs", "cached"],
  "The plan table lists 'Payroll tools' for the Business and Enterprise plans, and cached text of an earlier site version mentions running payroll. No payroll workflow, pay run, payslip or statutory deduction is documented.",
  "Pay staff from the same platform.",
  "Payroll is a recurring, high-stakes task for any business with employees.",
  "Not documented.",
  conf="Low",
  notes="The plan flag is real (hasPayroll in the plan data); the capability behind it is unverified. A merchant should not assume a working payroll module on the strength of the plan table.")
F("HR-04", "hr", "Staff roles and permissions", "NF", ["guide", "operations", "pricing"],
  "No role, permission, cashier, manager or read-only access level is described.",
  notes="Without roles, every user who can sign in can presumably see and change everything.")
F("HR-05", "hr", "Attendance and time tracking", "NF", ["guide", "features", "play"],
  "No clock-in, shift, timesheet or attendance feature is described.",
  notes="Loyverse describes clock-in and automatic work-hour calculation.")
F("HR-06", "hr", "Payslips and statutory deductions", "NF", ["guide", "pricing", "features"],
  "No payslip, salary structure, pension, tax or other statutory deduction is described.",
  notes="Nigerian payroll involves PAYE, pension and other statutory deductions that a 'payroll tools' flag would need to address.")
F("HR-07", "hr", "Staff activity log", "NF", ["guide", "privacy", "operations"],
  "No audit log of who created or changed a record is described for merchants. The privacy notice mentions security logs as technical data held by the platform.",
  notes="An audit trail matters when several people record sales and payments.")
F("HR-08", "hr", "Sales commission tracking", "NF", ["guide", "features"],
  "No commission, sales-by-staff or performance target is described.",
  notes="Moniebook describes staff performance reporting; Loyverse tracks sales by employee.")

# ----------------------------------------------------------- subscription ---
F("SUB-01", "sub", "Four plans", "VPD", ["pricing", "pricingjs"],
  "The plans are Free (NGN0), Starter (NGN3,000 per month), Business (NGN5,000 per month) and Enterprise (NGN25,000 per month).",
  "Offer a low entry price and a clear ladder.",
  "A merchant can start at no cost and upgrade as volume grows.",
  "The pricing page displays the plans after loading them from the plan service.",
  notes="Monthly amounts were read from the rendered page on 4 December 2026.")
F("SUB-02", "sub", "Plan limits", "VPD", ["pricing", "pricingjs"],
  "Limits cover users, products, invoices per month, receipts per month, storage in gigabytes and SMS per month.",
  "Meter the resources that cost the platform money.",
  "Creates predictable upgrade points.",
  "The plan table lists each limit; a value of -1 is shown as Unlimited.",
  notes="How the product behaves at a limit (block, warn or charge) is not documented.")
F("SUB-03", "sub", "Storefront flag", "VPD", ["pricing", "pricingjs"],
  "The online storefront is listed on all four plans.",
  "Make the shop the universal entry point.",
  "Every merchant can publish a catalogue, which is the platform's main differentiator.",
  "The hasStorefront flag is true for every plan; activation still costs 1,000 points the first time.")
F("SUB-04", "sub", "Inventory flag", "VPD", ["pricing", "pricingjs"],
  "Inventory management is listed on Business and Enterprise only.",
  "Reserve stock control for higher tiers.",
  "Gives a functional reason to upgrade from Starter to Business.",
  "The hasInventory flag is true for Business and Enterprise.")
F("SUB-05", "sub", "Payroll flag", "VPD", ["pricing", "pricingjs"],
  "Payroll tools are listed on Business and Enterprise.",
  "Add a second upgrade reason at the Business tier.",
  "Merchants with staff may upgrade for payroll.",
  "The hasPayroll flag is true for Business and Enterprise.",
  notes="The flag is verified; the capability is not (HR-03).")
F("SUB-06", "sub", "Custom domain flag", "VPD", ["pricing", "pricingjs"],
  "A custom domain is listed on Enterprise only.",
  "Hold a branding feature for the top tier.",
  "Merchants who want their own domain must take the highest plan.",
  "The hasCustomDomain flag is true for Enterprise.")
F("SUB-07", "sub", "Thirty-day trial", "VPD", ["pricing", "pricingjs"],
  "The pricing page states: 'Current signup trial: 30 days. Account creation starts on the Free plan with trial status.'",
  "Let a merchant use the product before choosing a plan.",
  "Reduces the risk of signing up for a paid plan blind.",
  "Register; the account starts on Free with trial status; the dashboard shows the end date.",
  notes="The trial duration comes from the plan service (trialDuration), so it can change without a page edit.")
F("SUB-08", "sub", "No card and no automatic charge", "VPD", ["pricing", "register"],
  "The pricing page states that the account is created without entering payment card details and that no automatic payment is taken during signup.",
  "Remove the fear of an unexpected charge.",
  "Many Nigerian users are reluctant to store a card for a trial.",
  "Register without a card; no charge occurs.",
  notes="The client script repeats: 'No automatic payment is taken during signup.'")
F("SUB-09", "sub", "Trial end behaviour", "VPD", ["pricing"],
  "When the trial ends, trial access ends and features may be restricted until an available plan is selected.",
  "Convert trial users to a plan.",
  "The restriction is the commercial mechanism for conversion.",
  "The dashboard shows the end date and the available options before the trial ends.",
  notes="Which features are restricted, and whether data becomes read-only, is not documented.")
F("SUB-10", "sub", "Contact-based upgrade", "VPD", ["pricing", "pricingjs"],
  "Paid plans are discussed through the contact form with the plan preselected; there is no self-service checkout.",
  "Qualify the merchant and agree payment terms before activation.",
  "Allows manual payment methods (transfer, POS) that a card checkout cannot cover.",
  "Choose 'Discuss this plan'; the contact form opens with ?plan=<planId>.",
  notes="This adds a human step to every upgrade and is a scaling constraint for the vendor.")
F("SUB-11", "sub", "Annual billing", "PV", ["pricing", "pricingjs", "pricingsrc"],
  "The pricing page has a Monthly and Annual toggle. The client script reads price.yearly for the Annual view and labels it 'the full yearly subscription total'. The annual amounts were not obtained.",
  "Reward a longer commitment.",
  "Annual billing improves cash flow and retention for the vendor.",
  "Choose Annual on the pricing page to see yearly totals.",
  conf="Medium",
  notes="INACCESSIBLE under the research rules: the amounts are produced by the page's own script from an API path that robots.txt disallows, and the research did not request it. The toggle's existence and the yearly field are verified from the page script.")
F("SUB-12", "sub", "Storage quota", "VPD", ["pricing", "pricingjs"],
  "Storage is 2 GB on Free, 1 GB on Starter, 5 GB on Business and 200 GB on Enterprise.",
  "Cap the media and document storage the platform must host.",
  "Images are the largest storage consumer for a storefront merchant.",
  "The limit is shown in the plan table.",
  notes="Anomaly: the Free plan has twice the storage of Starter. This looks like a configuration error and should be confirmed with the vendor before being relied on.")
F("SUB-13", "sub", "Unlimited quantities on Enterprise", "VPD", ["pricing", "pricingjs"],
  "Enterprise lists unlimited users, products, invoices, receipts and SMS, with 200 GB of storage.",
  "Remove metering for the largest customers.",
  "A high-volume merchant should not hit a ceiling.",
  "A limit of -1 is rendered as Unlimited.",
  notes="'Unlimited' is a plan label; fair-use limits are not documented.")
F("SUB-14", "sub", "Self-service billing", "NF", ["pricing", "faq", "register"],
  "No card-on-file, in-app upgrade, invoice for the subscription or billing history is described.",
  notes="All paid conversions appear to pass through a conversation.")
F("SUB-15", "sub", "Plan downgrade", "NF", ["pricing", "terms"],
  "No downgrade process is described, and the terms do not address what happens to data that exceeds a lower plan's limits.")
F("SUB-16", "sub", "Refund policy", "NF", ["terms", "faq", "pricing"],
  "The terms of service contain no refund, cancellation or cooling-off clause.",
  notes="The absence of a refund clause is a commercial risk for merchants and a trust gap for the vendor.")
F("SUB-17", "sub", "Price change policy", "VPD", ["terms"],
  "The terms state that fees may change at any time and take effect on posting.",
  "Reserve the right to change prices.",
  "Protects the vendor from rising costs.",
  "Changes are posted on the site.",
  notes="No notice period is promised.")
F("SUB-18", "sub", "Plan service", "VO", ["pricingjs", "pricingsrc"],
  "The pricing page loads plans from /api/subscriptions/plans and reads price.monthly, price.yearly, the limits object, the plan flags, planId, name, description and trialDuration. If the request fails it shows 'We couldn't load current prices' with Try again and Ask about pricing actions.",
  "Keep prices and limits in one place that the site and the product both read.",
  "Allows the vendor to change plans without redeploying the marketing site.",
  "The page script runs on load and whenever Try again is pressed.",
  notes="The route is under /api/, which robots.txt disallows for crawlers. The research read the page script, not the API.")

# ----------------------------------------------------------------- privacy ---
F("PRV-01", "prv", "Privacy notice and controller", "VPD", ["privacy"],
  "The notice names BosApp, support@bosapp.ng and Abuja as the controller contact, and describes the data categories and lawful bases.",
  "Meet the transparency obligation.",
  "Users and shoppers need to know who holds their data and why.",
  "Published at /privacy; linked from every page footer and from the store footer.")
F("PRV-02", "prv", "Vendor as controller", "VPD", ["privacy", "dpa"],
  "For vendor customer records, orders and campaigns, the vendor determines the purpose and BosApp processes the data. The notice adds that hosting a store does not remove BosApp's responsibility for its own processing.",
  "Allocate responsibility correctly in a two-party arrangement.",
  "Clarifies who answers a shopper's request about an order.",
  "A shopper contacts the vendor or uses the privacy request form; BosApp coordinates.",
  "The vendor data-processing terms (PRV-03).")
F("PRV-03", "prv", "Vendor data-processing terms", "VPD", ["dpa"],
  "The terms set out the vendor's purposes, BosApp's obligations (technical and organisational measures, confidentiality, tenant restrictions), incident notice without undue delay, and return or deletion on termination.",
  "Contractually bind the processor role.",
  "Gives vendors a published basis for their own compliance.",
  "Published at /data-processing.",
  notes="The page states that a signed agreement with the correct legal entities may be required and does not represent that an individual contract has been signed.")
F("PRV-04", "prv", "Named subprocessors", "VPD", ["subproc", "privacy"],
  "The list names Cloudinary (media), Resend (email), Termii (SMS), Paystack or Flutterwave (payment and billing flows), OpenAI (AI copy tools) and Google AdSense and Meta (advertising after consent).",
  "Disclose who else handles the data.",
  "Supports vendor due diligence and data-transfer assessment.",
  "Published at /subprocessors.",
  notes="Hosting, database, backups and support access are said to involve providers whose legal entities, regions and agreements must be confirmed against the active deployment.")
F("PRV-05", "prv", "Lawful bases", "VPD", ["privacy"],
  "The notice lists contract, legal obligation, legitimate interests (security and fraud) and consent (optional marketing and advertising tracking).",
  "State the legal ground for each processing purpose.",
  "Required for a compliant privacy notice.",
  "Published in the notice.")
F("PRV-06", "prv", "Marketing opt-in defaults", "VPD", ["privacy"],
  "Email and SMS marketing are off by default for new accounts; existing contacts are not automatically opted in; a preferences page and unsubscribe links are provided.",
  "Prevent accidental consent.",
  "Protects recipients and the merchant's sender reputation.",
  "Preferences are managed at /privacy/communications.",
  "A signed-in account (ACC-22).")
F("PRV-07", "prv", "Cookie consent", "VPD", ["privacy", "home"],
  "Optional Google AdSense and Meta Pixel tracking runs only after consent and is excluded from account, administrative, checkout, payment-verification and privacy-request pages.",
  "Keep optional tracking off until consent.",
  "Meets consent requirements and limits tracking on sensitive pages.",
  "The banner offers Reject optional, Accept optional and Preferences.",
  notes="The notice says choices may need to be set separately on different store domains, so a choice on www may not carry to a vendor subdomain.")
F("PRV-08", "prv", "Retention rules", "VPD", ["privacy", "delete"],
  "Retention depends on purpose and legal, accounting, fraud and security duties. Account closure does not automatically erase records that must be retained; deletion is reviewed by category; unconfirmed requests are removed after 7 days; unsubscribe links expire after one year; there is no blanket deletion of financial records.",
  "Retain what the law requires and delete what it does not.",
  "Balances the deletion right against tax and accounting obligations.",
  "Described in the notice and on the deletion page.",
  notes="The notice states explicitly that it does not promise every copy will be deleted within a fixed 90-day period.")
F("PRV-09", "prv", "Security statement", "VPD", ["privacy"],
  "The notice describes password hashing, access checks, tenant restrictions and minimising the information returned by APIs.",
  "State the security measures at a high level.",
  "Gives users and vendors a basis for trust without disclosing detail.",
  "Published in the notice.",
  notes="No technical detail, penetration test, audit report or certification is published.")
F("PRV-10", "prv", "No certification claimed", "VPD", ["privacy"],
  "The notice states: 'We do not claim a security certification or independent audit unless separately documented.'",
  "Avoid overstating security assurance.",
  "An honest statement is better than an unsupported claim.",
  "Published in the notice.",
  notes="No ISO 27001, SOC 2, PCI DSS or NDPC registration is claimed anywhere in the materials reviewed.")
F("PRV-11", "prv", "International transfers", "VPD", ["privacy", "subproc"],
  "The notice says providers may process data outside Nigeria and makes no representation of certification or NDPC approval.",
  "Disclose cross-border processing.",
  "Required where cloud providers operate abroad.",
  "Published in the notice.",
  notes="No transfer mechanism (standard clauses, adequacy) is named.")
F("PRV-12", "prv", "Data-subject rights", "VPD", ["privacy", "privreq"],
  "The rights are access, correction, deletion, portability, restriction and objection, with an aim to review verified requests within 30 days.",
  "Give people a route to exercise their rights.",
  "Required under the Nigeria Data Protection Act 2023.",
  "Submit the privacy request form (ACC-23).")
F("PRV-13", "prv", "Regulatory complaint route", "VPD", ["privacy"],
  "The notice points to the Nigeria Data Protection Commission as a complaint route.",
  "Tell people where to escalate.",
  "Compliant notices name the regulator.",
  "Published in the notice.")
F("PRV-14", "prv", "Per-store privacy notice", "VO", ["store_privacy"],
  "Each storefront has its own privacy page that names the vendor, gives the vendor's contact details and links to a privacy request form pre-filled with the store.",
  "Give shoppers a store-specific explanation.",
  "The shopper's relationship is with the vendor, so the notice should say so.",
  "Open the store's privacy link in the footer.")
F("PRV-15", "prv", "Age restriction", "VPD", ["terms", "privacy"],
  "The terms require users to be 18 or older, and the notice says vendor accounts are intended for adults.",
  "Keep the service to adults.",
  "Reduces the risk of processing children's data.",
  "Stated in the terms and the notice.",
  notes="No age-verification mechanism is described.")
F("PRV-16", "prv", "Children's data policy", "PV", ["privacy"],
  "The notice says vendor accounts are intended for adults but does not describe a children's data policy or a process for data about minors held in a vendor's customer list.",
  "Address data about minors.",
  "A merchant may hold records for customers who are minors.",
  "Not documented.",
  conf="Low")
F("PRV-17", "prv", "Breach notification", "PV", ["dpa", "privacy"],
  "The vendor data-processing terms require incident notice to vendors without undue delay. No user-facing breach notification policy or contact is published.",
  "Tell affected people when something goes wrong.",
  "Breach notification is a legal and trust obligation.",
  "Not documented for end users.",
  conf="Medium")
F("PRV-18", "prv", "Impact assessments", "VPD", ["privacy"],
  "The notice says data protection impact assessments are carried out where processing is high risk.",
  "Assess risky processing.",
  "A stated commitment to DPIAs supports accountability.",
  "Published in the notice.",
  notes="No DPIA summary is published.")

# ------------------------------------------------------------------ mobile ---
F("MOB-01", "mob", "Native Android app", "VPD", ["play", "home"],
  "BosApp is published on Google Play as com.bosapp.mobile in the Business category. The homepage leads with 'BosApp for Android - Your business. In your pocket.' and a Google Play link.",
  "Give merchants a phone application for everyday tasks.",
  "Most Nigerian small-business owners work primarily from a phone.",
  "Install from Google Play and sign in with the account credentials.",
  "An Android device and a BosApp account.",
  notes="VERIFIED that the listing exists and is published by the developer. The app was not installed or signed into during this audit.")
F("MOB-02", "mob", "Android feature claims", "VPD", ["play"],
  "The store listing describes online store creation and management, inventory monitoring, sales and order tracking, invoices and receipts, customer records, expense tracking, sales and business summaries, shareable product information, secure account access and mobile access.",
  "Present the product's scope to prospective users.",
  "The listing is the first thing a prospective user reads.",
  "Not applicable — this is a description rather than a workflow.",
  notes="These are the developer's own statements. They were not tested. They are consistent with the web guide but go beyond it in two places: 'order tracking' and 'order progress' (see STF-22).")
F("MOB-03", "mob", "Developer identity", "VPD", ["play", "websentral"],
  "The listing names Sentral Technologies Ltd, Plot 1425 Bakin Zuwo Street, Apo District, Abuja 900001, with phone +234 703 549 0311 and support@websentral.net, and links to bosapp.ng and the privacy notice.",
  "Identify the legal publisher of the app.",
  "Users and reviewers need to know who is responsible.",
  "Shown on the store listing under About the developer.")
F("MOB-04", "mob", "Version and update date", "VPD", ["play"],
  "The listing shows version 1.1.0, updated on 23 November 2026.",
  "Show that the app is maintained.",
  "An app that is updated is more likely to be secure and supported.",
  "Shown on the store listing.",
  notes="The first public version and the full version history are not visible on the listing.")
F("MOB-05", "mob", "Download band", "VPD", ["play"],
  "The listing shows 5+ downloads.",
  "Indicate adoption.",
  "A low download band is a signal about reach.",
  "Shown on the store listing.",
  notes="Google rounds to the nearest band; the true number is between 5 and 9. This is the lowest band a published app can show and indicates very small public adoption at the time of access.")
F("MOB-06", "mob", "Ratings and reviews", "VO", ["play"],
  "No star rating and no review count are shown on the listing.",
  "Let users judge the app by others' experience.",
  "Social proof is a major factor in app adoption.",
  "Not applicable.",
  notes="Google Play shows no rating when an app has too few ratings. The absence of a rating is consistent with the 5+ download band.")
F("MOB-07", "mob", "Data safety declarations", "VPD", ["play"],
  "The listing declares that the app may share Messages with third parties, may collect Personal info and Photos and videos, that data is encrypted in transit and that users can request data deletion.",
  "Disclose data handling to users before install.",
  "Required by Google Play for all apps.",
  "Shown on the store listing.",
  notes="These are developer declarations, not an independent assessment. 'Messages' as a shared data type is consistent with SMS sending through Termii.")
F("MOB-08", "mob", "In-app purchases", "VPD", ["play", "guide"],
  "The listing shows 'In-App Purchases'. The guide says points are bought through Paystack.",
  "Sell metered services inside the app.",
  "Points are the app's only purchasable item.",
  "Not verified. The billing path used inside the Android app was not observed.",
  notes="Unresolved compliance question: Google Play requires Play Billing for in-app purchases of digital features, and user-choice billing is not offered in Nigeria. If points can be bought inside the app with Paystack, that would conflict with the policy; if Play Billing is used, the web guide's Paystack description would not apply to the app. See Section 16.")
F("MOB-09", "mob", "Release notes", "VPD", ["play"],
  "Version 1.1.0 notes: a refreshed dashboard with quick access to everyday tasks; improved invoice and receipt workflows; updated Premium trial information and allowances; better product photo uploads and account setup; added privacy preferences and account-data requests; improved reliability and clearer error messages.",
  "Tell users what changed.",
  "Release notes show what the developer is working on.",
  "Shown on the store listing.",
  notes="The notes confirm that privacy preferences and data requests were added recently, which matches the November 2026 privacy notice date and the 23 November update.")
F("MOB-10", "mob", "iOS application", "NF", ["appstore_search", "play", "home"],
  "No iOS listing was found. App Store searches for 'BosApp' return unrelated apps (BostApp, BossApp Seller, BOSS App 2.0, BOSS.Tech, BOS.Pay). The website and the Play listing mention Android only.",
  "Serve iPhone users.",
  "iPhone users are a meaningful share of the Nigerian market.",
  "Not applicable.",
  notes="NOT FOUND is not proof of absence: the search covered English-language results and a small number of storefronts. No iOS app was verified. The web app (MOB-11) is the only route for iPhone users.")
F("MOB-11", "mob", "Installable web app", "VO", ["manifest"],
  "The site publishes a web app manifest with name, short name, description, start URL '/', display 'standalone', theme colour #006e2f, language en-NG, categories, icons, screenshots and three shortcuts.",
  "Let users install the website as an app-like shortcut.",
  "Gives iPhone and Android users an icon without a store listing.",
  "Add the site to the home screen from the browser.",
  notes="The manifest proves that the site is designed to be installable. It does not prove offline capability, which needs a service worker.")
F("MOB-12", "mob", "App shortcuts", "VO", ["manifest"],
  "The manifest defines shortcuts to Business Directory, Generate Invoice and Marketplace.",
  "Jump straight to the most used public pages.",
  "Saves steps for repeat visitors.",
  "Long-press the installed icon and choose a shortcut.")
F("MOB-13", "mob", "Offline capability", "NF", ["manifest", "play", "guide"],
  "No service worker was found at the conventional /sw.js path, and neither the website nor the Play listing claims offline use.",
  "Keep working without a data connection.",
  "Connectivity is unreliable for many Nigerian users.",
  "Not applicable.",
  notes="A service worker can be registered from any script path, so this is a check of one conventional location, not a proof of absence. Moniebook and Loyverse both advertise offline operation.")
F("MOB-14", "mob", "Mobile browser use", "PV", ["store_nex", "manifest", "guide"],
  "The public site and the storefronts are built with responsive layouts and mobile navigation, and the manifest sets a portrait orientation. No device test was possible in this audit.",
  "Let users work from a phone browser without installing anything.",
  "Not every user will install an app.",
  "Open the site in a phone browser.",
  conf="Low",
  notes="The evidence is design intent (viewport, manifest, mobile-first copy) rather than a tested result.")
F("MOB-15", "mob", "Offline mode in the Android app", "NF", ["play", "guide"],
  "The Play listing and the guide make no claim that the Android app works offline.",
  notes="Loyverse states that its POS keeps recording sales offline and syncs later.")
F("MOB-16", "mob", "Push notifications", "NF", ["play", "guide", "manifest"],
  "No push notification is described for the Android app, the web app or the storefront.",
  notes="Order alerts on a phone would be the natural use of push notifications; the WhatsApp ordering model makes them less necessary but not irrelevant.")
F("MOB-17", "mob", "Biometric sign-in", "NF", ["play", "login"],
  "No fingerprint or face sign-in is described.",
  notes="A common expectation for financial and business apps on modern phones.")
F("MOB-18", "mob", "Hardware peripherals", "NF", ["play", "guide", "features"],
  "No receipt printer, barcode scanner, cash drawer, card reader or other peripheral is described.",
  notes="Moniebook Register supports Bluetooth receipt printing; Loyverse and Square support printers, scanners and cash drawers.")
F("MOB-19", "mob", "Android version requirement and app size", "NF", ["play"],
  "The listing text available to the research tool did not expose the minimum Android version, the target API level or the download size.",
  notes="These values are normally shown on the listing; they were not present in the extracted text. They matter for users on older devices.")
F("MOB-20", "mob", "Tablet layout", "NF", ["play", "guide", "manifest"],
  "No tablet-specific layout is described. The Play screenshots are phone-sized.",
  notes="A tablet layout would matter for a counter or shop-floor use case.")
F("MOB-21", "mob", "Deep links between store and app", "NF", ["play", "store_nex", "home"],
  "No app link or deep link from a storefront or product page into the app is described; the website links to the Google Play listing.",
  notes="With WhatsApp ordering, the shopper never needs the app, so deep links matter mainly to the merchant.")
F("MOB-22", "mob", "Feature parity between app and web", "UV", ["play", "guide"],
  "The audit could not compare the signed-in Android app with the signed-in web dashboard. The listing and the guide describe the same feature families, but two listing claims (order tracking and order progress) are not in the guide.",
  "Know whether the app is a full client or a subset.",
  "A merchant needs to know which tasks can be done on the phone.",
  "Not verified.",
  notes="This is the largest single gap in the mobile investigation and is listed in the limitations register (LIM-03).")
F("MOB-23", "mob", "Install prompt on the website", "NF", ["home", "pricingsrc"],
  "No in-page prompt to install the app or the web app was observed; the homepage links to Google Play.",
  notes="The manifest exists, so the browser may offer installation, but the site does not prompt for it.")
F("MOB-24", "mob", "Store listing links", "VPD", ["play"],
  "The listing links to https://www.bosapp.ng/ as the website and to https://www.bosapp.ng/privacy as the privacy policy, and shows support@websentral.net as the support email.",
  "Connect the store listing to the official site and policies.",
  "Required by Google Play and expected by users.",
  "Shown on the store listing.",
  notes="The support email on the listing belongs to the parent company's domain rather than bosapp.ng, while the website's own support address is support@bosapp.ng.")
