# Master feature inventory, part 1: account, dashboard, clients.
from featlib import F

# ---------------------------------------------------------------- account ---
F("ACC-01", "acc", "Two-step account registration", "VPD", ["register", "home", "guide"],
  "Registration has two steps. Step 1 collects first name, last name, email address, phone number and password. Step 2 collects business details. The page states that the account is created only when the next step is completed.",
  "Capture both the person and the business before any records exist, so that every document and storefront belongs to a named business.",
  "Avoids empty or anonymous workspaces and removes the need for a separate business-setup pass after sign-up.",
  "Open /register, complete account details, choose 'Continue to business setup', enter business name, category and store address, then the account is created and the dashboard opens.",
  "Email delivery for confirmations (Resend is named as the email provider).",
  notes="Step 2 is described on the homepage; the step-2 form itself was not rendered to the research tool.")
F("ACC-02", "acc", "Email and password sign-in", "VPD", ["login"],
  "Sign-in uses an email address and a password, with links to password reset and registration.",
  "Provide the only documented way into the workspace.",
  "Gives a single credential path that works on the web and, according to the store listing, in the Android app.",
  "Open /auth/login, enter email and password, submit.",
  "An account created through ACC-01.",
  notes="No social sign-in, one-time code or two-factor prompt appears on the public page. This does not prove that none exists after sign-in.")
F("ACC-03", "acc", "Password reset by email link", "VPD", ["forgot"],
  "The reset page asks for an email address and sends a reset link.",
  "Let a user recover access without support intervention.",
  "Removes the support burden and the risk of permanent lock-out after a forgotten password.",
  "Open /auth/forgot-password, enter the email address, choose 'Send Reset Link', open the link and set a new password.",
  "Email delivery (Resend).",
  notes="The lifetime of the link and any rate limiting are not documented.")
F("ACC-04", "acc", "Password complexity rule", "VPD", ["register"],
  "The registration page states a rule of at least 8 characters with at least three of uppercase, lowercase and number.",
  "Raise the floor for credential strength.",
  "Reduces trivial passwords on accounts that hold customer and financial records.",
  "Enter a password during registration; the form validates the rule before continuing.",
  notes="The exact wording on the page is terse and ambiguous; the interpretation above is the most natural reading.")
F("ACC-05", "acc", "Business profile settings", "VPD", ["guide"],
  "Profile settings hold the business name, category, description, contact information, address, state and area.",
  "Supply the identity that appears on documents, the business page and the storefront.",
  "Removes repeated typing of business details and keeps public information consistent.",
  "Open Settings, then Profile Settings, and complete each field; the public page updates from the same record.",
  notes="A profile-completion percentage is calculated from these fields (see ACC-12).")
F("ACC-06", "acc", "Branding assets", "VPD", ["guide", "img_receipt"],
  "The profile holds a logo, a cover image and a featured image.",
  "Carry the business identity into documents, the business page and the storefront header.",
  "Makes a small business look credible without a designer.",
  "Open Settings, upload the logo, cover and featured images; the receipt template shows the logo in the document header.",
  "Media storage (Cloudinary is named as the media provider).",
  notes="Accepted formats and size limits for the cover and featured images are not documented.")
F("ACC-07", "acc", "Social links", "VPD", ["guide"],
  "The profile can hold links to Facebook, Instagram, Twitter and LinkedIn.",
  "Connect the public page to the merchant's existing social presence.",
  "Lets customers move from the business page to channels the merchant already uses.",
  "Open Settings and add the four social links; they appear on the public business page.",
  notes="Whether the links are validated or displayed on the storefront was not observed.")
F("ACC-08", "acc", "Bank details", "VPD", ["guide", "tool_inv"],
  "The profile can hold multiple bank accounts.",
  "Put payment instructions on invoices and quotations so that customers know where to transfer.",
  "Removes the repeated question 'where do I pay?' and supports the record-then-receipt model.",
  "Open Settings, add bank details; documents carry the details. The public invoice tool advises including bank details and using the invoice number as the transfer reference.",
  notes="No account-number masking or verification is documented.")
