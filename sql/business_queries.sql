-- ============================================================
-- MS DHONI COMPLETE CRICKET CAREER PERFORMANCE ANALYTICS
-- PostgreSQL Business SQL Queries
-- Database: dhoni_cricket_analytics
-- ============================================================

-- Connect to the database in psql:
-- \c dhoni_cricket_analytics


-- ============================================================
-- SECTION 1: BASIC DATA INSPECTION
-- ============================================================

-- 1. Display all players
SELECT *
FROM players;

-- 2. Display all cricket formats
SELECT *
FROM formats;

-- 3. Display all match records
SELECT *
FROM matches;

-- 4. Display all batting performance records
SELECT *
FROM batting_performance;

-- 5. Display all bowling performance records
SELECT *
FROM bowling_performance;

-- 6. Display career statistics
SELECT *
FROM career_statistics;


-- ============================================================
-- SECTION 2: CAREER PERFORMANCE ANALYSIS
-- ============================================================

-- 7. Total career runs by cricket format
SELECT
    f.format_name,
    c.matches,
    c.innings,
    c.runs
FROM career_statistics c
JOIN formats f
    ON c.format_id = f.format_id
ORDER BY c.runs DESC;

-- 8. Batting average by format
SELECT
    f.format_name,
    c.batting_average
FROM career_statistics c
JOIN formats f
    ON c.format_id = f.format_id
ORDER BY c.batting_average DESC;

-- 9. Highest individual score by format
SELECT
    f.format_name,
    c.highest_score
FROM career_statistics c
JOIN formats f
    ON c.format_id = f.format_id
ORDER BY c.highest_score DESC;

-- 10. Centuries and half-centuries by format
SELECT
    f.format_name,
    c.centuries,
    c.half_centuries
FROM career_statistics c
JOIN formats f
    ON c.format_id = f.format_id
ORDER BY c.centuries DESC;

-- 11. Strike rate comparison across formats
SELECT
    f.format_name,
    c.strike_rate
FROM career_statistics c
JOIN formats f
    ON c.format_id = f.format_id
ORDER BY c.strike_rate DESC;


-- ============================================================
-- SECTION 3: BATTING PERFORMANCE ANALYSIS
-- ============================================================

-- 12. Top 10 highest-scoring innings
SELECT
    p.player_name,
    b.innings,
    b.runs,
    b.balls_faced,
    b.fours,
    b.sixes
FROM batting_performance b
JOIN players p
    ON b.player_id = p.player_id
ORDER BY b.runs DESC
LIMIT 10;

-- 13. Average runs per recorded innings by format
SELECT
    f.format_name,
    ROUND(AVG(b.runs), 2) AS average_runs
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
GROUP BY f.format_name
ORDER BY average_runs DESC;

-- 14. Total fours and sixes by format
SELECT
    f.format_name,
    SUM(b.fours) AS total_fours,
    SUM(b.sixes) AS total_sixes
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
GROUP BY f.format_name
ORDER BY total_sixes DESC;

-- 15. Calculated strike rate by format
SELECT
    f.format_name,
    ROUND(
        SUM(b.runs) * 100.0 / NULLIF(SUM(b.balls_faced), 0),
        2
    ) AS calculated_strike_rate
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
GROUP BY f.format_name
ORDER BY calculated_strike_rate DESC;


-- ============================================================
-- SECTION 4: MATCH AND PERFORMANCE TRENDS
-- ============================================================

-- 16. Year-wise batting runs
SELECT
    EXTRACT(YEAR FROM m.match_date) AS match_year,
    SUM(b.runs) AS total_runs
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
GROUP BY EXTRACT(YEAR FROM m.match_date)
ORDER BY match_year;

-- 17. Runs scored against each opponent
SELECT
    m.opponent,
    COUNT(*) AS recorded_innings,
    SUM(b.runs) AS total_runs,
    ROUND(AVG(b.runs), 2) AS average_runs
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
GROUP BY m.opponent
ORDER BY total_runs DESC;

-- 18. Runs scored at each venue
SELECT
    m.venue,
    COUNT(*) AS recorded_innings,
    SUM(b.runs) AS total_runs
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
GROUP BY m.venue
ORDER BY total_runs DESC;

-- 19. ODI batting performance
SELECT
    m.match_date,
    m.opponent,
    m.venue,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
WHERE f.format_name ILIKE '%ODI%'
ORDER BY m.match_date DESC;

-- 20. T20I batting performance
SELECT
    m.match_date,
    m.opponent,
    m.venue,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
