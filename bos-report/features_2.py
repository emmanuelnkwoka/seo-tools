# Master feature inventory, part 2: products, inventory, documents.
from featlib import F

# --------------------------------------------------------------- products ---
F("PRD-01", "prd", "Add product or service", "VPD", ["guide"],
  "A new record is typed as Product or Service and holds name, description and price.",
  "Create the catalogue that invoices and the storefront draw from.",
  "Removes repeated typing of prices and descriptions on every document.",
  "Open Products/Services, choose Add New, select the type, enter the details and save.",
  notes="A plan limit applies to the number of products (10, 50, 100, unlimited).")
F("PRD-02", "prd", "Category and SKU", "VPD", ["guide", "store_nex"],
  "Category and SKU are optional fields on a product record. Categories appear as filter chips on the storefront.",
  "Organise the catalogue and give each item a merchant-defined code.",
  "Makes products findable for customers and staff.",
  "Enter the category and SKU when adding or editing a product; the category becomes a storefront filter.",
  notes="Sample storefront SKUs follow a third-party marketplace pattern (for example GE779LB81PSLNNAFAMZ), which suggests copy-and-paste entry rather than a generated code.")
F("PRD-03", "prd", "Product image upload", "VPD", ["guide", "store_nex", "prod_solar"],
  "A product can hold an image, with a documented maximum of 5 MB. Storefronts show multiple images per product with an image-count badge and a gallery.",
  "Show customers what they are buying.",
  "Products without photographs are hard to sell online; the storefront hides products without images (STF-17).",
  "Add or edit a product and upload images; they are stored with the media provider and shown on the storefront.",
  "Media storage (Cloudinary).",
  notes="The guide documents a single 5 MB limit; the storefront shows up to four images on sample products. Whether the limit is per image or per product is unclear.")
F("PRD-04", "prd", "In-stock switch", "VPD", ["guide", "prod_pcm"],
  "Each product has a stock status of In Stock or Out of Stock, shown as a switch in the product list and as a status label on the product page.",
  "Control whether an item can be ordered.",
  "Prevents customers ordering items that are unavailable.",
  "Toggle the in-stock switch in the product list; the product page shows 'In Stock' or the alternative state.",
  notes="This is a binary availability flag, not a quantity (see INV-03).")
F("PRD-05", "prd", "Product and service tabs with search", "VPD", ["guide"],
  "The catalogue has Products and Services tabs and can be searched by name or description.",
  "Separate physical goods from services and find items quickly.",
  "Keeps the list usable as the catalogue grows.",
  "Open Products/Services, switch tabs, and search by name or description.")
F("PRD-06", "prd", "Edit and delete products", "VPD", ["guide"],
  "Products can be edited and deleted from the list.",
  "Keep the catalogue accurate.",
  "Removes obsolete items and corrects wrong prices.",
  "Open the product list, choose an item, edit or delete.",
  notes="The effect of deletion on existing invoices and on the storefront is not documented (see PRD-17).")
F("PRD-07", "prd", "Compare-at price", "VO", ["prod_solar"],
  "A product page shows a current price and a struck-through higher price (NGN15,000.00 against NGN20,000.00 on the sample).",
  "Show a discount against a previous price.",
  "Communicates a sale without a separate promotion engine.",
  "Not documented. The sample storefront displays the pair; the dashboard field that sets it was not identified.",
  notes="Observed on a live product page only. Whether the merchant can set the compare-at price, and whether it is validated against the selling price, is unknown.")
F("PRD-08", "prd", "Multiple product images and gallery", "VO", ["store_nex", "prod_solar"],
  "Product cards show an image-count badge and product pages show a thumbnail gallery.",
  "Let customers see an item from several angles.",
  "Reduces uncertainty and questions about the product.",
  "Upload several images for a product; the storefront presents them as a gallery.",
  "Media storage (Cloudinary).")
F("PRD-09", "prd", "Structured product content", "VO", ["store_nex", "prod_solar", "bpage_nex"],
  "Storefront product pages show sections titled Key Features, Product Details, What's in the box and Specifications, with fields such as SKU, Product Line, Model, Production Country, Weight (kg), Color, Main Material and GTIN Barcode.",
  "Present detailed product information in a consistent layout.",
  "Gives shoppers the specification detail they expect from a marketplace listing.",
  "Not documented. The sample data appears to be copied from a third-party marketplace catalogue.",
  notes="No editor for these sections is described in the guide, and the sample content is marketplace copy. Whether these fields are merchant-editable, free text or imported is unresolved.")
