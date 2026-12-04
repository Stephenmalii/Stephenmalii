# 20 — Research Progress and Final Summary

**Project:** GLOBAL_CLIENT_ACQUISITION_RESEARCH
**Research window:** 3–4 December 2026
**Status:** **All 20 deliverables are produced.** This is a first pass done through search-result extracts. It is **not** a full-page verification pass; see §3 and §5.

---

## 1. Environment inspection (Section 3 of the brief)

| # | Question | Finding |
|---|---|---|
| 1 | Which browser is available? | Chromium + Playwright (headless) in the cloud container. |
| 2 | Which profiles exist? | None. A fresh container, no browser profiles. |
| 3 | Is a logged-in session available? | No. The user's computer was not attached, so there was no access to their logged-in Chrome. |
| 4 | Which websites can be accessed? | Direct container requests are blocked by the network proxy for nearly every research site (Google, Reddit, LinkedIn, YouTube, Upwork, job boards, Hunter, vendors). Instagram's root returned HTTP 200. The page-fetch tool (WebFetch) was also blocked for almost every host. **Only the web-search tool worked**, returning summaries and extracts of the pages it found. |
| 5 | Does browser automation work? | Playwright works locally, but it can't reach the blocked sites, so it was not used for research. |
| 6 | Can public social media be inspected? | Only through search extracts. No feeds, no private groups. |
| 7 | Can YouTube be watched? | No. 19 videos were catalogued at title, description and chapter level only. |
| 8 | Job boards and directories? | Through search extracts only. |
| 9 | Parallel agents? | Yes. 10 workstreams ran in parallel. |
| 10 | Limits? | About 200 web searches per turn, shared across agents (exhausted once); an account usage limit interrupted 7 agents, which were then resumed; the Apollo connector failed to connect (proxy refused). |

No accounts were logged into or out of. No credentials were seen. No CAPTCHAs or rate limits were bypassed. Nobody was contacted, nothing was submitted, and nothing was bought.

---

## 2. Workstreams and deliverables

| # | Workstream | Files | Status | Size / count |
|---|---|---|---|---|
| — | Synthesis and recommendations | 01 | Done | Answers all 41 questions; Strategies A/B/C; 7-day checklist |
| 12 | Market comparison | 02 (xlsx) | Done | 64 services scored; ranking, beginner, partnership and remote-job views |
| 1 | Cold email + examples | 03 | Done | ~9,400 words; 42 register entries (29 real-world cases, 5 expert techniques, 8 labelled templates) |
| 2 | ICP and prospecting | 04, 05 | Done | ~5,200 + ~5,900 words; 5 live demos + 1 bonus |
| 3 | Decision-makers, email discovery, verification, deliverability, law | 06, 07 | Done | ~4,700 + ~5,200 words |
| 4 | Industry strategies | 08 | Done | ~9,400 words; 9 categories × 20 questions; top-10 shortlist |
| 5 | Outreach templates | 09 | Done | ~19,900 words; 16 service libraries + remote-job outreach + reply scripts + opener bank |
| 6 | Case studies | 10 | Done | 45 case blocks (about 40 substantive; 21 Nigerian/African) + synthesis |
| 7 | Social media | 11 | Done | ~7,400 words; all 8 platforms + social listening; 19 YouTube videos |
| 8 | Remote employment | 12 | Done | ~6,800 words |
| 9 | Resume business + AI | 13, 14 | Done | ~7,300 + ~3,800 words |
| — | CRM template | 15 (xlsx) | Done | 30 required columns + fit score + deal value; dropdowns; auto follow-up dates; dashboard; suppression list; activity log; demo sheet |
| 10 | Tools | 16 (xlsx) | Done | 97 tools; about 40% with checked prices (others marked "could not verify") |
| — | Daily workflow / 30-day plan | 17, 18 | Done | Synthesised from 03–13 |
| — | Source database | 19 (xlsx) | Done | About 245 unique URLs, deduplicated, with evidence type and confidence |

Supporting data is in `_sources/`: per-workstream source logs, `skill_matrix.csv`, `tools.csv`, `tools_notes.md` (the $0/$30/$100 stacks) and `live_demos.csv`. The build scripts are in `_build/`. To regenerate the Excel files, run `python3 _build/build_xlsx.py` and `python3 _build/build_crm.py`.

---

## 3. Where the work falls short of the brief (honest list)

1. **Verification depth.** Almost every finding comes from search-result extracts of the cited page, not from reading the page itself. The URLs are real search results, but details such as exact prices, eligibility lists and quotes can be out of date or summarised imperfectly.
2. **Real cold-email examples (target: 30).** There are 29 real-world cases plus 5 expert techniques, and **none includes a full email body**. Pages couldn't be opened, and some emails exist only as images. Subject lines or fragments are quoted where available. No real resume-writer or video-editor cold email was found.
3. **Case studies (target: 40).** 45 blocks, of which about 40 are substantive. No documented video-editing case was found.
4. **Live demonstrations (target: 5).** 5 demos plus 1 bonus, across 5 services (podcast video editing, B2B CV white-label, recruitment content writing, short-form clips/social, executive CV referral). They come from **search extracts**; no decision-maker name could be confirmed; every email is "not verified". Website/booking, SaaS SEO, Shopify email and automation demos were **not** completed. A 20-minute procedure for each is in file 05 §9.7.
5. **YouTube.** No transcripts. Steps were extracted at description level only.
6. **Prices not verified this run.** Video, podcast, voice-over, social media, ads, SEO, VA, bookkeeping, translation and Power BI rates (file 08); sending tools, Google Workspace and Zoho (file 07); and about 60% of the tools in file 16.
7. **Payment availability from Nigeria.** Stripe, Wise, Contra payouts, Paystack international, Lemon Squeezy and card acceptance for SaaS were not confirmed.
8. **Unverified details.** Subreddit and Facebook group rules; Instagram, TikTok and Facebook DM limits; how X search operators currently behave; and the FTC, FBI and EFCC scam pages.

