-- Dubai Social Media Analytics
-- Sample practice project by Jeel Modiya
-- The table below matches data/sample_campaigns.csv.

CREATE TABLE social_posts (
    post_id INT PRIMARY KEY,
    post_date DATE,
    content_type VARCHAR(30),
    topic VARCHAR(100),
    reach INT,
    likes INT,
    comments INT,
    shares INT,
    saves INT,
    profile_visits INT,
    leads INT
);

-- 1. Which content type gets the best average engagement?
SELECT
    content_type,
    COUNT(*) AS total_posts,
    ROUND(AVG(reach), 0) AS avg_reach,
    ROUND(AVG(likes + comments + shares + saves), 0) AS avg_engagement,
    ROUND(AVG((likes + comments + shares + saves) * 100.0 / reach), 2) AS avg_engagement_rate_pct
FROM social_posts
GROUP BY content_type
ORDER BY avg_engagement_rate_pct DESC;

-- 2. Top 5 posts by leads
SELECT post_id, post_date, content_type, topic, reach, leads
FROM social_posts
ORDER BY leads DESC
LIMIT 5;

-- 3. Which posts turn profile visits into leads most efficiently?
SELECT
    topic,
    profile_visits,
    leads,
    ROUND(leads * 100.0 / profile_visits, 2) AS visit_to_lead_pct
FROM social_posts
ORDER BY visit_to_lead_pct DESC;

-- 4. Total results for the month
SELECT
    SUM(reach) AS total_reach,
    SUM(likes + comments + shares + saves) AS total_engagement,
    SUM(profile_visits) AS total_profile_visits,
    SUM(leads) AS total_leads
FROM social_posts;