F("PRD-10", "prd", "Featured product badge", "VO", ["prod_pcm", "prod_solar", "market"],
  "Some products carry a FEATURED badge on the product page and in marketplace cards.",
  "Draw attention to selected products.",
  "Gives the merchant a way to promote chosen items.",
  "Not documented. The control that sets the badge was not identified.",
  notes="Whether the badge is a paid placement, a manual flag or an automatic rule is unresolved.")
F("PRD-11", "prd", "Related products", "VO", ["prod_solar"],
  "Product pages end with a 'You May Also Like' block listing other products from the same store.",
  "Encourage additional purchases.",
  "Adds a basic cross-sell without a recommendation engine.",
  "Open a product page; the block appears below the seller information.",
  notes="The selection rule (same category, manual or random) is not documented.")
F("PRD-12", "prd", "Product variants", "NF", ["guide", "store_nex", "bpage_nex"],
  "No size, colour, option or variant structure is described. Sample listings show single products with specification text rather than selectable options.",
  notes="Moniebook's cashier app describes variant and bundled items (see Section 21).")
F("PRD-13", "prd", "Bulk import and export of products", "NF", ["guide", "inventory"],
  "No spreadsheet import or export of the catalogue is documented.",
  notes="The sample catalogue's marketplace-format SKUs suggest manual entry.")
F("PRD-14", "prd", "Barcode generation and scanning", "NF", ["guide", "features", "play"],
  "No barcode generation, label printing or camera scanning is described in the guide, the features page or the Play listing.",
  notes="Bumpa describes barcode generation from its Growth plan; Loyverse and Square include it.")
F("PRD-15", "prd", "Price lists and tiered pricing", "NF", ["guide", "pricing"],
  "No customer-specific prices, wholesale tiers or quantity breaks are described. The plans limit product counts, not price lists.",
  notes="Moniebook describes fixed, manual, range-based and multi-pricing types.")
F("PRD-16", "prd", "Service scheduling and appointments", "NF", ["guide", "features"],
  "Services are catalogue items with a price; no duration, calendar, booking or appointment capability is described.",
  notes="The platform targets freelancers and service businesses through documents rather than scheduling.")
F("PRD-17", "prd", "Effect of product changes on existing documents", "UV", ["guide"],
  "The guide does not say whether editing a price or deleting a product changes invoices already issued, or whether a document stores a snapshot of the line item.",
  notes="This matters for audit trails; it could not be tested without an account.")

# -------------------------------------------------------------- inventory ---
F("INV-01", "inv", "Inventory tools gated by plan", "VPD", ["pricing", "pricingjs"],
  "The plan table shows 'Inventory management' as a feature of the Business and Enterprise plans only.",
  "Make stock control a reason to upgrade.",
  "Separates basic catalogue users from merchants who need stock control.",
  "The plan flag hasInventory is true for Business and Enterprise; the dashboard shows the tools when the plan allows.",
  notes="The Free and Starter plans still have the in-stock switch on products (PRD-04).")
F("INV-02", "inv", "Stock record updates", "VPD", ["inventory"],
  "The inventory page describes updating stock records as products come in or go out, and reviewing before restocking.",
  "Keep quantities aligned with what is physically available.",
  "Reduces overselling and stock-outs.",
  "Open the inventory tools, record changes as stock arrives or leaves, and review before restocking.",
  notes="The page is a three-step marketing summary. No screens, fields, adjustment reasons or audit history are published.")
F("INV-03", "inv", "Stock quantity versus in-stock switch", "PV", ["guide", "inventory", "prod_pcm"],
  "The guide describes a binary In Stock / Out of Stock switch, while the inventory page speaks of keeping quantities up to date. The public evidence does not establish whether a numeric quantity is stored.",
  "Know how many units are available rather than only whether an item is available.",
  "A numeric quantity supports reorder decisions and prevents overselling during a busy period.",
  "Not documented. The two public descriptions are not reconciled.",
  conf="Medium",
  notes="This is the most important unresolved inventory question. The Play listing says 'monitor available stock' and 'inventory monitoring', which is consistent with either reading.")
F("INV-04", "inv", "Warehouses and locations", "NF", ["inventory", "guide", "features"],
  "No warehouse, store location, branch or bin concept is described.",
  notes="The Play listing mentions 'multiple locations' nowhere; Bumpa and Moniebook both describe multi-location inventory.")
