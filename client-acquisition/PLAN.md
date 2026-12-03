# OMG Appointment Booking: Client Acquisition Implementation Plan

Status: DRAFT FOR REVIEW. Nothing has been sent and no prospect has been contacted.
Prepared: 3 Dec 2026

How to read this:
- **[DO NOW]**: start this week.
- **[PREPARE FIRST]**: build this before the related outreach starts.
- **[POSTPONE]**: deliberately left until later, with the reason.
- `[brackets]` = fill in per prospect. Use only facts you have actually seen. Never guess an email, owner name or trigger.

---

## 0. Ranking at a glance

| # | Opportunity | Why it ranks here | Evidence level | Start |
|---|---|---|---|---|
| 1 | Meta Ad Library: med spas and salons sending paid traffic to weak booking pages | They already spend on ads (budget), and you can see the gap before you write (a provable leak) | Proven method | Day 2 |
| 2 | Upwork: inbound booking-setup jobs | Buyers already want this service. Proposals are not cold outreach, so the deliverability risk is lower | Your active channel | Day 1 |
| 3 | Google Maps review-gap cold email: massage and wellness studios | Low review count plus manual booking = an easy-to-spot automation gap. Large supply of owner-run businesses | Proven for drafting and sending | Day 3 |
| 4 | Booking-marketplace independents (Booksy / StyleSeat / Vagaro / Fresha) with no website of their own | Proves they are active and already take online bookings. The gap is a branded site | Untested, plausible | Day 5 (small test) |
| 5 | Chamber of Commerce member directories: fitness, yoga and personal-training studios | Owner-run, local, often listed with a website and a public contact route | Untested, from the 9 Oct archive | Day 6 (small test) |

**[POSTPONE] for this cycle:**
- Tier 3 healthcare (dentists, PTs, dermatology). It brings HIPAA and compliant-platform checks you have not set up yet.
- Therapists and counsellors. Same intake-privacy issue. Revisit once you have a compliant platform recommendation ready.
- Tier 2 niches (coaches, CPAs, attorneys). Your notes say to stay Tier 1 until a niche is proven.
- Cold email to the UK, EU or Canada. Stricter consent rules (GDPR/PECR/CASL). Run US-only cold email for now. Upwork clients from those countries are fine because they come to you.
- LinkedIn connection-request campaigns. Most Tier 1 owners live on Instagram, not LinkedIn.
- Instagram cold DMs (YouTube-creator follower scouting). Keep for week 2, once your email channel is producing.
- Paid data tools (ZoomInfo, Apollo, Vibe Prospecting) for list building. Your rule is no purchased lists, and they skew to bigger firms. (The Apollo connector also failed to connect in this session.)

---

## 1. Shared setup (used by every opportunity)

### 1a. The offer ladder (present only on or after the interview call)
| Rung | What it is | Price | When to offer |
|---|---|---|---|
| Front-end | **Booking Flow Audit**: review the site, ad landing page, booking steps, reminders, deposits and reviews. Short written report and a Loom. Delivered in 3 business days | $197–$497 | Default first paid step |
| Downsell | **Reminder & Deposit Setup**: SMS/email reminders, deposit or card-on-file rule, cancellation policy, review-request automation on their existing platform | $500–$1,500 *(confirm; the figure in your notes is partly corrupted)* | They have a platform but no-shows hurt |
| Core | **Full Booking System Build**: booking-first website plus a configured platform (Acuity / Square / Vagaro / GlossGenius / Calendly), intake form, reminders, deposits, review flow | **[CONFIRM: the core price in your skill file is corrupted ("build,000–queries,,000+")]** | After an audit, or when the owner names a site plus booking problem |