F("ACC-09", "acc", "Currency setting", "VPD", ["guide"],
  "The workspace has a currency setting that defaults to NGN.",
  "Label amounts in the merchant's operating currency.",
  "Avoids manual currency labels on documents.",
  "Open Settings and choose the currency.",
  notes="The guide documents the default only. No multi-currency document or conversion behaviour is described (see DOC-21).")
F("ACC-10", "acc", "VAT rate", "VPD", ["guide"],
  "The workspace has a VAT rate that defaults to 7.5 percent and is applied automatically on invoices.",
  "Keep tax calculation consistent across documents.",
  "Removes manual tax arithmetic on every invoice.",
  "Open Settings and set the VAT rate; invoice totals use it (see DOC-03).",
  notes="No other tax types (withholding tax, reverse charge) are documented.")
F("ACC-11", "acc", "Invoice prefix", "VPD", ["guide"],
  "The workspace has an invoice prefix with the examples INV and BILL.",
  "Match document numbering to the merchant's own convention.",
  "Keeps numbering continuous when a merchant moves from another system.",
  "Open Settings and set the prefix; new invoices use it.",
  notes="Receipt numbering is described separately (see DOC-10).")
F("ACC-12", "acc", "Profile-completion reward", "VPD", ["guide"],
  "Completing 80 percent of the profile grants a welcome bonus of 1,000 points, equal to 100 SMS units.",
  "Incentivise complete business records and give new accounts enough credit to try SMS.",
  "Solves the cold-start problem of an empty profile and an empty points wallet.",
  "Complete profile fields until the completion meter reaches 80 percent; the points are credited.",
  "The points wallet (PTS-01).",
  notes="The bonus is described as a welcome bonus; whether it is granted once per account is not stated.")
F("ACC-13", "acc", "Public business page link", "VPD", ["guide", "bpage_sentral"],
  "A 'View Profile' action opens the public business page at /business/[slug].",
  "Give the merchant one public address that can be shared.",
  "Lets a business without a website publish services, products and contact details.",
  "Choose 'View Profile' in the dashboard; the page opens at the business slug.",
  "A completed profile (ACC-05).",
  notes="The slug is created during business setup; changing it is not documented.")
F("ACC-14", "acc", "User seats by plan", "VPD", ["pricing", "pricingjs"],
  "The plans allow 1 user on Free, 1 on Starter, 2 on Business and unlimited users on Enterprise.",
  "Tie the number of people who can sign in to the subscription tier.",
  "Gives a commercial reason to upgrade as the team grows.",
  "The plan table displays the user limit; the workspace enforces it (enforcement not observed).",
  notes="The limit field is maxUsers in the plan data; -1 is rendered as 'Unlimited'.")
F("ACC-15", "acc", "Role-based permissions", "NF", ["guide", "operations", "pricing"],
  "No role, permission or access-level model is described anywhere in the public guide, product pages or plan table. The Business plan's 'payroll tools' flag and the 'user allowances' phrase are the only references to staff.",
  notes="Searched the user guide, the business-operations page and the pricing table. NOT FOUND is not proof of absence; the feature may exist inside the dashboard.")
F("ACC-16", "acc", "Two-factor authentication", "NF", ["login", "forgot", "privacy"],
  "No two-factor, one-time-code or authenticator option is described on the login, password-reset or privacy pages.",
  notes="The privacy notice lists password hashing, access checks and tenant restrictions but does not mention multi-factor authentication.")
F("ACC-17", "acc", "Session and device management", "NF", ["login", "privacy", "guide"],
  "No list of active sessions, device management or remote sign-out is documented.",
  notes="The privacy notice mentions security logs and device information as technical data, which does not establish a user-facing control.")
F("ACC-18", "acc", "Single sign-on", "NF", ["login", "guide", "pricing"],
  "No enterprise single sign-on (Google, Microsoft, SAML) is described on the login page or in the plan table, including on Enterprise.",
  notes="Enterprise is described only by unlimited quantities, 200 GB and a custom domain.")
F("ACC-19", "acc", "Trial status and end date", "VPD", ["pricing"],
  "The dashboard shows the trial end date and the options available to the business.",
  "Make the trial boundary visible so that the merchant can decide before access changes.",
  "Prevents surprise loss of access at the end of the 30-day trial.",
  "Sign in during the trial; the dashboard displays the end date and upgrade options.",
  "A subscription record created at registration (SUB-07).")
