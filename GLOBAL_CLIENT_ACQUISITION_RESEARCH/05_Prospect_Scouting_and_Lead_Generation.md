# 05 - Prospect Scouting and Lead Generation

Agent: A02_icp_prospecting | Research date: 2026-12-03 | Companion to 04_Target_Audience_and_ICP_Research.md

**Rules this playbook follows:** do not contact anyone during research; never guess or construct email addresses; record only observable facts with the URL where you saw them; label everything you could not verify. Everything in Section 9 (Live Prospecting Demonstrations) is an **unsent research demonstration**.

**Access limits hit while producing this file (2026-12-03):** the research container's network blocked direct fetching of most websites (clutch.co, ycombinator.com, mediabistro.com, podnews.net all returned a network block), no logged-in LinkedIn/Apollo/BuiltWith Pro accounts were available, and the shared web-search quota ran out partway through. Live demos therefore rely on facts visible in search-engine extracts of the cited pages. **Before sending anything, open each evidence URL in your own browser and re-confirm every fact.**

---

## 1. The weekly prospecting system (20-50 qualified prospects per week)

| Day | Task | Time | Output |
|---|---|---|---|
| Mon | Pick 1 ICP + 1 service (from doc 04). Run 5-8 search queries from Section 2. | 90 min | 80-120 raw candidates in a sheet |
| Tue | 2-minute triage per candidate: open site, check the signal, discard non-fits. | 2-3 h | 40-60 survivors |
| Wed | 5-minute qualification per survivor using the scorecard (Section 7). Save the evidence URL + one screenshot. | 3-4 h | 20-50 qualified (score >= 10/16) |
| Thu | Find the public contact route exactly as shown on the site; identify a named decision-maker only if publicly named. Write the personalisation line. | 2-3 h | Outreach-ready rows |
| Fri | (When you are ready to do outreach - not during this research) send, log, schedule follow-ups for +3 and +7 business days. Review reply rates per ICP. | 1-2 h | Data for next week's ICP choice |

Spreadsheet columns (same as `_sources/live_demos.csv`): business_name, website, industry, service_category, country, company_size, decision_maker, job_title, public_business_email, contact_source, email_discovery_method, email_verification_status, identified_need, buying_signal, evidence_url, personalization_angle, recommended_service, proposed_offer, portfolio_to_provide, email_subject.

Funnel maths you should measure yourself (do not trust vendor averages): vendor-reported cold-email reply rates range from 0.45% (Belkins, strict net-new 2025 dataset) to ~3.4% (Instantly 2026 benchmark) to "10-34%" for trigger-based emails (vendor claims, undisclosed methods). With 50 well-researched prospects/week, even the pessimistic case gives you data within 4-6 weeks. (belkins.io, instantly.ai, leadsforge.ai - Self-reported vendor data.)

---

## 2. Google search operators and queries by service

Operators reference (all standard Google syntax): `site:` restrict to a domain; `inurl:` word in URL; `intitle:` word in page title; `"exact phrase"`; `-word` exclude; `OR`; `after:YYYY-MM-DD` / `before:` (date filter, works on many indexed pages); `*` wildcard. Use Tools > "Past month" to bias to fresh pages.

### 2.1 Resume / CV writing - B2B partners
```
site:co.uk "recruitment agency" "CV tips" -hays -reed -"robert walters"
"recruitment" "boutique" "submit your CV" site:co.uk
"career coach" "resume review" -"resume writing" site:com
"career coaching" "LinkedIn profile" "book a call" -"resume writing service"
"outplacement" "partner" OR "alliance" "career transition" small firm
intitle:"career coach" "immigrants" OR "newcomers" Canada resume
"resume writer" "subcontract" OR "overflow" OR "white label"
site:linkedin.com/jobs "resume writer" contract
site:indeed.com "resume writer" "remote" "contract"
"we're hiring" "resume writer" "independent contractor"
```
### 2.2 Resume - B2C demand discovery (to find *where* job seekers ask)
```
site:reddit.com/r/resumes "worth paying" resume writer after:2026-06-01
site:reddit.com "laid off" "resume" "help" after:2026-09-01
"WARN notice" layoffs [state] November 2026
```
### 2.3 Website redesign / booking for local services
```
"call to book" OR "call us to schedule" dentist [city]
"call today to schedule" "family owned" plumbing [city]
intitle:"book appointment" -calendly -acuity -fresha [service] [city]
"powered by wix" OR "made with squarespace" physiotherapy [city]
"© 2021" OR "© 2020" "all rights reserved" chiropractor [city]
"request an appointment" "we will call you back" clinic [city]
inurl:contact "fill out the form" "within 48 hours" [service] [city]
```
Google Maps queries (in maps.google.com): `dentist in Leeds`, `physiotherapist Manchester`, `med spa Austin TX`, `HVAC contractor Columbus OH`. Filter mentally for: 4.5+ rating with 50+ reviews (busy, has budget) AND website link that lacks a "Book" button. Google Business Profile sometimes shows a "Book online" button; if absent and the website has none, that's your gap.

