"""
Pull tweets from an X list, optionally including media URLs.
Requires: pip install twikit
Run x_login.py first to create x_cookies.json.
Settings live in config.json.
"""
import asyncio
import json
import os
import sys

from twikit import Client

COOKIES_FILE = "x_cookies.json"
CONFIG_FILE = "config.json"
OUTPUT_FILE = "list_tweets.json"

client = Client("en-US")


def load_config():
    if not os.path.exists(CONFIG_FILE):
        print(f"No {CONFIG_FILE} found. Creating default.")
        defaults = {"list_id": "YOUR_LIST_ID", "tweet_count": 70, "scrape_media": False}
        with open(CONFIG_FILE, "w") as f:
            json.dump(defaults, f, indent=2)
        return defaults

    with open(CONFIG_FILE) as f:
        return json.load(f)


def extract_media_urls(tweet):
    """Pull photo/video/gif URLs from a tweet's media."""
    urls = []
    if not tweet.media:
        return urls

    for media in tweet.media:
        if hasattr(media, "media_url_https"):
            urls.append({"type": "photo", "url": media.media_url_https})

        if hasattr(media, "variants"):
            candidates = [v for v in media.variants if v.get("bitrate")]
            if candidates:
                lowest = min(candidates, key=lambda v: v["bitrate"])
                urls.append({"type": "video", "url": lowest["url"]})

    return urls


async def main():
    config = load_config()
    list_id = config["list_id"]
    tweet_count = config["tweet_count"]
    scrape_media = config.get("scrape_media", False)

    if list_id == "YOUR_LIST_ID":
        print("Set your list_id in config.json first.")
        sys.exit(1)

    if not os.path.exists(COOKIES_FILE):
        print(f"No {COOKIES_FILE} found. Run x_login.py first.")
        sys.exit(1)

    client.load_cookies(COOKIES_FILE)
    print("Loaded cookies.")

    # Pull tweets from the list
    all_tweets = []
    tweets = await client.get_list_tweets(list_id, count=20)

    for t in tweets:
        all_tweets.append(t)

    while len(all_tweets) < tweet_count and tweets:
        tweets = await tweets.next()
        for t in tweets:
            all_tweets.append(t)
            if len(all_tweets) >= tweet_count:
                break

    all_tweets = all_tweets[:tweet_count]

    # Print results
    for i, t in enumerate(all_tweets, 1):
        print(f"\n--- Tweet {i} ---")
        print(f"@{t.user.screen_name}: {t.text}")
        print(f"  {t.created_at}")
        if scrape_media:
            for m in extract_media_urls(t):
                print(f"  [{m['type']}] {m['url']}")

    # Save to JSON
    data = []
    for t in all_tweets:
        entry = {
            "id": t.id,
            "user": t.user.screen_name,
            "text": t.text,
            "created_at": t.created_at,
        }
        if scrape_media:
            entry["media"] = extract_media_urls(t)
        data.append(entry)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(data, f, indent=2)

    print(f"\nSaved {len(data)} tweets to {OUTPUT_FILE}")


asyncio.run(main())
