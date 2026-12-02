#!/usr/bin/env python3
"""Check a UGC creator shortlist CSV against the shortlist rules.

Each row is one creator. The script does not visit any site. It checks that
the evidence you recorded is complete and that it meets the rules:

  - profile_url opens one exact profile (no search, tag or explore links)
  - followers is a number in the allowed band, with the date it was checked
  - the creator speaks on camera or in voiceover, proved by 3 recent reel links
  - city_status is confirmed, likely or unconfirmed; likely needs a named source
  - collab_proof_url, if given, is a direct link (not a search)
  - no creator appears twice

Usage:
  python3 check_shortlist.py shortlist.csv
  python3 check_shortlist.py shortlist.csv --min 5000 --max 50000 --max-age-days 14 --today 2026-01-20

Exit code 0 when every row passes, 1 when any row fails.
"""
import argparse
import csv
import datetime as dt
import re
import sys
from urllib.parse import urlparse

REQUIRED = [
    "name", "profile_url", "followers", "followers_checked_on",
    "speaks", "reel_1_url", "reel_2_url", "reel_3_url", "speech_evidence",
    "city", "city_status", "city_source", "collab_proof_url",
]

SEARCH_MARKERS = [
    "/explore/", "/search", "search?", "?q=", "&q=", "keyword=", "/tags/",
    "/hashtag/", "google.", "bing.com", "duckduckgo", "/discover/",
]

PROFILE_PATTERNS = {
    "instagram.com": re.compile(r"^/[A-Za-z0-9._]{1,30}/?$"),
    "www.instagram.com": re.compile(r"^/[A-Za-z0-9._]{1,30}/?$"),
    "tiktok.com": re.compile(r"^/@[A-Za-z0-9._]{1,30}/?$"),
    "www.tiktok.com": re.compile(r"^/@[A-Za-z0-9._]{1,30}/?$"),
    "youtube.com": re.compile(r"^/@[A-Za-z0-9._-]{1,60}/?$"),
    "www.youtube.com": re.compile(r"^/@[A-Za-z0-9._-]{1,60}/?$"),
    "facebook.com": re.compile(r"^/[A-Za-z0-9.\-]{1,80}/?$"),
    "www.facebook.com": re.compile(r"^/[A-Za-z0-9.\-]{1,80}/?$"),
}

POST_PATTERN = re.compile(r"/(reel|reels|p|video|shorts)/[A-Za-z0-9_\-]+", re.I)
CITY_STATUSES = {"confirmed", "likely", "unconfirmed"}
SPEECH_WORDS = {"original audio", "subtitles", "captions", "face to camera", "voiceover", "listened"}


def is_search(url):
    low = url.lower()
    return any(m in low for m in SEARCH_MARKERS)


def check_profile(url):
    if not url:
        return "profile_url is empty"
    if is_search(url):
        return "profile_url is a search or tag link; use the exact profile"
    p = urlparse(url)
    if p.scheme not in ("http", "https"):
        return "profile_url is not a full https link"
    pat = PROFILE_PATTERNS.get(p.netloc.lower())
    if pat is None:
        return None  # other platforms: accept, but the human must open it
    if p.query:
        return "profile_url has extra query text; keep only the profile path"
    if not pat.match(p.path):
        return "profile_url does not look like a single profile page"
    return None


def parse_int(value):
    v = (value or "").strip().lower().replace(",", "")
    m = re.fullmatch(r"(\d+(?:\.\d+)?)\s*([km]?)", v)
    if not m:
        return None
    n = float(m.group(1))
    n *= {"": 1, "k": 1_000, "m": 1_000_000}[m.group(2)]
    return int(n)


