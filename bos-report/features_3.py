# Master feature inventory, part 3: payments, expenses, debt, storefront.
from featlib import F

# ---------------------------------------------------------------- payments ---
F("PAY-01", "pay", "Merchant-recorded payments", "VPD", ["collect", "guide", "faq"],
  "BosApp's default payment model is recording: the merchant agrees the amount, checks the payment with the bank or provider, then records it against the customer and issues a receipt.",
  "Keep an accurate record of money received without BosApp touching the money.",
  "Lets a business document cash, transfer and card payments that happen outside the platform.",
  "Agree the amount, share payment details, wait for the transfer, check the bank or provider, record the payment, issue the receipt.",
  "The merchant's own bank or payment provider.",
  notes="This is the central finding of the payment audit: recording a payment is not the same as processing one. The product page is explicit that the merchant verifies first.")
F("PAY-02", "pay", "Payment verification instruction", "VPD", ["collect"],
  "The product page instructs the merchant to check the payment with their bank or provider before recording it.",
  "Prevent recording payments that never arrived.",
  "Protects the ledger from the most common fraud and error in manual recording.",
  "Confirm the credit in the bank or provider, then record.",
  notes="The check is a manual step; no bank feed or confirmation exists to enforce it (see EXP-08).")
F("PAY-03", "pay", "Partial payments", "VPD", ["guide"],
  "Partial payments are recorded by creating receipts for specific amounts against an invoice.",
  "Track instalments and part-payments.",
  "Many Nigerian sales are paid in parts; without this, the invoice would be wrongly marked paid or unpaid.",
  "Create a receipt for the amount received, link it to the invoice, and repeat for each instalment.",
  "Receipts (DOC-14) and the client balance (CLI-06).",
  notes="The guide describes the technique rather than a dedicated 'part payment' control. Whether the invoice shows a remaining balance automatically is implied by the client balance but not stated.")
F("PAY-04", "pay", "Payment method capture", "VPD", ["guide", "img_receipt"],
  "The payment method is recorded on the receipt (Cash, Bank Transfer, Card, Cheque, Mobile Money). The receipt template shows 'Payment Method: Transfer'.",
  "Classify how each payment arrived.",
  "Supports reconciliation and shows which channels customers prefer.",
  "Choose the method when recording the payment.",
  notes="The template shows 'Transfer' while the guide lists 'Bank Transfer', another small inconsistency between the template and the guide.")
F("PAY-05", "pay", "Payment reference", "VPD", ["guide"],
  "An optional payment reference can be recorded on a receipt.",
  "Link the receipt to a bank or provider transaction.",
  "Makes reconciliation against a bank statement possible.",
  "Enter the reference when creating the receipt.",
  notes="The field is optional and free text; no validation or lookup is described.")
F("PAY-06", "pay", "Online gateway options", "PV", ["faq", "privacy", "subproc"],
  "The FAQ states that online gateway options depend on the plan and configuration and that provider charges may apply. The privacy notice and subprocessors page name Paystack or Flutterwave for configured payment and billing flows.",
  "Allow a merchant to accept online payments where configured.",
  "Some customers expect to pay online rather than by transfer.",
  "Not documented. No setup screen, supported-method list or fee table was found.",
  conf="Medium",
  notes="Whether gateways are available only on certain plans, which methods they support and who pays the fee are unresolved. The product page for payments does not describe processing.")
F("PAY-07", "pay", "Points purchase through Paystack", "VPD", ["guide", "privacy"],
  "Points are bought through the Paystack payment gateway from the Points page.",
  "Fund the wallet that pays for SMS and storefront activation.",
  "Gives the platform a payment rail without requiring a card on file for the subscription.",
  "Open Points, choose Purchase, select an amount, and complete payment through Paystack.",
  "A Paystack account and a payment method.",
  notes="The guide describes the web flow. Which billing path the Android app uses for the same purchase was not verified (see MOB-08 and Section 16).")
F("PAY-08", "pay", "Payment links", "NF", ["guide", "faq", "collect", "features"],
  "No payment link, pay button or hosted checkout page that a merchant can send to a customer is described.",
  notes="A payment link would reduce the gap between invoice and payment; none is documented.")
