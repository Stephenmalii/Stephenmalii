# Research Progress Tracker (live)

Started: 2026-12-03

## Environment inspection
- Browser: Chromium + Playwright installed in a cloud container (headless). No logged-in browser profiles exist; no user browser session is attached.
- Direct network from the container: blocked by proxy for nearly all research sites (Google, Reddit, LinkedIn, YouTube, Upwork, job boards, Hunter). Instagram root returned 200.
- Research route: WebSearch tool + WebFetch (via fetch agents). Logged-in content (LinkedIn feed, Sales Navigator, private groups, Apollo account) is NOT accessible.
- Apollo MCP connector: failed to connect (proxy refused host).
- Parallel agents: available.

## Workstreams
| # | Workstream | Output file(s) | Status |
|---|---|---|---|
| 1 | Cold email + 30 real examples | 03 | in progress |
| 2 | ICP + prospect scouting + live demos | 04, 05 | in progress |
| 3 | Decision-makers, email finding, verification, deliverability, law | 06, 07 | in progress |
| 4 | Industry-specific acquisition (all categories) | 08 | in progress |
| 5 | Outreach template libraries | 09 | in progress |
| 6 | Case studies (40+) | 10 | in progress |
| 7 | Social media prospecting | 11 | in progress |
| 8 | Remote employment | 12 | in progress |
| 9 | Resume writing + AI opportunities | 13, 14 | in progress |
| 10 | Tools/pricing + skill matrix data | 02, 16 | in progress |

## Log
- A08 Remote employment: DONE (12_Remote_Employment_Playbook.md, 33 sources). Limitation reported: WebFetch blocked for every host tried (gitlab, doist, zapier, greenhouse, himalayas, WWR, RemoteOK, FTC); findings rely on search-result snippets. Shared search budget exhausted after ~25 searches. Unverified: Jobspresso, Remote.co, JustRemote, Wellfound, Andela, Turing, Toptal, Arc, Toggl, Hotjar, Oyster/Rippling NG terms; FTC/FBI/EFCC scam pages.
- A07 Social media: DONE (11_Social_Media_Prospecting_Playbook.md, 28 sources, 19 YouTube videos catalogued at description/chapter level - transcripts NOT accessible because youtube.com fetches are blocked). Shared WebSearch budget (200/turn) exhausted mid-run. Unverified: IG/FB/TikTok DM limits, subreddit rules, Threads search, Nigerian card acceptance for Sales Navigator/X.
