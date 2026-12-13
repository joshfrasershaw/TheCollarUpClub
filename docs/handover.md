# The Collar Up Club - project handover

**13 December 2026 • [Article and Instagram desk](/desk/README.md) takes precedence for new work.** Check desk/state.json before any action. In review mode, keep all new work private. No publication, scheduling or backfills. One article advert per story. Generate alternatives separately. Choose a dominant illustration with a headline by default or a contextual excerpt when the reader needs evidence. The two-revision limit and independent 90-point check supersede older review limits. Never use older standing permissions to bypass this gate.

**For:** whoever picks this project up next, including ChatGPT checking in on Josh's instruction.
**Last updated:** 9 December 2026 for the recurring editorial workflow. Other operational snapshots retain their original dates.
**Status:** see desk/state.json for current release mode.

If you are ChatGPT checking in: start by reading this file in full, then `docs/content-map.md` (the human-readable map) and `docs/content-map.json` (the same map as structured data), then the research folder and the drafts folder. Do not invent facts. If a fact is not in these files or in a source you can verify by search, mark it unverified and ask Josh.

## What this project is

The Collar Up Club (TCUC) is an independent Manchester United journal: a website and an Instagram account run by Josh Fraser-Shaw. It is not the club, not affiliated with the club, and not official in any way.

Positioning, in Josh's words: "Basically, we are the Manchester United Independent Journal". The long-term vision, clarified on 3 December 2026, is an independent fan destination for discussing, learning about and exploring Manchester United across its entire history, from Newton Heath to the present. Education, history, tactical analysis and what makes United special are the core; a serious current-affairs newsroom complements the archive. The ambition is a trusted, interconnected reference for supporters, not a gossip feed. Adult tone. No kids content. A fan forum is an editorial/community aspiration here; a technical discussion board or comments system has not been commissioned.

This is primarily an experiment in how much a small, coordinated set of AI assistants can achieve with free tools and existing allowances, with minimal manual intervention or additional spending. It is not currently a commercial business. Monetisation may be considered if a substantial audience develops (Josh gave 50,000 social followers and 7,000 newsletter subscribers as illustrative examples, not committed targets or forecasts). Do not purchase additional subscriptions or introduce monetisation without agreement.

- Live site: https://thecollarupclub.co.uk (via Cloudflare)
- Instagram: @thecollarupclub (account id 17841451113294353)
- GitHub repo: joshfrasershaw/TheCollarUpClub (public, main branch)
- Name: The Collar Up Club, from Cantona playing with his collar up.

## Operating model

**Current social workflow (9 December): Single-image article companions.** The editorial desk may release one finished, checked Instagram feed image and caption per new, verified live article. Standalone Reels, Stories, carousels, backfills and previously rejected or deleted posts are outside this workflow.

Josh's brief (voice call, 2 December 2026): Collar Up is Muse's baby. The daily loop is automated once the format is right. Every day the assistants look for articles to write about, write them, follow the current editorial approval rules below, map the breadcrumbs each piece opens, prepare Instagram posts for published articles, and drive traffic to both the website and Instagram. SEO work and newsletter setup and management come behind the scenes later.

Self-productive model (Josh, 2 December): the content map is the connective tissue and drives the queue, so every piece gets built, reels are found and prepared for approval one to three a day, and the main feed gets as many relevant posts as possible, two a day on a non-game day and six or seven on a game day, so the engine keeps running even if Josh steps away.

Current editorial policy, 9 December 2026. This supersedes the earlier article-by-article approval rules for the workflow below.

- **New website editorial:** research, verify, write, and publish substantive current United news, match previews, reports and analysis, or original evergreen history and culture. Do not pad the news cycle or publish speculation as fact.
- **Instagram companions:** after research, writing and website publication, select a concise excerpt, produce a distinct 4:5 TCUC cover under the current image guide, write the caption and verify the live article. Use Buffer for Instagram delivery. Check both queues and the public feed for duplicates, and confirm the live permalink after submission. Do not retry an ambiguous result. Use Metricool only if no Buffer submission was made. Never queue a failed or missing visual.
- **Cadence:** check at 09:00, 12:00, 16:00 and 20:00 UK time. Prioritise verified news, then due fixture coverage, then worthwhile archive work. Preserve related story ideas in the repo.
- **Shared workflow:** GitHub main is the canonical handover and working record for all assistants, including ChatGPT and Muse. Read this file and the content maps before working, check current repo state, coordinate using the existing drafts, research backlog and schedule, and update the shared records when work or rules change. Muse may handle Instagram where its connector is better suited; all assistants follow the same approval boundaries. No separate copy-and-paste chat handover is required. Editorial autonomy does not bypass technical connector permissions or authorise unrelated settings changes.

The long-term automation ambition is a self-running editorial and distribution loop: discover, research, verify, draft, publish, update the map, release the companion and build the next pieces. Use assistants according to their strengths and available allowances (for example Muse for Instagram and ChatGPT for coding and website work). Keep releases within the scope above and follow any separate approval requirements. Multiple relevant posts may arise from a substantive story; volume is not a reason to repeat it or lower standards.

The content map (`docs/content-map.md`, `docs/content-map.json`, `map.html`) is how the queue is driven. Every published piece spins off about five more into `research/to-be-built.md`. Muse checks that file daily and works through it in the background. Josh does not want a daily reminder about it.

## Branding

**Required visual brief:** Before preparing any website or Instagram imagery, read [Editorial image generation](editorial-image-generation.md). It contains the approved examples, art families, reusable generator prompt and release checks. It supersedes earlier blanket preferences about always using the same layout or texture. It does not change which releases are authorised.

