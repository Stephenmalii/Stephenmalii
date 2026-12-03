# Tools & Software Comparison: Notes (A10_tools)

Companion to `_sources/tools.csv` (97 rows), which becomes `16_Tools_and_Software_Comparison.xlsx`.
Research date: 2026-12-03. Audience: a Nigeria-based freelancer (main skill: resume/CV/LinkedIn writing) looking for clients in the US, UK, Canada, Australia and Europe, and for remote jobs.

---

## 1. Methodology and how much to trust each row

**What was done**
1. I tried to load each vendor's official pricing page. **Every direct page fetch failed** because the session's network allowlist blocked it (upwork.com, freelancer.com, contra.com, himalayas.app, zerobounce.net and g2.com all failed on DNS). No logged-in browser was available, so dashboards, Upwork's Membership page, Sales Navigator and the Fiverr seller panel could not be inspected.
2. I then used web search, which returns summaries of official pages and third-party reviews. About 25 searches ran before **the shared web-search budget for this run ran out**. Searches covered the freelance marketplaces, the remote job boards, LinkedIn, Sales Navigator, Apollo, Hunter, Snov.io and Clay.
3. Data for verification tools, cold-email tools, email hosting, CRM, proposal tools, portfolio tools, scheduling tools and automation/AI tools could **not** be checked this run.

**How to read the CSV columns**
- `pricing_checked_date = "2026-12-03 (third-party sources via search; official page fetch blocked)"`: the figure comes from search results that summarise the official page or 2025-2026 reviews. Treat it as indicative. Where sources disagree, the conflict is written into the cell.
- `pricing_checked_date = "not verified 2026-12-03 ..."`: no price was checked. The paid-price cell says "could not verify". Free-plan cells marked "(general knowledge)" describe the long-standing structure of the product, such as "free CRM" or "free browser extension". They were **not** re-checked and may have changed. Open `pricing_url` before relying on them.
- No price in the CSV comes from memory. Where I had no verified source, the cell says "could not verify".

**Evidence classes used** (see `_sources/A10_tools.csv`):

| Class | Examples used |
|---|---|
| Official documentation | Upwork resources/support, Fiverr help, Malt help, LinkedIn compare-plans, FlexJobs pricing, Himalayas pricing, Jobgether FAQ, Snov.io KB, Clay docs |
| Expert opinion (blogs/reviews, often commercially biased) | Snov.io on Apollo, CASRAI on Hunter, Landbase on Clay, Lilach Bullock on Contra, Wise on PPH, Nigerian fintech guides |
| First-person / anecdotal | Legit.ng freelancer withdrawal story, Fiverr community thread on Seller Plus price |
| Research inference | Nigeria eligibility where no official statement was found (e.g., Malt, Wise) |

