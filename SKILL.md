---
name: ugc-creator-shortlist
description: Build a shortlist of UGC creators a brand can actually hire for speaking ads. Each creator is checked on their own profile for a follower count in the 5k-50k band (dated), proof from their 3 latest reels that they speak on camera or in voiceover, an exact profile link, a city with its source, and linked brand-collab proof. Includes a checker for the shortlist file. Use for "find UGC creators", "creator shortlist", "influencers for our ads", "who can we hire to make videos".
---

# UGC creator shortlist

A shortlist for UGC ads has one job: every name on it should be someone the brand can brief next week for a video where they talk about the product. Most lists fail because they collect creators who look right in a grid and then cannot deliver a talking video, are too big to afford, or cannot be found again from the link given.

This skill builds the checks into the search from the start, so nothing has to be thrown out at the end.

## When to use

- A brand needs creators for talking-head, review, voiceover or "honest review" ads.
- Someone hands you a list of creators and asks if they are any good.
- Planning a creator batch for a launch (pair with the [`d2c-launch-plan`](https://github.com/vishant-art/d2c-launch-plan) skill).

Do not use it for celebrity or large-influencer deals. Those need a different process (agents, rate cards, contracts).

## Inputs you need

- The product, the buyer, and the language(s) the ads will run in.
- Target cities or regions, if the shoot is in person or the brand wants local faces.
- The niche words buyers and creators use (for example "skincare routine", "mom life", "desk setup").
- How many creators the brand wants to brief. Build a list about three times that size, because many will not reply or will quote too high.
- Optional tools: a creator search tool (for example Virlo's `find_creators` and `lookup_creator`), web search, and a normal browser session on Instagram or TikTok.

## The rules (each with the reason)

### 1. Follower count between 5k and 50k, checked on the profile, with the date

Open the profile and read the count yourself. Write down the number and the date you read it.

Why: creators above about 50k charge brand-campaign rates and often will not do plain UGC. Below 5k, there is usually not enough past content to judge them. Counts from search tools and old lists are often months out of date. One early list was rejected because nobody had checked followers at all.

### 2. They must speak, proved from their 3 latest reels

Open the three most recent reels. Count a creator as "speaks" only if you see at least one of:
- the "Original audio" label (as opposed to a trending sound),
- burned-in subtitles or captions of their own words,
- the creator talking to camera.

Record which one you saw, and link the three reels.

Why: UGC ads need someone who can talk about the product. Creators who post music, trending audio, aesthetic shots or silent "standing" reels cannot be briefed for that. Expect a big drop here: in past searches, about half of the creators who looked right in a niche failed this check. Checking the latest three, beyond the pinned posts, tells you what they make now.

These checks are visual. Before anyone is briefed, a person should listen to 20 seconds of one reel to confirm voice, language and clarity.

### 3. Exact profile links only

Every link must open one specific profile, for example `https://www.instagram.com/<handle>/`. Never a search URL, a hashtag page, an explore page or a guessed handle.

Why: a reader cannot tell if a search result is the right person. A list full of links they must check themselves reads as unreliable, and they stop trusting the rest of it. If you cannot find the exact account honestly, leave the creator off.

### 4. City with a source

Mark each creator's city as one of:
- **confirmed**: in their own bio or said in their own content;
- **likely**: from an indirect source, and you name it (for example "tags a Jaipur cafe in two posts");
- **unconfirmed**: put these in a separate group at the end.

Why: an in-person shoot or a regional campaign falls apart if the creator lives somewhere else. Saying where the city came from lets the brand judge the risk.

### 5. Brand-collab proof, linked

Past paid work is a plus. Link the actual proof: the "Paid partnership" post, or the partnership ad in the Meta Ad Library.

Meta's Branded Content search often returns nothing even for creators who do paid work. Write "none found", never "has no brand deals".

Why: proof that a creator has delivered for a brand before lowers the risk of no-shows and poor briefs. Missing search results only mean the search did not find any.

### 6. Browse like a person, and stop at a login wall

Open profiles one at a time at a normal pace. Do not run scraping scripts against Instagram or TikTok. If a login wall, captcha or "try again later" appears, stop and report how far you got.

Why: automated scraping breaks the platforms' terms and gets the account that is browsing blocked. A half list that is honest is better than a full list built by getting around a block.

## Method

1. **Write the search plan.** 5-10 niche phrases, 3-5 hashtags, the target cities, and 3-5 competitor brands whose tagged and partnership posts you will look through.
2. **Collect candidates.** Use the creator search tool, competitor tags, partnership ads in the Ad Library, and hashtag pages. Take only the profile link at this stage.
3. **Check each candidate against rules 1-5 in one pass,** in this order: followers (quickest fail), then the 3 reels, then city, then collab proof. Drop a creator at the first failed rule and note why.
4. **Fill the sheet.** Use `examples/shortlist_template.csv`. One row per creator. The notes column is for what they make and the language they speak.
5. **Run the checker:**
   ```
   python3 scripts/check_shortlist.py shortlist.csv
   ```
   Options: `--min 5000 --max 50000` for the follower band, `--max-age-days 14` for how old a count may be. It prints passing creators grouped by city status and lists every problem on failing rows. It does not visit any site, so it cannot catch a wrong link that looks right. To see it work on the bundled example (dated January 2026), run `python3 scripts/check_shortlist.py examples/shortlist_template.csv --today 2026-01-20`: rows A and B pass, C and D fail.
6. **Open every link yourself** before sending. Read every row against its source.
7. **Send in three groups:** city confirmed, city likely, city unconfirmed. For each creator: name, link, followers with date, what they make, the speech proof, city and source, collab proof.

## Common traps

- Copying a follower count from a search tool or an old list.
- Judging "speaks" from the profile grid or the pinned posts.
- Using a search link because the handle was hard to find.
- Writing "no brand deals" when the search just came back empty.
- Counting a creator who speaks only over trending audio, with no words of their own.
- Building a list of 10 for 10 slots. Expect a third or fewer to reply with a workable rate.

## Worked example

Example brief: 8 creators for Hindi-English skincare review videos, women 22-35, any city in India.

- Candidates collected: 61 from niche phrases, competitor tags and partnership ads.
- Dropped on followers: 17 (12 over 50k, 5 under 5k).
- Dropped on speech: 22 of the remaining 44 (music, aesthetic or trending-audio reels only).
- Dropped on links: 2 (could not find the exact account again).
- Final list: 20. City confirmed 11, likely 6 (sources named), unconfirmed 3. Collab proof linked for 9; "none found" for 11.
- Checker: 20 pass. Every profile and one reel per creator opened by hand before sending.

## What good output looks like

- Every link opens one profile or one post.
- Every follower count has a date within the last two weeks.
- Every creator has three linked reels and a stated speech proof.
- Cities are grouped by how sure you are, with the source for "likely".
- "None found" where a search came back empty, never "none".
- A line at the end saying how far the search got and where it stopped, if it hit a login wall.