### 1b. Email infrastructure [PREPARE FIRST, Day 1]
1. Send from a mailbox on your domain (e.g. `stephen@omgappointmentbooking.com`) in Zoho Mail.
2. Check SPF, DKIM and DMARC at **mxtoolbox.com** (SuperTool → "SPF Record Lookup", "DMARC Lookup"). Fix anything missing in your DNS.
3. Send one test email to the address **mail-tester.com** gives you. Aim for 9/10 or better.
4. Signature and compliance footer for every cold email:
   ```
   Stephen [Surname]
   OMG Appointment Booking
   [Real business mailing address]
   check out what other service business owners like you have to say about me  ← hyperlink to https://omgappointmentbooking.com/#reviews
   Not relevant? Reply "no thanks" and I won't email again.
   ```
5. Volume ramp: Week 1, 10 new cold emails a day at most, sent by hand, spaced out. Raise it only if bounces stay under 2% and nothing lands in spam (send a weekly seed test to your own Gmail and Outlook).

### 1c. Interview booking link [PREPARE FIRST, Day 1]
Make a 15-minute "Business chat" event in your own booking tool (Calendly or Acuity) with 3 questions: business name, website or Instagram, "What's been the biggest headache with bookings lately? (optional)". Use the link only *after* someone says yes. Don't put it in the first email.

### 1d. Tracker [PREPARE FIRST, Day 1]
Use `client-acquisition/prospect-tracker.csv` (in this folder) as a Google Sheet. One row per business. The `opt_out` column overrides everything.

### 1e. Finding decision-makers (all opportunities)
Use this order and stop at the first confirmed name:
1. The business's own **About / Meet the team** page ("Owner", "Founder", "Medical Director" for med spas).
2. **Google Business Profile**: owner replies to reviews are often signed ("Thanks! – Jenna").
3. **Instagram bio** and highlights ("Owner @…", "Founder of…").
4. **Facebook Page** → About → Page transparency / "Owner" posts.
5. **State licence lookup** (public): e.g. Arizona State Board of Cosmetology, Texas TDLR, NC Board of Massage & Bodywork. Use it only to confirm the person is real and licensed, never to collect personal addresses.
6. **LinkedIn**: `"[Business Name]" owner` and confirm the profile lists that business.

If you can't confirm a name, write "Hi there," + business name. Don't guess.

### 1f. Finding and verifying emails (all opportunities)
**Allowed sources (published by the business itself):** website Contact page or footer, the Instagram "Email" button (mobile app), Facebook Page About → Contact info, Google Business Profile website → contact page, the chamber or directory listing if the business supplied it.

**Not allowed:** guessing `info@` / `firstname@` patterns, buying lists, scraper extensions.

**Verify before sending:**
1. Copy it exactly, then check the domain has MX records (mxtoolbox.com → MX Lookup).
2. Run it through your `email-verifier` skill, or NeverBounce / ZeroBounce free credits. Status `valid` = send. `catch-all` = send only if it is published on their own site. `invalid` / `unknown` = don't email; use their contact form or a Facebook Page message instead.
3. Record the source URL and the date checked in the tracker.

### 1g. Pre-send checklist (every message)
- [ ] Real, sourced Why-Now trigger in line one (or a seasonal one, or none)
- [ ] Business name spelled exactly as they spell it
- [ ] No service pitch, demo, price or attachment in the first touch
- [ ] Reviews link hyperlinked on the anchor text
- [ ] Footer with address and opt-out
- [ ] Passed the `humanizer` + `hidden-unicode-cleaner` skills
- [ ] **You have read the exact text and approved it**

---

## OPPORTUNITY 1: Meta Ad Library × med spas and salons with weak booking behind paid ads

**1. Service to sell:** Booking Flow Audit ($197–$497) focused on the ad-to-booking path. Upsell: Full Booking System Build or a booking-first landing page for their ads.

**2. Ideal customer:** An owner-operated med spa, aesthetics studio, lash/brow studio or hair salon, 1–3 locations, running at least one active Facebook/Instagram ad whose landing page:
- says "call to book" or shows only a phone number, or
- goes to a homepage with no visible Book button above the fold, or
- uses a generic form ("we'll contact you") instead of live availability, or
- sends people to a DM ("DM us to book").

**3. Countries and industries:** United States only. Med spas and aesthetics first, salons and lash second. Test metros: **Scottsdale/Phoenix AZ** and **Charlotte NC**, one high-spend beauty market and one mid-size, less crowded market.