F("INV-05", "inv", "Suppliers", "NF", ["inventory", "guide", "features"],
  "No supplier record, supplier catalogue or supplier contact is described.",
  notes="The user's brief asks specifically about supplier management; no public evidence of it exists.")
F("INV-06", "inv", "Purchase orders", "NF", ["inventory", "guide", "features"],
  "No purchase order, goods-received note or procurement workflow is described.",
  notes="Loyverse describes sending orders to suppliers and tracking receipts.")
F("INV-07", "inv", "Stock transfers", "NF", ["inventory", "guide"],
  "No transfer between locations or between stores is described.",
  notes="Requires a location model (INV-04), which is also absent.")
F("INV-08", "inv", "Low-stock alerts and reorder points", "NF", ["inventory", "guide", "play"],
  "No reorder level, low-stock alert or automatic reorder is described.",
  notes="Moniebook describes automated reordering; Loyverse describes low-stock alerts.")
F("INV-09", "inv", "Stock valuation and cost of goods", "NF", ["img_dash", "guide", "inventory"],
  "No cost price, stock valuation or cost-of-goods-sold calculation is described. The dashboard profit figure is revenue minus expenses.",
  notes="Without cost of goods, profit on the dashboard is a cash figure rather than a gross-margin figure.")
F("INV-10", "inv", "Batch, expiry and serial tracking", "NF", ["inventory", "guide"],
  "No batch, lot, expiry date or serial number tracking is described.",
  notes="Relevant to pharmacies and food vendors, both present on the marketplace.")
F("INV-11", "inv", "Stocktake and physical count", "NF", ["inventory", "guide"],
  "No stocktake, count sheet or variance reconciliation is described.",
  notes="The inventory page's 'review before restocking' step is the closest public statement.")
F("INV-12", "inv", "Inventory reports", "NF", ["guide", "inventory"],
  "No stock-level, movement, ageing or valuation report is described. The product performance report (RPT-04) ranks best sellers but is not a stock report.",
  notes="The guide's report list contains revenue, expense, client, product performance and outstanding invoices only.")

# -------------------------------------------------------------- documents ---
F("DOC-01", "doc", "Create invoice", "VPD", ["guide"],
  "An invoice is created by selecting or adding a client, setting the invoice date and due date, adding line items and saving.",
  "Produce a formal request for payment.",
  "Replaces handwritten or chat-based quotes with a document that states what is owed and by when.",
  "Choose Invoices, then Create Invoice; select the client; set dates; add line items; save or save and send.",
  "A client record (CLI-01) and product or service records (PRD-01).")
F("DOC-02", "doc", "Line items from products and services", "VPD", ["guide"],
  "Line items are drawn from the product and service records with quantity and price.",
  "Keep prices consistent between the catalogue and the document.",
  "Avoids retyping prices and reduces pricing errors.",
  "In the invoice form, add a line item and choose a product or service; set the quantity.",
  "The catalogue (PRD-01).")
F("DOC-03", "doc", "Automatic VAT calculation", "VPD", ["guide"],
  "The invoice total includes VAT calculated automatically from the workspace VAT rate.",
  "Apply the correct tax without manual arithmetic.",
  "Removes a common source of arithmetic error on invoices.",
  "Add line items; the total updates with VAT at the configured rate.",
  "The VAT rate setting (ACC-10).")
F("DOC-04", "doc", "Save or save and send via WhatsApp", "VPD", ["guide"],
  "An invoice can be saved, or saved and sent to the client's WhatsApp as a PDF.",
  "Deliver the document through the channel Nigerian customers already use.",
  "Avoids the customer needing email or a portal to receive the invoice.",
  "Complete the invoice and choose Save & Send via WhatsApp; the PDF is shared to the client's WhatsApp.",
  "WhatsApp on the sender's device or the web session; the client must have a WhatsApp number.",
  notes="The guide says the PDF is sent to the client's WhatsApp. Whether this uses the WhatsApp share sheet, a link or the WhatsApp Business API is not documented.")
F("DOC-05", "doc", "Preview and download PDF", "VPD", ["guide"],
  "Invoices can be previewed and downloaded as PDF.",
  "Give the merchant and the customer a portable document.",
  "Supports printing, archiving and forwarding to third parties such as accountants.",
  "Open an invoice and choose the preview (eye) action or the download action.")