F("PAY-09", "pay", "In-store card processing or POS terminal", "NF", ["guide", "features", "play", "faq"],
  "No card reader, terminal, tap-to-pay or in-store checkout is described. The Play listing describes recording sales and tracking orders, not taking card payments.",
  notes="This is the main functional difference from Moniebook, Square, Loyverse and Lightspeed (see Section 21).")
F("PAY-10", "pay", "Split payments", "NF", ["guide", "collect"],
  "No split of one sale across several payment methods is described. Partial payments are instalments against an invoice, not a split tender.",
  notes="Moniebook's cashier app describes split payments across methods and payers.")
F("PAY-11", "pay", "Refunds", "NF", ["guide", "faq", "terms"],
  "No refund, reversal or return workflow is described for customer payments or for the subscription.",
  notes="The terms contain no refund clause.")
F("PAY-12", "pay", "Payment reconciliation", "NF", ["guide", "collect", "records"],
  "No matching of recorded payments against bank statements or provider settlements is described.",
  notes="Reconciliation is entirely manual, which is consistent with the record-only model.")
F("PAY-13", "pay", "Payouts and settlement", "NF", ["faq", "collect", "subproc"],
  "BosApp does not hold or move merchant funds in the documented model, so no payout, settlement or balance is described.",
  notes="Where a gateway is configured, settlement would be between the merchant and the gateway; the platform's role is not documented.")
F("PAY-14", "pay", "Multi-currency settlement", "NF", ["guide", "faq"],
  "No foreign-currency acceptance or settlement is described.",
  notes="Bumpa advertises naira and US dollar payments on its Growth plan.")
F("PAY-15", "pay", "Payment provider fee notice", "VPD", ["pricing"],
  "The pricing page states that payment providers may charge processing fees and that SMS and other paid services have their own allowances or charges.",
  "Warn merchants that third-party fees are separate from the subscription.",
  "Prevents the subscription price being read as the total cost of using the platform.",
  "Displayed on the pricing page under 'Are there other charges?'.",
  notes="No fee amounts or rates are published.")

# --------------------------------------------------- expenses and income ---
F("EXP-01", "exp", "Log expense", "VO", ["img_dash", "guide"],
  "A Log Expense quick action appears on the dashboard, and the guide lists expenses as a dashboard metric.",
  "Record money going out.",
  "Without expense records, profit is overstated and cash is unexplained.",
  "Choose Log Expense on the dashboard, enter the details and save.",
  notes="The expense fields (amount, date, category, description, attachment) were not published; the screenshot shows only the action.")
F("EXP-02", "exp", "Expense categories", "VPD", ["guide"],
  "The expense report groups expenses by category.",
  "Show where money is being spent.",
  "Turns a list of payments into a spending picture.",
  "Assign a category when logging an expense; the expense report groups by it.",
  notes="Whether categories are fixed or merchant-defined is not documented.")
F("EXP-03", "exp", "Income records", "PV", ["tool_income", "records", "img_dash"],
  "An older landing page describes recording all revenue streams in one place; the business-records page describes recording a sale or expense; the dashboard shows total revenue.",
  "Capture income that does not arrive through an invoice.",
  "Cash sales and other income would otherwise be missing from the revenue figure.",
  "Not documented in the guide. The landing page's calls to action point to the admin route rather than a described workflow.",
  conf="Low",
  notes="The guide has no income-entry section, so the mechanism that feeds 'Total Revenue' is not fully documented.")
F("EXP-04", "exp", "Link records to customers and documents", "PV", ["records"],
  "The business-records page says a sale or expense can be associated with a customer and a document 'where supported'.",
  "Keep the reason for each entry attached to the record.",
  "Supports later questions about why an amount was recorded.",
  "Not documented. The phrase 'where supported' signals that the link is not universal.",
  conf="Low")
F("EXP-05", "exp", "Profit figure", "VO", ["img_dash", "records"],
  "The dashboard shows Profit as a KPI. In the sample it is revenue minus expenses (NGN351,737.85 minus NGN280,000).",
  "Give a single headline figure for business performance.",
  "Answers 'are we making money?' without a spreadsheet.",
  "Sign in; the figure appears on the dashboard.",
  "Revenue and expense records.",
  notes="This is a cash-in minus cash-out figure. It is not gross profit, because no cost of goods is deducted (INV-09), and it is not accrual profit, because unpaid invoices are not counted as revenue.")