### 2.4 Content / SEO for B2B SaaS
```
site:*.com inurl:blog "B2B" "SaaS" "2023" -2025 -2026  (then open and check last post date)
"Series A" OR "seed round" SaaS announced after:2026-06-01 -techcrunch
site:producthunt.com/products "B2B" launched 2026
site:ycombinator.com/companies B2B hiring "marketing"
intitle:"blog" "[product category] software" "read more" (inspect dates)
```
### 2.5 Email marketing / copy for Shopify brands
```
"powered by Shopify" skincare -klaviyo
inurl:/collections/all "free shipping over" [niche]
site:myshopify.com [niche]
"cdn.shopify.com" "[niche]" (search engines index some source text inconsistently; better: use BuiltWith/Wappalyzer on each candidate)
```
Then: Wappalyzer on the store. No Klaviyo/Omnisend/Mailchimp/Privy detected + Meta Ad Library shows active ads = priority prospect.

### 2.6 Video editing / short-form
```
site:youtube.com "podcast" "full episode" [niche] (sort by upload date)
"hiring" "video editor" "podcast" part-time remote
site:linkedin.com/jobs "podcast video editor" contract
site:podnews.net/job video editor
site:remotive.com "video editor"
"looking for an editor" podcast site:x.com OR site:twitter.com
```
### 2.7 Social media management
```
site:instagram.com [business type] [city]  (check last post date manually)
"follow us on Instagram" [service] [city] (then check if account is stale)
"hiring" "social media manager" part-time remote small business
```
### 2.8 Paid ads
- Meta Ad Library (facebook.com/ads/library): country = US/UK, category = All ads, keyword = niche ("skincare", "dentist", "roof repair"). Filter active ads; note "Started running on" date and number of creatives. Page transparency shows admin locations (hint of an existing agency abroad).
- Google Ads Transparency Center (adstransparency.google.com): search a domain to see whether it runs Google ads.
```
"free consultation" "limited time" [service] [city] (landing pages from ads)
```
### 2.9 SEO / technical
```
site:[domain] (count indexed pages; compare to competitor)
[service] [city] (see who ranks; prospects on page 2 with good reviews are ideal)
```
### 2.10 VA / ops / bookkeeping
```
site:linkedin.com/jobs "virtual assistant" "part-time" remote
"executive assistant" "remote" "contract" "10-20 hours"
"bookkeeper" "QuickBooks Online" "part-time" remote contract
site:upwork.com/freelance-jobs bookkeeping (public job category pages)
```
### 2.11 AI & automation
```
site:linkedin.com/jobs "Zapier" OR "Make.com" OR "n8n" contract
"automation specialist" "part-time" agency
"GoHighLevel" "hiring" "VA" OR "automation"
"Airtable" "operations" "contract" startup
```
### 2.12 Data / Power BI / Excel
```
site:linkedin.com/jobs "Power BI" contract remote
"Excel expert" "freelance" OR "contract" "financial model"
"dashboard" "Power BI" "consultant" small business
```
### 2.13 Translation / tutoring / consulting
```
"Yoruba" OR "Hausa" OR "Igbo" translator "request for proposals"
"expanding to Nigeria" OR "launch in Nigeria" fintech 2026
"Nigeria market entry" consultant
```

---

## 3. Directory and platform sources (what each is good for)

| Source | Best for | Free access? | How to use | Nigeria note |
|---|---|---|---|---|
| Google Maps | Local service businesses | Free | Search "[service] in [city]", open each listing, check website/booking | Accessible |
| Yelp (US) | Local services, review counts | Free browsing | Category + city; high reviews but weak site = target | Accessible |
| Clutch.co | Agencies (to subcontract to) | Free browsing | Filter small agencies (2-49 staff) in US/UK; pitch white-label | Accessible in browser (blocked in this research container) |
| Crunchbase | Funding/growth triggers | Free account with unpublished limits; Pro reported $49/mo (yr1 annual) - $99 monthly; API free tier removed (2026 reports, verify) | Use news + company profiles; paid for advanced search/export | Card payment from Nigeria may need a dollar card |
| Product Hunt | New launches, founders | Free | Browse daily/weekly launches; product pages show makers | Accessible |
| Y Combinator directory | Funded startups, hiring | Free | Directory has a "hiring" filter (YC blog); static pages like /companies/location/new-york/hiring | Accessible in browser |
| Wellfound | Startup jobs incl. contract roles | Free for candidates | Job type "contract" filter; remote filter shows timezone/country policy | Some roles location-restricted; read policy |
| Meta Ad Library | Who is spending on ads | Free | Keyword + country + active ads | Accessible |
| Google Ads Transparency Center | Who runs Google ads | Free | Search domain/advertiser | Accessible |
| Shopify store lists | DTC brands | BuiltWith lists paid (reported $295+/mo); free alternatives: manual Google + Wappalyzer | Use operators in 2.5 | - |
| YouTube | Creators/podcasts | Free | Search niche + "podcast", filter "This month", check Shorts tab | Accessible |
| Job boards (LinkedIn Jobs, Indeed, Remotive, We Work Remotely, Podnews jobs, Mediabistro) | Budgeted needs | Free browsing | See Section 4 | Many posts are US-only - read eligibility |
| Upwork / Fiverr | Inbound marketplace | Free to join (Connects cost on Upwork) | Covered in other reports | Payouts via Payoneer etc. |