**4. Where to find them:** facebook.com/ads/library → Ad category: All ads → Country: United States → keyword search. Click the ad's CTA to see where the traffic lands.

**5. Exact search queries:**
Ad Library keyword field (one at a time, Active ads only):
```
med spa Scottsdale
botox Scottsdale
lip filler Phoenix
hydrafacial Charlotte
med spa Charlotte
lash extensions Charlotte
balayage Scottsdale
"book your consultation" med spa
"call to book" med spa
"new client special" botox
```
Then check the advertiser's landing page with Google:
```
site:[theirdomain.com] "book"
site:[theirdomain.com] "call to schedule"
```

**6. Qualifying a prospect (all must be true):**
- Ad is active and started within the last 90 days (shown in the Ad Library)
- Advertiser is a single business, not a franchise HQ (skip names like Ideal Image, LaserAway, Ever/Body)
- Landing path has at least one leak from section 2 (screenshot it for your call-prep notes only)
- Real address and a Google Business Profile with reviews
- Not a marketing agency running ads on the business's behalf

Score 1–3: 3 = phone-only or DM-only booking, 2 = booking takes 3+ clicks or sits behind a form, 1 = minor friction. Email 3s and 2s first.

**7. Decision-maker:** Owner / founder / nurse-injector owner. At med spas, the "Medical Director" is often a contracted doctor, so look for the owner instead (section 1e).

**8. Email:** section 1f. Med spas usually publish `hello@` or `info@`. That's fine if it is published.

**9. Offer to present (after the interview, in their words):**
> "You mentioned [their words, e.g. 'people click the ad and then just don't call']. I can do a Booking Flow Audit of the path from your [promo name] ad to a confirmed appointment. You'd get a short report and a video showing where people drop off and what to change, in 3 business days, for $[X]."

**10. Portfolio and support material [PREPARE FIRST]:**
- One-page **"Ad-to-Booking Audit" sample** (PDF + HTML): run it on a fictional med spa or a demo you built. Label it as a sample and use no real business's numbers.
- A 90-second Loom showing what "booking in 2 taps from an ad" looks like on a phone (your own demo site).
- Your reviews page, live and loading fast on mobile.

**11. Cold email (first touch = interview invite):**

Subject: `OMG Appointment Booking / [Business Name]`
```
Hi [First name],

Saw [Business Name] has the [promo name, e.g. "holiday Botox special"] running on Instagram right now. I'm talking with independent med spa owners about how they handle bookings when a promo is live: what's working and what's been a headache lately.

It's a relaxed 15-minute chat, no prep needed.

Would you be open to it this week or next?

Stephen
[footer from 1b, including the reviews link]
```

**12. Follow-up sequence** (same thread unless noted; stop when they reply or opt out):
- **Day 1, second channel:** if they have an Instagram account, send this DM:
  `hi [Name], just sent you an email too. saw the [promo] is live at [Business Name], nice. I'm talking with independent med spa owners about how bookings go during promos. relaxed 15 min, no prep. open to it this week or next?`
- **Day 4, new trigger:**
  ```
  Hi [First name], noticed [Business Name] posted [new thing: new treatment / new injector / before-and-after series] this week. Still keen to hear how you're handling the extra demand. 15 minutes this week or next?
  ```
- **Day 7, value drop (no ask):**
  ```
  Hi [First name], came across [article/resource you've actually read] on [e.g. "reducing no-shows for injectable appointments"]. The part about [specific section] seemed relevant to a busy promo season. No need to reply. Have a good week.
  ```
- **Day 10, seasonal trigger:**
  ```
  Hi [First name], January's usually the busiest stretch for med spas with New Year resets. Before it kicks off, I'd still love 15 minutes to hear how bookings run at [Business Name]. Open to it?
  ```
- **Day 14, close the loop:**
  ```
  Hi [First name], I'll stop here so I'm not cluttering your inbox. If a quick chat about bookings at [Business Name] ever sounds useful, just reply to this and I'll make time.
  ```

