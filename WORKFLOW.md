# Fact or Bust? – weekly workflow

Image host and toolkit for the Instagram account **@factorbust.darts** (English, fan account, not affiliated with the PDC).
Posts are published through Buffer (Instagram channel `factorbust.darts`), which pulls media from
`https://raw.githubusercontent.com/factorbust-images/factorbust-images/main/posts/<file>`.
**Never delete or rename files in `posts/`** – scheduled posts fetch them at publish time.

## Weekly mix (since 2026-12-03)
Insights after week 1: reels reach ~110 people each, carousels 1–3 (no followers yet). So for now: **reels only.**
- **10 reels per batch** (Thu → Wed): one every day at **19:30 Europe/Berlin**, plus extra reels on **Fri, Sun, Tue at 12:30**.
- Buffer free plan allows max 10 scheduled posts → the batch is created Thursday morning when the previous batch has fully published.
- Carousels come back once the account has real followers (owner decides).

## Formats
- **Reel** (9:16, 1080×1920, ~8 s, H.264 + AAC): hook badge + claim 2.5 s → countdown badge 3-2-1 (claim stays visible) → reveal at ~3.7 s, 4.6 s long. Insight: avg watch time was 4 s and viewers left when the old countdown dimmed the claim – the answer must appear before 4 s. Short on purpose: completion and rewatches drive reach.
  JSON fields for reels: `hook` (optional, ≤ 6 words, default "Most fans get this wrong 👀"), `reel_answer` (**max. 25 words**, the short reveal text; `answer` stays the long version for carousels).
  Soundtrack is synthesised by `tools/sound.py` (own, royalty-free): beat, countdown beeps, dart thunk + verdict stinger (FACT fanfare, BUST buzzer, LEGEND chord). Never add third-party music.
  Render: `python3 tools/render_reel.py data/week-YYYY-WW.json posts [numbers…]` → `posts/fob-NNN-reel.mp4`.
  Buffer: `assets=[{video:{url, metadata:{title:"Fact or Bust #NNN", thumbnailOffset:1000}}}]`,
  `metadata.instagram = {type:"reel", shouldShareToFeed:true, isAiGenerated:false}`.
- **Carousel** (4:5, 1080×1350, 2 slides): claim + FACT/BUST pills, then verdict stamp + answer + sources.
  Render: `python3 tools/render.py data/week-YYYY-WW.json posts` → `posts/fob-NNN-1.png`, `-2.png`.
  Buffer: two image assets with alt text, `metadata.instagram = {type:"post", shouldShareToFeed:true, isAiGenerated:false}`.
- Same JSON format for both (`no`, `claim`, `verdict` Fact/Bust/Legend, `answer` ≤ ~55 words, `sources`). Add `"format": "reel"` or `"carousel"`.
- Mix verdicts across the week. Numbering continues from the last post in `data/topics.md`.
- Always look at every rendered frame/slide before publishing (text must not overflow).

## Captions
- Line 1: short hook. Line 2: `Fact or Bust? Type F or B before the reveal 👇` (reel) or `Fact or Bust? Guess first, then swipe 👉` (carousel).
- Line 3: `Send this to the mate who thinks he knows darts 🎯` (DM sends are the strongest signal for reaching new people).
- Blank line, then **max. 5 hashtags** (Instagram hard limit since Dec 2025): `#darts #dartsfacts #factorbust` + 2 topical. No `#pdc`.

## World Championship 11 Dec 2026 – 3 Jan 2027 (Alexandra Palace)
- Prefer facts about players who play that day or the next (check the official schedule), Ally Pally history, records, walk-ons, nicknames.
- Facts only – no predictions, no results we cannot verify yet, no betting odds.
- No play 24–27 Dec: use evergreen facts.

## Fact-check rules (non-negotiable)
- Every claim needs **at least two independent sources**, at least one reliable/primary (darts historian Dr Patrick Chaplin, PDC, Sky Sports, BBC, AP/Reuters, Wikipedia with references, MasterCaller, DartsNews).
- Sources disagree or only one source → mark as **Legend** (if it's a famous story) or **drop it**. Better no post than a wrong one.
- Open and read every source yourself before listing it – no citing from search snippets or second-hand. Satire columns, forums, Q&A sites and AI wikis (e.g. Grokipedia) don't count as sources.
- "Independent" means the second source didn't just copy the first (e.g. two articles that both only quote Chaplin = one source).
- Numbers that change (followers, rankings) → say "more than X" and only from a recent source.

## Topic quality (owner feedback 2026-12-03)
- No common knowledge every darts fan knows (basic rules, 170 = highest checkout, 180 = max score). The claim must make a fan hesitate before guessing.
- Write everything in our own words. No quotes longer than a few words.

## Legal / taste rules
- No photos of players, no TV screenshots or clips, no logos. Only our own graphics.
- No private matters (health, family, relationships), nothing defamatory, no mocking.
- No betting odds, no bookmaker links or promotion.
- Fan account: never imply we are official.
- AI Act: texts are AI-assisted; the account owner reviews and approves every post before scheduling (editorial control). Graphics/videos are template renders, not AI images → `isAiGenerated: false`.

## Scheduling
- Buffer `customScheduled` with correct Europe/Berlin UTC offset.
- **Nothing is scheduled without the owner's explicit approval in chat.**