---

## 4. Job boards as a lead source

A job post is a public statement of budget + need + timeline. Three ways to use it:
1. **Apply** (if open to your location and you want employment).
2. **Pitch fractional/contract** when: part-time, per-episode/per-project pay, "contract", "5-10 hrs/week", open 30+ days, or company < 50 staff. Example language: "If a part-time hire is hard to fill, I can cover this on a per-episode contract from next week, starting with one paid trial episode."
3. **Mine the post for adjacent needs**: a "Marketing Coordinator" post listing "manage email, social, website updates" = 3 freelance services to unbundle.

Do not: misrepresent your location/eligibility; bypass a platform where you met the client if its terms forbid it.

---

## 5. Trigger tools (free first)

| Trigger | Free tool | Setup |
|---|---|---|
| Funding rounds | Google Alerts: `"raises" "seed round" SaaS`, `"Series A" "[niche]"`; TechCrunch funding tag via RSS; Crunchbase News | Alerts -> "As-it-happens" -> RSS into Feedly/Inoreader |
| Product launches | Product Hunt daily; Google Alert `"launches" "[niche]" "today"` | Check weekly |
| New locations | Google Alert `"opens new location" [service] [city]`; local business journals | Weekly |
| Hiring | LinkedIn/Indeed job alerts for target titles; YC "hiring" pages | Daily email alerts |
| Ad spend | Meta Ad Library saved searches (manual) | Weekly |
| Content staleness | Your own sheet: re-check blog dates monthly | Monthly |
| Layoffs (B2C resume demand) | Google Alert `"layoffs" [industry] [city]`; state WARN notice pages (US) | Weekly |

Timing: several vendor sources recommend contacting within 24-48h of a trigger (prospeo.io, cleverly.co) - unverified vendor advice, but low-cost to follow.

---

## 6. Free vs paid lead databases (prices as reported 2026-12-03; verify on vendor pages)

| Tool | Free tier (reported) | Paid (reported) | Use it for | Conflicts / caveats |
|---|---|---|---|---|
| Apollo.io | Conflicting: 75 credits/month (900/yr) per several sources; others report 10,000 email credits/month or 720/month; limits reportedly change without warning | $49 / $79 / $119 per seat/mo (annual); ~$59/$99/$149 monthly | Company/people search by title, size, industry | **Sources conflict** - check apollo.io/pricing |
| Hunter.io | 50 credits/month shared across Domain Search, Email Finder, Verifier (Hunter help centre) | Paid tiers on hunter.io/pricing | Shows emails *publicly found* on the web for a domain, with source URLs | Older sites still say 25 searches - outdated. For this project's demos we do **not** use email-finder outputs; contact route = what the business publishes |
| BuiltWith | Free single-site lookup | Reported $295 / $495 / $995 per month | Tech-stack lists (e.g., Shopify stores without Klaviyo) | Older posts quote $199 - stale |
| Wappalyzer | Browser extension free; account reported 50 lookups/month | Reported from ~$250/mo | One-site tech checks | Verify on wappalyzer.com |
| Crunchbase | Free account, limits unpublished | Pro reported $49-99/mo | Funding triggers | Capterra/G2 list no free version - conflict |
| Vibe Prospecting / Explorium (MCP in your workspace) | Exploration preview free (masked); samples/exports cost credits | Credit-based | Events (funding, hiring dept growth), tech stack filters | Not run in this research to avoid spending credits |
| Google + Maps + Wappalyzer + PageSpeed | Free | - | Everything in this playbook | Time-intensive, but highest-quality personalisation |

Recommendation: for the first 8 weeks use the free stack (Google, Maps, Ad Library, Wappalyzer, PageSpeed, job boards). Only pay for a database once one ICP shows replies and you need volume.

---

## 7. Qualification scorecard (copy into your sheet)

| # | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Observable need with evidence URL | none | indirect | direct & specific |
| 2 | Budget evidence | none | has staff/tools | job post with pay / ads running / funding |
| 3 | Trigger recency | none | 90-180 days | < 90 days |
| 4 | Decision-maker | unknown | contact form only | named on site + public contact route |
| 5 | Proof match (your portfolio) | none | adjacent | same deliverable & industry |
| 6 | Time-zone / async fit | local required | workable | clear overlap |
| 7 | Payment feasibility (Nigeria) | unclear | platform only | direct invoice ok |
| 8 | Ethics & compliance | red flag | minor risk | clean |

**>= 10 pursue | 7-9 nurture (re-check monthly) | <= 6 or any red flag: reject.**

---

## 8. Buying-signal library

| Signal | Where to observe | Service(s) | Strength | How to phrase it (observable, not judgmental) |
|---|---|---|---|---|
| Job post: part-time/contract role you do | Job boards | Any | Very high | "I saw your [title] listing on [board]..." |
| Job post open 30+ days | Job boards ("posted 45 days ago") | Any | High | "...in case you're still covering this..." |
| "Call to book" only, no online booking | Website | Website/booking, automation | High | "Your site asks visitors to call to book..." |
| Mobile LCP > 4s / failing CWV | PageSpeed Insights | Web, SEO | Medium-high | "PageSpeed shows mobile LCP of X s (Google's 'poor' threshold is 4s)..." |
| Copyright footer 2+ years old | Website | Web | Medium | Avoid mentioning directly; pair with a stronger signal |
| No clear primary CTA above fold | Website | Web, CRO, copy | Medium | "The homepage doesn't show a single next step..." |
| Last blog post > 90 days | Blog | Content/SEO | Medium-high | "Your last article was published [date]..." |
| Shopify + no ESP detected | Wappalyzer | Email marketing | High | "I couldn't find an email sign-up or welcome flow..." |
| Active Meta ads | Meta Ad Library | Ads, creative, video, landing pages | High (budget proof) | "I noticed you're running [N] ads since [date]..." |
| Recent funding | Crunchbase/TechCrunch | Content, dev, design, ops | High | "Congrats on the [round]..." |
| New product launch | Product Hunt, blog | Content, video, design | High | "Saw the launch of [product] on [date]..." |
| New location | News, GBP | Web, local SEO, booking | High | "Congrats on opening in [area]..." |
| Long-form video, no Shorts/clips | YouTube Shorts tab, Instagram | Short-form video, SMM | Medium-high | "Your episodes are long-form only; no Shorts tab yet..." |
| Social account dormant > 60 days | Instagram/Facebook | SMM | Medium | Only mention if they link it from their site |
| Publishes CV advice for candidates | Recruiter blog | Resume B2B | Medium | "Your CV tips post on [date] shows you invest in candidate quality..." |
| Coach sells coaching but not writing | Coach site | Resume B2B (white-label) | Medium-high | "Your packages cover coaching; if clients ask for the written CV..." |
| Layoff news | News, WARN notices | Resume B2C, outplacement partners | High (for B2C) | Never target individuals with layoff mentions in cold email; use content/Reddit instead |
| Job post mentions Zapier/Make/n8n | Job boards | Automation | High | "Your listing mentions Zapier..." |
| Manual "we'll reply in 48 hours" form | Website | Automation, chatbot | Medium | "...an instant confirmation and booking link could..." |
| Hiring receptionist/admin | Job boards | Booking, VA, automation | Medium-high | "...booking automation could take some calls off the desk" |
| Data-heavy role posts (reporting) | Job boards | Power BI/Excel | High | "Your listing mentions weekly Excel reporting..." |

---

## 9. Live Prospecting Demonstrations (UNSENT RESEARCH DEMONSTRATIONS)

> **Status: unsent research demonstrations. Nobody was contacted.** Decision-makers are listed only where publicly named on the cited page; none were confirmable in this session, so all are "not identified". No email address was guessed or constructed. Email verification status for all: **not verified**.
>
> **Method limitation (important):** direct page fetches from the research container were blocked by its network policy, so each fact below is what the search engine's extract of the cited page showed on 2026-12-03. Before using any demo, open the evidence URL, re-confirm the fact, check whether the job/post is still live, and find the contact route on the business's own site.
>
> **Coverage note:** the coordinator suggested demos for website/booking (local business), SaaS blog SEO, Shopify email, and agency automation. I could not verify a specific real business for those four before the shared search quota ran out, and I will not invent one. Section 9.7 gives a 20-minute procedure per service to complete them yourself. The five demos below cover five different service lines using businesses whose signals I could observe.

### Demo 1 - Podcast video editing (long-form, fractional): The 33rd Team LLC