F("ACC-20", "acc", "Plan upgrade by contact", "VPD", ["pricing", "pricingjs"],
  "Paid plans are not bought in the product. Each paid plan has a 'Discuss this plan' link to /contact?plan=<planId>.",
  "Route upgrades through a conversation rather than a checkout.",
  "Lets the vendor qualify the merchant, explain limits and agree a payment method before activation.",
  "Open the pricing page, choose 'Discuss this plan' on a paid plan, and submit the contact form with the plan preselected.",
  "The contact form (SUP-04).",
  notes="The Free plan is the only plan with a direct 'Start free' registration link.")
F("ACC-21", "acc", "Account deletion request", "VPD", ["delete", "privreq", "play"],
  "Deletion is requested through the privacy request form or by emailing support with the subject 'Delete My BosApp Account'. The team verifies identity, confirms authority over the records and explains retention exceptions.",
  "Meet the deletion right and the app-store account-deletion requirement.",
  "Gives a documented route to close an account and understand what must still be retained.",
  "Submit a privacy request or email support; the team reviews the request across account records, files, providers and backups.",
  "Identity verification by email or sign-in.",
  notes="Google Play requires both an in-app deletion path and an external web link for apps with account creation; BosApp publishes the external page. Whether an in-app path exists was not verified.")
F("ACC-22", "acc", "Marketing communication preferences", "VPD", ["privcomm", "privacy"],
  "A preferences page lets a user choose BosApp marketing channels. It requires sign-in. Store messages are controlled by the unsubscribe link in each message.",
  "Record and honour marketing consent for the platform's own messages.",
  "Separates platform marketing from vendor messages and prevents accidental opt-in to vendor campaigns.",
  "Sign in, open the communication preferences page, and change the choices.",
  "An account (ACC-01).",
  notes="Email and SMS marketing are off by default for new accounts, and existing contacts are not automatically opted in.")
F("ACC-23", "acc", "Privacy requests", "VPD", ["privreq", "privacy"],
  "A public form accepts requests for access, correction, deletion, portability, restriction and objection, with an optional store name or subdomain. Signed-in requests use the account email; other requests are confirmed by an emailed link.",
  "Give data subjects a single route to exercise their rights.",
  "Avoids ad-hoc email handling and creates a record of each request.",
  "Open /privacy/requests, choose the request type, describe the request, submit; the team aims to review verified requests within 30 days.",
  "Email delivery for confirmation.",
  notes="The form warns against sending passwords, bank or card details, identity documents or other people's records.")
F("ACC-24", "acc", "Cookie consent for advertising", "VO", ["home", "privacy", "bpage_sentral"],
  "A consent banner states that optional advertising tools from Google and Meta are off until the user accepts, with Reject optional, Accept optional and Preferences choices. The same banner appears on business pages.",
  "Keep advertising trackers off until consent is given.",
  "Meets the consent requirement for optional tracking and lets users change their choice later.",
  "On first visit, choose Reject, Accept or Preferences; the choice can be changed at any time from the footer.",
  notes="The privacy notice says choices may need to be set separately on different store domains. The banner was observed on www pages; the store subdomain footer shows a 'Cookie choices' link.")
F("ACC-25", "acc", "Data export of account records", "PV", ["guide", "privreq", "privacy"],
  "Reports can be exported to PDF and Excel, and a portability request can be made through the privacy form. No self-service export of all account data is documented.",
  "Let a merchant take their records out of the platform.",
  "Reduces lock-in and supports the portability right.",
  "Export individual reports, or submit a portability request and wait for the team to respond.",
  notes="The terms of service contain no data-export clause. The scope and format of a portability response are not published.")
F("ACC-26", "acc", "Account lock-out and brute-force protection", "NF", ["login", "forgot", "privacy"],
  "No lock-out policy, attempt limit, captcha or rate limit is described for sign-in or password reset.",
  notes="The privacy notice refers to security logs and fraud prevention as a legitimate interest, which does not establish a user-visible control.")

