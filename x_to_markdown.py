"""
Convert list_tweets.json to a simple Markdown file.
Each run generates a new timestamped output file.
"""
import json
import os
import sys
from datetime import datetime

INPUT_FILE = "list_tweets.json"
OUTPUT_DIR = "markdown_output"


def convert(tweets):
    lines = [f"# X List Tweets", f""]
    lines.append(f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*")
    lines.append(f"*{len(tweets)} tweets*")
    lines.append("")
    lines.append("---")
    lines.append("")

    for i, t in enumerate(tweets, 1):
        lines.append(f"**@{t['user']}**: {t['text']}")
        lines.append("")

    return "\n".join(lines)


def main():
    if not os.path.exists(INPUT_FILE):
        print(f"No {INPUT_FILE} found. Run x_list_scraper.py first.")
        sys.exit(1)

    with open(INPUT_FILE, "r") as f:
        tweets = json.load(f)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(OUTPUT_DIR, f"tweets_{timestamp}.md")

    md = convert(tweets)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(md)

    print(f"Saved {len(tweets)} tweets to {output_file}")


if __name__ == "__main__":
    main()