**What to re-check first once official sites are reachable.** These items affect money directly.
1. Upwork's fee on each offer and the Freelancer Plus price shown in *Settings > Membership*.
2. The Fiverr Seller Plus price ($29 vs $49 conflict).
3. Contra's payout methods for Nigeria-resident users.
4. Whether Wise lets Nigeria residents open receiving accounts.
5. Current Payoneer fees (https://www.payoneer.com/fees/).

---

## 2. Freelance marketplaces: platform by platform

### Upwork (Use now)
- **Fees (evidence: Official documentation, via search summary).** Contracts started on or after **1 May 2025** carry a **variable freelancer fee of 0-15%**. The rate is set per contract, shown on the offer, and locked once the contract starts. Contracts started before 1 May 2025 keep the flat 10%. Sources: https://www.upwork.com/resources/is-upwork-free and https://support.upwork.com/hc/en-us/articles/211062538.
- **Connects.** Basic accounts get 10 free Connects a month, and extra Connects cost $0.15 each, per the pricing page as summarised (https://www.upwork.com/pricing).
- **Freelancer Plus.** One summary of the pricing page lists **$19.99/month with 100 Connects and 0% freelancer fees**. Another source says Upwork no longer publishes one universal price and shows it per account. **Conflict: confirm in your own account.**
- **Direct contracts.** Fee reported as 5% on Basic and 0% on Plus.
- **Nigeria.** Open to Nigerians and widely used. Withdrawals go via Payoneer, direct-to-local-bank options, or USD into Grey/Raenest/Cleva accounts. Nigerian guides disagree on Payoneer transfer fees: one says $0 and another says about $1.50, plus FX spread (https://techeconomy.ng/best-platform-to-withdraw-from-upwork-in-nigeria-2026, https://www.getcleva.com/blog/how-to-receive-payments-from-upwork-in-nigeria-in-2025). These are vendor-biased.
- **For resume writing.** Upwork has steady demand from US/UK job seekers and executives. Spend Connects only on jobs posted under 24 hours ago, with payment verified, from clients with hire history.
- **Practical search queries in Upwork:** `"resume writer" OR "CV writer"`, `"LinkedIn profile" optimization`, `"executive resume"`, `"federal resume"`, `"ATS resume"`, `"cover letter"`. Save each one as a feed with alerts.

### Fiverr (Use now)
- **Fees.** The **20% seller commission** is consistent across sources and includes tips. Buyers pay about 5.5% plus a $3.50 small-order fee (third-party). Clearance takes 14 days, or a reported 7 days with Seller Plus.
- **Seller Plus price conflict.** Sources give $29 or $49/month, and one forum thread says it rose to $49 (https://community.fiverr.com/public/forum/boards/ask-the-community-xsm/posts/fiverr-seller-plus-price-increased-to-usd49-or-month-cz5up48pyb). Skip it until you have steady orders.
- **Nigeria.** Works for Nigerians. Payoneer or bank transfer is the practical payout. Sources disagree on PayPal, so assume PayPal will not work for receiving.
- **Fit.** Productised packages such as "ATS resume + cover letter, 3 days" and "LinkedIn profile rewrite". The resume category is saturated, so pick a niche gig (e.g., "nurse resume for US/UK NHS", "career-change resume for tech").

### Contra (Use now, mainly as an invoicing and contract tool)
- **0% freelancer commission.** On the free plan, clients pay $15 or $29 per payment over $500. **Contra Pro** is reported at $29/month or $199/year, but one January 2026 source shows Pro as "contact sales" (https://www.lilachbullock.com/contra-fees-and-how-freelancers-get-paid/, https://contra.com/commission-free).
- **Nigeria.** **Not verified.** contra.com could not be loaded. Before relying on it, confirm which payout methods Nigeria-resident users get.
- **Use case.** Send off-platform clients, such as those you find on LinkedIn or by cold email, a Contra proposal/contract/invoice link. This gives them escrow-like comfort without the 10-20% marketplace cut.

### Freelancer.com (Later)
- Freelancer fee of 10% or $5 minimum on projects. Membership prices are reported from Basic $4.99/month to about $99/month, and sources conflict (older Wise figures are outdated). The official page shows temporary 0%-commission promotions (https://www.freelancer.com/feesandcharges).
- High bid competition and many low-budget jobs. Use it only to land a few first reviews, if at all.

### PeoplePerHour (Later)
- Gives 15 free proposal credits a month, which do not roll over (https://wise.com/gb/blog/peopleperhour-review).
- The service fee is reported to start at about 20% and fall with client spend. This is unconfirmed on an official page.
- The buyer base skews to the UK, which suits UK-format CV writing.
- Nigeria-focused blogs say it is usable from Nigeria with Payoneer or bank payouts. Those are low-quality, affiliate-style sources.

### Guru (Skip), Workana (Skip), Legiit (Skip)
- **Guru:** job fee reported at 9%, falling to about 5% with a roughly $39.95/month membership. Traffic is low.
- **Workana:** single-source tiered fee (20%, then 10%, then 5%). The client base is Latin American and Spanish/Portuguese-speaking.
- **Legiit:** an SEO/content niche. No fee data could be verified.

### Toptal (Skip for resume writing)
- Toptal takes no freelancer commission. It runs a multi-week screening (up to about 5 weeks, per Wise). The "top 3%" acceptance claim was **not verified**. It has no resume-writing category.

### Malt (Skip)
- A European platform. Fees are deducted from the project amount (https://help.malt.com/hc/en-150/articles/29567589850002), and third-party figures conflict.
- It is **probably not available** to Nigeria residents because it appears to require residency or a business entity in a supported European country. This is research inference and was not confirmed.

### "Payoneer marketplace"
- I found no evidence that Payoneer runs a job marketplace. It is a **payout rail** integrated with Upwork, Fiverr and others (https://www.payoneer.com/freelancer-marketplace-payment/). Do not confuse it with Freelancer.com.

### Marketplace summary table

| Platform | Freelancer fee | Monthly cost to start | Nigeria | Verdict |
|---|---|---|---|---|
| Upwork | 0-15% variable (from 1 May 2025) | $0 (10 Connects); Connects $0.15 | Yes | Use now |
| Fiverr | 20% | $0 | Yes (Payoneer/bank) | Use now |
| Contra | 0% | $0 | Payouts unverified | Use now as invoicing tool |
| Freelancer.com | 10% / $5 min | $0; plans from ~$4.99 | Yes | Later |
| PeoplePerHour | ~20% falling (unconfirmed) | $0 (15 credits) | Reportedly yes | Later |
| Guru | ~9% to 5% | $0 | Likely | Skip |
| Workana | 20/10/5% (1 source) | $0 | Unverified | Skip |
| Toptal | 0% | $0 | Yes (global) | Skip (no resume category) |
| Malt | Varies | $0 | Likely no | Skip |
| Legiit | Unverified | $0 | Unverified | Skip |

---

## 3. Remote job boards: platform by platform

Nearly all remote boards are **free for job seekers** and charge employers. The real constraint for a Nigerian applicant is **location eligibility**: many "remote" jobs are limited to US, UK or EU residents or time zones. Apply only to listings marked "Anywhere", "Worldwide", "EMEA" or "Africa", or to listings that explicitly name Nigeria.

| Board | Seeker cost (evidence) | Nigeria usefulness | Verdict |
|---|---|---|---|
| We Work Remotely | No seeker charge found; employer posts paid | Use "Anywhere in the World" filter | Use now |
| Remote OK | Free browsing; seeker premium mentioned, no price found | Worldwide filter | Use now |
| Himalayas | Free; Plus $9/mo; Max $29/mo (https://himalayas.app/pricing) | Country-eligibility filter is very useful | Use now |
| Remotive | Free public listings; employer $358/$398 | Worldwide filter | Use now |
| Jobgether | Free: 5 matches/week, manual apply; Premium has 7-day trial, price not found | Location-eligibility matching | Later |
| Working Nomads | Free list; premium exists, price not found | OK | Later |
| Remote.co | Free for seekers (secondary source) | Many US-only listings | Later |
| Jobspresso | No seeker pricing found | Low volume | Later |
| Wellfound | Free for seekers (general knowledge) | Startup roles, often time-zone bound | Later |
| Indeed | Free | Remote US roles usually need US work authorisation; ng.indeed.com for local roles | Use now (filtered) |
| Glassdoor | Free | Research employer pay and reviews | Later |
| LinkedIn Jobs / Premium Career | Free; Premium Career $29.99 vs $39.99/mo (conflict) | Fully available | Free now; Premium later |
| FlexJobs | Trial $2.95; ~$24.95/mo, $39.95/3mo, $59.95/yr (third-party, Mar 2026); older official $71.40/yr | Mostly US-restricted roles | Skip |

**Ready-to-use search strings**
- LinkedIn Jobs: `("resume writer" OR "career coach" OR "recruiting coordinator" OR "talent sourcer") AND (remote) AND ("worldwide" OR "EMEA" OR "Africa")`, with location set to "Nigeria" and "Remote" ticked.
- Google, to find board listings open to Nigeria: `site:weworkremotely.com "anywhere in the world" writer`, `site:remoteok.com "worldwide" recruiter`, `site:himalayas.app "Nigeria" remote jobs`.
- Jobs that fit a resume writer's skills: recruiting coordinator, sourcer, career services coach, content writer (HR tech), and customer success for HR/ATS SaaS.

---

## 4. Prospecting, verification and sending (direct client acquisition)

### What was verified
- **LinkedIn Sales Navigator Core:** US$119.99/month per licence, or $1,079.88/year (official compare-plans page, https://business.linkedin.com/sell/sales-navigator/compare-plans). Older pages show $99.99. **Later:** too expensive before you have a proven offer.
- **Apollo:** Basic $49, Professional $79 and Organization $119 per user per month, billed annually. Monthly billing is about $65/$99. The free plan's credit figure conflicts across sources (~75/month vs 1,200/year) (https://snov.io/blog/apollo-io-pricing/, a competitor source). **Use the free plan now** to search for prospects.
- **Hunter:** free 50 credits/month. Starter is $49/month, or $34/month billed annually (https://www.casrai.org/guides/hunter-io-pricing, checked Aug 2026).
- **Snov.io:** free trial of 50 credits/month (https://snov.io/knowledgebase/?p=38550). Starter is about $29-39/month depending on billing.
- **Clay:** free 100 data credits/month. The old Starter plan was $149/month. A 2026 restructure reports **Launch $185** and **Growth $495**, with Data Credits split from Actions (https://landbase.com/blog/clay-pricing; https://docs.clay.com/en/articles/9654243-free-vs-starter-vs-explorer-vs-pro-vs-enterprise-plans). **Later.**

### Not verified this run (prices marked "could not verify")
Crunchbase, RocketReach, Lusha, ContactOut, Prospeo, BuiltWith (lists), Wappalyzer (bulk), Similarweb, Outscraper and Ubersuggest. Their free tools, such as Meta Ad Library, Google Maps, PageSpeed Insights, Ahrefs Webmaster Tools and the Wappalyzer extension, are long-standing free products. They are marked "general knowledge".

All five **email verifiers** (ZeroBounce, NeverBounce, Bouncer, MillionVerifier, Reoon) and all eight **cold-email senders** (Instantly, Smartlead, Lemlist, Woodpecker, Saleshandy, GMass, Mailmeteor, YAMM) are unverified on price. In the CSV, the Gmail-native mail-merge tools (GMass, Mailmeteor, YAMM) are rated "Use now" because they fit a volume of 20-40 hand-personalised emails a day. Instantly, Smartlead and Saleshandy are rated "Later", for when you scale across several inboxes.

### Which prospects to target for a resume writer
B2C job seekers are hard to cold-email. These segments buy resume work in a repeatable way:
1. **Career coaches and outplacement firms** that subcontract resume writing (US/UK/CA/AU).
2. **Recruitment agencies** and **university career services** that need CV refresh programmes.
3. **Immigration/relocation consultants** whose clients need Canada-, UK- or Australia-format CVs.
4. Individuals reached through **LinkedIn content and DMs**, not cold email.

Example Apollo free search: Titles `"Career Coach" OR "Founder"`, Keywords `"career coaching" OR "outplacement"`, Location `United States, United Kingdom, Canada, Australia`, Employees `1-50`. Then:
- run the domains through Hunter or Snov free credits,
- verify the addresses (see `anthropic-skills:email-verifier` or a verifier free trial),
- send through Gmail with Mailmeteor or YAMM.

**Compliance.** For UK/EU recipients, B2B cold email falls under GDPR and PECR. Email corporate addresses only, state why you are contacting them, and include an easy opt-out. For the US, CAN-SPAM requires a valid physical postal address and an opt-out. These are general legal norms, not legal advice.

---

## 5. Nigeria access notes (payments are the bottleneck)

| Need | Works from Nigeria? | Notes / evidence |
|---|---|---|
| Receive from Upwork/Fiverr | Yes | Payoneer (official integration); also direct bank or fintech USD accounts. Fees disputed across Nigerian guides. |
| Receive direct USD from US clients (ACH) | Yes, via Grey / Raenest / Geegpay | Grey reported at 0.8% ACH deposit (min $2), 1% conversion, 0.5% withdrawal (third-party). Raenest and Geegpay fees not verified. |
| Receive GBP/EUR | Yes, via the same fintechs (not verified per product) | Check whether accounts are in your own name. Some clients reject fintech accounts. |
| PayPal (receive) | Treat as **No** | Nigerian guides report PayPal cannot receive in Nigeria. Sources conflict, so verify at https://www.paypal.com/ng. |
| Stripe (direct merchant account) | Treat as **No** for Nigeria-registered individuals (general knowledge, not verified this run) | Use Paystack (Stripe-owned) for card payments once international card acceptance is enabled, or a Grey payment link. |
| Wise | Likely restricted for Nigeria residents (general knowledge, verify) | Do not plan around Wise. |
| HoneyBook | No (US/Canada businesses only) | Use Google Docs + Contra or PandaDoc instead. |
| Bonsai / Dubsado payments | Limited | Their payment processing runs on Stripe/PayPal. You can still use their contracts. |
| Deel | Yes, if the client uses Deel | Common for foreign employers paying Nigerian contractors (general knowledge). |
| Paying for SaaS in USD | Often hard with naira cards because of FX limits (research inference) | Use a USD virtual card from a fintech such as Grey, Raenest or Geegpay (verify card availability). |

**Practical payout setup**
1. Open Payoneer for marketplace payouts.
2. Open one USD receiving account (Grey or Raenest) for direct clients.
3. Keep a second one (e.g., Geegpay) as a backup.
4. Before the first large payment, test each route with a small transfer and record the effective naira rate you received.

---

## 6. Free stack recommendation (what to use now)

| Job | Free tool |
|---|---|
| Inbound marketplace | Upwork Basic (10 free Connects/mo) plus one niche Fiverr gig |
| Off-platform contracts and invoices | Contra free (0% to freelancer) or a Google Docs contract template |
| Portfolio | Notion public page or Carrd free, with 3 anonymised before/after resumes in Google Drive (PDF) |
| Booking calls | Cal.com free or Calendly free (one event type) |
| Video personalisation | Loom free (short videos) |
| Design | Canva free |
| Email | Zoho Mail free on your domain, if the free plan is available in your region (verify); otherwise Gmail |
| Domain | Cloudflare Registrar (at-cost) or Namecheap; Cloudflare Email Routing for forwarding |
| Lead sourcing | Apollo free, Hunter free (50/mo), Snov.io free (50/mo), LinkedIn free search, Meta Ad Library, Google Maps |
| Verification | Free trial credits from a verifier, plus Hunter/Snov built-in verification |
| Sending | Gmail + Mailmeteor or YAMM free daily quota |
| CRM | HubSpot CRM free or Google Sheets |
| Jobs | Himalayas, WWR, Remote OK, Remotive, LinkedIn, Jobgether free |
| AI drafting | ChatGPT free / Claude free (fact-check; strip client personal data first) |
| Payments | Payoneer + Grey/Raenest |

---

## 7. Stacks by monthly budget

Prices are only those verified above. Items marked "price unverified" need checking at their `pricing_url` before you budget for them.

### $0/month
The free stack in section 6. Budget for **time**:
- 10 targeted Upwork proposals a month on free Connects,
- 20-30 personalised cold emails a day to career coaches and agencies,
- 3 LinkedIn posts a week.

### About $30/month
| Item | Cost | Evidence |
|---|---|---|
| Extra Upwork Connects (e.g., 100 Connects) | ~$15 at $0.15 each | Upwork pricing page, via search |
| Domain (.com) | ~$1/month amortised (price unverified) | Cloudflare/Namecheap |
| Himalayas Plus (optional, for job hunting) | $9 | Himalayas pricing |
| Remaining ~$5 | Verifier pay-as-you-go credits (price unverified) | n/a |

**Alternative:** Upwork Freelancer Plus at a reported **$19.99** (if your account shows that price), plus a domain and verifier credits. If the 0%-fee claim holds for your account, Plus is the best $20 you can spend once you win more than about $200/month on Upwork. Verify before buying.

### About $100/month
| Item | Cost | Evidence |
|---|---|---|
| Upwork Freelancer Plus | $19.99 reported (verify) | Upwork pricing summary |
| Hunter Starter (annual billing) | $34/mo | CASRAI, Aug 2026 |
| or Apollo Basic (annual) | $49/user/mo | Snov.io/G2 summaries |
| Google Workspace for an outreach inbox | price unverified | workspace.google.com/pricing |
| Verifier credits | price unverified | n/a |
| Loom/Calendly paid (optional) | price unverified | n/a |

Hold off on Sales Navigator ($119.99/month) and Clay ($149-185+/month) until one channel is producing paying clients. Each costs more than this whole budget on its own.

---

## 8. Key conflicts found between sources
1. **Upwork Freelancer Plus.** One summary gives $19.99/month with a 0% fee; another says the price varies by account.
2. **Fiverr Seller Plus.** $29 vs $49/month; one forum thread reports a rise to $49.
3. **Contra Pro.** $29/month ($199/year) vs "contact sales".
4. **FlexJobs.** About $59.95/year (Mar 2026 third-party) vs $71.40/year on an older official FAQ.
5. **LinkedIn Premium Career.** $29.99 vs $39.99/month.
6. **Apollo free credits.** About 75/month vs 1,200/year vs higher claims.
7. **Clay.** Old Starter $149 vs new Launch $185 / Growth $495 structure.
8. **Payoneer.** Fee for Upwork transfers reported as $0 vs about $1.50; naira conversion spread estimated at 1-3%.
9. **PayPal in Nigeria.** Nigerian guides say receiving does not work, but one Fiverr guide still lists PayPal as a withdrawal option.

## 9. Access limitations hit
- Every direct fetch to vendor websites failed: the session's network allowlist blocked them (DNS failure). Hosts tried include upwork.com, freelancer.com, contra.com, himalayas.app, zerobounce.net and g2.com.
- The shared web-search budget ran out after about 25 searches. Verification, cold-email, hosting, CRM, proposal, portfolio and automation pricing were therefore not checked. Those rows say "could not verify".
- No logged-in access to Upwork, Fiverr, LinkedIn or Sales Navigator dashboards.

---

## Sources
- Upwork, Is Upwork free: https://www.upwork.com/resources/is-upwork-free
- Upwork support (fees): https://support.upwork.com/hc/en-us/articles/211062538
- Upwork pricing: https://www.upwork.com/pricing
- Raenest, Upwork fees for African freelancers: https://www.raenest.com/es-ar/blog/upwork-fees-for-african-freelancers
- Fiverr Seller Plus help: https://help.fiverr.com/hc/en-us/articles/360017140717
- Fiverr community, Seller Plus $49: https://community.fiverr.com/public/forum/boards/ask-the-community-xsm/posts/fiverr-seller-plus-price-increased-to-usd49-or-month-cz5up48pyb
- Contra commission-free: https://contra.com/commission-free
- Lilach Bullock, Contra fees: https://www.lilachbullock.com/contra-fees-and-how-freelancers-get-paid/
- Freelancer.com fees: https://www.freelancer.com/feesandcharges
- Wise, PeoplePerHour review: https://wise.com/gb/blog/peopleperhour-review
- Wise, Toptal vs Upwork: https://wise.com/us/blog/upwork-vs-toptal-comparison
- Malt help, fees: https://help.malt.com/hc/en-150/articles/29567589850002
- Jobbers.io fee encyclopedia: https://www.jobbers.io/the-freelance-platform-fee-encyclopedia-every-fee-on-every-platform-documented/
- Payoneer marketplace payouts: https://www.payoneer.com/freelancer-marketplace-payment/
- TechEconomy, Upwork withdrawal Nigeria 2026: https://techeconomy.ng/best-platform-to-withdraw-from-upwork-in-nigeria-2026
- Cleva, Upwork payments Nigeria 2025: https://www.getcleva.com/blog/how-to-receive-payments-from-upwork-in-nigeria-in-2025
- Legit.ng, Upwork withdrawal: https://www.legit.ng/business-economy/technology/1667589-how-withdraw-earnings-upwork-nigeria-free-2025/
- Abokiforex, Payoneer in Nigeria: https://abokiforex.app/guides/how-to-use-payoneer-in-nigeria
- FlexJobs pricing: https://www.flexjobs.com/pricing
- Himalayas pricing: https://himalayas.app/pricing
- Jobgether free vs premium: https://jobgether.com/faq/answer/whats-the-difference-between-the-free-and-premium-plan
- Working Nomads premium: https://workingnomads.com/premium-subscription
- Remotive cost: https://support.remotive.com/en/article/how-much-does-it-cost-1cdq0y7/
- LinkedIn Sales Navigator plans: https://business.linkedin.com/sell/sales-navigator/compare-plans
- Salesbread, LinkedIn Premium 2026: https://salesbread.com/how-much-does-linkedin-premium-cost/
- Snov.io, Apollo pricing: https://snov.io/blog/apollo-io-pricing/
- CASRAI, Hunter pricing: https://www.casrai.org/guides/hunter-io-pricing
- Snov.io KB, trial: https://snov.io/knowledgebase/?p=38550
- Clay docs, plans: https://docs.clay.com/en/articles/9654243-free-vs-starter-vs-explorer-vs-pro-vs-enterprise-plans
- Landbase, Clay pricing 2026: https://landbase.com/blog/clay-pricing