F("EXP-06", "exp", "Receipt and document attachments", "NF", ["guide", "records", "tool_rcp"],
  "No attachment of a receipt image, bank alert or supporting document to an expense or payment is described.",
  notes="The receipt generator has a 'payment details' field, which is text rather than an upload.")
F("EXP-07", "exp", "Recurring expenses", "NF", ["guide", "records"],
  "No recurring or scheduled expense (rent, salaries, utilities) is described.",
  notes="Recurring costs are a large share of a small business's expenses.")
F("EXP-08", "exp", "Bank feeds and reconciliation", "NF", ["guide", "records", "collect"],
  "No bank connection, statement import or automatic matching is described.",
  notes="The merchant verifies payments manually (PAY-02).")
F("EXP-09", "exp", "Cash book and petty cash", "NF", ["guide", "records"],
  "No cash register, till or petty-cash record is described.",
  notes="Relevant to retailers who handle cash daily.")
F("EXP-10", "exp", "Expense approval", "NF", ["guide", "operations"],
  "No approval, submission or review workflow for expenses is described.",
  notes="There is no role model to support it (ACC-15).")

# ---------------------------------------------------------- debt and credit ---
F("DBT-01", "dbt", "Unpaid invoice filter", "VPD", ["guide"],
  "Invoices can be filtered by 'Unpaid' to show receivables.",
  "See everything that is owed in one list.",
  "Removes the need to scan the whole invoice list for open items.",
  "Open Invoices and apply the Unpaid filter.")
F("DBT-02", "dbt", "Client outstanding balance", "VPD", ["guide"],
  "The client profile shows the total outstanding balance.",
  "Know what each customer owes.",
  "Supports collection conversations and credit decisions.",
  "Open a client profile; the balance is displayed.",
  "Invoices and receipts.")
F("DBT-03", "dbt", "Overdue tracking", "VPD", ["guide"],
  "Overdue invoices are tracked by due date.",
  "Separate what is late from what is merely unpaid.",
  "Focuses collection effort where it is needed.",
  "Invoices past their due date are identified as overdue.")
F("DBT-04", "dbt", "Payment reminders", "VPD", ["guide"],
  "Reminders can be sent by SMS or WhatsApp.",
  "Prompt the customer to pay.",
  "Shortens the collection cycle.",
  "From the invoice or client record, send a reminder through the chosen channel.",
  "SMS units or WhatsApp.",
  notes="The guide recommends following up within 3 to 5 days and reviewing aged receivables monthly; these are practices, not automated rules.")
F("DBT-05", "dbt", "Aged receivables report", "VPD", ["guide"],
  "The outstanding invoices report shows unpaid and aged receivables.",
  "See how long money has been owed.",
  "Older debts are harder to collect; ageing makes that visible.",
  "Open Reports, choose Outstanding Invoices, and review the ageing.",
  notes="The ageing buckets (30, 60, 90 days) are not specified.")
F("DBT-06", "dbt", "Payables", "PV", ["guide"],
  "The guide lists receivables and payables under Debt & Credit Management, but describes workflows only for receivables.",
  "Track money the business owes to suppliers.",
  "Payables affect cash flow as much as receivables.",
  "Not documented.",
  conf="Low",
  notes="No supplier record exists (INV-05), so there is no obvious anchor for a payable.")
F("DBT-07", "dbt", "Credit limits", "NF", ["guide"],
  "No credit limit, credit term or hold on a customer is described.",
  notes="The guide's Net 30 and Net 15 terms are advice for the merchant, not system controls.")
F("DBT-08", "dbt", "Interest on overdue amounts", "NF", ["guide", "tool_inv"],
  "No interest or late fee calculation on overdue invoices is described.",
  notes="The public invoice tool has a tax rate field but no interest field.")
F("DBT-09", "dbt", "Debt collection workflow", "NF", ["guide"],
  "No escalation, promise-to-pay, collection agency or write-off workflow is described.",
  notes="The blog has a debt-recovery article, which is advice rather than a product feature.")