---

## 4. Conflicts between sources, and how we resolved them

| Topic | Conflict | Resolution used |
|---|---|---|
| Cold email reply rate | Belkins 0.45% vs Instantly 3.43% vs Hunter 4.5% (vs trigger vendors' 10–34%) | They measure different things (strict agency data vs platform averages). Plan for about 2–5% and measure your own. |
| Do follow-ups help? | Instantly: 42% of replies come from follow-ups; Belkins: no lift from one generic follow-up | Send follow-ups, but each must add something new. |
| PayPal in Nigeria | Older guides say "send only"; TechCabal (Jan 2026) says it can now receive through Paga | Treat as a newer, valid backup route. Don't depend on it. |
| Outlier / Mercor eligibility for Nigeria | SEO sites say yes; Techsoma (May 2026) says Outlier excludes Nigeria; one extract shows Mercor's official list includes Nigeria, another doesn't | Check the official lists before applying. Never use a VPN. |
| Apollo free credits | 75/month, 900/year, 1,200/year, 10,000/month | Check the pricing page on sign-up. |
| Sales Navigator price | $99.99 vs $119.99 for Core | Depends on region and page version. |
| Fiverr Seller Plus, Contra Pro, LinkedIn Premium, FlexJobs prices | Two figures each | Recorded both in file 16. |
| Upwork rate pages | Content writers: $15–40 vs $30–50; Webflow: $20–45 vs $30–140 | Use the lower figure to judge competition and the higher one for positioning. |
| Nigeria Tax Act 2025 top band | ₦50m vs ₦24m | Confirm with the Act or a tax adviser. |
| Payoneer in Nigeria | "Unusable" vs "works through Kuda for CAC-registered businesses" | Widely used for Upwork and Fiverr payouts. Test with a small transfer. |
| TopResume executive tier; Arielle (AU) | $599/$619/$699; AUD 597 vs 2,500–2,995 | Use ranges as anchors only. |

---

## 5. Key discoveries (the ten that matter most)

1. **AI is reshaping freelance demand.** Generic writing and translation are shrinking. Writing job posts are down 33% (Bloomberry); AI-exposed freelancers saw −5.2% earnings (Hui et al.). AI integration (+178%), chatbots (+71%), e-commerce management (+130%) and video (+39%) are growing. **Sell expertise and implementation, not words.**
2. **Niche resume work holds its price.** The US mass market anchors at $139–299. Federal resumes run $205–999, with a 2-page rule since 27 Sept 2025. NHS nurse CVs and Australian KSC responses are format-knowledge niches where cheap AI output tends to be wrong.
3. **Coaches and agencies already pay for resume capacity.** Resume Worded sells coaches a white-label review plan at $149/month. A human white-label service is a credible upgrade to pitch.
4. **Short, specific emails with an interest-based ask win.** The best-performing length was 20–90 words, and "Worth sending over?" beats "Can we meet Tuesday?" on the first touch.
5. **Replies are not revenue.** Self-reported paid conversion is about 1–6% of emails sent (e.g. 43 → 17 replies → 1 client). Optimise reply-to-paid: samples, pilots, fast proposals.
6. **Documented Nigerian successes used one trust platform plus a relationship channel.** The biggest reported outcomes came from LinkedIn, mentorship, referrals and communities, not from cold marketplace bidding alone.
7. **Payment friction kills deals.** Ask how the client pays international contractors before you start. One $50k deal was lost over an SSN requirement.
8. **The law decides who you may cold email.** US: yes, with an opt-out. UK: companies yes, sole traders no. Canada and Australia: only conspicuously published addresses, and only about the person's role. Germany and Austria: no.
9. **Truly "work from anywhere" jobs are about 3% of remote jobs.** Target EMEA/UTC roles and companies with evidence of hiring worldwide or in Africa (Canonical, Doist, Zapier).
10. **A working $0 stack exists.** Free tiers of Hunter, Snov and Prospeo, free MillionVerifier credits, Loom, Canva, Cal.com, this CRM, and Payoneer plus a Grey USD account. The only essential paid item is a domain plus a mailbox (about $15 setup + about $7–8/month).

---

## 6. Priority actions

1. Follow the 7-day checklist in file 01, Part C.
2. **Before you spend money or publish prices**, re-open the pages listed in §3 items 6–7 in your own browser.
3. Complete the 4 remaining live-demo procedures in file 05 §9.7 as your first real prospect research, in your own browser.
4. Use file 17 daily and file 18 for the month. Review weekly using the CRM dashboard.

---

## 7. Next research actions (to finish the remaining verification)

To finish verification, a follow-up session needs the network to allow page fetches for the key domains: upwork.com, fiverr.com, hunter.io, apollo.io, instantly.ai, reddit.com, youtube.com, the remote-job boards, the career-service vendors, and the Nigerian fintech and news sites (techcabal.com, techpoint.africa, zikoko.com). Alternatively, attach the user's own computer so its browser can be used. That follow-up would:

- [ ] Re-verify every "could not verify" price in file 16 and file 08.
- [ ] Capture full email texts for the 29 real-world cold email cases (file 03 §10) and add at least 1 more real case.
- [ ] Open the 6 live demos in a browser, confirm the observations, and complete the 4 missing service demos.
- [ ] Pull YouTube transcripts for the 19 videos in file 11 and extract the actual steps shown.
- [ ] Confirm Nigeria eligibility for Contra payouts, Wise, Stripe alternatives, Mercor, DataAnnotation and Alignerr.
- [ ] Confirm current subreddit and Facebook group self-promotion rules.