**7 December 2026 artwork benchmark, for website and Instagram:** [The approved Solskjaer cover](https://thecollarupclub.co.uk/assets/solskjaer-red-card-newcastle-1998-editorial.jpg). Lead with one recognisable person or moment at phone size; make it visually dominant with a purposeful crop, strong serif and the established cream, maroon and black. Avoid clip-art objects, generic symbols or empty layouts, and don't pad a carousel when one image tells the story. Match the website’s lead art, cards and social previews to the same quality. For routine Instagram football news, prefer the illustration-first style in the current image guide. For website news use relevant cleared photography or clearly labelled, story-specific editorial illustration as appropriate; never invent documentary imagery. For sensitive or investigative news prefer cleared documentary evidence. If suitable art isn't ready, leave it out of the article and hold the Instagram post rather than publishing filler.

- Cream background #FBF6E9, ink #17130E, maroon #5E0B15, maroon-bright #7A1220, gold #C9A227.
- Site fonts: Newsreader (serif), Archivo (sans).
- Instagram uses the visual families in the editorial image generation guide. The intro carousel’s cream and serif layout is one option, not the required layout for every story.
- The plain maroon-background type-only slide style is banned. It was used for the Wilcox v1 carousel, the Newcastle preview, fixture history and the Wilcox single on 2 December 2026 and must not be repeated.
- No horizontal divider lines under headings on Instagram slides. Josh reads them as AI furniture. Separation comes from type size, weight, spacing and colour blocks only. The only line allowed is the small attribution dash before a quoted person's name.
- Carousel rules: one story and consistent design across the slides; no decorative corner tags or badge on content slides. Use the real logo only on the cover where appropriate. Choose the art treatment from the guide, not a fixed illustration position.
- Logo rule (settled 2 December 2026): the maroon circular badge on a light background is for LIGHT backgrounds (cream slides). The cream-on-maroon version is for DARK backgrounds only. Never paste the cream-on-maroon square onto a cream slide.
- Do not reproduce the club crest in any TCUC graphic. The TCUC collar-up badge is original and safe.

## Content rules

- Standard: Athletic / Tifo. Detailed, journalistic, well researched and sourced. Not gossip. Prioritise educational evergreen coverage, including the club's origins, people, eras, tactical evolution, landmark matches and institutions. Current coverage should focus on verified breaking news, match reports, meaningful developments and evidence-led tactical analysis, not daily speculative transfer updates.
- Transfer coverage is primarily analytical: sensible targets and squad needs, affordability, recruitment strategy and INEOS constraints, grounded in verifiable evidence and clearly separated from confirmed reporting. No rumour churn, gossip, invented budgets or unsupported claims of interest. Historically documented near-misses remain a valid archive strand.
- En-GB spelling. No em dashes in anything readers see. Select a different passage or paraphrase accurately if a quotation contains one.
- Nothing invented. Unverified items are flagged, never guessed. Disputed minutes, shapes and quotes stay disputed in the body, never in a facts list.
- Sources: real URLs found by search only, never invented. Omit rather than fake.
- Internal links only to articles that exist. No dead links. Internal linking is Wikipedia-style, no dead ends.
- Breadcrumbs: every published piece spins off about five more into `research/to-be-built.md`.
- Photography for articles: only real, relevant, legal, appropriate photography. No AI images, no generic stock, no unrelated images, no Getty / PA / AFP / Alamy / BBC / Sky / club editorial images without a licence. Editing a copyrighted photo does not make it yours. This is the site rule.
- Original, clearly identified editorial illustration is permitted for routine news when it genuinely serves the story; never present it as documentary photography. Follow the current image guide.
- "What happened today" rule (Josh's own test): write up only if it is "a thing to discuss". Not merely that a date exists, not a routine win or loss, a birthday alone is NOT a story. Worth it: Ronaldo's first Ballon d'Or on 2 December 2008, De Gea's 14 saves v Arsenal in 2017.
- Terms to use: Fergie time, squeaky bum time.
- Content strands agreed 2 December: what-if transfers are a strand of their own, only real near-misses, never invented stories (players United genuinely almost signed who went elsewhere, for example Ronaldinho). Stadium is another strand: its history from the Newton Heath days, location, size and growth, where "Theatre of Dreams" comes from, plus a timeline of the new stadium and the people involved in it.

### Editorial voice and language (3 December 2026)

- Write as an informed football columnist or analyst for United supporters, rather than as a general newsreader, corporate communications writer or literary essayist. The Collar Up Club should develop its own voice; use the football expertise, supporter perspective, specificity and reporting discipline of Andy Mitten, Laurie Whitwell and Tifo as broad editorial reference points, not as a style to impersonate.
- Reference reading: Andy Mitten's FourFourTwo columns on [Solskjaer and attacking football](https://www.fourfourtwo.com/features/andy-mitten-column-why-solskjaer-euphoria-died-and-what-must-happen-get-it-back) and [supporter protests](https://www.fourfourtwo.com/features/andy-mitten-column-rage-and-reality-two-very-different-things-when-it-comes-glazers-and). Notice the concrete match details, historical comparisons, football vocabulary, willingness to make a judgement and acknowledge complexity. Do not invent eyewitness experience, interviews, contacts or insider knowledge.
- Avoid the habitual AI construction “it's not just X, it's Y”, including variants such as “this wasn't X, it was Y”, rhetorical reversals used for manufactured emphasis, and hollow dramatic slogans. Make the substantive point directly.
- Avoid contextually peculiar words chosen to sound clever, corporate jargon, forced synonyms, unnecessary verbosity and manufactured profundity. Sophisticated vocabulary is welcome when it is natural, precise and useful. Use ordinary British football language where it communicates the idea better. Explain specialist tactical terms when needed.
- News and factual archive pieces should distinguish verified fact from interpretation; opinion pieces may take a clear, reasoned position and tactical pieces should explain what happened on the pitch and why. Do not pretend all formats need the same tone. Do not pad with generic introductions or conclusions that repeat the headline.
- Before publishing, read the prose as a football supporter would: would a knowledgeable person actually say this, and does the sentence add a fact, observation, argument or useful context? Rewrite or remove anything that fails. Preserve the existing sourcing, language and approval rules.

### Hard bans

These must NEVER be stated as fact:

- Fellaini's "15 aerial duels" (Ajax final). Unverified.
- Giggs's "four assists" vs Roma. Unverified.

### Other standing corrections

- Wilcox signings total must NOT be stated as a single figure (range £568m to £615m+).
- Academy graduate count is disputed (254 vs 258). Debt figures differ by date. Veron fee disputed (£28m vs £36.44m).
- The Pochettino "slap joke" story is unverified. Do not publish.
- Martinez / Fernandes: there was no verified joint press-conference incident. Two separate outbursts: Martinez 13 October 2026 after Atletico, Fernandes 21 October after Como, plus Fernandes "I can't speak, I'm not allowed" 18 October. Open question for Josh: was the moment he remembers TV or a seated press conference, which match, who was speaking, any remembered phrase?
- The 2023 Shaw quotes trap: web search returns old Luke Shaw quotes about "passion and hunger" after a 2-0 Newcastle defeat, from the Erik ten Hag era. Those are from an old game, not 2 December 2026. Never use them for that game.
- Tactical map corrections (games 16-29, in `drafts/tactics/PROGRESS.md`; `research/content-map-tactics-detailed.md` still needs amending): Arsenal 2009 third goal 61' not within 39'; Blackpool 1948 not first post-war final, 37 years not 39; Bilbao 1957 was United's FIRST European campaign; Anderlecht 1956 only Colman and Edwards were teenagers; Man City 2020 not last game before Covid, shape was deep block not high-press mirror; Liverpool 2024 Ten Hag quote is "We have to save the season together", United were sixth not eighth.

## The site

### Structure

- Home: Hero / Latest (1 lead + 5 text items = 6 total) / Timeline (horizontal, green and gold, Newton Heath colours) / Features and Long Reads / All Things United (9 shelves) / About and footer.
- Latest categories: News, Matchday, Analysis, Opinion. Full list at `/latest.html`. Category pages: `latest/news.html`, `latest/matchday.html`, `latest/analysis.html`, `latest/opinion.html`.
- Every click destination is its own separate page with its own slug (`articles/<id>.html`). No JavaScript views, no `#article-` hashes.
- The homepage "United right now" box: 19th after 13 games, 8 points, W1 D5 L7, last result Newcastle 2-1 United, 2 Dec 2026.
- Stats strip Josh loves: 1878 / 20 / 3 / 68.
- Josh loves the green and gold timeline ("exceptional") and All Things United ("INSANELY GOOD"). All Things United layout is poor but Josh said "keep for now" (2 December).
- Timeline hover illustrations: briefs for all 21 timeline points are in `timeline-illustration-briefs.md`. The hover feature is NOT built. Waiting on Josh to generate the images in ChatGPT and return them. Paused, not cancelled.

### Workflow

- GitHub is canonical. Do not publish new work to any Muse artifact site.
- Local files: `~/workspace/collar-up-club/git-site/` (note: this folder is NOT itself a git repository). Verify publication by reading the live site, not local git.
- One push per round. Batch edits locally first. Check the remote head before pushing (Josh makes his own commits).
- Text files go via push-files. Binary images cannot go via push-files: upload via the browser. The sign-in that works is Continue with Google, joshfrasershaw@gmail.com (Josh taps Yes on Google 2-Step on his iPhone). The saved GitHub password was rejected.
- GitHub writes ask for fresh approval each call. Josh should pick "Always allow" / "Allow for this task" when offered.
- Cloudflare deploy lag: new pages can 404 for a few minutes after each push, then appear. Verify commits on GitHub. Do not treat an immediate live 404 as failure.
- GitHub Pages is NOT needed to serve the live site, which runs via Cloudflare. MEMORY.md records that on 2 December 2026 Josh agreed to switch GitHub Pages on ("Yes, switch Pages on for me"), reversing the earlier position that Pages should stay off. That agreement came from a tap on a stale options widget at 22:35 on 2 December, whose meaning was originally unclear, so it is recorded here as an agreement in the record, not as a verified instruction to act. Nothing has been enabled. Before anyone enables Pages, confirm with Josh in plain words that he wants it on.
- Mobile optimisation: the live site reads as a shrunk desktop on phones (horizontal scrolling, images not loading right, clunky navigation). Needs a proper mobile pass. Unblocked, not started.
- Footer navigation (desktop and mobile): needs a much better footer with categories and subcategories (match analysis, glossary, player history, etc.). Unblocked, not started.
- Mobile app (3 December 2026): owner requested a separate installed PWA interface. `/mobile.html` provides Home, Latest, Archive, Saved and Club navigation and reads existing article/category HTML. Website visitors keep the existing layout; standalone home launches redirect to the app. Bookmarks are device-local; a network-first service worker caches the shell and previously fetched pages. Push notifications, accounts and discussion are not implemented. Verify on iPhone after Cloudflare deploy; no paid services added.
- Newsletter: Buttondown recommended 2 December 2026 (email-first, embeds in the static site, free to 100 subscribers, then $9/month to 1,000). Offer to swap the current mailto button for a Buttondown form is open and unanswered. No account created, nothing implemented.

### Published articles (53, as of 2 December 2026)

46 Latest, 7 Features. By category: Analysis 35, Matchday 5, News 4, Opinion 2, Icons 2, History 1, Academy 1, Ferguson 1, Heritage 1, Club 1. Full list with URLs, categories, people, links and breadcrumbs is in `docs/content-map.md` and `docs/content-map.json`.

Highlights:

- Original 21 (Latest 15 + Features 6), including the Wilcox series (wilcox-gone, wilcox-signings, wilcox-targets, wilcox-timeline, wilcox-before-united, wilcox-verdict rated 3/10) and newcastle-preview.
- All 29 tactical games written and published. 8 alternates mapped but not written: Newcastle 1996, Chelsea 2011, Liverpool 2009, Barcelona 1991 CWC final, Newton Heath 1892, Bristol City 1909, Lyon 2025, Leeds 2021. Plus linked standalone pieces, the tactical glossary (49 terms) and club-connections pieces.
- Wayne Rooney deep dive, "Wayne Rooney was never just a goalscorer", Features / Icons, https://thecollarupclub.co.uk/articles/wayne-rooney.html. Fee stated as £25.6m as approved.
- Pochettino "stop being toxic", https://thecollarupclub.co.uk/articles/pochettino-toxic.html, Latest / News, no hero image. Source: Sky Sports report of 30 November 2026. Updated after Newcastle with the result and a link to the review.
- Roy Keane / Juventus, "Roy Keane drags United to Barcelona", https://thecollarupclub.co.uk/articles/1999-04-21-juventus-2-3-united.html. Full minute-by-minute breakdown, disputed minutes flagged.
- Treble final, "The homework won the Treble", https://thecollarupclub.co.uk/articles/1999-05-26-bayern-1-2-united.html.
- Newcastle review, "Three games, three defeats. How bad is this now?", https://thecollarupclub.co.uk/articles/2026-12-02-newcastle-2-1-united.html, Latest / Matchday, lead of Latest. Includes post-match quotes (Shaw, Pochettino, Wilcox line) added the same night.

### Drafts (3)

- "The worst start in 105 years" (pochettino-worst-start, Latest / News). Publishes Thu 3 Dec 2026 09:00.
- "Drop like a unit" (pochettino-drop-like-a-unit, Latest / Analysis). Publishes Thu 3 Dec 2026 09:00.
- "Ryan Giggs was never just a winger" (ryan-giggs, Features / Icons, about 1,900 words). Draft file is titled "Ryan Giggs, the man who never left". No date yet. Story card built, not posted. See the Giggs section below.

### Research files

- United history: `research_notes/manchester-united-history-heritage-20261201-2058/report.md`.
- Wilcox: `research_notes/jason-wilcox-sacking-manchester-united-20261202-1210/report.md`.
- `research/to-be-built.md`: 374 breadcrumb and spin-off ideas.
- `research/content-map-archives.md`: 78 archive ideas.
- `research/content-map-tactics.md` and `content-map-tactics-detailed.md`: tactical games and glossary.
- `research/link-slugs.md`: people (372), managers (19), glossary (49) taxonomy.
- `research/club-connections.md`: felt connections Ajax, Sporting Lisbon, Aberdeen, Rangers, wider Scottish connection. NOT connections: Juventus (tactics only), Feyenoord, PSV, Real Madrid. Bayern is a Munich disaster link only. Royal Antwerp is an interesting loan-pipeline article (32 loans), not a felt connection. Preston and Shrewsbury are open questions only. Do NOT mention that Josh is half Scottish.
- `research/events-calendar.md`: about 333 events, about 214 dates.
- `research/managers-appointments-sackings.md`: 35 spells, 78 events. Some dates unverified and flagged (Atkinson sacking 4/5/6 Nov 1986, caretaker Jack Crompton May 1981).
- **The United Diary** is intended to be a comprehensive, date-indexed reference of United history, not just a match-results calendar: all verifiable matches, player arrivals and departures, signings, player births and deaths, trophy wins, managerial appointments and departures, and other documented club milestones. Distinguish comprehensive factual diary entries from selective anniversary articles (a birthday alone belongs in the diary but does not automatically merit an article). Link entries to relevant articles where available; preserve sources, uncertain dates and coverage gaps. Muse is already building this; coordinate rather than duplicating the work.
- `research/day-by-day/INDEX.md`: about 2,576 verified matches. Gaps: 1902-1945 about 1,550, 1993-2013 about 1,100, 2017-2026 about 500. Assists absent entirely: source decision needed, Opta not freely available. The United diary is NOT published yet.
- `research/2026-27-season-archive.md`: season archive, including the Martinez / Fernandes correction above.
- `drafts/tactics/PROGRESS.md`: tactical writing progress and corrections.

## Instagram

Account: @thecollarupclub, "The Collar Up Club | Man Utd". Bio: "Collar up. / Manchester United history, legends, and the good and the bad. / Thought pieces, not match reports." Professional (creator) account since 2 December 2026, so native Instagram scheduling and the creator marketplace are available.

### Approval model

Article companions follow the standing editorial workflow in Operating model above. Standalone archive Reels and releases outside that workflow retain item-specific approval. The Instagram bio link and GitHub Pages require separate permission before any change.

### Bio link

The bio link is permanently https://thecollarupclub.co.uk/latest (title "Latest", link_id 1147749428122802, set 2 December 2026). It no longer rotates per post. Every caption says "link in bio" and the Latest page is the hub. Do not change it.

### Links

Instagram links are NOT clickable in comments or captions. Links work only in the bio link, story link stickers, and DMs. Never paste a URL in a caption or comment again. Each post gets a story with a READ HERE sticker to the exact article.

### Image rules

- News posts use real images, the same as news on the website.
- Heritage and nostalgia content uses real images and genuine clips from the archives.
- Illustrations are only for the designed stuff: celebrations and the history carousels.
- Copyright: the site rule above stands for the site. For Instagram, Josh said on 2 December 2026, after Muse flagged that his own Pochettino cards used a Sky Sports News graphic: "Yeah, screw copyright. Just find me the best image you can." Going forward on Instagram, best image wins, per his instruction. That instruction covers Instagram only. Josh has not made a separate decision about using unlicensed images on the site.
- CC-licensed photos used on Instagram must be credited, with the credit line baked onto the card, since Instagram has no licence field.

### Formats

Laurie Whitwell article-promo format (adopted 2 December 2026). Mimic the FORMAT, never The Athletic's branding, wordmark or navy. Use TCUC colours, fonts and logo.

1. Story card: image on top, dark panel below carrying publication name, "Free to read", headline, byline, with a READ HERE link sticker added in the Instagram app. Leave clear space at the top of the card.
2. Feed excerpt card: image-led, "An excerpt from The Collar Up Club:" plus two or three sentences from the article plus byline overlaid at the bottom.

### Reels

- One nostalgia reel a day. The source can be a tactical breakdown, or just good highlights and funny moments from players or interviews. Reels do not need to relate to that day's article. The goal is clicks and followers.
- 16:9 archival footage must be centre-cropped to 9:16, never stretched to fill.
- No on-screen hook text on reels. The caption's first line is the hook and the clip carries itself.
- For close-ups, shift the crop window so the subject's face stays in frame.
- Reels so far: Keane / Juventus 1999 (live), Treble final 1999 (scheduled Thu 3 Dec 10:00), Giggs / Arsenal 1999 (scheduled Fri 4 Dec 10:00). The live Keane reel uses the old stretch treatment and a hook panel; Muse offered to rebuild it the new way and Josh has not answered.

### Match nights

The full-time score graphic goes out FIRST, immediately at full time, and the full review article follows after it, never the other way round. Next match night: Coventry City at home, Sat 5 Dec 2026, 15:00.

### Posting mechanics

- Publishing uses the Instagram CLI with account id 17841451113294353. Post-feed takes one --file per image (order is display order). MP4/MOV videos require a --cover image.
- An accepted upload is not a published post. Always read the post back with `post --id` to verify.
- Never retry a publish automatically. Video uploads are slow (the Keane reel took over two minutes and a timed-out first attempt still completed server-side; a retry returned "an equivalent connector write is already running").
- Stories can be posted via the CLI. A link sticker is `{"type":"link","text":"READ HERE","url":"...","style":"default","x":0.5,"y":0.08}`. The story read-back does not expose the sticker destination, so it cannot be independently re-verified after publishing; confirm it in the draft preview.
- There is NO DM command in the Instagram CLI. Muse cannot send Instagram DMs. Josh sends them himself from his phone.
- The `posts` read-back shows created_at in US Pacific time (UTC-8). Add 8 hours for GMT.
- Posting cadence for the back catalogue: 2 per day is the working plan (clears about 50 articles in about 25 days). Matchday extras sit outside that cadence. Treat 2 per day as the working plan, not explicitly locked in.

### Monetisation (no route chosen)

Sequence: affiliates (Kitbag / Fanatics, Amazon books) plus tips (Ko-fi) first; display ads plus paid newsletter / membership once traffic is a few thousand visits a month; sponsorships, merch, YouTube Partner Program, digital products at 10k+ reach. Instagram's creator marketplace is open to the account now it is professional. Trademark caution: never sell anything with the United crest, never imply official status, keep the independent disclaimer. The TCUC collar-up badge is original and safe. TCUC monetisation is separate from Allerton Digital's goal of one paying customer through Instagram.

### Starting XI matchday post (standing rule, 13 December 2026)

On any Manchester United match day, 57 minutes before kick-off, find the official starting XI and publish it as a standalone Instagram post. No article needed. Official sources first, manutd.com and the club's official channels, verified against a second source such as the Premier League, BBC Sport or Sky Sports. Never guess and never use a predicted lineup. If the team is not out at T-57, recheck every few minutes until T-40. If still unconfirmed, flag Josh and post nothing. Capture the starting XI with shirt numbers, captain, substitutes, fixture, competition and kick-off time.

Image format, following Josh's Newcastle example: cream background, maroon and ink, house programme illustration style. MATCHDAY kicker top left in maroon caps, "United's starting XI" in large serif, fixture line beneath in italic serif, the Collar Up Club circular logo top right. One featured player illustrated large on the left in contemporary kit, numbered XI list on the right in formation order, goalkeeper, defence, midfield, attack, shirt numbers in maroon, names in ink serif, captain marked (C), substitutes along the bottom. Export 1080 × 1350 sRGB JPEG.

Featured player rule: if there is an obvious candidate based on recent events, return from injury or illness, controversy, milestone, debut or a captain's story, use them. Otherwise a senior name such as the captain. The featured player must be in the starting XI, never a substitute, and carries recognisable features in stylised form. Generate the player art only, no baked-in lettering, and typeset the headline, XI list and substitutes separately in Newsreader and Archivo so every name and number is exact. Hard gates apply, reads cold, era match, named-person features. Two designs if the clock allows, live before kick-off and ideally by T-45, correction rounds capped by the clock. Read the finished image back against the official XI before posting. Every name, number, accent, captain mark, substitute and fixture line must be correct. A beautiful image with a wrong name never posts. Caption: hook first line, the starting XI in text, one line on the featured player or team news, hashtags, no URL, en-GB, zero em dashes, zero semicolons. Verify live, capture the URL, never retry a publish automatically. No article and no story for lineup posts unless Josh asks.

### Breaking news post template (13 December 2026)

The characters of the news story front and centre: large illustrated portraits in the house programme style, main figure dominant, secondary figure behind or beside where the story has two sides. Collar Up Club circular logo top right. A small yellow pill tag above a big serif headline across the bottom over dark maroon to black, cream type, sharp and factual, 5 to 12 words. Cream and maroon house palette, old gold for the pill tag. Export 1080 × 1350 sRGB JPEG.

The pill tag is an editorial claim and matches verification status. BREAKING for confirmed major news verified from primary or multiple reliable sources. NEWS for confirmed standard news. REPORTED for credible reporting not yet confirmed by the club or primary sources, with the headline and caption carrying the same reported framing. Never BREAKING for a rumour. When in doubt, step the tag down, not up.

Generate the portrait art only, no baked-in lettering, and typeset the pill tag and headline separately in Newsreader and Archivo. Hard gates apply: reads cold, named-person features recognisable in stylised form, era match, no crest, no invented events. The people in the image are the people in the story. Two designs where time allows, correction loop capped by the story's shelf life, accuracy and tag honesty outranking speed. Caption: hook first line, what is known and what is not, source attribution, link in bio where an article exists, hashtags, en-GB, zero em dashes, zero semicolons. Verify live, capture the URL, never retry a publish automatically.

## Schedule

### One-off items (exact, as approved 2 December 2026)

- Thu 3 Dec 2026 09:00: the two Pochettino articles publish (worst start + drop like a unit). This is the recorded approval for these current-news articles; the evergreen editorial exception in Operating model applies separately. Cron: collar-up-club-pochettino-articles-publish.
- Thu 3 Dec 2026 10:00: Treble reel posts. Cron: collar-up-club-treble-reel-post. Residual duplicate risk: a native-scheduling retry was started 2 December about 21:56 and killed about 21:57 with unknown outcome. The cron's duplicate check only sees published posts, not scheduled ones.
- Thu 3 Dec 2026 12:00: "10 in 3" photo-led stat piece. Cron: collar-up-club-pochettino-10-in-3-post.
- Thu 3 Dec 2026 17:30: "Drop like a unit" photo-led stat piece. Cron: collar-up-club-pochettino-drop-unit-post.
- Fri 4 Dec 2026 10:00: Giggs reel. Cron: collar-up-club-giggs-reel-post. Goes out as it is, no questions asked, not dependent on the Giggs article or story.
- Fri 4 Dec 2026 12:00: "Drop like a unit" excerpt card. Cron: collar-up-club-pochettino-excerpt-post.
- "105 years" stat piece: draft only, NOT approved, not scheduled. Do not schedule it unless Josh approves it.
- Giggs deep-dive article and story: drafts, no date yet.

### Daily jobs (Europe/London, deliver to the Collar Up chat)

- 06:00 Daily United Rundown (collar-up-club-6am-roundup): message to Josh opening "This is the rundown", latest United news only, one line each with links. Sources Josh likes: Stretford Paddock, United People's TV, Tifo, The Athletic, Adam Clery, The Overlap, Ornstein, Whitwell, Romano. Fan channels are for reaction; verify hard news against reliable reporting.
- About 09:52 daily backlog (collar-up-club-daily-backlog): background writing through the backlog.
- 13:00 scan (collar-up-club-1pm-scan): new story = draft Latest article; nothing new = archive piece.
- 18:00 scan (collar-up-club-6pm-scan): scan since 1pm; includes team news and kick-off on match nights.
- 21:30 post-match (collar-up-club-post-match, match days only): timing flaw noted 2 December. The 21:30 check ran mid-match (56 minutes, 1-0) on a 20:15 kick-off, so this slot cannot produce a post-match report at 21:30 on 20:15 kick-offs. A retime to about 22:15 is a proposal only. Raise it with Josh and apply only if he agrees. It has NOT been raised with him yet.
- The schedule is a record of prior decisions, not a backfill queue. New website editorial and its matching Instagram companions follow the 7 December Operating model above. The recorded schedule and the separate hold for the 105 years piece are inconsistent; verify its actual approval and scheduling state before release rather than treating the schedule entry as approval.

## Key facts

### The 2026-27 season so far (as of the evening of 2 December 2026)

- Head coach Mauricio Pochettino, appointed 13 November 2026, began work 18 November.
- Newcastle United 2-1 Manchester United, St James' Park, Wed 2 Dec 2026, kick-off 20:15, referee Darren England. Half time 1-0. Scorers: Harvey Barnes 30' (assist Malick Thiaw) and 85' (assist Anthony Elanga); Luke Shaw 88' (header from a Bryan Mbeumo cross), the first United goal of the Pochettino era. Minute disputes, stated as disputed in the review: Barnes first 30' (Sky / Sportradar / The Times) vs 32' (NBC live blog); Barnes second 85' (Sportradar / Sky / The Sun) vs 83' (The Times) vs 86' (Transfermarkt).
- Table after the match: United 19th, 8 points from 13 games (W1 D5 L7, 15 scored, 29 conceded), three points behind 17th-placed Fulham. Palace bottom on 7 points, Sunderland 18th on 9 after losing at Liverpool.
- Pochettino: three league defeats in three games (Liverpool 4-0 away, Brentford 4-0 at home, Newcastle 2-1 away), ten conceded, one scored, still waiting for his first point. Winless league run now eleven games (club record in the Premier League era). United's only league win of the season remains the 5-2 against Ipswich on 30 August.
- Next fixture: Coventry City at home, Saturday 5 December, 15:00 GMT. Champions League: seven points, 19th in the league phase.
- Confirmed lineups for Newcastle are in the site review and in the Instagram lineup post. Tonight was exactly two changes from the Brentford XI (Dalot and Maguire out, Shaw and De Ligt in).

### Pochettino's start in context (verified 2 December 2026)

- First United manager to lose his first three league games since John Chapman in 1921, only the second in club history (105 years).
- Second only to Roy Hodgson's Crystal Palace in 2017 (first three lost 10-0) for the worst Premier League start aggregate.
- Only the third United manager to lose his first two league games (Chapman 1921, Ten Hag 2022). Ten Hag's first three league games: Brighton 1-2, Brentford 0-4, Liverpool 2-1 win, 7 conceded, 3 points. He recovered to win the EFL Cup and finish third.
- First time United conceded four or more goals in three straight league games since 1961. Consecutive league defeats by four or more goals, first since December 1963.
- Eleven league games without a win, matching the worst run in 1989-90 under Ferguson.
- His first game (Liverpool 4-0) was the joint-heaviest defeat for a United manager in his first game, equalling Lal Hilditch's 4-0 at Bolton in October 1926.
- Goals conceded in each manager's first three league games: Pochettino 10, Ten Hag 7, Van Gaal 3, Solskjaer 3, Amorim 3, Moyes 2, Ferguson 2, Mourinho 1, Rangnick 1. Carrick is NOT in the table: only his first game could be verified (Man Utd 2-0 Man City, 17 Jan 2026). Chapman's actual 1921 results could NOT be verified, so the articles only state what TSN and talkSPORT report.
- Pochettino "stop being toxic" (Sky Sports, 30 Nov 2026): headline quote "We need to stop being toxic and think in a positive way." Back-to-back 4-0 league defeats to start; 10-game winless run; fans chanted "you're not fit to wear the shirt" after Brentford; relegation for the first time since 1974 is a CONCERN in the reporting, never a fact. His "10 days" line is his own approximate wording.
- Post-match quotes, Newcastle: Shaw spoke to NBC Sports (four quotes, in the review). Pochettino spoke to NBC Sports (three quotes: the defeat, the offside line "It was a mistake. We are not trying to play offside", and the defensive concept "you need to drop like a unit"). At the post-match press conference he said of Wilcox: "Always you feel sad because he's a boss, a guy who was involved in bringing me here. He's a very good person and our connection over the first few days was fantastic. But these things happen in football and it's a club decision." A January line was left out: its timing as tonight's is unverified. Fernandes gave no post-match interview; after the final whistle he confronted fourth official Bobby Madley and had to be pulled away.
- No single quote warrants a standalone article. The fuller idea is a future tactical piece on Pochettino's defensive concept ("drop like a unit") across his first three games. It needs more games and more evidence, so it is a future piece, not one to draft now from quotes alone.

### Ryan Giggs (the deep dive and the boundary)

- Draft: "Ryan Giggs was never just a winger", Features / Icons, about 1,900 words, draft file `drafts/2026-12-03-ryan-giggs.md`. Angle is reinvention, not a trophy list: the flying winger who became a central midfielder, and the boy from Cardiff who never played for another club.
- Verified numbers: 963 appearances (club record, 205 more than Charlton's 758); 168 goals; 632 Premier League appearances, all for one club, 109 goals, 162 assists (still the Premier League assists record); scored in 21 consecutive Premier League seasons (1992-93 to 2012-13) and played in all 22, plus 23 consecutive top-flight seasons counting the two First Division campaigns; 13 Premier League titles; 34 trophies; Wales 64 caps, 12 goals; Team GB captain at London 2012.
- Correction to Josh's framing, stated in the draft: he did NOT score in every Premier League season he played. He scored in 21 of 22 and went scoreless in his final season, 2013-14.
- Flags in the draft's notes: League Cups, three or four. The 34-trophy count uses three (1992, 2006, 2009). Wikipedia's honours list also includes 2009-10, but Giggs missed that final with a broken arm. Some sources count four and 35 trophies. First goal (4 May 1991 vs City) was credited to Giggs though it appeared to be a Colin Hendry own goal; the draft says so. Goals: 168 is the widely cited total; one source (Coaches Voice) gives 171. Premier League appearances: 632 was the record when he retired; Gareth Barry and then James Milner (658, retired June 2026) have since passed it. The draft says so.
- BOUNDARY (Josh, 2 December 2026): "I want to avoid any conversation about the Ryan Giggs brother affair. We're not a gossip mag and he's one of our greatest ever most legendary players." No mention of the affair anywhere in Giggs coverage. The draft was verified clean of it. A short factual section on the 2020 arrest and the 2023 clearance (a different matter, not the affair) was removed because Josh said the piece is about his football only. It can be restored from the research if Josh wants it.
- Spin-off idea (Josh, 2 December): "Premier League Hall of Fame's greatest exclusion", the footballing case for Giggs as the Hall of Fame's greatest omission, on his record alone, without discussing the affair or any personal-life reasons. Verified: Giggs has never been nominated for the Premier League Hall of Fame since it launched in 2021, and was omitted from the 2025 shortlist again while teammates Neville, Carrick, Vidic, Van der Sar, Owen, Evra and Sheringham were all on it.
- Giggs reel (scheduled Fri 4 Dec 10:00): Ryan Giggs's solo goal vs Arsenal, FA Cup semi-final replay, Villa Park, 14 Apr 1999. 20 seconds. Arsenal 1-2 United (a.e.t.). Beckham 17', Bergkamp 69', Giggs 109'. Keane sent off. Schmeichel saved Bergkamp's penalty in the 90th minute after Phil Neville fouled Ray Parlour. Giggs intercepted Vieira's misplaced pass and beat five Arsenal players. The original tie was 0-0 on 11 April, also at Villa Park. Last ever FA Cup semi-final replay.

### Jason Wilcox

- Left as director of football Tue 1 Dec 2026, by mutual agreement, after 956 days. Ornstein / Whitwell broke it about 12:07 GMT, club confirmed about 15:30. Technical director 19 Apr 2024, director of football 4 Jun 2025. Reasons contested (BBC Dan Roan conflicts: "incredibly frustrated", no Pochettino link). Direct replacement to be hired, Pochettino involved but stays head coach. Most corroborated successors: Paul Mitchell and Laurence Stewart.
- No free photo of Wilcox exists (site rule stands; Instagram follows Josh's "best image wins" instruction).
- Wilcox downfall carousel v1 is live on Instagram in the banned maroon type-only style (https://www.instagram.com/p/DgdOhUCk5rc/). Josh said redo it. The v2 rebuild is done (five finished slides Josh generated himself, in `instagram/article-posts/wilcox-downfall-v2/final/`). To post v2, Josh must first delete the live v1 in the Instagram app (the CLI cannot delete). He has not yet confirmed he has done so. Do not post v2 until he says so. The article-order rebuild proposal is still unanswered.
- Santos item (unverified): from a mutd_view Instagram post Josh sent twice, 2 December. "Jason Wilcox's relationship with Chelsea sporting director Joe Shields was seen by some as a factor in Manchester United's £50M signing of Andrey Santos. Omar Berrada handled the matter with agents. Wilcox has privately expressed his belief that Santos has not yet been used to best effect." Sourced to Whitwell and Crafton. Not yet checked against the Wilcox signings article. Josh has not confirmed whether he wants anything built from it.

### Other key facts

- Club founded 1878 as Newton Heath LYR. Munich air disaster 6 Feb 1958. Ferguson 1986-2013. Giggs 963 appearances record. Rooney 253 goals record. 68 major trophies.
- United were 18th when Carrick was sacked, 19th only after Liverpool 22 Nov 2026.
- Key future dates: Bobby Charlton born 11 Oct 1937, died 21 Oct 2023 (would have turned 90 on 11 Oct 2027). Nobby Stiles died 30 Oct 2020 (30 Oct 2027 is seven years on).
- Newcastle fixture history (verified): 183 meetings, United 93 wins / 41 draws / Newcastle 49, goals 351-259. Four straight defeats at St James' Park. Last United win there 1-4, 17 Oct 2020. Biggest United win there 2-6, 12 Apr 2003 (Scholes hat-trick).
- Treble reel (scheduled Thu 3 Dec 10:00): Bayern 1-2 United, Camp Nou, 26 May 1999, 25 seconds. Caption opens "Two goals. Two minutes. One Treble." Clip from UEFA's own flashback film on YouTube. The goal minutes are disputed in the article, so the caption says "stoppage time" and "two minutes later". "Football, bloody hell" is omitted because the article flags it unverified.
- Keane reel (live): Juventus 2-3 United, Turin, 21 Apr 1999, 24 seconds, https://www.instagram.com/reel/Dgdey8Yzaoq/. Performance at about 22:01 on 2 Dec (57 minutes live): 122 views, all from non-followers, 3 likes, 0 comments / saves / shares, 1 repost (Josh himself), average watch 10.9s of 24s, skip rate 23.6%.

## Boundaries and trademark

- Never invent portfolio work, before and after clients, or fake websites. (This is an Allerton rule that applies everywhere.)
- Do not present a concept business as a real client.
- Do not manufacture website problems in outreach, research every prospect individually and verify observations. (Allerton outreach; included because the same honesty standard applies here.)
- No mention of the Ryan Giggs brother affair anywhere in Giggs coverage. The site is not a gossip mag.
- Trademark caution (still stands): Manchester United, Man Utd, MUFC, Old Trafford are club marks. Using them increases takedown risk if commercial, implying official status, or using the crest. Safer: the evocative name plus an "unofficial / independent, not affiliated" disclaimer in the site footer. Do not reproduce club crests in TCUC graphics.
- Josh is half Scottish. He explicitly does NOT want that mentioned.
- Do not paste widget tokens from subagent handoffs into replies without knowing what they show. (Lesson from 2 December: a stale options widget led Josh to tap "Yes, switch Pages on for me". See open items.)

## Open items (unanswered as of the evening of 2 December 2026)

1. **The "Pages" question. UPDATED after this handover was first written.** On 2 December about 22:35 Josh tapped "Yes, switch Pages on for me" on a stale options widget Muse pasted into a reply without knowing what it showed. The handover first recorded this as unanswered. MEMORY.md was then updated to record that Josh agreed on 2 December to switch GitHub Pages on, reversing the earlier position that Pages should stay off. Nothing has been enabled. The site is already live via Cloudflare and does not need Pages. Before anyone enables Pages, confirm with Josh in plain words that he wants it on, because the agreement rests on that one tap and its meaning was originally unclear. Do not enable Pages on the tap alone.
2. **The "105 years" stat piece.** Draft only, not approved, not scheduled. Do not schedule it unless Josh approves it.
3. **Wilcox v2 carousel.** Post only after Josh confirms he has deleted the live maroon v1 in the app. The article-order rebuild proposal is still unanswered.
4. **Laurie-format Wilcox cards** (`instagram/article-posts/wilcox-story/`): presented, awaiting Josh's verdict, including whether to remove the standfirst from the story card.
5. **Santos item.** Unverified against the Wilcox signings article. Josh has not confirmed whether he wants anything built from it.
6. **Keane reel rebuild offer.** The live reel uses the banned stretch treatment and a hook panel. Muse offered to rebuild it the new way (crop, no hook). Josh has not answered.
7. **Post-match cron retime proposal.** Propose retiming the 21:30 post-match check to about 22:15 and apply only with Josh's agreement. Not yet raised with him.
8. **Josh's unfinished "deep dive into..." comment request** (2 December 22:07). Muse asked "Into what?" There is no Luke Shaw deep dive on the site. Awaiting his answer. It may have been superseded by the review and quote work.
9. **Mystery content on the account.** A story and a feed image post with caption "We know, boss. We know." appeared about 22:11-22:12 on 2 December (https://www.instagram.com/p/DgdmRTJNYJL/). Muse asked Josh "Was that you?" He has not answered. Likely posted by Josh himself from his phone, but unconfirmed.
10. **Mobile optimisation pass and footer navigation build.** Unblocked, not started.
11. **Day-by-day diary gaps** (1902-1945, 1993-2013, 2017-2026 matches) and the assists source decision before the diary can publish.
12. **Amend `research/content-map-tactics-detailed.md`** with the games 16-29 corrections.
13. **Martinez / Fernandes open question for Josh** (which match, TV or press conference, who was speaking, any remembered phrase).
14. **Timeline hover illustrations.** Waiting on Josh's ChatGPT images.
15. **Newcastle 2018 carousel** (`instagram/article-posts/newcastle-2018/`): Josh decided 2 December 17:18 it "feels odd tonight as we play them today". Held for a quieter day. Do not post it on a match night.
16. **Newsletter.** Buttondown offer open and unanswered. No account created.
17. **Wordography rebuild verdict** (Allerton) and the seven Local SEO FAQ answers and the first tactical publish decision and the Cafe Two Ten DM choice are Allerton items, not TCUC. They are listed here only so they are not mistaken for TCUC open items.
18. **The "105 years" piece and the Giggs article and story** are drafts with no date. The Giggs reel goes out Friday 4 December 10:00 regardless.

## Working with Josh

- Josh works by precise visual feedback by screenshot and voice, spots layout problems himself, decides quickly between options, corrects plainly when something misses, and expects a rebuild rather than a defence. He prefers to judge a draft now over debating execution in advance.
- For replicating reels he prefers the watch, millisecond-by-millisecond prompt, rebuild-from-prompt workflow: watch the video and audio, build a detailed timed prompt, then rebuild from that prompt.
- He decides quickly between options. Present choices plainly rather than acting on them.
- When he refines a criterion in his own words, keep his exact filter rather than substituting a plausible neighbouring one. Example: the daily history test is whether something is "a thing to discuss", not whether a date merely exists.
- When he says he does not understand something, explain plainly. When he says "more of them", ask which format and scope he means. Never improvise an interpretation.
- State scheduling limits and counts in plain complete sentences, counts as counts, never compressed into shorthand. If the meaning of a prior phrase or number is uncertain, say so and check the source rather than guessing.
- Josh is Founder and Technical Lead at Allerton Digital, a sole trader web design and SEO business for UK service businesses, and works full time as operations manager for Whitfield Plumbing, Heating and Cooling in Shrewsbury. Allerton Digital is a separate project from The Collar Up Club. Its primary objective is one paying customer through Instagram. Prospecting stays outside Shropshire. Allerton work is not covered by this handover.
- Married 1 April 2023. Birthday 7 May.

## The content map files (added 2 December 2026)

- `docs/content-map.md`: the human-readable map. Site hierarchy, every published article with its category and URL, each article's breadcrumbs and spin-offs with statuses, scheduled items with dates, research backlog. Built around the connective web model, with the Giggs draft as the worked example.
- `docs/content-map.json`: the same map as structured data (articles, people, managers, categories, themes, connections, statuses, dates). The interactive page and any tool, including ChatGPT, can read it.
- `map.html`: the interactive map page. It renders from `docs/content-map.json` and is live at https://thecollarupclub.co.uk/map.html. It is NOT added to the site navigation. It has four views (the web, hierarchy, schedule, research backlog), expand and collapse, filter by status and category, and a search box. Do not publish it to Instagram. Do not add it to the navigation without Josh saying so.
- Regeneration: in `~/workspace/collar-up-club`, run `python3 build_content_map.py` (rebuilds `content-map-data.json` from app.js, to-be-built.md, the content maps and the drafts folder) then `python3 build_content_map_outputs.py` (rebuilds `docs/content-map.json` and `docs/content-map.md` in the push staging area). Then push the regenerated files in one commit. `map.html` reads the JSON, so it updates automatically when the JSON is repushed.

## What this handover does not cover

- Allerton Digital (Josh's business). Separate project, separate rules, separate Instagram account.
- Why Is It Like That (a low-cost traffic-only experiment). Separate project.
- Anything after the evening of 2 December 2026. Check the live site, the repo commit history, and the Instagram account before assuming the state described here is still current.


### PWA design pass 2 (3 December 2026)
Owner confirmed the installed iPhone app works and requested experimental iteration. App-only edits: compact sticky masthead, shorter hero, tighter article cards with original headlines retained, existing editorial imagery on archive tiles, a dated United Today snapshot derived from the website homepage, refresh button and pull-to-refresh gesture, versioned app assets and offline cache migration. Navigation and local reading list remain unchanged. No invented fixture details; no new subscriptions or editorial changes.

### App competition tables and push notification roadmap (4 December 2026)

The fixtures page and installed app share the Fixtures & Results / Tables switch, with dated Premier League and Champions League standings and domestic cup progress. Update the full standings and summary from verified sources after relevant match rounds alongside fixture maintenance. Never imply that the snapshot is a live feed. The league table is sourced from Opta Analyst and the Champions League snapshot from the league-phase standings, with official links in the UI. Push notification request: article publication (only when actually published, subject to existing editorial gates), matchday reminder (proposed 09:00 Europe/London on the day), and a daily editorial rundown (proposed 19:00 Europe/London, only on days with relevant reporting). Push delivery is not enabled yet; requires a secure server-side subscription store, Web Push VAPID keys/secrets and scheduled delivery with deduplication, opt-in permission and category preferences. Do not claim it works until a real device has received a test notification. No paid service without approval.