**13. Tools:** Meta Ad Library, Google Maps, phone (to test the mobile path), Zoho Mail, Google Sheets, mxtoolbox, NeverBounce/ZeroBounce or the `email-verifier` skill, Loom.

**14. Daily workflow (75 min):**
- 25 min: 4 Ad Library queries, open 15 advertisers, log them all
- 20 min: test each landing path on your phone and score 1–3
- 15 min: find owner and email for the 3s and 2s, then verify
- 15 min: draft 5 personalised emails and put them in the review folder for your approval

**15. Metrics (weekly):** advertisers reviewed · % with a leak (score ≥2) · emails verified · emails sent · bounce % (<2%) · reply % (target 5–10%) · interviews booked (target 1–2 a week) · audits sold.

---

## OPPORTUNITY 2: Upwork inbound booking-setup jobs

**1. Service to sell:** Fixed-price "Booking System Setup" on the client's chosen platform (Acuity, Calendly, Square Appointments, Vagaro, GlossGenius, Wix Bookings, Squarespace Scheduling). Upsell: reminders, deposits and a review flow.

**2. Ideal customer:** A small-business owner posting a fixed-price or hourly job with Payment verified, $100+ spent or a hire history, a clear description, and fewer than 20 proposals.

**3. Countries and industries:** US, Canada, UK and Australia clients. Beauty, wellness, fitness, coaching and consultants. (Inbound, so the cold-email rules for those countries don't apply.)

**4. Where:** Upwork Find Work → saved searches, sorted Newest, with "Payment verified" and "Less than 20 proposals" filters.

**5. Exact saved searches** (add them via your `upwork-keyword-feed-manager` skill):
```
Acuity Scheduling
Calendly setup
Square Appointments
GlossGenius
Vagaro
booking website
appointment booking system
online booking setup
Wix Bookings
Squarespace scheduling
salon website booking
med spa website
SMS appointment reminders
```

**6. Qualifying a job:** payment verified · posted within 24 hours · a real service business (not "build me a booking SaaS") · budget ≥ $150 fixed or ≥ $20/hr · client hire rate > 0% or a new client with a detailed post. Skip it if they want a custom-coded booking app or the post is unclear.

**7. Decision-maker:** the job poster. Use their first name from the reviews they left, if shown.

**8. Email:** not applicable. Upwork messaging only (taking contact off-platform before a contract breaks Upwork's terms).

**9. Offer:** a fixed-price milestone that fits their post, plus one optional add-on (reminders or deposits).

**10. Portfolio [PREPARE FIRST]:** 3 Upwork portfolio items (use your `upwork-portfolio-profile-builder` skill): (a) a salon booking site demo, (b) a med spa consultation flow, (c) a reminder + deposit setup walkthrough. Each needs a screenshot, a problem → setup → result line (no invented metrics) and a 60-second Loom.

**11. Proposal template** (Upwork's version of the "cold email"):
```
Hi [Name],

You mentioned [quote their exact pain from the post, e.g. "clients keep double-booking the same slot"]. In [their platform], that's usually [one-line, honest cause, e.g. "buffer times and staff calendars not syncing"]. I'd fix that first, then set up [the other items they listed].

Here's how I'd do it:
1. [Step tied to their post]
2. [Step]
3. Test booking on mobile with you before handover, plus a short video so you can manage it yourself

I've set up booking flows for salons, spas and studios. Here's a similar one: [portfolio link]. And here's what other service business owners say: [reviews link].

One question so I quote accurately: [one specific question, e.g. "Do you take deposits now, or would that be new?"]

Stephen
```

**12. Follow-up:** Upwork doesn't allow chasing without a reply. If the client views but doesn't reply, send one message after 3 days only if they invited you or messaged you. After an interview with no decision: Day 2 send a short recap of their need plus a fixed quote, Day 5 one last check-in that adds one useful tip.

**13. Tools:** Upwork (Freelancer Plus helps with Connects and competitor bid ranges), Loom, your demo sites, Canva for portfolio thumbnails.

**14. Daily workflow (45 min, twice a day):** 08:00 and 16:00 US Eastern (14:00 and 22:00 WAT, if you're in Nigeria): check the saved searches, qualify, write 2–4 tailored proposals, and log them in the tracker under `source=upwork`.

**15. Metrics:** proposals sent · views % · replies % (target 15%+) · interviews · hires · average contract value · Connects per hire.

---

## OPPORTUNITY 3: Google Maps review-gap cold email for massage and wellness studios

**1. Service to sell:** Reminder & Deposit Setup + automated review requests (downsell rung, $500–$1,500, to confirm). Front door: the Booking Flow Audit.

**2. Ideal customer:** An independent massage therapy studio, day spa, float/sauna/wellness studio or facialist with **fewer than 40 Google reviews** despite 2+ years in business, and booking that is phone-only, a form, or a basic scheduler with no visible reminders.

**3. Countries and industries:** US. Massage and wellness first, facial and skin studios second. Metros: **Charlotte NC** and **Denver CO**. Test 2 and compare.

**4. Where:** Google Maps (desktop), then the business's website and booking page.

**5. Exact search queries:**
Google Maps:
```
massage therapist Charlotte NC
massage studio South End Charlotte
day spa Charlotte NC
facial spa Denver CO
massage Denver Highlands
wellness studio Denver
infrared sauna studio Charlotte
```
Google web search (to surface manual booking):
```
"massage" "Charlotte, NC" "call to book" -groupon -yelp
"massage" "Denver, CO" "text to book"
"day spa" "Charlotte" "to schedule an appointment please call"
"facial" "Denver" "book by phone"
```

**6. Qualifying a prospect:**
- Under 40 Google reviews, but the profile is 2+ years old (oldest review date) → no review-request flow
- Booking is phone, text, form or DM, or the scheduler shows no confirmation or reminders
- Owner-operated (1–5 therapists) and not part of a chain (skip Massage Envy, Hand & Stone, Elements)
- Website or Instagram active in the last 60 days

**7. Decision-maker:** the owner-therapist. Usually named on the About page or signing review replies. Confirm with the state massage board's licence lookup if needed.

**8. Email:** section 1f. Many solo therapists only publish a contact form. Record "form only", fill in the form by hand with the same text (after your approval), and don't guess an address.

**9. Offer (after the interview):**
> "You said [their words, e.g. 'I lose a slot almost every week to people who just don't show']. I can set up automatic reminders, a card-on-file rule and a review request after each visit inside [their current platform], so [outcome they named]. It's a fixed $[X], done within a week."

**10. Portfolio [PREPARE FIRST]:**
- A **screen recording** of a full reminder flow on a demo account: booking confirmation → 24-hour reminder → post-visit review request (60 seconds).
- A one-page **"No-show policy + deposit setup" sample** for a fictional massage studio.
- Note: don't quote no-show reduction percentages unless you have a real client result.

**11. Cold email:**

Subject: `OMG Appointment Booking / [Business Name]`
```
Hi [First name],

I'd love to hear how you run [Business Name]. I'm talking with independent massage and wellness studio owners about how they handle bookings, cancellations and busy weeks: what's working and what's been a headache lately.

It's a relaxed 15-minute chat, no prep needed.

Would you be open to it this week or next?

Stephen
[footer from 1b, including the reviews link]
```
With a sourced trigger, swap line one for: `Saw [Business Name] just added [hot stone / cupping / a new therapist], congrats.` or the seasonal: `With gift-card season starting, I'd love to hear how you run [Business Name].`

**12. Follow-up sequence:**
- **Day 4:** `Hi [First name], saw [new post / new service / a recent 5-star review mentioning X] at [Business Name]. Still keen to hear how bookings run on your end. 15 minutes this week or next?`
- **Day 7 (value drop):** a real resource on cancellation policies or reminder timing for massage studios that you've read. No ask.
- **Day 10 (seasonal):** `Hi [First name], with January being the big reset month for wellness bookings, I'd still love 15 minutes to hear how [Business Name] handles the rush. Open to it?`
- **Day 14:** close the loop (same text as Opportunity 1, Day 14).

**13. Tools:** Google Maps, Google Search, Zoho Mail, Sheets, email verification, Loom, a demo account on Square Appointments or Acuity (free trial) for the recording.

**14. Daily workflow (60 min):** 20 min on 2 Maps queries, logging 15 businesses · 15 min qualifying (reviews, booking method) · 10 min finding and verifying emails · 15 min drafting 5 emails for approval.

**15. Metrics:** businesses reviewed · % qualified · % with a published email vs form only · sent · bounce % · reply % · interviews · Reminder & Deposit Setups sold.

---

## OPPORTUNITY 4: Booking-marketplace independents with no website of their own [small test]

**1. Service to sell:** a **booking-first mini website** (1–3 pages, their brand, services, policies, Instagram feed) that sends people to the booking platform they already use. That lets them own their search presence and cut reliance on the marketplace.

**2. Ideal customer:** an independent lash tech, brow artist, esthetician or stylist with an active Booksy, StyleSeat, Vagaro or Fresha profile, 20+ marketplace reviews, and **no website of their own** (their Instagram and Google profiles link to the marketplace page).

**3. Countries and industries:** US. Lash, brows, esthetics and braiding/natural-hair stylists. Metros: **Atlanta GA** and **Houston TX**.

**4. Where:** Google search into the marketplace sites (browse by hand, one profile at a time; check each site's terms first), then their Instagram.

**5. Exact search queries:**
```
site:booksy.com "lash" "Atlanta, GA"
site:booksy.com "braids" "Houston, TX"
site:styleseat.com "Atlanta" lash extensions
site:styleseat.com "Houston" silk press
site:vagaro.com "esthetician" "Houston"
site:fresha.com "brows" "Atlanta"
site:instagram.com "book via booksy" "Atlanta"
site:instagram.com "styleseat" "Houston" lash
```

**6. Qualifying:** 20+ marketplace reviews · posted within 30 days · no own domain (check the Instagram link and Google Business website field) · a solo or suite-based business. Skip anyone whose bio says "no solicitation" or "no vendors."

**7. Decision-maker:** the practitioner. The profile owner is the business.

**8. Email:** these businesses often have no email. Check the Instagram "Email" button and the Google Business Profile. If neither exists, record "IG only". The first touch then becomes an Instagram DM (drafted below, sent by you, one at a time, after approval).

**9. Offer (after the interview):**
> "You said [their words, e.g. 'people can't find me on Google unless they already know Booksy']. I can build you a simple site at [yourname].com that shows your services and policies and books straight into your Booksy, so [outcome]. Fixed price $[X], live within a week."

**10. Portfolio [PREPARE FIRST]:** one demo mini-site for a fictional lash studio linked to a real booking-platform test account, plus a PNG mockup (Instagram DMs can't carry PDFs).

**11. First touch, email version** (if an email is published):

Subject: `OMG Appointment Booking / [Business Name]`
```
Hi [First name],

Saw [Business Name] just [opened January books / moved into a new suite / added a new set style], congrats. I'm talking with independent lash and beauty pros about how they handle bookings and busy weeks: what's working and what's been a headache lately.

It's a relaxed 15-minute chat, no prep needed.

Would you be open to it this week or next?

Stephen
[footer from 1b, including the reviews link]
```
**Instagram DM version (50–80 words, you send it):**
```
hi [Name], saw [Business Name] just [specific post: opened January books / new set style], congrats. I'm talking with independent lash and beauty pros about how they handle bookings and busy weeks, what's working and what's been a headache lately. relaxed 15 min, no prep. open to it this week or next?
```

**12. Follow-up:** Day 4 a new trigger (comment-free: just a DM or email referencing a new post) → Day 7 value drop → Day 14 close. On Instagram, stop after 2 unanswered DMs.

**13. Tools:** Google search, the marketplace sites, Instagram (mobile, for the email button), Canva for the PNG mockup, Zoho Mail.

**14. Daily workflow (40 min, Days 5–7 only):** 8 marketplace queries → log 10 profiles → qualify → draft 3–5 messages for approval.

**15. Metrics:** profiles reviewed · % with no own site · % with an email vs IG only · reply % by channel · interviews · sites sold. **Decision rule:** after 30 sends, if replies are under 3%, drop it.

---

## OPPORTUNITY 5: Chamber of Commerce directories for fitness, yoga and personal-training studios [small test]

**1. Service to sell:** class and session booking setup: class schedule, memberships or packs, waitlist, intro-offer funnel (e.g. first class free → auto follow-up), on Square, Acuity or Momence/Mindbody-lite alternatives.

**2. Ideal customer:** an owner-run boutique fitness, yoga, Pilates or personal-training studio that is a chamber member, with a website where the schedule is an image or PDF, or "email us to book", or the intro offer is a contact form.

**3. Countries and industries:** US. Fitness, yoga, Pilates and PT studios. Metros: **Scottsdale AZ** and **Charlotte NC** (same as Opportunity 1, so you learn those markets faster).

**4. Where:** chamber member directories, browsed by hand. **First verify** the directory is public, shows business websites, and that its terms allow viewing (log the URL and the date checked).

**5. Exact search queries** (to find the directories, then the studios):
```
Scottsdale Area Chamber of Commerce member directory
Charlotte Regional Business Alliance member directory
"chamber of commerce" "member directory" fitness Scottsdale
"chamber" "business directory" yoga Charlotte
"personal training" "Scottsdale, AZ" "contact us to schedule"
"pilates" "Charlotte, NC" "email to book"
"yoga studio" Scottsdale "schedule" filetype:pdf
```

**6. Qualifying:** the studio's own site shows a booking gap (static or image schedule, form-only intro offer, no online packs) · owner-run (not F45, Orangetheory, Club Pilates, CorePower) · active socials within 30 days.

**7. Decision-maker:** owner or founder from the About page or chamber listing contact name (only if the business listed it).

**8. Email:** the chamber listing (if business-supplied) or the studio's own site. Verify per section 1f.

**9. Offer (after the interview):**
> "You said [their words, e.g. 'people take the free class and we never hear from them again']. I can set up online class booking with packs, and an automatic follow-up after the first class, so [outcome]. Fixed $[X], about a week."

**10. Portfolio [PREPARE FIRST]:** a demo class schedule with a free-first-class flow and a 3-email follow-up sequence, as a Loom plus screenshots.

**11. Cold email:**

Subject: `OMG Appointment Booking / [Business Name]`
```
Hi [First name],

Found [Business Name] through the [Chamber name] directory. I'm talking with independent studio owners about how they handle class bookings and new-member intros: what's working and what's been a headache lately.

It's a relaxed 15-minute chat, no prep needed.

Would you be open to it this week or next?

Stephen
[footer from 1b, including the reviews link]
```
Seasonal swap for line one (true in December): `With New Year sign-ups about to start, I'd love to hear how you run [Business Name].`

**12. Follow-up:** Day 4 a new trigger (new class, new instructor, a New Year challenge post) → Day 7 value drop (a real article on intro-offer follow-up) → Day 10 a New Year seasonal touch → Day 14 close.

**13. Tools:** chamber directory sites, Google, Zoho Mail, Sheets, email verification, Loom.

**14. Daily workflow (40 min, Days 6–7 only):** verify 1 directory → log 10 studios → qualify → draft 3–5 for approval.

**15. Metrics:** same as Opportunity 3, plus the directory → qualified conversion rate. Same 30-send / 3% decision rule as Opportunity 4.

---

## 2. Seven-day execution plan

All "send" steps happen **only after you approve the exact text**. I draft; you approve; then you (or I, if you say so) send.

| Day | Priority actions | Time | Output by end of day |
|---|---|---|---|
| **Day 1 (Thu 3 Dec)** | [PREPARE] Email setup: SPF/DKIM/DMARC check, mail-tester 9+/10, signature with address + reviews link + opt-out. [PREPARE] 15-min "Business chat" event. [PREPARE] Import the tracker into Sheets. [DO NOW] Upwork: create the 13 saved searches, send 2–4 proposals. **Confirm the core-offer price and the downsell price.** | 3 h | Infra passes; tracker live; first Upwork proposals out |
| **Day 2 (Fri)** | [PREPARE] Build the Ad-to-Booking sample audit (fictional business) and record the 90-second mobile booking Loom. [DO NOW] Opportunity 1 research: 4 Ad Library queries (Scottsdale), 15 advertisers logged and scored. Upwork, twice | 4 h | Sample audit done; 15 med spas scored; 5 Opp-1 drafts in your review folder |
| **Day 3 (Sat)** | Review and approve the Opp-1 drafts → send 5 (spaced through the day) plus Instagram second-channel DMs. [DO NOW] Opp 3 research: Charlotte massage, 15 logged. Record the reminder-flow demo | 3.5 h | 5 Opp-1 sent; 5 Opp-3 drafts ready |
| **Day 4 (Sun)** | Light day: approve and send 5 Opp-3. Upwork, once. Update your Upwork portfolio with 3 items | 2 h | 10 cold sent total; portfolio updated |
| **Day 5 (Mon)** | Opp 1: Charlotte queries, 5 new drafts → approve → send. Opp 4 test: 10 marketplace profiles, 3–5 drafts. Build the lash mini-site PNG mockup. Upwork, twice | 4 h | 15 sent; Opp-4 drafts ready |
| **Day 6 (Tue)** | **Day-4 follow-ups** for Day-3 sends (new trigger each). Opp 3: Denver batch of 5. Opp 5: verify 1 chamber directory, log 10 studios. Upwork, twice | 4 h | First follow-ups out; directory verified |
| **Day 7 (Wed)** | Day-4 follow-ups for Day-4 sends. Opp 5: 3–5 drafts → send. **Weekly review:** fill in the metrics, compare by niche and metro, and decide what to scale, keep or drop. Prepare your interview call notes (questions from your playbook) | 3 h | ~25–30 cold sent + ~15 Upwork proposals; metrics sheet; decision for week 2 |

**Week-1 targets (realistic, not promised):** 25–30 cold first touches · 15–20 Upwork proposals · bounce under 2% · 1–3 interview calls booked · 0–1 paid audit or Upwork hire.

**Stop or slow signals:** bounce over 3% → pause and re-verify the list. A seed test lands in spam → halve the volume and re-check DNS. Instagram shows "action blocked" or message-request warnings → stop DMs for 7 days. Anyone replies "no thanks" → mark `opt_out=yes` everywhere, immediately.

---

## 3. Immediate vs prepare vs postpone

**Do immediately (Days 1–3):** Upwork saved searches and proposals · email DNS checks and mail-tester · tracker · Ad Library research for Opportunity 1 · confirm your prices.

**Prepare first (before the related outreach):** the sample Ad-to-Booking audit · the mobile booking Loom · the reminder-flow demo recording · Upwork portfolio items · the lash mini-site mockup · the class-booking demo · your interview call question sheet · a final pass on your reviews page.

**Postpone (week 2 or later):** Opportunities 4 and 5 beyond the small tests · Instagram cold-DM scouting via YouTube creators · LinkedIn outreach · Tier 2/3 niches (therapists, dental, coaches, professional services) · UK/EU/Canada cold email · any paid data tool · any automation or sequencing software. Do everything by hand until a channel shows replies.

---

## 4. Open items you need to decide
1. Core build price and the exact Reminder & Deposit price (your notes are corrupted).
2. Your real business mailing address for the footer (required under CAN-SPAM).
3. Whether you have a client result you're allowed to quote. Until then, outreach uses only the honest context line and makes no results claims.
4. Whether to swap the test metros (Scottsdale, Charlotte, Denver, Atlanta, Houston) for ones from your earlier research.