WHERE f.format_name ILIKE '%T20I%'
ORDER BY m.match_date DESC;


-- ============================================================
-- SECTION 5: IPL PERFORMANCE ANALYSIS
-- Requires matches.competition column
-- ============================================================

-- 21. IPL batting performance
SELECT
    m.match_date,
    m.opponent,
    m.venue,
    b.innings,
    b.runs,
    b.balls_faced,
    b.fours,
    b.sixes
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
WHERE m.competition ILIKE '%IPL%'
   OR m.competition ILIKE '%Indian Premier League%'
ORDER BY m.match_date DESC;

-- 22. Year-wise IPL runs
SELECT
    EXTRACT(YEAR FROM m.match_date) AS match_year,
    SUM(b.runs) AS total_runs,
    COUNT(*) AS recorded_innings
FROM batting_performance b
JOIN matches m
    ON b.match_id = m.match_id
WHERE m.competition ILIKE '%IPL%'
   OR m.competition ILIKE '%Indian Premier League%'
GROUP BY EXTRACT(YEAR FROM m.match_date)
ORDER BY match_year;


-- ============================================================
-- SECTION 6: MULTI-TABLE ANALYSIS
-- ============================================================

-- 23. Complete match-wise batting performance
SELECT
    p.player_name,
    f.format_name,
    m.match_date,
    m.opponent,
    m.venue,
    b.innings,
    b.runs,
    b.balls_faced,
    b.fours,
    b.sixes
FROM batting_performance b
JOIN players p
    ON b.player_id = p.player_id
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
ORDER BY m.match_date DESC;

-- 24. Compare career statistics with recorded match-level runs
SELECT
    p.player_name,
    f.format_name,
    c.runs AS career_api_runs,
    COALESCE(SUM(b.runs), 0) AS recorded_match_level_runs,
    c.matches AS career_matches
FROM career_statistics c
JOIN players p
    ON c.player_id = p.player_id
JOIN formats f
    ON c.format_id = f.format_id
LEFT JOIN matches m
    ON m.format_id = c.format_id
LEFT JOIN batting_performance b
    ON b.match_id = m.match_id
   AND b.player_id = c.player_id
GROUP BY
    p.player_name,
    f.format_name,
    c.runs,
    c.matches
ORDER BY f.format_name;


-- ============================================================
-- SECTION 7: BOWLING PERFORMANCE ANALYSIS
-- ============================================================

-- 25. Total bowling wickets and runs conceded by format
SELECT
    f.format_name,
    SUM(b.wickets) AS total_wickets,
    SUM(b.runs_conceded) AS total_runs_conceded
FROM bowling_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
GROUP BY f.format_name
ORDER BY total_wickets DESC;

-- 26. Match-wise bowling performance
SELECT
    m.match_date,
    f.format_name,
    m.opponent,
    m.venue,
    b.wickets,
    b.runs_conceded
FROM bowling_performance b
JOIN matches m
    ON b.match_id = m.match_id
JOIN formats f
    ON m.format_id = f.format_id
ORDER BY m.match_date DESC;


-- ============================================================
-- SECTION 8: ADVANCED BUSINESS ANALYSIS
-- ============================================================

-- 27. Rank years based on total batting runs using RANK()
WITH yearly_runs AS (
    SELECT
        EXTRACT(YEAR FROM m.match_date) AS match_year,
        SUM(b.runs) AS total_runs
    FROM batting_performance b
    JOIN matches m
        ON b.match_id = m.match_id
    GROUP BY EXTRACT(YEAR FROM m.match_date)
)
SELECT
    match_year,
    total_runs,
    RANK() OVER (
        ORDER BY total_runs DESC
    ) AS performance_rank
FROM yearly_runs
ORDER BY performance_rank;

-- 28. Highest-scoring innings in each format using ROW_NUMBER()
WITH ranked_innings AS (
    SELECT
        f.format_name,
        m.match_date,
        m.opponent,
        b.runs,
        ROW_NUMBER() OVER (
            PARTITION BY f.format_name
            ORDER BY b.runs DESC
        ) AS innings_rank
    FROM batting_performance b
    JOIN matches m
        ON b.match_id = m.match_id
    JOIN formats f
        ON m.format_id = f.format_id
)
SELECT
    format_name,
    match_date,
    opponent,
    runs
FROM ranked_innings
WHERE innings_rank = 1
ORDER BY runs DESC;


-- ============================================================
-- END OF MS DHONI BUSINESS SQL QUERIES
-- ============================================================