F("DBT-10", "dbt", "Statement of account", "NF", ["guide", "bpage_sentral"],
  "No customer statement showing all invoices, receipts and balance over a period is described.",
  notes="A statement is the standard document a customer asks for when reconciling what they owe.")

# ------------------------------------------------------------- storefront ---
F("STF-01", "stf", "Storefront activation", "VPD", ["guide"],
  "A Storefront switch on the Products page turns the public store on or off. The first activation costs 1,000 points; later toggles are free.",
  "Let a merchant publish a shop without building a website.",
  "Gives a business a shareable catalogue in minutes.",
  "Open Products, switch Storefront on, confirm the 1,000-point charge; the store becomes public.",
  "A points balance of at least 1,000 (PTS-01) and at least one product with an image that is in stock.",
  notes="The one-off point charge is unusual among the competitors reviewed; most include the storefront in the subscription.")
F("STF-02", "stf", "Store address", "VO", ["store_nex", "store_www", "market"],
  "Each store is served on its own subdomain (nex-digital.bosapp.ng) and also under the www path (/business/nex-digital/store).",
  "Give every merchant a short, memorable shop address.",
  "A subdomain looks like a real shop and is easy to share on WhatsApp or social media.",
  "The address is derived from the business slug created at setup.",
  notes="Two public addresses exist for the same store. Which one is canonical for search engines is not documented.")
F("STF-03", "stf", "Store header and banner", "VO", ["store_nex", "img_store"],
  "The store shows a logo, name, 'Online Store' label, description, location, banner image and a cart icon.",
  "Present the merchant's identity at the top of the shop.",
  "Makes the shop feel like the merchant's own.",
  "Set the branding and banner images in the profile; the header renders them.",
  "Branding assets (ACC-06).")
F("STF-04", "stf", "Category filter", "VO", ["store_nex", "guide"],
  "Category chips (All Products and one chip per category) filter the catalogue.",
  "Help shoppers narrow a long catalogue.",
  "Reduces scrolling on a phone.",
  "Choose a chip; the grid shows the matching products.",
  "Categories on product records (PRD-02).")
F("STF-05", "stf", "Product cards", "VO", ["store_nex", "img_store"],
  "Each card shows the image, an image-count badge, the name, a description excerpt, the price in naira and an Add button.",
  "Present the catalogue in a scannable grid.",
  "Lets a shopper compare items quickly.",
  "Browse the store; choose Add to put an item in the cart.")
F("STF-06", "stf", "Product detail page", "VO", ["prod_pcm", "prod_solar"],
  "The product page shows a gallery, featured badge, category, name, price (with compare-at price where set), In Stock status, description, structured sections, quantity stepper, action buttons, seller information and related products.",
  "Give the shopper everything needed to decide.",
  "Reduces pre-purchase questions.",
  "Choose a product from the grid or a marketplace card; the product page opens at /product/<slug>.")
F("STF-07", "stf", "Quantity stepper", "VO", ["prod_pcm", "prod_solar"],
  "A quantity control with remove and add buttons sits beside the product actions.",
  "Choose how many units to buy.",
  "Supports multi-unit purchases without a separate cart edit.",
  "Adjust the quantity on the product page before adding to the cart.",
  notes="Whether the stepper is limited by available stock is unknown, because no stock quantity is documented (INV-03).")
F("STF-08", "stf", "Shopping cart", "VPD", ["guide", "img_store"],
  "The storefront has a cart that holds items with quantities and a total. The homepage screenshot shows a cart with an 'order via WhatsApp' option.",
  "Collect several items before ordering.",
  "Enables multi-item orders in one message.",
  "Add items from the grid or product page; open the cart to review quantities and total.",
  notes="The cart is a client-side drawer; the /cart path returned no page.")
F("STF-09", "stf", "Checkout route", "VO", ["checkout"],
  "A checkout route exists on the store subdomain and shows an empty-cart state with a Continue Shopping link.",
  "Move from cart to order.",
  "Provides the expected next step after the cart.",
  "With items in the cart, open /checkout.",
  notes="The checkout form could not be inspected because the cart was empty. What it collects (name, phone, address, payment) and where it sends the order are unverified.")
