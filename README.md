# ugc-creator-shortlist

Build a list of creators with 5k-50k followers who speak on camera, with exact links and city sources, plus a script that checks the list.

A Claude Code skill. It is part of [cosmisk-skills](https://github.com/vishant-art/cosmisk-skills), a set of skills for running Meta ads for D2C brands. The lessons come from Smashed, our performance marketing agency. Published by [Cosmisk](https://cosmisk.com).

## Install

```bash
git clone https://github.com/vishant-art/ugc-creator-shortlist ~/.claude/skills/ugc-creator-shortlist
```

Start a new Claude Code session and the skill loads. To use it in one project only, clone it into that project's `.claude/skills/` folder.

## Needs

- Python 3 (standard library only) for the shortlist checker.
- A normal browser session on Instagram or TikTok to open profiles and reels by hand. The skill does not scrape; it stops at a login wall.
- Optional: a creator search tool (for example Virlo) and web search to collect candidates.

## First run

```bash
cd ~/.claude/skills/ugc-creator-shortlist
python3 scripts/check_shortlist.py examples/shortlist_template.csv --today 2026-01-20
```

You should see "Checked 4 creators: 2 pass, 2 fail". Creator A passes with city confirmed and Creator B with city likely. Creator C fails on a search link and a missing reel; Creator D fails on 120,000 followers, an 80-day-old count, no speech and no city source. Then copy the template, fill it with your own creators and run the same command without `--today`. In Claude Code, say "find 8 UGC creators who speak on camera for [product] in [language]".

## Inside

- `SKILL.md`: the method and the rules, with the reason for each.
- `scripts/`: helper scripts. Run any of them with `--help` first.

- `examples/`: sample data to try the scripts on.

## Use with care

Read the rules in SKILL.md and check what Claude produces before you use it. Example numbers are labelled as examples. Nothing here promises a result.

## Licence

MIT. See [LICENSE](LICENSE).