def check_row(row, args, today):
    problems = []
    p = check_profile((row.get("profile_url") or "").strip())
    if p:
        problems.append(p)

    followers = parse_int(row.get("followers"))
    if followers is None:
        problems.append("followers is missing or not a number")
    elif not (args.min <= followers <= args.max):
        problems.append(f"followers {followers} is outside {args.min}-{args.max}")

    checked = (row.get("followers_checked_on") or "").strip()
    try:
        d = dt.date.fromisoformat(checked)
        age = (today - d).days
        if age > args.max_age_days:
            problems.append(f"follower count is {age} days old; re-check it on the profile")
        if age < 0:
            problems.append("followers_checked_on is in the future")
    except ValueError:
        problems.append("followers_checked_on must be a date like 2026-01-20")

    speaks = (row.get("speaks") or "").strip().lower()
    if speaks not in ("yes", "y", "true"):
        problems.append("speaks is not yes; music-only or silent creators do not go on the list")
    reels = [(row.get(f"reel_{i}_url") or "").strip() for i in (1, 2, 3)]
    for i, r in enumerate(reels, 1):
        if not r:
            problems.append(f"reel_{i}_url is empty; prove speech from the 3 latest reels")
        elif is_search(r) or not POST_PATTERN.search(r):
            problems.append(f"reel_{i}_url is not a direct post or reel link")
    if len({r for r in reels if r}) < len([r for r in reels if r]):
        problems.append("the same reel is listed twice")
    ev = (row.get("speech_evidence") or "").strip().lower()
    if not any(w in ev for w in SPEECH_WORDS):
        problems.append("speech_evidence should say what you saw (original audio, subtitles, face to camera, voiceover, listened)")

    status = (row.get("city_status") or "").strip().lower()
    if status not in CITY_STATUSES:
        problems.append("city_status must be confirmed, likely or unconfirmed")
    if status in ("confirmed", "likely") and not (row.get("city") or "").strip():
        problems.append("city is empty but city_status says it is known")
    if status == "likely" and not (row.get("city_source") or "").strip():
        problems.append("city_status is likely; name the source in city_source")

    collab = (row.get("collab_proof_url") or "").strip()
    if collab and is_search(collab):
        problems.append("collab_proof_url is a search link; link the partnership post or the ad itself")

    return problems, followers, status


def main():
    ap = argparse.ArgumentParser(description="Check a UGC creator shortlist CSV against the shortlist rules.")
    ap.add_argument("csv", help="shortlist CSV (see examples/shortlist_template.csv)")
    ap.add_argument("--min", type=int, default=5000, help="lowest follower count allowed (default 5000)")
    ap.add_argument("--max", type=int, default=50000, help="highest follower count allowed (default 50000)")
    ap.add_argument("--max-age-days", type=int, default=14, help="how old a follower check may be (default 14)")
    ap.add_argument("--today", help="date to measure age from, YYYY-MM-DD (default: today)")
    args = ap.parse_args()

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()

    with open(args.csv, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            print("Missing columns: " + ", ".join(missing))
            return 1
        rows = list(reader)
    if not rows:
        print("No creators in the file: add one row per creator under the header.")
        return 1

    seen = {}
    passed, failed = [], []
    for n, row in enumerate(rows, start=2):
        problems, followers, status = check_row(row, args, today)
        key = (row.get("profile_url") or "").strip().lower().rstrip("/")
        if key and key in seen:
            problems.append(f"same profile as row {seen[key]}")
        seen.setdefault(key, n)
        name = (row.get("name") or "").strip() or f"row {n}"
        if problems:
            failed.append((n, name, problems))
        else:
            passed.append((n, name, followers, status))

    print(f"Checked {len(rows)} creators: {len(passed)} pass, {len(failed)} fail\n")
    for group in ("confirmed", "likely", "unconfirmed"):
        g = [p for p in passed if p[3] == group]
        if g:
            print(f"PASS, city {group} ({len(g)}):")
            for n, name, fol, _ in g:
                print(f"  row {n}: {name} ({fol:,} followers)")
            print()
    if failed:
        print("FAIL:")
        for n, name, problems in failed:
            print(f"  row {n}: {name}")
            for p in problems:
                print(f"    - {p}")
    print("\nThe script checks the record, not the creator. Open every profile and reel yourself before sending.")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
