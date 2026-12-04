# 01 — Master Research Report: Global Freelance Client Acquisition, Cold Email and Remote Employment

**Prepared for:** a Nigeria-based freelancer whose main skill is resume writing, who wants international clients (US, UK, Canada, Australia, Europe) and remote employment.
**Research dates:** 3–4 December 2026.
**Scope:** files 02–20 in this folder. This report summarises them, settles conflicts between them, and gives the final recommendations.
**Sources:** about 245 unique URLs, recorded in `19_Research_Source_Database.xlsx`.

> **How to read this report.** Each claim is tagged by type: **[E]** evidence with a source in the linked file; **[V]** vendor or self-reported data (directional only); **[R]** our recommendation or inference. Prices were checked on 2026-12-03, mostly through search-result extracts of the official pages, and should be re-checked before you pay or publish. Nothing in this project contacted anyone, sent anything, applied anywhere, or bought anything.

---

## Part A — How the research was done, and its limits

| Item | Finding |
|---|---|
| Browser | Headless Chromium + Playwright in a cloud container. **No browser profiles and no logged-in sessions.** The user's own computer was not attached. |
| Direct web access | The container's network proxy blocked direct requests to Google, Reddit, LinkedIn, YouTube, Upwork, job boards, Hunter and most vendor sites. Page fetches (WebFetch) were also blocked for most hosts. |
| What worked | The web-search tool, which returned summaries of the pages it found. Most findings therefore come from **search-result extracts of the cited pages**, not from reading full pages. Each file marks what it could not verify. |
| Not accessible | LinkedIn feed and Sales Navigator; private Facebook groups; paid dashboards (Apollo, BuiltWith Pro, Clay); YouTube transcripts. The 19 YouTube videos in file 11 were assessed at title and description level only. |
| Apollo connector | Failed to connect: the proxy refused its host. |
| Search budget | The research workers share a cap of about 200 searches per turn. It ran out partway through the first pass. Some prices (video, SEO, VA, bookkeeping, sending tools, email hosting) are marked "could not verify". |
| Parallel work | 10 research workstreams ran in parallel (files 03–14, 16). They were interrupted once by an account usage limit and then resumed. |

**What this means for you:** the strategic conclusions are well supported, because several independent sources agree. Individual prices, platform eligibility for Nigeria, and the live-demo details should be re-opened in your own browser before you rely on them. File 20 lists exactly what to re-check.

---

## Part B — The answers to your 41 questions

### Market opportunities

**1. What freelance skills are worth selling?**

[E] AI has **hit plain writing hardest**:
- Brookings / Hui-Reshef-Zhou: freelancers in AI-exposed work got −2% monthly jobs and −5.2% earnings after ChatGPT.
- Bloomberry (5M jobs): writing posts −33%, translation −19%, customer service −16%.

Demand is **growing** for:
- video (+39%);
- web design (+10%);
- graphic design (+8%);
- AI integration (+178%);
- AI skills in general (+109%);
- chatbots (+71%);
- e-commerce management (+130%) (Upwork In-Demand Skills 2026).

[V] Fiverr's Fall 2025 search data shows faceless YouTube +488% and AI automation +136%. These are search volumes, not orders. Full detail is in file 08 and file 14.

[R] The services worth selling are those where **human judgement, format expertise or implementation** is the product. These include:
- niche resume and career documents (federal, NHS nursing, Canadian newcomer, Australian Key Selection Criteria);
- AI and automation implementation;
- email flows tied to revenue;
- video editing and short-form clips;
- website redesign with a maintenance retainer;
- LinkedIn ghostwriting for executives.

**2. Which have the strongest commercial opportunities?**

[R] These are the top of the scored matrix in `02_Freelance_Skills_Opportunity_Matrix.xlsx` (Scored_Ranking sheet). Scores are inferences, not measurements.

| Rank | Service | Score |
|---|---|---|
| 1= | Klaviyo email marketing | 27 |
| 1= | Zapier/Make/n8n automation | 27 |
| 3= | Ad creatives | 26 |
| 3= | AI chatbots | 26 |
| 3= | AI agents | 26 |
| 6= | Email copywriting | 25 |
| 6= | LinkedIn ghostwriting | 25 |
| 6= | Ad scripts | 25 |
| 6= | Booking websites | 25 |
| 6= | Website maintenance | 25 |
| 6= | Short-form clipping | 25 |
| 6= | AI UGC video | 25 |
| 6= | E-commerce management | 25 |

