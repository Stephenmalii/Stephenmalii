# 07 - Email Verification, Deliverability and Cold-Email Law

Agent: A03_contacts_deliverability. Research date: 2026-12-03.
Audience: a Nigeria-based freelancer (resume writing plus other services) running low-volume, personalised B2B outreach to the US, UK, Canada, Australia and Europe.

> **DISCLAIMER: this is not legal advice.** It is a practical research summary for orientation. Laws change and depend on facts. For anything high-stakes, read the regulator pages linked here or speak to a qualified lawyer in the recipient's country.

> **Evidence limits for this file**
> - Verifier pricing comes from **web-search summaries of vendor and third-party pricing pages on 2026-12-03**. Direct page fetches to vendor domains were blocked in this sandbox.
> - The session's web-search budget ran out before I could re-check the **official** Google, Yahoo and Microsoft sender pages, sending-tool pricing, Google Workspace and Zoho pricing, and the legal texts. Those sections rest on **prior knowledge of the official documents** and give the official URLs. They are marked **[not re-verified 2026-12-03]**. Confidence is medium for the rules, which are stable and widely documented, and **low for any price**.

---

## Part 1 - Email verification

### 1.1 What a verifier actually checks

| Check | What happens | What it catches | Limits |
|---|---|---|---|
| **Syntax** | RFC 5322 format check (one @, valid characters, no trailing dot) | Typos like `jane@@acme.com`, `jane@acme` | Can't tell if a mailbox exists |
| **Domain / DNS** | Does the domain resolve? | Dead or misspelt domains (`acme.con`) | |
| **MX record** | Does the domain publish mail exchangers? | Domains that don't receive email | Some domains accept mail through an A-record fallback |
| **SMTP handshake** | Verifier connects to the MX, issues `HELO/EHLO`, `MAIL FROM`, `RCPT TO:<address>` and reads the reply code (250 OK vs 550 no such user), then **disconnects without sending** | Nonexistent mailboxes on servers that answer honestly | Greylisting, rate-limits, anti-verification defences (common at Microsoft 365 and large corporates) produce "unknown" |
| **Catch-all / accept-all detection** | Verifier also probes a random, surely-fake address at the same domain; if that is accepted too, the domain is accept-all | Domains where the server says "250 OK" to everything | **Real existence of the specific mailbox cannot be confirmed.** Some newer tools claim extra signals for catch-all; treat with caution |
| **Disposable** | Domain matched against lists of throwaway providers | Mailinator-type addresses | Irrelevant for most B2B lists |
| **Role** | Local part matched to role list (info, admin, sales, support, careers…) | Role accounts | Flagged "risky" by many tools. That is not the same as invalid |
| **Free / webmail** | gmail.com, outlook.com, yahoo.com… | Personal webmail | For B2B, often signals a sole trader (legal implications, see Part 4) |
| **Spam-trap / abuse lists** (some vendors) | Proprietary lists of known traps and complainers | Some traps | No vendor can detect all traps; buying lists is the main way traps get in |

### 1.2 Status vocabulary (how to act on each)

| Status (typical names) | Meaning | Action |
|---|---|---|
| **Valid / Deliverable / OK** | Server confirmed the mailbox | Send |
| **Invalid / Undeliverable / Bad** | Server rejected the mailbox, or the domain doesn't exist | Never send; suppress |
| **Accept-all / Catch-all** | Domain accepts everything; existence unknown | Send only at low share of daily volume; watch bounces; prefer `PUBLIC-LISTED` |
| **Unknown / Unverifiable** | Server didn't answer (timeout, greylisting, defences) | Re-verify later; don't send yet |
| **Risky** (vendor-specific umbrella) | Role, disposable, full inbox, or accept-all | Read the sub-reason |
| **Spam trap / Abuse / Do-not-mail** (ZeroBounce-style) | Known trap or complainer | Never send |

