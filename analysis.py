"""Dubai Social Media Analytics - a small SQL/Python practice project.

Reads the sample campaign data, calculates engagement for each post,
and prints a simple summary. The dataset is sample data created for
learning; it is not real client data.
"""

import csv
from collections import defaultdict
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "sample_campaigns.csv"


def load_posts():
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        for field in ("reach", "likes", "comments", "shares", "saves",
                      "profile_visits", "leads"):
            row[field] = int(row[field])
        row["engagement"] = row["likes"] + row["comments"] + row["shares"] + row["saves"]
        row["engagement_rate"] = row["engagement"] / row["reach"] * 100
    return rows


def main():
    posts = load_posts()

    total_reach = sum(p["reach"] for p in posts)
    total_engagement = sum(p["engagement"] for p in posts)
    total_leads = sum(p["leads"] for p in posts)

    print("Dubai Social Media Analytics")
    print("=" * 32)
    print(f"Posts analysed:   {len(posts)}")
    print(f"Total reach:      {total_reach:,}")
    print(f"Total engagement: {total_engagement:,}")
    print(f"Total leads:      {total_leads}")
    print()

    by_type = defaultdict(list)
    for post in posts:
        by_type[post["content_type"]].append(post)

    print("Average engagement rate by content type:")
    for content_type, group in sorted(by_type.items()):
        avg_rate = sum(p["engagement_rate"] for p in group) / len(group)
        avg_leads = sum(p["leads"] for p in group) / len(group)
        print(f"- {content_type}: {avg_rate:.2f}% engagement, {avg_leads:.1f} leads per post")

    print()
    print("Top 3 posts by leads:")
    for post in sorted(posts, key=lambda p: p["leads"], reverse=True)[:3]:
        print(f"- {post['topic']} ({post['content_type']}): {post['leads']} leads")


if __name__ == "__main__":
    main()