| Field | Detail |
|---|---|
| Business | The 33rd Team LLC (NFL analysis media; listing location New York, NY) |
| Evidence URL | https://www.mediabistro.com/jobs/3543008629-remote-part-time-podcast-video-editor-for-nfl-shows |
| Observed (search extract, 2026-12-03) | Listing titled "Remote Part-Time Podcast Video Editor for NFL Shows"; seeks a remote contract editor for **two weekly video podcasts**; part-time seasonal, **approx. 5-10 hrs/week**; turning **multi-camera and Riverside recordings** into "polished, story-driven episodes"; listing ~68 days old at time of search. |
| Not verified | Whether the role is still open; eligibility for non-US contractors; company size; decision-maker. |
| Decision-maker | Not identified (not publicly named in what I could see). |
| Contact route | Apply via the listing (job board). Company email: not found - use the listing / company contact form. |
| Why it qualifies | Budgeted, recurring (weekly), explicitly contract and part-time, async-friendly; listing open ~2 months suggests possible difficulty filling (inference). Score: need 2, budget 2, recency 1, DM 1, proof (depends on your reel) 1, TZ 1, payment 1, ethics 2 = **11/16 pursue** (if you have a sports/podcast edit sample). |
| Recommended service | Per-episode multi-cam podcast edit + 3 vertical clips per episode as an add-on. |
| Supporting material | 60-90s reel of a multi-cam podcast edit (Riverside footage if possible); a before/after clip; turnaround commitment (e.g., 24-48h); time-zone note (WAT = ET+6h, so overnight turnaround for US mornings). |