Hunter's help centre lists **Valid, Invalid, Accept-all and Unknown**. Credits are used when a result returns Valid, Invalid or Accept-all, and an "Unknown" occurs when the recipient's server is unavailable or slow (Official documentation; search summary: https://help.hunter.io/en/articles/6103281-what-are-the-possible-verification-statuses-for-an-email). The API schema reportedly also returns `webmail` and `disposable`.

### 1.3 Verifier pricing (checked 2026-12-03 via search summaries; re-confirm before buying)

| Tool | Free credits (as reported) | ~Price per 1,000 | ~Price for 10,000 | Notes and conflicts |
|---|---|---|---|---|
| **ZeroBounce** | **100 credits/month** (reportedly needs a business-domain signup) + 10 finder queries | ≈ $12.90 PAYG | **$129 one-off PAYG**; or **ZeroBounce ONE $99/mo (≈$79/mo annual) for 10,000** | Credit expiry policy disputed (one source says accounts created after 1 June 2026 face expiry; others say never expire) |
| **NeverBounce** | **≈1,000 free trial verifications** (some sources say the number isn't published) | **$8** PAYG | ≈ $80 PAYG at the base rate (volume discounts apply); **Growth $49/mo up to 10K** (as reported) | PAYG credits reportedly **expire 12 months** after purchase |
| **Bouncer** | **100 free credits** at signup, no card | **$8** | **$60** (5,000 = $35; 50,000 = $250) | Credits don't expire (as reported) |
| **MillionVerifier** | **200 free trial credits with a business email** (official help centre); up to 10,000 via an integration | ≈ $3.7-3.9 | **$37-$39 one-off** (sources conflict); 100,000 ≈ $149 | Toolradar change note (Nov 2026) suggests the pricing page changed, so **re-check** |
| **Emailable** | **250 free credits** | ≈ $5-7.6 | ≈ **$50** (one source); another quotes 5,000 for $38 | Credits reportedly never expire |
| **Kickbox** | **100 free verifications** | ≈ $7-8 | **$70-$80** (sources conflict) | "Unknown" results refunded (as reported) |
| **Reoon** | **Up to 600 verifications/month + 100 instant credits** (aggregator citing Reoon page, May 2026) | ≈ $1.2 | **≈ $12 for 10,000** (TrustRadius); daily-credit plans from ~$9/mo | Budget option; the low price makes it worth a test batch against a known list |
| **DeBounce** | **100 free monthly verifications** (as reported) | ≈ $1.5 | **$15** (DeBounce pricing page quoted at $0.0015/verification) | Unknowns not charged (as reported) |
| **Hunter Verifier** | Included in Hunter's **50 credits/month** free | Via Hunter plan (~$34-49/mo for 2,000 credits) | n/a | Convenient if you already use Hunter for finding |

**Recommendation (not evidence):** with a few hundred prospects a month, the free tiers (ZeroBounce 100, Reoon ~600, DeBounce 100, Bouncer 100 one-off, MillionVerifier 200 one-off) are enough. When you outgrow them, a one-off **$12-$60 pack per 10k** from Reoon, DeBounce, MillionVerifier or Bouncer is the budget tier. Before trusting a cheap verifier, run the **same 200 addresses** through two tools and compare "valid" agreement, then track real bounce rates.

---

## Part 2 - Deliverability: authentication and mailbox-provider rules

### 2.1 SPF, DKIM, DMARC: what they are, with example DNS records

Replace `yourbrand-mail.com` with your domain. The values below are **illustrative syntax**: copy the exact include/selector values from your email provider's own setup page.

**SPF** (TXT record at the root `@`): lists the servers allowed to send for the domain.
```
Type: TXT   Host: @   Value: v=spf1 include:_spf.google.com ~all          (Google Workspace)
Type: TXT   Host: @   Value: v=spf1 include:zoho.com ~all                 (Zoho Mail; check Zoho's regional include, e.g. zoho.eu)
```
- Only **one** SPF record per domain. Merge includes if you use two services, for example `v=spf1 include:_spf.google.com include:sendgrid.net ~all`.
- There is a limit of **10 DNS lookups** in SPF (RFC 7208).

**DKIM** (TXT or CNAME at a selector): cryptographic signature. The provider generates the key.
```
Type: TXT   Host: google._domainkey   Value: v=DKIM1; k=rsa; p=MIIBIjANBgkqh...(long key from Google Admin console)
```
- In Google Workspace: Admin console → Apps → Google Workspace → Gmail → Authenticate email → Generate new record (2048-bit) → add to DNS → click **Start authentication**.

**DMARC** (TXT at `_dmarc`): tells receivers what to do if SPF/DKIM fail alignment, and where to send reports.
```
Type: TXT   Host: _dmarc   Value: v=DMARC1; p=none; rua=mailto:dmarc-reports@yourbrand-mail.com; adkim=r; aspf=r
```
- Start at `p=none` (monitor). After 2-4 weeks of clean reports, move to `p=quarantine; pct=100`, and eventually `p=reject`.
- `p=none` meets the Google, Yahoo and Microsoft minimum for bulk senders [not re-verified 2026-12-03].

**Other basics:** a **custom tracking domain** (CNAME such as `track.yourbrand-mail.com` pointing to your sending tool's tracking host) if you track clicks. **MX records** so replies arrive. **A website or redirect** on the domain so it doesn't look like a throwaway.

Free checkers to test the setup (not fetched this session): Google Admin Toolbox CheckMX (toolbox.googleapps.com/apps/checkmx/), MXToolbox (mxtoolbox.com), mail-tester.com.

### 2.2 Google and Yahoo sender requirements (effective February 2024) [not re-verified 2026-12-03]

Official: Google "Email sender guidelines" https://support.google.com/a/answer/81126 and its FAQ https://support.google.com/a/answer/14229414; Yahoo https://senders.yahooinc.com/best-practices/. Evidence type: Official documentation, from prior knowledge.

**All senders to Gmail personal accounts:**
- SPF **or** DKIM.
- Valid forward and reverse DNS (PTR) for sending IPs (handled by Google/Zoho if you use their mailboxes).
- TLS for transmission.
- Spam rate in Postmaster Tools **below 0.3%**. Google recommends staying **below 0.1%**.
- Messages formatted per RFC 5322. Don't impersonate Gmail From: headers.

**Bulk senders** (≈ **5,000+ messages a day to Gmail personal accounts**; once classified, the status is permanent):
- **SPF and DKIM** both.
- **DMARC** published (`p=none` acceptable).
- From: domain **aligned** with SPF or DKIM domain.
- For marketing/subscribed messages, **one-click unsubscribe** (RFC 8058 `List-Unsubscribe` + `List-Unsubscribe-Post` headers) and a visible unsubscribe link in the body. Unsubscribes **honoured within 2 days**.

Yahoo's requirements are aligned with Google's: authentication, DMARC for bulk, one-click unsubscribe, honouring within 2 days, and the 0.3% complaint threshold.

**What this means for a freelancer:** sending 20-100 personalised emails/day, you will not be a "bulk sender" by Google's definition. But the **0.3% spam-complaint ceiling applies to everyone**, and authentication is required of everyone. Practical move: set up SPF, DKIM and DMARC anyway, and add a plain opt-out sentence. Many cold-email tools also add a `List-Unsubscribe` header, which is worth enabling.

### 2.3 Microsoft Outlook consumer rules (announced April 2025, enforced from 5 May 2025) [not re-verified 2026-12-03]

Official: Microsoft Defender for Office 365 blog, "Strengthening Email Ecosystem: Outlook's New Requirements for High-Volume Senders", Microsoft Tech Community (https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730).
- Applies to domains sending **more than 5,000 emails/day** to Outlook.com, Hotmail.com and Live.com consumer addresses.
- Requires **SPF pass, DKIM pass, and DMARC at least `p=none` aligned with SPF or DKIM**.
- Non-compliant mail was initially routed to Junk, with Microsoft stating it would later be rejected (error `550 5.7.515` reported by practitioners).
- Recommended (not mandatory) practices: functional unsubscribe links, list hygiene and bounce management, and a valid reply-capable From/Reply-To.
- These rules cover **consumer** Outlook mailboxes. Corporate Microsoft 365 tenants use their own filtering (Defender / Exchange Online Protection), which is often *stricter* for cold mail.

### 2.4 Bounce and complaint thresholds

| Metric | Threshold | Source type |
|---|---|---|
| Gmail user-reported spam rate | **< 0.3%** hard ceiling; aim **< 0.1%** | Official (Google sender guidelines) [not re-verified] |
| Hard bounce rate | Practitioners commonly cite **< 2%** per campaign (many aim < 1%). Pause sending if above ~3% | Expert opinion / anecdotal (no mailbox-provider official number) |
| Google Workspace sending limit | **2,000 messages/day per paid user** (lower during trial) | Official Google help page "Gmail sending limits in Google Workspace" https://support.google.com/a/answer/166852 [not re-verified] |

### 2.5 Google Postmaster Tools
- Free at https://postmaster.google.com. Verify your domain with a DNS TXT record.
- Shows spam rate, authentication results, encryption and delivery errors.
- Google added a **compliance status** view tied to the sender requirements [not re-verified].
- **Caveat:** data appears only once you send enough daily volume to Gmail users. A freelancer at 30 emails/day will often see **no data**. That's normal, not a fault.
- Microsoft's equivalent is **SNDS** (Smart Network Data Services). It is IP-based, so it's mostly irrelevant when using Google or Zoho shared IPs.

### 2.6 Domain strategy: secondary lookalike domains vs subdomains

| Option | Example | Pros | Cons |
|---|---|---|---|
| **Main domain** | `stephenresumes.com` | Most trusted, no setup | If cold email burns its reputation, your client communications and invoices suffer |
| **Secondary lookalike domain** (practitioner standard) | `getstephenresumes.com`, `stephenresumes.co`, `trystephenresumes.com` | Isolates cold-outreach reputation; redirect the web root to your main site | Costs ~$10-15/year per domain (check registrar); new domains need a few weeks of gentle sending; some filters view new domains with suspicion |
| **Subdomain** | `mail.stephenresumes.com` | Cheap, clearly yours | Reputation is partly shared with the parent domain (organizational domain for DMARC), so the isolation is weaker |

Practitioner consensus in the cold-email industry (sending-tool vendors such as Instantly and Smartlead, and many Reddit r/coldemail threads) favours **separate lookalike domains** with 2-3 mailboxes each. That's expert opinion and anecdotal discussion; no mailbox provider endorses it. **For a solo freelancer at < 50 emails/day, one secondary domain with 1-2 mailboxes is plenty.**

### 2.7 Volume per inbox (practitioner consensus)

- Widely repeated cold-email guidance is **about 20-50 cold emails per inbox per day**, with many vendors suggesting ~30. [Expert opinion / anecdotal; not re-verified with specific URLs this session. Instantly's and Smartlead's own help articles and blogs are the usual sources.]
- This is far below Google's 2,000/day technical limit. The low number protects *reputation* and keeps the pace human; it is not a quota.
- **Personalised one-to-one writing caps you at ~20-40 well-researched emails/day anyway.** For a freelancer, quality is the bottleneck, not inbox count.

### 2.8 Warm-up: what it is, and the debate

- **What it is:** tools (Instantly, Smartlead, Lemlist's lemwarm, Mailwarm, etc.) send automated emails between a pool of inboxes, open them, mark them important and pull them out of spam, so the new inbox builds positive engagement history.
- **The case for:** vendors and many practitioners report better inbox placement on new domains after 2-4 weeks of warm-up (self-reported / anecdotal).
- **The case against:**
  1. Google's terms forbid artificial engagement schemes, and Google has said it detects coordinated "warm-up" networks [research inference; not verified this session].
  2. Warm-up pool traffic does not resemble real recipient behaviour.
  3. Some deliverability experts argue that **real, low-volume, relevant sending to real people with replies** is the only warm-up that truly counts.
- **Practical middle path (recommendation):** for a new domain, spend **2-3 weeks sending real emails manually**. Write to friends, colleagues, past clients and newsletter signups, and get replies. Then ramp cold sends slowly: 5/day in week 1, 10 in week 2, 20 in week 3, up to 30-40. Optionally run a reputable warm-up tool at low volume. Keep realistic expectations: warm-up cannot fix bad lists or spammy copy.

### 2.9 Content: plain text vs HTML, links, attachments, tracking

| Factor | Recommendation | Evidence type |
|---|---|---|
| Plain text vs HTML | **Plain text (or minimal HTML) for cold email.** Personal-looking, fewer spam signals, renders everywhere | Expert opinion / practitioner consensus |
| Open tracking | Uses an invisible pixel (an HTML image). Apple Mail Privacy Protection makes open rates unreliable anyway. **Turn it off for cold email**, or accept the small deliverability cost | Research inference; Apple MPP since iOS 15 (2021) is official Apple behaviour |
| Click tracking | Rewrites links through a tracking domain. If used, use a **custom tracking domain**, never the vendor's shared one | Practitioner consensus |
| Links | **0-1 links in the first email.** No URL shorteners (bit.ly is widely blocklisted). Link your own domain | Practitioner consensus |
| Attachments | **No attachments in a first cold email** (PDF portfolio, CV samples). Offer "Happy to send samples, shall I?" or link to a portfolio page | Practitioner consensus; attachments from unknown senders are a common malware vector, so filters weigh them |
| Images | Avoid in cold first touches | Practitioner consensus |
| Spammy wording | Avoid ALL CAPS, "100% free", "guaranteed", excessive "!" | Practitioner consensus (filters are mostly reputation- and engagement-based now, so wording matters less than list quality) |
| Personalisation | One specific, true observation about the recipient's business beats any merge tag | Expert opinion |

### 2.10 Suppression lists (do this from day 1)

Keep one master sheet, `SUPPRESSION`, with columns: `email`, `domain`, `reason` (unsubscribed / hard bounce / complaint / "not interested" / legal request / competitor), `date`, `source_campaign`.
- Check every new list against it before importing into any sending tool.
- Suppress **at domain level** when a company asks "don't email anyone here".
- Never delete suppression entries. Under GDPR, keeping a minimal "do not contact" record is generally accepted as necessary to honour the objection.
- CAN-SPAM forbids selling or transferring opted-out addresses (FTC guidance).

### 2.11 Sending tools [prices NOT verified 2026-12-03; prior-knowledge list prices, likely outdated, confidence Low]

| Tool | Model | Last-known entry price (unverified) | Fit for a solo freelancer | Official pricing URL |
|---|---|---|---|---|
| **Gmail / Google Workspace manually** | One-to-one | Workspace subscription only | **Best for the first 1-2 months** (<20/day) | https://workspace.google.com/pricing |
| **GMass** (Gmail add-on) | Mail-merge + follow-ups inside Gmail | ~$25/mo range historically | Good: works with your existing inbox | https://www.gmass.co/pricing |
| **YAMM** (Yet Another Mail Merge, Google Sheets) | Mail-merge from Sheets | Free tier ~50 emails/day historically; paid ~$25-50/yr | Good and cheap for small batches | https://yamm.com/pricing |
| **Instantly** | Unlimited inboxes, warm-up, sequences | ~$37/mo "Growth" historically | Good once you run 2+ inboxes | https://instantly.ai/pricing |
| **Smartlead** | Unlimited inboxes, warm-up | ~$39/mo "Basic" historically | Similar to Instantly | https://www.smartlead.ai/pricing |
| **Lemlist** | Multichannel (email + LinkedIn tasks), lemwarm | ~$59-69/user/mo historically | Pricier; good personalisation features | https://www.lemlist.com/pricing |
| **Woodpecker** | Cold email, per-slot pricing | ~$29+/mo historically | OK | https://woodpecker.co/pricing/ |
| **Saleshandy** | Cold email, unlimited inboxes | ~$25-36/mo historically | Budget option | https://www.saleshandy.com/pricing/ |
| **Mailshake** | Cold email + phone | ~$59/user/mo historically | Pricier | https://mailshake.com/pricing/ |
| **Hunter Campaigns / Snov.io drip** | Built into the finder | Included in plans (Hunter Starter lists 3 connected accounts / 2,500 recipients per sequence per search summaries) | Convenient: one tool for find + send | see 06 |

**Recommendation:** start with **Gmail or Zoho, sent manually or with YAMM/GMass**. Move to Instantly, Smartlead or Saleshandy only once you have 2+ inboxes and a proven message.

---

## Part 3 - Starter setup for a Nigerian freelancer (budget build)

**Prices in this part were NOT verified on 2026-12-03** (search budget exhausted). Figures are prior-knowledge list prices for orientation only; confirm at the linked pages.

| Item | Options | Indicative cost (unverified) | Nigeria-specific notes |
|---|---|---|---|
| Sending domain | Namecheap, Cloudflare Registrar (at-cost; requires Cloudflare account), Porkbun; or Nigerian registrars (Whogohost, Qservers, Web4Africa) that **accept naira** | `.com` ≈ $10-15/yr | Paying a Nigerian registrar in naira avoids card failures. Confirm the registrar lets you edit DNS (TXT, CNAME, MX) |
| Mailbox | **Google Workspace Business Starter** (best deliverability reputation; 2,000/day limit) | Historically ~$7-8.40/user/mo (Google raised prices in 2025 when it bundled Gemini; check local NGN pricing) | Workspace has local-currency pricing in some countries. Check if NGN billing is offered at signup |
| Mailbox (cheaper) | **Zoho Mail**: Forever Free plan (up to 5 users, web-only, custom domain, where offered) or Mail Lite | Free / ~$1/user/mo historically | Zoho's free plan availability varies by region and has had restrictions; Zoho's outbound reputation for cold email is debated in practitioner forums (anecdotal) |
| Verifier | Free tiers (Part 1.3) | $0 | No payment needed |
| Finder | Free tiers (file 06) | $0 | No payment needed |
| Sending | Gmail/Zoho manual + YAMM free | $0 | |
| **Total minimum** | 1 domain + 1 Workspace seat | ≈ $15 setup + ≈ $7-8.40/month | |

**Payment from Nigeria (anecdotal / research inference; not verified this session):**
- Nigerian **naira debit cards** have had international spending limits, and at times suspensions, by banks (widely reported 2022-2024). Many SaaS checkouts (Stripe-based) may also decline Nigerian-issued cards on risk rules.
- Alternatives to test with a small charge: a **USD virtual card** from a fintech that serves Nigerians (Grey, Geegpay, Chipper Cash, etc.; check their current card terms and fees), a **domiciliary USD account card**, or **PayPal** where the merchant accepts it.
- **Register the domain with a Nigerian registrar in naira** and point the DNS to Google or Zoho. Of all the steps, this one is most reliable from Nigeria.
- Keep receipts. Use the same name and billing address consistently, since mismatches trigger fraud checks.

**Day-by-day setup checklist (recommendation):**
1. **Day 1:** buy the secondary domain; set the web root to redirect to your main site or portfolio.
2. **Day 1:** create the mailbox (`firstname@domain`); add a profile photo and signature (name, service, website, **postal address**).
3. **Day 1:** add MX, SPF, DKIM (generate 2048-bit key) and DMARC `p=none` with a `rua` address. Test with mail-tester.com and Google CheckMX.
4. **Day 2:** verify the domain in Google Postmaster Tools.
5. **Days 2-21:** send real emails and get replies; optional low-volume warm-up.
6. **Day 22+:** cold sends at 5/day, rising weekly to 20-40/day per inbox; keep bounces < 2% and stop if complaints appear.

---

## Part 4 - The law: cold B2B email by country

> **Not legal advice.** This is a simplified orientation. The location of the **recipient** determines which law applies; Nigerian law (NDPA) may also apply to *you* as the processor of the data.

### 4.1 Summary matrix

| Country / regime | Recipient type | Cold B2B email allowed without prior consent? | Required elements | Regulator |
|---|---|---|---|---|
| **USA: CAN-SPAM Act** | Any (B2B and B2C treated alike) | **Yes** (opt-out regime) | Accurate header/From; non-deceptive subject; identify message as an ad (clearly and conspicuously; flexible wording); **valid physical postal address**; clear opt-out; honour opt-out **within 10 business days**; opt-out must work for **30 days** after sending; no charging or extra info to opt out; can't sell opted-out addresses. Penalties over **$50,000 per violating email** (inflation-adjusted, see FTC) | FTC: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business |
| **UK: PECR + UK GDPR** | **Corporate subscriber** (Ltd, PLC, LLP, Scottish partnership, government body), including named employee addresses at them | **Yes under PECR**, but you must identify yourself and give a valid contact address. **UK GDPR still applies** to named individuals: legitimate interests + transparency + right to object | Sender identity; contact address; easy opt-out; privacy notice / Art. 14 information; LIA on file | ICO: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/ |
| UK | **Individual subscriber**: sole traders and (non-Scottish) partnerships, and consumers | **No**: needs consent, or the "soft opt-in" (existing customer, similar products, opt-out given at collection) | Consent records | ICO (same) |
| **EU: GDPR + ePrivacy Directive (national laws)** | Named business contacts | **Depends on the member state.** GDPR lawful basis is usually **legitimate interests (Art. 6(1)(f); Recital 47 says direct marketing "may" be a legitimate interest)**, but national ePrivacy rules decide whether consent is needed for email to legal persons/their staff. Several states (Germany, Austria) require consent even for B2B. Others (e.g. France per CNIL guidance) allow B2B email without consent if the message relates to the recipient's professional role, with an opt-out | Art. 13/14 information (who you are, source of data, purpose, lawful basis, rights) **at the latest at first communication**; **absolute right to object** to direct marketing (Art. 21(2)-(3)); opt-out in every message; LIA | EDPB: https://www.edpb.europa.eu/ ; national DPAs |
| **Germany: UWG §7(2) No. 2 + GDPR** | Any, **including B2B** | **No**: email advertising without **prior express consent** is an "unreasonable nuisance". The narrow §7(3) exception is for existing customers who bought from you | Consent proof; Impressum-style identification | Enforcement mostly via cease-and-desist (*Abmahnung*) by competitors, associations or recipients; DPAs for GDPR |
| **Canada: CASL** | Any commercial electronic message (CEM) to/from Canada | **Only with consent: express or implied.** Implied consent covers (a) existing business relationship (purchase within 2 years / inquiry within 6 months) and (b) **conspicuous publication**: the address is conspicuously published (e.g. on the company website), **not accompanied by a statement refusing unsolicited messages**, and **the message is relevant to the person's business role or functions**. A limited B2B exemption also exists for messages between organisations that already have a relationship | Identify sender (name, business name); **mailing address + phone, email or web address**; unsubscribe mechanism that works for **60 days** after sending and is processed **within 10 business days**. Penalties up to **$10M per violation (organisations), $1M (individuals)** | CRTC: https://crtc.gc.ca/eng/com500/faq500.htm ; https://fightspam.gc.ca |
| **Australia: Spam Act 2003** | Any commercial electronic message with an Australian link | **Only with consent: express or inferred.** Inferred includes **conspicuous publication**: the address is conspicuously published, there's no statement that unsolicited messages are unwanted, and **the message relates to the recipient's employment role or business** | Accurate sender identification; **functional unsubscribe** (honoured **within 5 business days**); no address-harvesting software or harvested lists | ACMA: https://www.acma.gov.au/avoid-sending-spam |
| **Nigeria: NDPA 2023** (applies to **you** processing personal data, and to Nigerian recipients) | Personal data of identifiable individuals | Lawful bases include consent and **legitimate interest** (with balancing); data subjects have a right to object, including to direct marketing | Transparency (privacy notice), data minimisation, security, honour objections; NDPC guidance (incl. the 2025 General Application and Implementation Directive) | NDPC: https://ndpc.gov.ng/ |

All rows: Official documentation from prior knowledge, [not re-verified 2026-12-03]. Confidence: Medium. For exact current penalties, wording and sections, open the regulator links.

### 4.2 Points that trip people up

1. **CAN-SPAM's "valid physical postal address".** It can be a street address, a USPS PO box, or a private mailbox registered with a commercial mail receiving agency (FTC). A Nigerian freelancer can use their **real Nigerian business or postal address**: CAN-SPAM does not require a US address. Some people use a virtual-mailbox service; note that providers vary in KYC requirements for Nigerian customers.
2. **UK sole traders.** A small UK "plumber" or "career coach" emailing from `name@gmail.com` is most likely a sole trader, which makes them an **individual subscriber**: no cold email without consent. Check Companies House: if the business is a Ltd company, it's a corporate subscriber.
3. **UK enforcement got sharper.** The **Data (Use and Access) Act 2025** aligned PECR maximum fines with UK GDPR levels (up to £17.5m or 4% of turnover) [Medium confidence; verify on ICO].
4. **GDPR's reach to a Nigeria-based sender.** GDPR Art. 3(2) can apply to non-EU businesses that offer services to people in the EU. Whether cold B2B pitches trigger it is debated (research inference). Safe course: behave as if GDPR applies to EU/UK recipients.
5. **Germany and Austria.** Treat cold email as **off-limits**. Use LinkedIn connection requests or InMail (not email law, but LinkedIn's rules apply), referrals, partnerships or inbound marketing.
6. **Conspicuous publication** (Canada, Australia) needs **all three** conditions: published by or with the consent of the person, no "no spam" statement, and the message relevant to their role. An address found by a *tool* is **not** conspicuously published.
7. **"It's only one email" is not a defence.** CAN-SPAM, CASL and the Spam Act apply to single commercial messages.

### 4.3 Compliant footer and opt-out wording (templates)

Plain text. Replace bracketed parts. One footer can be designed to satisfy CAN-SPAM, PECR/UK GDPR, CASL and the Spam Act. **Don't use these templates for Germany or Austria without consent.**

**Short footer (US/UK corporate/CA/AU), for 1:1 cold email:**
```
--
[Your Full Name] | [Service, e.g. Resume & LinkedIn Writing for Recruitment Agencies]
[Business name, if any] · [Street address or PO Box], [City], Nigeria
[website] · [reply-to email]

Not relevant? Reply "no thanks" and I won't contact you again.
```

**Extended footer (EU/UK named contacts, for GDPR Art. 14 transparency):**
```
--
[Your Full Name], [Business name], [Postal address], Nigeria · [email]
Why you're getting this: I found your business email on [source, e.g. your company's team page]
and contacted you because it relates to your role as [title]. I keep only your name, business
email, company and role, and delete them if you don't reply within [6 months]. Reply "unsubscribe"
or "no thanks" and I'll stop immediately and keep only a do-not-contact note.
Privacy notice: [link to a simple privacy page on your website]
```

**Opt-out handling rules (recommendation, aligned to the strictest deadlines above):**
- Act on any negative reply ("stop", "not interested", "remove") **the same day**. The strictest statutory deadline above is Australia's 5 business days, then 10 business days for the US and Canada.
- Add the address to `SUPPRESSION` and stop every sequence containing it.
- Optional confirmation: "Done, you won't hear from me again. Thanks for letting me know." Send it once and never follow up.
- Keep the unsubscribe mechanism working: reply-to inboxes must stay active for at least **60 days** after the last send (CASL) and 30 days (CAN-SPAM).

### 4.4 One-page compliance checklist per campaign

- [ ] Recipient country identified; Germany/Austria excluded unless consent.
- [ ] UK: legal form checked (Ltd/LLP = corporate; sole trader/partnership = needs consent).
- [ ] Canada/Australia: address is conspicuously published, no "no spam" statement, message relevant to role, source URL saved.
- [ ] EU/UK: LIA note saved; Art. 14 transparency text in the email or linked privacy notice.
- [ ] Non-deceptive From name and subject line.
- [ ] Postal address and opt-out line in the footer.
- [ ] List run against `SUPPRESSION`; all addresses verified; accept-all limited.
- [ ] SPF/DKIM/DMARC passing; volume ≤ 20-40/inbox/day.
- [ ] Opt-outs processed the same day; bounces > 2% means pause.

---

## Sources

Evidence type in brackets. **Search summary** means the claim came from a web-search result summarising the page on 2026-12-03 (direct fetch blocked). **Prior knowledge, not re-verified** means the session's search budget ran out before re-checking.

**Verifiers**
- Hunter verification statuses (Official; search summary): https://help.hunter.io/en/articles/6103281-what-are-the-possible-verification-statuses-for-an-email ; https://help.hunter.io/en/articles/1935079-what-is-an-accept-all-email-address
- ZeroBounce (Official page + third-party; search summary): https://www.zerobounce.net/pricing ; https://zerobounce.net/zerobounce-one ; https://www.activepieces.com/blog/zerobounce-pricing-2026-plans-credits-costs ; https://bouncezero.io/zerobounce-pricing
- NeverBounce: https://www.activepieces.com/blog/neverbounce-pricing-in-2026-credits-plans-costs ; https://scrupp.com/blog/neverbounce-pricing ; https://bouncezero.io/neverbounce-pricing
- Bouncer: https://www.usebouncer.com/pricing ; https://www.hackceleration.com/labs/bouncer-pricing ; https://tomba.io/blog/bouncer-pricing-reviews-pros-and-cons
- MillionVerifier (Official help centre): https://help.millionverifier.com/millionverifier/free-trial-credits ; https://emelia.io/software/millionverifier/pricing ; https://toolradar.com/tools/millionverifier/pricing.md
- Reoon: https://www.xpay.sh/saas-pricing/reoon-email-verifier/ ; https://www.trustradius.com/products/reoon-email-verifier/pricing ; https://www.g2.com/products/reoon-email-verifier/pricing
- Emailable / Kickbox / DeBounce: https://nerdbot.com/2026/08/25/7-best-bulk-email-verification-tools-in-2026-price-at-10000-volume-compared/ ; https://moderninbound.com/blog/debounce-vs-kickbox ; https://prospeo.io/s/cheapest-email-verification-service ; https://www.capterra.com/p/176754/Emailable/pricing/

**Mailbox-provider rules** (Official documentation; prior knowledge, not re-verified)
- Google Email sender guidelines: https://support.google.com/a/answer/81126 ; FAQ: https://support.google.com/a/answer/14229414
- Gmail sending limits in Google Workspace: https://support.google.com/a/answer/166852
- Google Postmaster Tools: https://postmaster.google.com
- Yahoo sender best practices: https://senders.yahooinc.com/best-practices/
- Microsoft Outlook high-volume sender requirements (April 2025): https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730
- RFC 8058 (one-click unsubscribe): https://www.rfc-editor.org/rfc/rfc8058 ; RFC 7208 (SPF): https://www.rfc-editor.org/rfc/rfc7208 ; RFC 7489 (DMARC): https://www.rfc-editor.org/rfc/rfc7489

**Law** (Official; prior knowledge, not re-verified)
- FTC CAN-SPAM compliance guide: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- ICO direct marketing and PECR: https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/
- ICO electronic mail marketing (corporate vs individual subscribers): https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/electronic-mail-marketing/
- EDPB: https://www.edpb.europa.eu/ ; GDPR Art. 6, 14, 21 and Recital 47: https://gdpr-info.eu/
- CRTC CASL FAQ: https://crtc.gc.ca/eng/com500/faq500.htm ; Government of Canada anti-spam: https://ised-isde.canada.ca/site/canada-anti-spam-legislation/en
- ACMA Spam Act: https://www.acma.gov.au/avoid-sending-spam
- German UWG §7: https://www.gesetze-im-internet.de/uwg_2004/__7.html
- Nigeria Data Protection Commission (NDPA 2023): https://ndpc.gov.ng/

**Sending tools and mailbox pricing** (official pricing pages; NOT verified this session)
- https://workspace.google.com/pricing ; https://www.zoho.com/mail/zohomail-pricing.html ; https://instantly.ai/pricing ; https://www.smartlead.ai/pricing ; https://www.lemlist.com/pricing ; https://woodpecker.co/pricing/ ; https://www.saleshandy.com/pricing/ ; https://mailshake.com/pricing/ ; https://www.gmass.co/pricing ; https://yamm.com/pricing