# -------------------------------------------------------------- dashboard ---
F("DSH-01", "dsh", "KPI cards", "VO", ["img_dash", "guide"],
  "Four cards show Total Revenue, Expenses, Profit and Total Clients. In the published screenshot they read NGN351,737.85, NGN280,000, NGN71,737.85 and 1.",
  "Give the owner a one-screen summary of money in, money out, the difference and the customer base.",
  "Replaces a mental tally of sales and expenses with four figures that can be checked at any time.",
  "Sign in; the dashboard opens with the four cards.",
  "Invoices, receipts, expenses and client records.",
  notes="The screenshot is labelled 'Actual BosApp interface · sample data'. Profit equals revenue minus expenses; no cost-of-goods component is shown.")
F("DSH-02", "dsh", "Outstanding payments metric", "VPD", ["guide"],
  "The dashboard metrics include outstanding payments.",
  "Show how much money is owed to the business at a glance.",
  "Makes receivables visible before they become a cash-flow problem.",
  "Sign in; the metric appears with the other dashboard figures.",
  "Unpaid invoices (DBT-01).",
  notes="The published screenshot does not show this card, so its exact placement and format were not observed.")
F("DSH-03", "dsh", "Quick actions", "VO", ["img_dash", "guide"],
  "Eight quick actions are shown: Create Invoice, Generate Receipt, New Quotation, Log Expense, Manage Clients, Products/Services, Reports and Send via WhatsApp.",
  "Put the most frequent tasks one tap from the home screen.",
  "Shortens the path from opening the app to recording a transaction.",
  "Sign in and choose a quick action; the matching workflow opens.",
  notes="'Send via WhatsApp' is a sharing action rather than a messaging feature; its target is not defined in the screenshot.")
F("DSH-04", "dsh", "Recent activity timeline", "VPD", ["guide"],
  "The dashboard includes a recent activity timeline.",
  "Show what happened recently without opening each module.",
  "Lets the owner spot unusual or missing entries.",
  "Sign in; recent activity is listed on the dashboard.",
  notes="Which events appear, and how far back the list goes, are not documented.")
F("DSH-05", "dsh", "Points and SMS balances in the navigation", "VPD", ["guide"],
  "The top navigation shows the points balance and the equivalent SMS units.",
  "Keep the spendable balance visible wherever the user is.",
  "Prevents a send from failing for lack of units and shows when a top-up is needed.",
  "Sign in; the balance is visible in the top bar and can be hovered for the conversion.",
  "The points wallet (PTS-01).")
F("DSH-06", "dsh", "Change badges on KPI cards", "VO", ["img_dash"],
  "Each KPI card carries a percentage badge; the sample shows +100% on revenue, expenses and profit and +0 on clients.",
  "Indicate direction of change against a previous period.",
  "Gives a quick sense of trend without opening a report.",
  "Sign in; badges appear on the cards.",
  notes="The comparison period is not defined in the screenshot, and a +100% badge on a first-period sample suggests a default rather than a computed comparison.")
F("DSH-07", "dsh", "Dashboard date filter", "NF", ["img_dash", "guide"],
  "No date-range or period selector is described for the dashboard or visible in the published screenshot. Date filters are documented for reports (RPT-06).",
  notes="The guide lists dashboard metrics without a period control.")
F("DSH-08", "dsh", "Notifications centre", "NF", ["img_dash", "guide", "play"],
  "No notification bell, inbox or alert centre is described for the web dashboard or the Android app.",
  notes="The Play listing does not mention push notifications either (see MOB-16).")
F("DSH-09", "dsh", "Global search", "NF", ["guide", "img_dash"],
  "No global search across clients, products, invoices and receipts is described. Search is documented inside the client list and the product list only.",
  notes="Client search (CLI-02) and product search (PRD-05) are module-level.")
F("DSH-10", "dsh", "Multiple businesses per account", "NF", ["guide", "register", "pricing"],
  "No account is described as holding more than one business, and no business switcher appears in the published dashboard.",
  notes="Registration creates one business in step 2; the plan table counts users, not businesses.")

# ---------------------------------------------------------------- clients ---
F("CLI-01", "cli", "Add client", "VPD", ["guide"],
  "A client record holds name, email, phone and address.",
  "Create the customer register that every invoice, receipt and balance depends on.",
  "Stops customer details being retyped or lost in chat threads.",
  "Open Clients, choose Add Client, complete the four fields and save.",
  notes="No duplicate detection, required-field rules or custom fields are documented.")