F("STF-10", "stf", "WhatsApp ordering", "VPD", ["guide", "home"],
  "An order can be sent to the merchant's WhatsApp with the customer's details and the items. The merchant confirms on WhatsApp, creates an invoice in the app, updates delivery progress manually and generates a receipt.",
  "Close the sale in the channel where the conversation already is.",
  "Many Nigerian customers prefer chat; this avoids forcing them into a checkout they do not trust.",
  "Build the cart, choose order via WhatsApp, send the message; the merchant confirms, invoices, delivers and receipts.",
  "The merchant's own WhatsApp account.",
  notes="The order exists only as a WhatsApp message. There is no order record inside BosApp, which is the most significant commerce limitation found (STF-22).")
F("STF-11", "stf", "Visit Store to Purchase", "VO", ["prod_pcm", "prod_solar"],
  "Product pages carry a 'Visit Store to Purchase' button that links to the store home page.",
  "Direct the shopper to the merchant's store.",
  "Used where the product page itself does not complete the purchase.",
  "Choose the button; the store home opens.",
  notes="On the two product pages observed, the button replaced an add-to-cart action. The storefront screenshot shows Add buttons on cards, so the product-page behaviour may depend on the store's configuration.")
F("STF-12", "stf", "Share product", "VO", ["prod_pcm", "prod_solar"],
  "A Share Product action sits beside the purchase button.",
  "Let shoppers pass a product to others.",
  "Word of mouth and social sharing are the main traffic sources for small shops.",
  "Choose Share Product and pick a destination.",
  notes="The share targets were not listed in the page text.")
F("STF-13", "stf", "Seller information", "VO", ["prod_pcm", "prod_solar"],
  "The product page shows the seller's logo, name, phone number and a View All Products link.",
  "Tell the shopper who is selling.",
  "Trust and direct contact matter when buying from an unknown business.",
  "Displayed automatically from the business profile.",
  notes="The phone number is the merchant's own; BosApp does not mask or proxy it.")
F("STF-14", "stf", "Inactive store message", "VPD", ["guide"],
  "A store that is switched off shows 'Store Temporarily Unavailable'.",
  "Explain why the shop cannot be used.",
  "Avoids a blank page or an error when a merchant pauses sales.",
  "Switch the storefront off; visitors see the message.")
F("STF-15", "stf", "Store share buttons", "VPD", ["guide"],
  "The store can be shared through Facebook and WhatsApp buttons at the top right.",
  "Spread the store link.",
  "Social and chat sharing are the primary distribution channels for small merchants.",
  "Choose the share button on the store page.")
F("STF-16", "stf", "Custom domain", "VPD", ["pricing", "pricingjs"],
  "The Enterprise plan includes a custom domain.",
  "Let a merchant use their own web address for the shop.",
  "A branded domain increases trust and keeps the merchant's identity independent of bosapp.ng.",
  "Not documented. No setup instructions, DNS requirements or certificate handling were found.",
  notes="Whether the custom domain applies to the storefront, the business page or both is not stated.")
F("STF-17", "stf", "Product visibility rules", "VPD", ["guide"],
  "Products need an image and In Stock status to appear on the storefront.",
  "Keep the shop presentable and sellable.",
  "Prevents empty cards and out-of-stock items from being shown.",
  "Add an image and set the product in stock; it then appears.",
  "Product images (PRD-03) and the in-stock switch (PRD-04).")
F("STF-18", "stf", "Advertisement slot in the storefront", "VO", ["img_store"],
  "An ADVERTISEMENT slot appears inside the storefront product grid.",
  "Monetise merchant storefront traffic.",
  "Creates revenue for the platform from vendor traffic.",
  "Rendered automatically in the grid.",
  notes="The slot appears in the official screenshot of the Nex-Digital store. Whether merchants can remove it, and whether it appears on every store, was not established. The privacy notice says advertising trackers run only after consent.")