**Cold message draft (via the listing's apply route) - UNSENT**
> Subject: Contract editor for your two weekly NFL podcasts (multi-cam, Riverside)
>
> Hi 33rd Team hiring team,
>
> Your listing for a part-time podcast video editor mentions two weekly shows recorded multi-cam in Riverside, at roughly 5-10 hours a week. That's the workflow I edit in: syncing Riverside's separate tracks, cutting between angles on the speaker, tightening dead air, and adding lower-thirds and chapter markers.
>
> I'm based in Nigeria (UTC+1), so a recording finished in a US afternoon can be edited overnight and be ready for review by your next morning.
>
> Here's a 90-second sample of a multi-cam podcast I edited: [link]. If it's useful, I'm happy to edit one episode as a paid trial at my standard per-episode rate before you commit to anything longer.
>
> Thanks,
> [Name] | [portfolio link]

**Follow-up draft (+5 business days) - UNSENT**
> Hi again - following up on the editor role. If you've already hired, a backup editor for weeks when volume spikes (draft week, playoffs) may still help. I can also cut 3 vertical clips per episode for Shorts/Reels. Sample: [link]. Thanks, [Name]

---

### Demo 2 - Resume/CV writing B2B partnership: Thornbaker (UK recruitment)

| Field | Detail |
|---|---|
| Business | Thornbaker (UK recruitment agency) |
| Evidence URL | https://www.thornbaker.co.uk/blog/2025/10/top-tips-to-make-your-cv-stand-out |
| Observed (search extract) | Blog post "Top Tips to Make Your CV Stand Out", published October 2025 (date in URL path); the post states that using a recruitment agency is one of the best ways to find your next role. |
| Not verified | Company size, sectors, whether they already offer CV writing, current contact details, decision-maker. |
| Decision-maker | Not identified. |
| Contact route | Not found - use the contact form/details on thornbaker.co.uk (check the Contact page). |
| Why it qualifies | Publishes candidate CV advice -> cares about candidate CV quality; UK agencies submit CVs to clients and often reformat them (inference). Score: need 1, budget 1, recency 0 (post >1 yr old), DM 1, proof 2 (your core skill), TZ 2, payment 2, ethics 2 = **11/16 pursue**. |
| Recommended service | White-label "CV polish for shortlisted candidates": 48-hour turnaround, agency-branded template, priced per CV with a monthly bundle. Alternative: a candidate-facing referral (agency refers candidates who need a full rewrite). |
| Supporting material | 2 anonymised before/after UK CVs (2 pages, UK spelling, no photo); one agency-branded template mock-up; a one-page process + GDPR note (how you handle candidate data, deletion after delivery). |

**Cold email draft - UNSENT**
> Subject: CV polishing for your shortlisted candidates (white-label)
>
> Hello Thornbaker team,
>
> I read your October 2025 post on making a CV stand out. It's clear you put effort into helping candidates present well.
>
> I'm a CV writer, and I work with recruiters on one specific step: when a strong candidate's CV undersells them, I rewrite it within 48 hours in your template, so it's ready to send to your client. Your consultants keep the relationship and I stay behind the scenes.
>
> Two anonymised before/after examples are here: [link]. Candidate data is handled under a simple data-processing note and deleted after delivery.
>
> Would a paid trial on your next 2-3 candidates be useful?
>
> Kind regards,
> [Name] | [portfolio link]

**Follow-up (+7 business days) - UNSENT**
> Hello again - a short follow-up. If white-label isn't a fit, some agencies prefer a referral arrangement instead: you send candidates who need a full rewrite to me, and I quote them directly. Happy to send a one-page outline. [Name]

---

### Demo 3 - Content writing (candidate-advice content series): Coburg Banks (UK recruitment)

| Field | Detail |
|---|---|
| Business | Coburg Banks (UK recruiter) |
| Evidence URLs | https://coburgbanks.co.uk/blog/5-essential-cv-tips/ ; https://coburgbanks.co.uk/blog/how-to-impress-recruiters-with-your-cv/ |
| Observed (search extract) | Blog posts "5 (More) Essential CV Tips" (including a tip that recruiters search CVs by keywords) and "11 Insider Secrets Revealed: How to Impress Recruiters With Your CV (VIDEO)" (states candidates have roughly 30 seconds to impress a recruiter). |
| Not verified | Post dates, publishing frequency, company size, decision-maker, contact route. |
| Decision-maker | Not identified. |
| Contact route | Not found - use contact form/details on coburgbanks.co.uk. |
| Why it qualifies | Invests in candidate-advice content (content is part of their marketing). Gap is **not yet verified** - check post dates: if the last post is >90 days old, the signal becomes strong. Current score: need 1, budget 1, recency 0, DM 1, proof 2, TZ 2, payment 2, ethics 2 = **11/16** but **conditional** on confirming a freshness gap; otherwise nurture. |
| Recommended service | Monthly candidate-advice article pack (2-4 posts on CV, interview, salary negotiation in their sectors) written by a CV specialist, plus a downloadable CV template as a lead magnet to capture candidate emails. |
| Supporting material | 2 published or sample articles on CV/ATS topics; a proposed 3-month content calendar for their sectors. |

**Cold email draft - UNSENT**
> Subject: A CV specialist writing your candidate advice posts?
>
> Hello Coburg Banks team,
>
> Your post on CV tips makes a point I make to clients all the time: recruiters search CVs by keyword, so wording matters as much as layout.
>
> I write CVs professionally, and I also write candidate-advice content for recruiters: CV, interview and salary topics, written from inside the work. One idea for you is a downloadable "recruiter-approved CV template" that candidates swap their email for, which builds your candidate database.
>
> Samples: [link]. I could draft one article on a topic of your choice as a paid trial.
>
> Best regards,
> [Name]

**Follow-up (+7 business days) - UNSENT**
> Hello again - here are three title ideas for your sectors in case they're useful, whether or not we work together: [3 titles]. [Name]

---

### Demo 4 - Social media management / short-form clip distribution: Talking Feds

| Field | Detail |
|---|---|
| Business | Talking Feds (podcast; weekly video roundtable) |
| Evidence URL | https://podnews.net/job/talking-feds-3/part-time-video-editor |
| Observed (search extract) | A part-time remote video editor job for a **weekly video version of its roundtable**; listing **closed June 26, 2026**. |
| Inference | The show invested in a weekly video format in 2026; the role probably got filled, so a long-form editor pitch is likely too late. The adjacent opportunity is distribution: clips, captions, scheduling across Shorts/Reels/TikTok/LinkedIn. |
| Not verified | Current clip/social activity (check their YouTube Shorts tab and Instagram before pitching - if they already post daily clips, **reject**); company size; decision-maker; contact route. |
| Decision-maker | Not identified. |
| Contact route | Not found - use the contact route on the show's website or the podcast page. |
| Score | need 1 (unverified), budget 2 (paid editor), recency 1 (~5 months), DM 0, proof 1, TZ 1, payment 1, ethics 2 = **9/16 nurture** until the Shorts/social gap is confirmed. |
| Recommended service | "Clip and distribute" package: 5 captioned vertical clips per episode + scheduling + monthly performance summary. |
| Supporting material | Clip examples from a talk/news-style show (caption style, hook-first edit); a sample one-week posting calendar. |

**Cold email draft - UNSENT (send only after confirming the gap)**
> Subject: Turning each weekly roundtable into 5 short clips
>
> Hi Talking Feds team,
>
> Earlier this year you hired an editor for the weekly video version of the roundtable. I noticed [observed fact - e.g., "the YouTube channel has no Shorts in the last 30 days"; insert only if true].
>
> I edit and schedule short clips for talk shows: I pick the strongest 30-60 second exchanges, caption them for silent viewing, and schedule them across Shorts, Reels and LinkedIn.
>
> Here are three sample clips from a similar format: [link]. Would a paid trial on one episode help you judge the fit?
>
> Best,
> [Name]

**Follow-up (+7 business days) - UNSENT**
> Hi again - I put together a mock clip plan for one recent episode (timestamps + hook lines) so you can see the approach: [link]. No obligation. [Name]

---

### Demo 5 - Executive CV & LinkedIn profile writing referral partnership: FD Capital (UK CFO/finance recruiter)

| Field | Detail |
|---|---|
| Business | FD Capital (UK recruiter for CFO/FD roles) |
| Evidence | Search extract (2026-12-03) of FD Capital pages stated it publishes CFO-focused career tips and that "its founder regularly offers tips and advice to candidates". Exact page URL was not captured before the search quota ran out; locate it on fdcapital.co.uk (domain to be confirmed in your browser). |
| Not verified | Domain, founder name, post dates, size, contact route. |
| Decision-maker | Founder (named on their site per the extract - **name not recorded here; confirm on site**). |
| Contact route | Not found - use contact form/details on their site. |
| Why it qualifies | Executive candidates (CFO/FD) have high willingness to pay for CV + LinkedIn profiles; the founder already produces candidate advice, which suggests interest in candidate presentation (inference). Score: need 1, budget 1, recency 0 (unknown), DM 1, proof 1 (depends on your executive samples), TZ 2, payment 2, ethics 2 = **10/16 pursue cautiously**. |
| Recommended service | Executive CV + LinkedIn profile rewrite for finance leaders; offered as a referral partnership (agency refers interim/permanent CFO candidates; you deliver; optional referral fee or discounted rate for their candidates). |
| Supporting material | One anonymised CFO/FD CV (board-level achievements, P&L, fundraising, M&A); LinkedIn headline + About rewrite example; confidentiality statement. |

**Cold email draft - UNSENT**
> Subject: Board-level CVs for your CFO candidates
>
> Hello [Founder name if confirmed on site / FD Capital team],
>
> I've read your advice for finance leaders. It's practical and specific to CFO searches.
>
> I write executive CVs and LinkedIn profiles for finance leaders, focused on the things boards look for: P&L ownership, fundraising, transactions and transformation, each with a number attached.
>
> Some of your candidates may come to you with CVs that undersell them. I'd be glad to be the specialist you refer them to, either at a reduced rate for your candidates or white-label under your brand.
>
> An anonymised CFO example is here: [link]. Would a 15-minute call be useful?
>
> Kind regards,
> [Name]

**Follow-up (+7 business days) - UNSENT**
> Hello again - in case it's useful for your candidates regardless, here is a one-page "CFO CV checklist" I use: [link]. Happy to co-brand it with FD Capital. [Name]

---

### Demo 6 (bonus) - White-label podcast editing for a production company: Podcast Plus Media

| Field | Detail |
|---|---|
| Evidence URL | https://www.glassdoor.com/job-listing/part-time-podcast-video-editor-remote-contract-podcast-plus-media-JV_KO0,46_KE47,65.htm?jl=1009889408767 |
| Observed (search extract) | Part-time, project-based, contract podcast (video) editor; **$25 per episode** flat rate; edits audio and video from **StreamYard** recordings. |
| Not verified | Company website (a separate search for "Podcast Plus Media" returned no matching company page), location, decision-maker, eligibility. |
| Assessment | Real budget signal, but **$25/episode is low**: if an episode takes 2-3 hours, that is about $8-12/hour. Qualifies only if episodes are short or templated. Score **8/16 - nurture/likely reject on price**. Included as a teaching example of rejecting on rate. |

---

### 9.7 Completing the four suggested demos yourself (20 minutes each)

| Service | Find (query) | Verify (free tool) | Record (evidence) | Reject if |
|---|---|---|---|---|
| Website redesign/booking - US/UK local business | Google Maps: `physiotherapist Leeds` / `dentist Columbus OH`; pick 4.5+ stars, 50+ reviews | Open site: is there a "Book online" button? PageSpeed mobile LCP; Wappalyzer for Wix/old WordPress | URL of the "call to book" text; PageSpeed report URL | Booking widget already present (Fresha, Dentally, Jane, Calendly) or franchise site |
| SEO/content - small B2B SaaS with inactive blog | `site:producthunt.com/products B2B` -> open product site -> /blog | Note last post date; check post count | Blog URL + last post date | Last post < 60 days ago or content team listed |
| Email marketing - Shopify brand | `"powered by Shopify" [niche]` or Ad Library keyword | Wappalyzer: no Klaviyo/Omnisend; subscribe and wait 24h for welcome email | Screenshot of Wappalyzer + note "no welcome email within 24h on [date]" | ESP with active flows already |
| Automation - small agency | `site:linkedin.com/jobs "Zapier" agency contract` or Clutch small agencies | Job post text; site contact form behaviour | Job post URL | Requires on-site/US-only employment |

Write each row into `_sources/live_demos.csv` format and never fill `public_business_email` unless the address is printed on the business's own site; if not, write "not found - use contact form".

---

## 10. Recommendations (separate from evidence)

1. Start with Demo 2-type prospects (UK boutique recruiters) and Demo 5-type (specialist exec recruiters): 25/week each, using queries in 2.1. These use your core skill and have the clearest proof.
2. Add one job-board-driven service (video editing or VA) where budgets are explicit; reject sub-floor rates (Demo 6).
3. Keep the free stack for 8 weeks; track reply rate per ICP; only then consider Apollo/BuiltWith (and resolve the Apollo free-tier conflict on its pricing page first).
4. Re-verify every observation the day you send; stale signals (closed jobs, old posts) hurt credibility.

---

## Sources

| # | Source | URL | Evidence type |
|---|---|---|---|
| 1 | Apollo pricing summaries (conflicting) | https://markaicode.com/pricing/apollo-io-pricing/ ; https://www.salesgear.io/blog/apollo-pricing/ ; https://prospeo.io/s/apolloio-pricing | Expert opinion (third-party) |
| 2 | Hunter free plan (help centre) | https://help.hunter.io/en/articles/11060999-what-s-included-in-hunter-s-free-plan | Official documentation |
| 3 | Hunter pricing update 2021 | https://hunter.io/blog/pricing-update-february-2021/amp | Official documentation (historic) |
| 4 | BuiltWith plans | https://builtwith.com/plans | Official documentation |
| 5 | Rework - Wappalyzer vs BuiltWith | https://resources.rework.com/tools/sales-intelligence/wappalyzer-vs-builtwith | Expert opinion |
| 6 | Crunchbase free vs paid (support) | https://support.crunchbase.com/hc/en-us/articles/360062989313-What-is-the-Difference-between-a-Free-Crunchbase-Account-and-Crunchbase-Paid-Subscriptions | Official documentation |
| 7 | Crunchbase API free tier removed (2026) | https://dev.to/agenthustler/crunchbase-api-in-2026-free-tier-gone-what-startup-data-hunters-do-now-1177 | Anecdotal discussion |
| 8 | YC blog - directory hiring filter | https://www.ycombinator.com/blog/the-yc-directory | Official documentation |
| 9 | YC hiring page example | https://www.ycombinator.com/companies/location/new-york/hiring | Official documentation |
| 10 | Wellfound - job search features | https://wellfound.com/blog/7-best-job-search-features-on-angellist-talent-you-might-not-know-about | Official documentation |
| 11 | Wellfound review (caveats) | https://www.moneycrashers.com/wellfound-review/ | Expert opinion |
| 12 | Buffer - Meta Ad Library | https://buffer.com/resources/meta-ad-library/ | Expert opinion |
| 13 | WordStream - Facebook Ad Library | https://wordstream.com/blog/ws/2023/06/06/facebook-ad-library | Expert opinion |
| 14 | web.dev - CWV thresholds | https://web.dev/articles/defining-core-web-vitals-thresholds | Official documentation |
| 15 | Klaviyo benchmarks | https://klaviyo.com/products/email-marketing/benchmarks | Official documentation (vendor) |
| 16 | Belkins cold email response rates | https://belkins.io/blog/cold-email-response-rates | Self-reported (vendor dataset) |
| 17 | Instantly benchmark report | https://instantly.ai/report-page | Self-reported (vendor) |
| 18 | Leadsforge - event triggers | https://www.leadsforge.ai/blog/how-event-triggers-boost-cold-outreach | Self-reported (vendor) |
| 19 | Cleverly - trigger-based cold email | https://www.cleverly.co/blog/trigger-based-cold-email | Self-reported (vendor) |
| 20 | Mediabistro - The 33rd Team listing | https://www.mediabistro.com/jobs/3543008629-remote-part-time-podcast-video-editor-for-nfl-shows | Independently verifiable evidence |
| 21 | Glassdoor - Podcast Plus Media listing | https://www.glassdoor.com/job-listing/part-time-podcast-video-editor-remote-contract-podcast-plus-media-JV_KO0,46_KE47,65.htm?jl=1009889408767 | Independently verifiable evidence |
| 22 | Podnews - Talking Feds listing | https://podnews.net/job/talking-feds-3/part-time-video-editor | Independently verifiable evidence |
| 23 | Thornbaker CV tips (Oct 2025) | https://www.thornbaker.co.uk/blog/2025/10/top-tips-to-make-your-cv-stand-out | Independently verifiable evidence |
| 24 | Coburg Banks CV tips | https://coburgbanks.co.uk/blog/5-essential-cv-tips/ | Independently verifiable evidence |
| 25 | Coburg Banks video CV post | https://coburgbanks.co.uk/blog/how-to-impress-recruiters-with-your-cv/ | Independently verifiable evidence |
| 26 | Remotive - Hireframe podcast editor | https://remotive.com/remote/jobs/all-others/podcast-video-editor-4258536 | Independently verifiable evidence |
| 27 | Careerminds Global Alliance | https://careerminds.com/global-alliance | Official documentation |
