# Dubai Social Media Analytics

A small SQL and Python practice project by **Jeel Modiya**, a Graphic Designer and Social Media Content Creator in Dubai who is studying for an MSc in Big Data & AI.

I made this project to connect my social media design work with basic data analysis: if I design carousels and reels for property campaigns, I should also be able to check which content actually performs well.

> Note: the dataset in this project is sample data created for learning. It is not real client data.

## What is inside

- `data/sample_campaigns.csv` — 12 sample social media posts with reach, likes, comments, shares, saves, profile visits and leads
- `sql/queries.sql` — SQL queries to compare content types, find top posts by leads, and check profile-visit-to-lead conversion
- `analysis.py` — a simple Python script (no extra libraries needed) that reads the CSV and prints a summary
- `make_charts.py` — creates the charts below from the sample data
- `charts/` — chart images used in this README

## How to run the Python analysis

```bash
python3 analysis.py
```

## Results from the sample data

- 12 posts analysed, with 123,700 total reach and 13,469 total engagement
- Carousels had the highest average engagement rate (11.71%)
- Reels brought the most leads per post (27.2 on average)
- The top post by leads was the AI property video reel (42 leads)

![Engagement rate by content type](charts/engagement-rate-by-content-type.png)

![Leads per post by content type](charts/leads-per-post-by-content-type.png)

## What I learned

- How to calculate engagement rate instead of only looking at likes
- How to group results by content type in both SQL and Python
- Why saves and shares matter for carousel content, while reels are stronger for reach and leads

## Next steps

- Practise the same queries in MySQL
- Replace the sample data with my own Instagram post data

## About me

- Portfolio: https://jeel-modiya-portfolio-apz4.vercel.app/
- LinkedIn: https://www.linkedin.com/in/jeel-modiya-a5070b304/