F("DOC-06", "doc", "Mark as paid with optional receipt", "VPD", ["guide"],
  "An invoice can be marked as paid, with an option to generate a receipt at the same time.",
  "Close an invoice and issue proof of payment in one step.",
  "Removes the double entry of creating a receipt separately.",
  "Open the invoice, choose Mark as Paid, select the payment method, and choose whether to generate a receipt.",
  "The receipt workflow (DOC-14).")
F("DOC-07", "doc", "Edit unpaid invoices only", "VPD", ["guide"],
  "Invoices can be edited while unpaid. The guide states that editing is available for unpaid invoices only.",
  "Allow correction before payment and protect the record afterwards.",
  "Prevents silent alteration of a document that has been paid.",
  "Open an unpaid invoice and choose Edit.",
  notes="No credit note or reversal workflow is described for correcting a paid invoice (see DOC-22).")
F("DOC-08", "doc", "Delete invoice", "VPD", ["guide"],
  "Invoices can be deleted.",
  "Remove documents created in error.",
  "Keeps the invoice list clean.",
  "Open the invoice and choose Delete.",
  notes="Whether deletion is permanent, whether it leaves an audit record and whether paid invoices can be deleted are not documented.")
F("DOC-09", "doc", "Due dates and overdue status", "VPD", ["guide"],
  "Invoices carry a due date, and overdue status is tracked by that date.",
  "Know when payment is expected and when it is late.",
  "Supports collection discipline and cash-flow planning.",
  "Set the due date when creating the invoice; overdue invoices are identified by date.",
  "The receivables views (DBT-01, DBT-03).")
F("DOC-10", "doc", "Document numbering", "PV", ["guide", "img_receipt", "tool_rcp"],
  "The workspace has an invoice prefix (INV, BILL) and the guide says receipt numbers are auto-incremented in the form REC-0001. The published receipt template shows a different format, RCP20250001.",
  "Give every document a unique, ordered identifier.",
  "Supports audit trails, customer references and bank transfer references.",
  "Numbers are assigned automatically when a document is created.",
  conf="Medium",
  notes="The guide and the template disagree on the receipt format. The template's year-based number suggests a different generator from the in-app sequence.")
F("DOC-11", "doc", "Amount in words", "VO", ["img_receipt"],
  "The receipt template prints the total in words ('Amount in words: Five Hundred Thousand Naira').",
  "Make the amount unambiguous and harder to alter.",
  "Matches the convention on Nigerian invoices and receipts.",
  "Generated automatically on the document.",
  notes="Observed on the receipt template; whether invoices also print the amount in words was not observed.")
F("DOC-12", "doc", "Business branding on documents", "VO", ["img_receipt", "guide"],
  "Documents carry the business logo, name, address, phone and email.",
  "Make the document recognisable as the merchant's own.",
  "Builds trust with customers and distinguishes the document from a generic template.",
  "Upload the logo and complete the profile; documents use these values.",
  "Profile and branding settings (ACC-05, ACC-06).")
F("DOC-13", "doc", "Payment details on documents", "VPD", ["guide", "tool_inv"],
  "Bank details from settings can be placed on documents; the public invoice tool advises including bank details and asking customers to use the invoice number as the transfer reference.",
  "Tell the customer exactly where and how to pay.",
  "Reduces payment delays and unidentified transfers.",
  "Add bank details in settings; the document shows them.",
  "Bank details (ACC-08).")
F("DOC-14", "doc", "Generate receipt manually", "VPD", ["guide"],
  "A receipt can be created from the Receipts section without first marking an invoice as paid.",
  "Record a payment that was not tied to an invoice, such as a cash sale.",
  "Gives every sale a receipt regardless of how it was billed.",
  "Choose Receipts, then Generate Receipt; complete the fields and save.")
F("DOC-15", "doc", "Receipt fields", "VPD", ["guide"],
  "A receipt records the payment method, an optional payment reference, the linked invoice and the items paid for.",
  "Capture the evidence of payment in a structured way.",
  "Makes reconciliation and dispute resolution possible later.",
  "Complete the receipt form with the method, reference, linked invoice and items.",
  notes="No attachment of bank alerts or proof of payment is described.")
F("DOC-16", "doc", "Payment methods", "VPD", ["guide"],
  "The payment method list is Cash, Bank Transfer, Card, Cheque and Mobile Money.",
  "Classify how the money arrived.",
  "Supports reconciliation by method and reporting on payment mix.",
  "Select the method when marking an invoice paid or creating a receipt.",
  notes="The list is fixed in the guide; custom methods are not documented.")