F("STF-19", "stf", "Per-store privacy notice", "VO", ["store_privacy", "prod_pcm"],
  "Each store has a privacy page naming the vendor as the controller of order and customer data, with the vendor's contact details and a store-specific privacy-request link.",
  "Tell shoppers who controls their data.",
  "Shoppers need to know that the merchant, not BosApp, handles their order.",
  "Open the store's privacy link in the footer.",
  notes="The page is generated from the vendor's profile. It states that placing an order does not opt the shopper into marketing.")
F("STF-20", "stf", "Online payment at checkout", "PV", ["faq", "sellonline", "privacy"],
  "The FAQ says online gateway options depend on the plan and configuration, and the online-store page says ordering and payment options depend on each store's configuration. No checkout payment step was observed.",
  "Let a shopper pay online at the point of order.",
  "Removes the manual transfer and verification step from the sale.",
  "Not documented.",
  conf="Low",
  notes="The two product pages observed did not show a payment step. The marketplace notice tells buyers to confirm payment arrangements with the store before paying.")
F("STF-21", "stf", "Delivery options, fees and tracking", "NF", ["faq", "guide", "market"],
  "BosApp does not handle delivery. The FAQ says to confirm delivery location, fees and timing with the seller; the guide says the merchant updates delivery progress manually; the marketplace repeats the warning.",
  notes="No courier integration, delivery zone, fee table or tracking is described.")
F("STF-22", "stf", "In-app order management", "NF", ["guide", "faq", "play"],
  "No order list, order status, fulfilment or returns module is described. Orders arrive as WhatsApp messages; the merchant confirms there, creates an invoice in the app and updates delivery progress manually.",
  notes="The Play listing says 'view customer orders and monitor order progress from one dashboard', which suggests an orders view may exist in the app; the web guide describes the WhatsApp flow. This contradiction is unresolved (see Section 23).")
F("STF-23", "stf", "Customer accounts and order history", "NF", ["guide", "store_nex", "store_privacy"],
  "Shoppers cannot create an account on a store. The store privacy page says order information is shared with the vendor to process the request; no login, history or reorder is described.",
  notes="Guest checkout only.")
F("STF-24", "stf", "Discount codes and promotions", "NF", ["guide", "store_nex", "prod_solar"],
  "No coupon, promo code, sale banner or automatic discount is described. The only discount signal observed is the struck-through compare-at price.",
  notes="Bumpa advertises 'run discount sales'.")
F("STF-25", "stf", "Stock reservation at checkout", "NF", ["guide", "inventory"],
  "No reservation or decrement of stock when an item is added to a cart or ordered is described. The in-stock switch is manual.",
  notes="With WhatsApp ordering, stock can only be updated after the merchant reads the message.")
F("STF-26", "stf", "Storefront search", "NF", ["store_nex", "store_www"],
  "No search box was observed on the storefront; only category chips. The marketplace has a search box (MKT-04).",
  notes="Large catalogues are harder to browse without search.")
F("STF-27", "stf", "Storefront analytics for the merchant", "PV", ["privacy", "guide"],
  "The privacy notice says store visitor statistics use aggregate counts. No merchant-facing visitor, traffic or conversion report is described.",
  "Show the merchant how the shop performs.",
  "Without traffic data, the merchant cannot tell whether the store link is working.",
  "Not documented.",
  conf="Low")
F("STF-28", "stf", "Search-engine indexing", "PV", ["privacy", "sitemap"],
  "The privacy notice says public store and directory information may be indexed by search engines. Business pages appear in the sitemap; store subdomains were not listed in the sitemap.",
  "Make the shop discoverable through search.",
  "Organic discovery reduces dependence on social sharing.",
  "Automatic.",
  conf="Medium",
  notes="Whether store subdomains are submitted to search engines, and whether product pages carry structured data, was not verified.")
F("STF-29", "stf", "Multiple languages and currencies", "NF", ["store_nex", "guide", "manifest"],
  "The storefront is English-only in the pages observed, with naira prices. The web app manifest declares en-NG.",
  notes="Nigeria has several major languages; no localisation is described.")
F("STF-30", "stf", "Product reviews", "NF", ["store_nex", "prod_solar", "bpage_sentral"],
  "No product-level rating or review is described. Reviews exist on the business page (BPG-06), where the sample profile had none.",
  notes="Product reviews are a major conversion factor in online retail.")