F("CLI-02", "cli", "Search and filter clients", "VPD", ["guide"],
  "The client list can be searched and filtered by name, email or phone.",
  "Find a customer quickly in a growing list.",
  "Removes the need to scroll through the whole list to record a sale.",
  "Open Clients and type in the search box or apply a filter.")
F("CLI-03", "cli", "Client detail with linked documents", "VPD", ["guide"],
  "The client detail view shows all invoices and receipts for that client.",
  "Give a complete history of what a customer has been billed and has paid.",
  "Answers 'what does this customer owe and what have they paid?' without opening several lists.",
  "Open Clients, choose a client, and review the invoices and receipts shown.")
F("CLI-04", "cli", "Edit client", "VPD", ["guide"],
  "Client details can be edited.",
  "Keep the register accurate as customers change phone numbers or addresses.",
  "Prevents stale contact details from reaching documents and messages.",
  "Open the client record, choose edit, change the fields and save.",
  notes="Whether edits propagate to existing documents is not documented.")
F("CLI-05", "cli", "Quick invoice from a client profile", "VPD", ["guide"],
  "A client profile offers a quick invoice action.",
  "Start an invoice with the customer already selected.",
  "Cuts the steps for the most common document task.",
  "Open a client profile and choose Quick Invoice; the invoice form opens with the client filled in.",
  "Invoicing (DOC-01).")
F("CLI-06", "cli", "Client outstanding balance", "VPD", ["guide"],
  "The client profile shows the total outstanding balance.",
  "Show how much each customer owes.",
  "Supports collection conversations with a single figure.",
  "Open a client profile; the outstanding balance is displayed.",
  "Unpaid invoices and partial payments (DBT-02).")
F("CLI-07", "cli", "Client ranking by revenue and transactions", "VPD", ["guide"],
  "The client report lists top clients by revenue and by transaction count.",
  "Identify the customers who matter most.",
  "Supports retention and prioritisation decisions.",
  "Open Reports, choose the client report, and review the ranking.",
  "Reports (RPT-03).")
F("CLI-08", "cli", "Customer tags and segments", "NF", ["guide", "bulksms"],
  "No tags, groups or segments are described for clients. Bulk SMS recipients can be selected from the workspace or typed as numbers, but no saved segment is mentioned.",
  notes="The older site text mentions 'selected customers', which does not establish a segmentation tool.")
F("CLI-09", "cli", "Lead capture and sales pipeline", "NF", ["guide", "features", "play"],
  "No lead, opportunity, stage, deal or pipeline concept appears in the guide, the features page or the Play listing. The client list is a record of customers, not prospects.",
  notes="This is the clearest boundary between BosApp's client register and a CRM (see Section 9).")
F("CLI-10", "cli", "Bulk import of clients", "NF", ["guide"],
  "No import from a spreadsheet or another system is documented for clients.",
  notes="The absence of import matters for a merchant moving from a spreadsheet or another app.")
F("CLI-11", "cli", "Client communication history", "NF", ["guide", "bulksms"],
  "No log of calls, messages or emails per client is described. SMS send history is a separate list with per-recipient delivery status (SMS-06).",
  notes="A communication timeline would require integration with the SMS and email providers.")
F("CLI-12", "cli", "Customer portal", "NF", ["guide", "store_nex", "faq"],
  "No customer login, statement view or self-service portal is described. Customers receive documents by WhatsApp or download and order through WhatsApp.",
  notes="Storefront shoppers have no account (see STF-23).")
F("CLI-13", "cli", "Loyalty programme", "NF", ["guide", "features", "play"],
  "No points-for-customers, rewards, tiers or loyalty scheme is described for shoppers. The points system is the merchant's own wallet.",
  notes="Loyverse, Moniebook and Square all describe customer loyalty features (see Section 21).")
F("CLI-14", "cli", "Per-client marketing consent", "PV", ["bulksms", "privacy"],
  "The bulk SMS page and the privacy notice require that recipients have agreed to receive messages, and marketing is off by default. No per-client consent field or opt-out list is described in the guide.",
  "Keep a record of who has agreed to receive promotional messages.",
  "Avoids sending promotional SMS to people who have not opted in.",
  "Not documented. The merchant is expected to send only to customers who have agreed.",
  notes="Consent is stated as a rule rather than enforced by a documented system field.")