F("DOC-17", "doc", "PAID watermark", "VO", ["img_receipt"],
  "The receipt template carries a diagonal PAID watermark.",
  "Signal at a glance that the document is a receipt rather than an invoice.",
  "Prevents a receipt being mistaken for a request for payment.",
  "Applied automatically to the receipt layout.",
  notes="Observed on the receipt template; the in-app receipt layout was not observed.")
F("DOC-18", "doc", "Quotation creation", "PV", ["img_dash", "guide", "tool_quo"],
  "The dashboard shows a 'New Quotation' quick action and a public quotation generator exists with fields for scope, schedule, labour and materials, deposit terms and client acceptance. No in-app quotation workflow is described in the guide.",
  "Give a customer a priced offer before an invoice.",
  "Supports the estimate stage of a sale, which is common for services and contracts.",
  "Not documented inside the product. The public tool covers the document; the dashboard action suggests an in-app form.",
  conf="Medium",
  notes="The guide's table of contents has no quotation section, and the plan table limits invoices and receipts but not quotations.")
F("DOC-19", "doc", "Quotation to invoice conversion", "NF", ["guide", "tool_quo"],
  "No conversion from a quotation to an invoice is described.",
  notes="Without conversion, a merchant re-keys the accepted quotation into an invoice.")
F("DOC-20", "doc", "Recurring invoices", "NF", ["guide", "features"],
  "No recurring, scheduled or subscription invoice is described.",
  notes="Relevant to retainers and rent, which are common for service businesses.")
F("DOC-21", "doc", "Multi-currency documents", "NF", ["guide"],
  "The workspace has a currency setting that defaults to NGN, but no per-document currency, exchange rate or foreign-currency total is described.",
  notes="Bumpa and Zoho Books describe multi-currency; BosApp's own marketplace includes imported goods priced in naira.")
F("DOC-22", "doc", "Credit notes and refunds", "NF", ["guide", "faq", "terms"],
  "No credit note, refund document, return or reversal is described. The terms of service contain no refund clause for the subscription either.",
  notes="Returns are a normal retail event; the only documented route is to create a new document.")
F("DOC-23", "doc", "E-invoicing and tax-authority integration", "NF", ["guide", "features", "privacy"],
  "No electronic invoicing standard, tax-authority connection or fiscal device integration is described.",
  notes="Zoho's Nigeria edition advertises e-invoicing; this is a gap for merchants with formal tax obligations.")
F("DOC-24", "doc", "Document template customisation", "PV", ["tool_inv", "tool_rcp", "tool_quo", "guide"],
  "The public generators include notes, footer, authorised signature and client acceptance lines. In-app template selection, colour, layout or field customisation is not documented.",
  "Let a merchant adapt the document to their trade.",
  "Different trades need different wording and layout.",
  "Not documented inside the product.",
  notes="The public tools show what a template can contain; they do not establish that the dashboard offers the same options.")
F("DOC-25", "doc", "Monthly document allowances", "VPD", ["pricing", "pricingjs", "sendinv"],
  "Each plan allows a number of invoices and receipts per month: 5 and 5 on Free, 20 and 20 on Starter, 50 and 50 on Business, unlimited on Enterprise.",
  "Meter document volume by plan.",
  "Creates a natural upgrade trigger as transaction volume grows.",
  "The counters are shown in the plan table; the product page refers to 'plan-based document allowances'.",
  notes="What happens at the limit (block, warn, charge) is not documented. The Free allowance of five invoices and five receipts per month is very low for an active shop.")
F("DOC-26", "doc", "Invoice reminders", "VPD", ["guide"],
  "Payment reminders can be sent by SMS or WhatsApp.",
  "Prompt the customer before and after the due date.",
  "Shortens collection cycles without a collections team.",
  "From the unpaid invoice or client record, send a reminder by SMS or WhatsApp.",
  "SMS units (SMS-05) or WhatsApp.",
  notes="No automatic reminder schedule is described; reminders appear to be manual.")
F("DOC-27", "doc", "Email delivery of documents", "PV", ["subproc", "guide", "privacy"],
  "Resend is named as the provider for transactional and permitted marketing emails. The guide documents WhatsApp sending for invoices and does not describe sending a document by email.",
  "Deliver documents to customers who do not use WhatsApp.",
  "Email is still the standard channel for formal documents and accountants.",
  "Not documented.",
  conf="Low",
  notes="The provider list establishes that the platform sends email; it does not establish that merchants can email invoices from the product.")