File 08 §14 adjusts this ranking for **your** skills:
1. AI automation for recruiters and small businesses
2. Recruitment assistant
3. LinkedIn ghostwriting
4. Klaviyo email flows
5. AI chatbots
6. Website redesign plus maintenance
7. Short-form video
8. Grant writing
9. YouTube scripts
10. Career-services bundle

**3. Who buys them?**

Small and medium businesses (owners and founders); marketing managers at companies of 10–200 people; agencies that need overflow or white-label capacity; recruiters, career coaches and outplacement firms (for resume work); creators and podcasters (for video); and individual job seekers (B2C resume work). File 04 has ideal customer profiles for every category, and file 06 maps which job title makes the decision.

**4. Which markets should I target first?**

[R] **The UK first, then the US, then Canada and Australia.**
- The UK is in your working hours: WAT is UTC+1; the UK is UTC+0/+1.
- The UK has big international-recruitment flows, especially nurses.
- UK B2B law allows cold email to limited companies, but not to sole traders (file 07).

The **US** has the highest prices and the most permissive email law (CAN-SPAM opt-out regime). The catch is that afternoon and evening Lagos time is when US prospects are working.

**Canada and Australia** need consent, or "conspicuous publication" (the address is published openly on the business's own site) plus a message relevant to the person's role. Email only addresses published on their own sites. **Avoid cold email to Germany and Austria**, which require consent even for B2B.

**5. Which opportunities are accessible from Nigeria?**

[E]
- **Upwork and Fiverr:** both accessible, paying out via Payoneer or a local bank. Upwork's freelancer fee has been variable (0–15%) since May 2025. Fiverr takes 20%.
- **Contra:** 0% commission; payout eligibility for Nigeria is not verified.
- **PayPal:** can now receive in Nigeria via a Paga wallet (TechCabal, Jan 2026). Older guides say otherwise, so treat it as a backup only.
- **Stripe:** does not onboard Nigeria-registered businesses directly. Use Paystack or Flutterwave payment links, Payoneer invoices, or Grey / Raenest / Geegpay USD accounts.
- **AI-training platforms:** Outlier reportedly **excludes Nigeria** (Techsoma, May 2026). Mercor's official supported-countries page lists Nigeria (file 14), though another extract did not show it; check before applying. Nigerian-language AI data roles (Yoruba, Igbo, Hausa, Fulfulde) are the clearest Nigeria-eligible openings in that sector.

See files 10 §4.3, 12 §4–6 and 16.

### Client discovery

**6. Where do I find potential customers?**

File 05 §2 has copy-paste Google queries for each service. File 05 §3 lists directories: Google Maps, Clutch, the YC directory (it has a hiring filter), Wellfound (contract filter), Crunchbase news, Meta Ad Library, and Shopify store discovery. Job boards double as lead sources (file 05 §4). File 11 covers social listening on LinkedIn, X, Reddit and Facebook groups.

For resume B2B specifically, look for:
- career coaches selling resume packages;
- nurse-recruitment agencies and OSCE/NCLEX prep schools;
- immigration and relocation consultants;
- small UK recruitment agencies.

File 13 §5 covers all of these.

**7. How do I identify the right target audience?**

Pick **one ICP per week**: an industry, plus a company size, plus a country, plus a visible trigger. Use the ICP cards in file 04, and the targeting by technology, hiring, growth, website and social signals in file 04 and file 05 §8 (the buying-signal library).

**8. How do I know whether a prospect needs my service?**

Only from **observable evidence with a URL**. Examples:
- a job post for the skill (the strongest budget signal);
- a stale blog;
- no online booking;
- poor Core Web Vitals (Google's thresholds: LCP > 4s is poor);
- a Shopify store with no email tool installed;
- outdated CV samples.

Score each prospect with the 8-criterion scorecard (file 05 §7). Pursue at 10/16 or higher; reject on any red flag.

**9. How do I find the decision-maker?**

Use the decision-maker matrix in file 06. In companies under 20 people, the owner or founder decides. For content, go to the marketing or content manager. For resume B2B, go to the agency owner, head of talent, or the coach themselves. Find them on company team and about pages, LinkedIn public search, press releases, Companies House (UK) and OpenCorporates, podcast guest bios, and association directories.

**10. How do I find their business email?**

Follow the responsible workflow in file 06:
1. Publicly listed on their website.
2. Their team or contact page.
3. A free finder tier. [E] Hunter gives 50 credits a month, Snov.io 50, Prospeo about 100, Apollo a free plan whose size sources disagree on.
4. A verifier. [E] MillionVerifier gives 200 free credits; Reoon, DeBounce and others charge about $12–60 per 10,000 checks.

Label each address **publicly listed**, **tool-discovered** or **verified**. Never send to an unverified guess. Clearbit's free tools closed in April 2025.

### Cold email

**11. How do successful freelancers write their cold emails?**

[E/V] Every dataset agrees: **short (20–90 words), specific to the recipient, and a low-friction ask**.
- Hunter: 20–39 words performed best.
- Instantly 2026: under 80 words, 4–7 steps.

Self-reported tests show that a subject or first line about something the prospect did recently lifted replies sharply (e.g. 4% → 23%). The anatomy is: **observation → problem → why it matters → offer → proof link → yes/no question**. File 03 §6 and §12 have short, medium and detailed models, and 30+ examples are in the register in file 03 §10.

**12. What should the subject line say?**

Lowercase, 2–6 words, specific and plain. Examples: "your nurse candidates' CVs", "question about {company} hiring", "{podcast} episode 112 intro". Avoid hype and false "Re:". Subject types and examples, with notes on how reliable each is, are in file 03 §5.

**13. How should the email begin?**

With one **verifiable observation** about them, not a compliment and not your name. Example: "Saw you're hiring a contract video editor for The Show — the last three episodes' clips only went to YouTube, not Shorts." The good and bad opener bank is in file 09.

**14. How should the service be presented?**

As one specific, small entry offer tied to the observation. Examples: "I'll rewrite 2 candidate CVs so you can compare." "60-second Loom on your booking page." Then one sentence on the outcome, using no claims you can't prove.

**15. What proof should I provide?**

**One** link to the most relevant sample: an anonymised before/after for resumes, a Loom audit for websites and SEO, a 30-second recut for video, a workflow demo for automation. The matrix in file 03 §7 shows what to provide for each service, and file 08 shows what is reasonable to give free versus charge for.

**16. Should I attach a resume, portfolio, audit, proposal or sample?**

**No attachments in the first email.** They hurt deliverability and trust. Link to one item instead. Send PDFs (proposal, full portfolio) **after they reply**. For job applications, attach or upload a CV only where the employer asks for it.

**17. What CTA should I use?**

On the first touch, an **interest question**: "Worth sending over?" "Open to me taking 2 CVs this week?" [V] Gong: interest CTAs did better on the first touch, while specific-time CTAs did better once a deal was active. Ask for a call only after they engage.

**18. How do I encourage a meaningful reply?**

Relevance, plus timing (a trigger in the last 90 days), plus a tiny ask, plus credible proof, plus a real person sending from a healthy domain. What recipients say about why they ignore or reply is in file 03 §9. Measure **positive replies and paid outcomes**, not opens. Apple Mail privacy features inflate open counts.

**19. How do I follow up?**

Two or three follow-ups, about 4 and 10 days later, **each adding something new** (a sample, an insight, an answer to a likely objection). Then a polite break-up note, and stop. [V] Instantly says 42% of replies come from follow-ups; Belkins found almost no lift from one generic follow-up. So make each follow-up useful.

**20. How do I avoid spam and deliverability problems?**

Use a separate domain; set up SPF, DKIM and DMARC; use Google Workspace or Zoho; warm up through real conversations; start at about 5 cold sends a day and rise slowly to 20–40 a day per inbox; send plain text with no attachments or tracking at first; keep bounces under 2% and spam under 0.3%; give a one-line opt-out and a postal address; keep a suppression list. Country law is covered in file 07 Part 4. Not legal advice.

### Social media

**21. How do freelancers use YouTube to learn client acquisition?**

File 11 catalogues 19 relevant videos from creators such as Alex Berman, Nick Saraev, Jordan Platten and Ryan Ramshaw (Upwork). We could see **descriptions only, not transcripts**, so their claims (e.g. Saraev's 5–10% reply rate) are self-reported. YouTube is also a **prospecting ground** for video editors, thumbnail designers and scriptwriters.

**22. How do they find clients through LinkedIn?**

[E] LinkedIn bans automation tools, and it does not publish its invite limit (third parties estimate 100–200 a week).

[R] The method:
1. Optimise your profile as a landing page.
2. Search hiring posts ("looking for a freelance" OR "contract" + skill).
3. Comment usefully on posts by people you'd like to work with.
4. Send a short connection note with no pitch, then a DM with a specific observation.
5. Move to email or a call.

Sales Navigator Core costs about $99.99–119.99 a month (the price depends on region and page version) and is optional.

**23. How do they use Instagram and Facebook?**

**Instagram:** research the business profile (the contact button, bio link, posting frequency), then send a DM with one specific observation and an offer to share an idea. Best suited to design, social media, video and local businesses.

**Facebook:** use groups to find buying requests ("looking for recommendations", "need someone to"). Follow each group's rules, help before you pitch, and offer to DM rather than spam. Nurse-relocation and Japa groups are B2C channels for resume work.

**24. How do they use X and Reddit?**

**X:** advanced search for buying intent, e.g. `"looking for a" (resume OR "cv writer") -filter:replies`. X Pro (formerly TweetDeck) now requires Premium+, at about $40 a month.

**Reddit:** r/forhire, r/HireaWriter, r/DesignJobs and r/VideoEditingRequests for requests. Reply fast; documented cases report 10+ bids in the first hour. Use F5Bot or Reddit RSS for free alerts. Observe each subreddit's self-promotion rules.

**25. How do they turn social conversations into paid work?**

Value first (an answer, a mini-critique), then permission ("want me to take a quick look?"), then a sample or Loom, then a small paid pilot, then a proposal. Covered in file 11 and file 09.

### Conversion

**26. How do I handle replies?**

Use the scripts in file 03 §11 and file 09:
- "How much?" → a range, the tier link, and a question about scope.
- "Portfolio?" → one niche-matched sample.
- "We have someone" → offer overflow or white-label capacity.
- "Not now" → ask permission to check back on a date.
- "Not interested" → thank them and add them to the suppression list.

**27. How do I arrange discovery calls?**

After a positive reply, offer two time slots in **their** time zone, or a booking link (Calendly or Cal.com free). Send a 3-question agenda. File 09 has the discovery questions for each service.

**28. How do I present proposals?**

Within 24 hours, cover: their situation, the outcome, scope in tiers, timeline, price, payment terms and the next step. Offer a paid pilot for B2B. The structure is in file 09 and file 18 Week 4.

**29. How do I price services?**

Anchor to the buyer's market, not to Nigerian rates.

Resume work [E]: the US mass market is $139–299 (ZipJob, TopResume), premium firms $395–1,295, and the UK £50–210.

The **recommended launch prices** [R] (file 13 §8.1):

| Tier | Launch price |
|---|---|
| Starter | $79 |
| Professional | $159 |
| Career Accelerator | $249 |
| Executive | $449 |
| International Nurse | $119 / £95 |
| White-label partner rate | 40–60% of the partner's retail price |

Raise prices 15–25% after every 10 five-star reviews. For other services, the Upwork medians are low (e.g. WordPress $15–28 an hour), so compete on niche and outcome, not price.

**30. How do I close and retain clients?**

Close with:
- a written scope;
- a 50% deposit, or escrow on a marketplace;
- an early question about how they pay international contractors, before work starts. A $50k contract was lost because the US vendor system required an SSN (file 10, A3).

Then retain them:
- deliver early;
- ask for a testimonial and a referral;
- offer recurring work (LinkedIn management, job-search support, monthly retainers).

### Remote employment

**31. Where are the best remote job opportunities?**

[E] Company careers pages at firms with evidence of hiring worldwide or in Africa:
- **Canonical:** roles tagged "Home based – Africa, Lagos".
- **Doist:** "never places restrictions on locations".
- **Zapier:** names Nigeria among the countries its team lives in.
- **GitLab:** check its country table.

Then the job boards with real location filters:
- **Himalayas:** has country pages; Plus costs $9 a month.
- **Jobgether:** filters by your country.
- **We Work Remotely:** "Anywhere in the World".

FlexJobs is mostly US-restricted, so skip it. Full detail in file 12.

**32. How do I find jobs available to Nigerians?**

Read the location line on every posting:
- "Remote – US" is **not** open to you.
- "EMEA" or a UTC range is often open.
- "Anywhere" is open.

[E] Only about 3% of remote jobs are truly "work from anywhere" (Jobgether). Expect a contractor agreement or an employer of record (Deel, Remote), and get paid to a USD account. Self-file tax under the Nigeria Tax Act 2025, in force from 1 Jan 2026. See file 12 §2–4.

**33. How do I approach recruiters and hiring managers?**

Apply first, then send the hiring manager a 3-sentence note:
1. The role.
2. One specific proof.
3. A question.

Ask recruiters early about location eligibility. Templates are in file 09 (remote-job section) and file 12 §8.

**34. How do I stand out?**

- A tailored top third of your CV, which is your own core skill.
- A portfolio link.
- A short Loom or work sample answering the job's main problem.
- Overlap with their time zone.
- A referral through communities. Referral and mentorship led to the strongest Nigerian outcomes in file 10.

**35. How do I avoid employment scams?**

Never pay a fee. Refuse cheque deposits, "equipment" purchases and task-earning apps. Be suspicious of Telegram or WhatsApp-only recruiters. Verify the employer's domain, its careers page, and the recruiter on LinkedIn. Checklist in file 12 §11.

### Implementation

**36. Which opportunities should I pursue first?**

See Part C below: Strategy A first, while building B and C in parallel.

**37. Which tools should I use?**

[R] Start with a **$0–$30 a month stack** (`16_Tools_and_Software_Comparison.xlsx` and `_sources/tools_notes.md`):

| Need | Tool |
|---|---|
| Email | Google Workspace or Zoho mailbox on your own domain |
| Finding addresses | Hunter, Snov or Prospeo free tiers |
| Verifying addresses | MillionVerifier or Reoon free credits |
| Tracking | The CRM in this folder |
| Proof and booking | Loom free, Canva free, Calendly or Cal.com free |
| Getting paid | Payoneer plus a Grey or Raenest USD account |
| Marketplaces | One Upwork or Fiverr profile |
| Job search | Himalayas and Jobgether |

Add paid tools only when volume justifies them (e.g. Hunter Starter at $49, or $34 a month billed yearly).

**38. What should I do every day?**

`17_Daily_Client_Acquisition_Workflow.md`: reply triage → signal sweep → research 10 prospects → find and verify contacts → send 10 personalised emails and 10 LinkedIn touches → follow-ups → 2 job applications → 1 proof asset → log.

**39. How many qualified prospects should I research?**

About 10 a day and 40–50 a week, after a week of setup. Judge each ICP and offer only after about 100–200 sends.

**40. How should I measure progress?**

Track reply rate, positive-reply rate, calls, proposals, wins, revenue, bounce and complaint rates, and job-application response rate. Use the Daily_Activity_Log and Dashboard sheets in the CRM.

**41. How should I improve the system?**

Run a weekly review, changing one variable at a time. The diagnosis table is in file 18 §6: reply rate under 1% means change the ICP or check deliverability; replies but no calls means make the ask smaller; calls but no wins means pricing, proof or payment friction.

---

## Part C — Final executive recommendations

### Ranked opportunities for you

| Rank | Opportunity | Why it ranks here |
|---|---|---|
| **1** | **Niche international career documents**: UK-bound nurses / Canada-UK newcomers / US federal / executive. Sold B2C on Upwork and Fiverr and to your warm network, **and B2B white-label to career coaches and nurse-recruitment agencies** | Your existing skill; format expertise resists commoditisation by AI; buyers already pay $139–299+; your Nigerian context is an advantage with Nigerian and African migrants and with agencies that recruit them |
| **2** | **AI and automation for recruiters, career coaches and small businesses**: CV intake → draft → booking, interview scheduling, CRM follow-ups (Make, Zapier or n8n) | Fastest-growing demand (AI integration +178%, chatbots +71%); low exposure to AI price pressure; your recruitment domain knowledge gives you a niche |
| **3** | **Remote employment** in career services, recruiting or HR tech, content, or customer success, at worldwide or EMEA employers | Stable income; your CV skill helps you directly |
| 4 | LinkedIn ghostwriting and profile management for executives | Natural recurring upsell from resume clients |
| 5 | Klaviyo email flows for Shopify brands | Revenue-measurable; recurring; but needs new learning |

### Opportunity cards

| # | Field | 1. Niche career docs + B2B white-label | 2. AI automation for recruiters and coaches | 3. Remote employment |
|---|---|---|---|---|
| 1 | Service | Resume, CV, LinkedIn and cover letter packages; white-label writing | Automation builds + maintenance retainer | Resume writer, career content, recruiting coordinator, customer success roles |
| 2 | Target customer | B2C: internationally educated nurses; Canada/UK newcomers; US federal applicants. B2B: solo career coaches; nurse-recruitment agencies; OSCE/NCLEX schools; relocation consultants | Small recruitment agencies (2–30 staff), career coaches, clinics with booking problems | Remote-first companies hiring worldwide or EMEA |
| 3 | Target country | UK → US → Canada → Australia | UK, US | Worldwide/EMEA employers |
| 4 | Why it's attractive | Existing skill; buyers already pay $139–699; format knowledge is defensible | Demand +109–178%; Low AI exposure; recurring | Predictable income; benefits through employer of record |
| 5 | Where to find customers | Upwork/Fiverr; Facebook nurse and Japa groups; LinkedIn; Google queries for coaches and agencies (13 §5.3, 05 §2) | LinkedIn recruiters; job posts mentioning "manual", "spreadsheet", "Calendly"; agency websites | Company careers pages, Himalayas, Jobgether, WWR, LinkedIn |
| 6 | How to identify prospects | Coach sites selling resume packages; agencies that place international nurses; outdated CV samples | Signals: intake via email/PDF, no booking link, high posting volume, hiring a coordinator | The location line on the posting; the company's handbook or careers policy |
| 7 | How to find the decision-maker | Coach = owner; agency owner or head of international recruitment (team pages, LinkedIn, Companies House) | Agency owner or operations manager | Hiring manager named on the posting, or the team lead on LinkedIn |
| 8 | How to get contact info | Publicly listed email or contact form → free finder tier → verify | Same | Apply on the careers page; recruiter on LinkedIn |
| 9 | What to offer | Free or low-cost 2-CV pilot at partner rate; free 2-minute Loom critique for B2C | Free 15-minute process map + Loom demo; fixed-price first workflow | Tailored application + short work sample |
| 10 | What goes in the first email | Observation on their candidates or packages → white-label offer → 1 before/after link → "Open to me taking 2 CVs this week?" | Observed manual step → 90-second demo link → "Worth a look?" | Role, one proof, a question (to the hiring manager after applying) |
| 11 | Portfolio or sample | 3 anonymised before/afters in the niche + a case note | 1 working demo flow on Loom | Portfolio link + a role-specific sample |
| 12 | Follow-up strategy | Day 4: a different sample. Day 10: an insight (e.g. NHS format change). Then a break-up note | Day 4: time-saved estimate. Day 10: a second use case | Follow up on day 7 after applying; once more on day 14 |
| 13 | Tools | Upwork/Fiverr, Hunter/Snov free, MillionVerifier, Loom, Canva, CRM, Payoneer + Grey | Make/Zapier/n8n free tiers, Loom, Calendly | Himalayas, Jobgether, WWR, LinkedIn, Deel to a USD account |
| 14 | First practical action | Build 3 niche before/after samples today | Build one CV-intake automation demo this week | Build a 25-company list from evidence of worldwide hiring |
| 15 | Main risks | Writing is exposed to AI price pressure; bias against Nigerian sellers on platforms; payment friction; never guarantee interviews | Learning curve of 4–8 weeks (estimate); price evidence is weak; competition rising | Only about 3% of jobs are truly worldwide; many "remote" jobs are US-only; scams |

### Strategy A — Fastest practical route to a first freelance client

1. **Warm network announcement (day 1).** "Taking 3 clients for UK/US/Canada-ready CVs at an introductory rate in exchange for a review." File 10 shows first clients mostly come from warm or adjacent networks.
2. **One niche marketplace gig or profile.** For example: "NHS-ready CV + supporting statement for international nurses". Send 5 good proposals a day.
3. **Helpful presence in 3 nurse-relocation or Japa communities.** Free critiques, then DMs.
4. **Hand-written B2B emails** to 5–10 career coaches a day, offering a white-label pilot.

**Trade-off:** fastest cash and reviews, but lower prices and more one-off clients.

### Strategy B — Strongest long-term freelance business

Turn your resume expertise into a **B2B partner model plus an automation layer**:
- white-label writing for coaches and recruitment agencies, billed monthly;
- automation of their intake, scheduling and follow-up;
- LinkedIn ghostwriting retainers for executive clients.

**Trade-off:** slower (relationships and learning take 1–3 months), but recurring, higher value, and less exposed to AI commoditisation.

### Strategy C — Most promising remote-employment strategy

Target **career-services, edtech, recruiting-tech and HR-tech companies** and remote-first firms with evidence of hiring worldwide or in Africa (Canonical, Doist, Zapier; others verified case by case). Roles to target:
- resume writer;
- career-content writer;
- recruiting coordinator;
- customer success.

The method: 2 tailored applications a day, each followed by a hiring-manager note, plus community referrals.

**Trade-off:** stable, but competition is global and eligible roles are scarce. Run it alongside A and B rather than alone.

**How the three fit together:** run **A for cash and proof now**, **build B in parallel** (it compounds), and **run C at a fixed daily dose** (2 applications) as insurance. The routine in file 17 already allocates time to all three.

### First seven days — execution checklist

- [ ] **Day 1:** choose your niche (nurses or newcomers) and B2B channel (coaches or nurse agencies). Write your positioning sentence. Post your warm-network announcement.
- [ ] **Day 2:** publish your price list (file 13 §8.1) and your honesty and revisions policy.
- [ ] **Day 3:** create 3 anonymised before/after samples and a portfolio page. Record your Loom critique template.
- [ ] **Day 4:** buy a domain from a Nigerian registrar. Set up Workspace or Zoho. Add SPF, DKIM and DMARC. Test with mail-tester. Add your signature with postal address.
- [ ] **Day 5:** set up and test Payoneer and Grey/Raenest. Launch one Upwork or Fiverr niche profile under your real location.
- [ ] **Day 6:** adapt the templates (file 09 resume library + file 13 §5.3). Optimise your own LinkedIn profile. Join 3 communities and post 3 helpful answers.
- [ ] **Day 7:** build your job kit (ATS CV, cover letter, 25-company list, alerts). Research and qualify your first 15 B2B prospects in the CRM with evidence URLs.

Then follow `18_30_Day_Implementation_Plan.md` from Week 2.

---

## Part D — Where to find each topic

| Need | File |
|---|---|
| Cold email system, data, 30+ examples, reply scripts | 03 |
| ICPs per service | 04 |
| Prospect search queries, buying signals, scorecard, **live demonstrations** | 05 |
| Decision-makers, email-finding tools | 06 |
| Verification, deliverability, the law | 07 |
| Separate acquisition strategy per industry, pricing, AI impact | 08 |
| Ready templates per industry | 09 |
| 45 case studies (about 40 substantive; 21 Nigerian/African), Nigeria obstacles and workarounds | 10 |
| Social platforms and YouTube catalogue | 11 |
| Remote jobs | 12 |
| Resume-writing business | 13 |
| AI opportunities | 14 |
| CRM / tools / skills matrix / source database (Excel) | 15 / 16 / 02 / 19 |
| Daily routine / 30-day plan | 17 / 18 |
| Status, limitations, items to re-verify | 20 |
