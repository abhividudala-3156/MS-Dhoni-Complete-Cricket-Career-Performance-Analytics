
-- ================================================================
-- MS DHONI COMPLETE CRICKET CAREER PERFORMANCE ANALYTICS
-- COMPLETE POSTGRESQL SQL QUERY COLLECTION
--
-- DATA SOURCES:
-- 1. Cricket API: Career aggregate statistics
-- 2. Cricsheet: Available match-level performance records
--
-- FORMATS:
-- Test, ODI, T20I, T20 League, IPL
--
-- SQL CONCEPTS:
-- SELECT, WHERE, ORDER BY, LIMIT, JOIN, GROUP BY,
-- Aggregate Functions, CTE, RANK(), ROW_NUMBER(), LEFT JOIN
-- ================================================================


-- ================================================================
-- SECTION 1: BASIC DATABASE QUERIES
-- ================================================================


-- 1. VIEW ALL PLAYERS
SELECT *
FROM players;


-- 2. VIEW ALL AVAILABLE CRICKET FORMATS
SELECT *
FROM formats;


-- 3. VIEW ALL CAREER STATISTICS
SELECT *
FROM career_statistics;


-- 4. VIEW ALL BATTING PERFORMANCE RECORDS
SELECT *
FROM batting_performance;


-- 5. VIEW ALL BOWLING PERFORMANCE RECORDS
SELECT *
FROM bowling_performance;


-- 6. VIEW ALL MATCH RECORDS
SELECT *
FROM matches;


-- 7. VIEW FORMAT NAMES AND THEIR IDS
SELECT
    format_id,
    format_name
FROM formats
ORDER BY format_id;


-- ================================================================
-- SECTION 2: FORMAT-WISE CAREER STATISTICS
-- ================================================================


-- 8. VIEW TEST CAREER STATISTICS
SELECT
    f.format_name,
    cs.*
FROM career_statistics cs
JOIN formats f USING (format_id)
WHERE f.format_name = 'Test';


-- 9. VIEW ODI CAREER STATISTICS
SELECT
    f.format_name,
    cs.*
FROM career_statistics cs
JOIN formats f USING (format_id)
WHERE f.format_name = 'ODI';


-- 10. VIEW T20I CAREER STATISTICS
SELECT
    f.format_name,
    cs.*
FROM career_statistics cs
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20I';


-- 11. VIEW T20 LEAGUE CAREER STATISTICS
SELECT
    f.format_name,
    cs.*
FROM career_statistics cs
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20 League';


-- 12. CHECK IPL CAREER STATISTICS
-- May return no rows if the API aggregate is stored
-- under T20 League rather than IPL.

SELECT
    f.format_name,
    cs.*
FROM career_statistics cs
JOIN formats f USING (format_id)
WHERE f.format_name = 'IPL';


-- ================================================================
-- SECTION 3: FORMAT-WISE BATTING PERFORMANCE
-- ================================================================


-- 13. VIEW TEST BATTING RECORDS
SELECT
    m.match_date,
    m.opponent,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'Test'
ORDER BY m.match_date;


-- 14. VIEW ODI BATTING RECORDS
SELECT
    m.match_date,
    m.opponent,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'ODI'
ORDER BY m.match_date;


-- 15. VIEW T20I BATTING RECORDS
SELECT
    m.match_date,
    m.opponent,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20I'
ORDER BY m.match_date;


-- 16. VIEW T20 LEAGUE BATTING RECORDS
SELECT
    m.match_date,
    m.opponent,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20 League'
ORDER BY m.match_date;


-- 17. VIEW IPL BATTING RECORDS
SELECT
    m.match_date,
    m.opponent,
    b.innings,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'IPL'
ORDER BY m.match_date;


-- ================================================================
-- SECTION 4: FORMAT-WISE MATCH RECORDS
-- ================================================================


-- 18. VIEW TEST MATCHES
SELECT m.*
FROM matches m
JOIN formats f USING (format_id)
WHERE f.format_name = 'Test'
ORDER BY m.match_date;


-- 19. VIEW ODI MATCHES
SELECT m.*
FROM matches m
JOIN formats f USING (format_id)
WHERE f.format_name = 'ODI'
ORDER BY m.match_date;


-- 20. VIEW T20I MATCHES
SELECT m.*
FROM matches m
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20I'
ORDER BY m.match_date;


-- 21. VIEW T20 LEAGUE MATCHES
SELECT m.*
FROM matches m
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20 League'
ORDER BY m.match_date;


-- 22. VIEW IPL MATCHES
SELECT m.*
FROM matches m
JOIN formats f USING (format_id)
WHERE f.format_name = 'IPL'
ORDER BY m.match_date;


-- ================================================================
-- SECTION 5: TOP SCORING INNINGS BY FORMAT
-- ================================================================


-- 23. TOP 10 TEST INNINGS
SELECT
    m.match_date,
    m.opponent,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'Test'
ORDER BY b.runs DESC
LIMIT 10;


-- 24. TOP 10 ODI INNINGS
SELECT
    m.match_date,
    m.opponent,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'ODI'
ORDER BY b.runs DESC
LIMIT 10;


-- 25. TOP 10 T20I INNINGS
SELECT
    m.match_date,
    m.opponent,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20I'
ORDER BY b.runs DESC
LIMIT 10;


-- 26. TOP 10 T20 LEAGUE INNINGS
SELECT
    m.match_date,
    m.opponent,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20 League'
ORDER BY b.runs DESC
LIMIT 10;


-- 27. TOP 10 IPL INNINGS
SELECT
    m.match_date,
    m.opponent,
    b.runs,
    b.balls_faced
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'IPL'
ORDER BY b.runs DESC
LIMIT 10;


-- ================================================================
-- SECTION 6: CAREER BUSINESS ANALYSIS
-- ================================================================


-- 28. CAREER AGGREGATE RUNS BY FORMAT
SELECT
    f.format_name,
    cs.runs AS career_runs
FROM career_statistics cs
JOIN formats f USING (format_id)
ORDER BY cs.runs DESC;


-- 29. CAREER MATCHES PLAYED BY FORMAT
SELECT
    f.format_name,
    cs.matches AS career_matches
FROM career_statistics cs
JOIN formats f USING (format_id)
ORDER BY cs.matches DESC;


-- 30. TOP 10 HIGHEST INDIVIDUAL INNINGS
-- Based on available Cricsheet match-level records.

SELECT
    m.match_date,
    f.format_name,
    m.opponent,
    b.runs,
    m.venue
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
ORDER BY b.runs DESC, m.match_date
LIMIT 10;


-- 31. CAREER CENTURIES AND HALF-CENTURIES BY FORMAT
SELECT
    f.format_name,
    cs.centuries,
    cs.half_centuries
FROM career_statistics cs
JOIN formats f USING (format_id)
ORDER BY f.format_name;


-- 32. AVERAGE RUNS PER INNINGS BY FORMAT
SELECT
    f.format_name,
    ROUND(AVG(b.runs)::numeric, 2) AS average_innings_runs
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
GROUP BY f.format_name
ORDER BY average_innings_runs DESC;


-- 33. YEAR-WISE RUNS
SELECT
    EXTRACT(YEAR FROM m.match_date)::int AS calendar_year,
    SUM(b.runs) AS total_runs
FROM batting_performance b
JOIN matches m USING (match_id)
GROUP BY EXTRACT(YEAR FROM m.match_date)
ORDER BY calendar_year;


-- 34. IPL CALENDAR YEAR-WISE RUNS
SELECT
    EXTRACT(YEAR FROM m.match_date)::int AS calendar_year,
    SUM(b.runs) AS total_runs
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'IPL'
GROUP BY EXTRACT(YEAR FROM m.match_date)
ORDER BY calendar_year;


-- 35. T20 LEAGUE CALENDAR YEAR-WISE RUNS
SELECT
    EXTRACT(YEAR FROM m.match_date)::int AS calendar_year,
    SUM(b.runs) AS total_runs
FROM batting_performance b
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
WHERE f.format_name = 'T20 League'
GROUP BY EXTRACT(YEAR FROM m.match_date)
ORDER BY calendar_year;


-- 36. OPPONENT-WISE BATTING PERFORMANCE
SELECT
    m.opponent,
    COUNT(*) AS innings,
    SUM(b.runs) AS total_runs,
    ROUND(AVG(b.runs)::numeric, 2) AS average_runs
FROM batting_performance b
JOIN matches m USING (match_id)
GROUP BY m.opponent
ORDER BY total_runs DESC, m.opponent;


-- ================================================================
-- SECTION 7: MULTI-TABLE JOINS
-- ================================================================


-- 37. JOIN PLAYERS, MATCHES AND BATTING PERFORMANCE
SELECT
    p.player_name,
    m.match_date,
    m.opponent,
    b.innings,
    b.runs,
    b.balls_faced
FROM players p
JOIN batting_performance b USING (player_id)
JOIN matches m USING (match_id)
ORDER BY m.match_date, b.innings;


-- 38. JOIN PLAYERS, FORMATS AND CAREER STATISTICS
SELECT
    p.player_name,
    f.format_name,
    cs.matches,
    cs.runs,
    cs.batting_average,
    cs.strike_rate
FROM career_statistics cs
JOIN players p USING (player_id)
JOIN formats f USING (format_id)
ORDER BY f.format_name;


-- ================================================================
-- SECTION 8: ADVANCED SQL - CTE AND WINDOW FUNCTIONS
-- ================================================================


-- 39. RANK YEARS BY TOTAL RUNS
-- Uses CTE and RANK().

WITH yearly AS (
    SELECT
        EXTRACT(YEAR FROM m.match_date)::int AS calendar_year,
        SUM(b.runs) AS total_runs
    FROM batting_performance b
    JOIN matches m USING (match_id)
    GROUP BY EXTRACT(YEAR FROM m.match_date)
)
SELECT
    calendar_year,
    total_runs,
    RANK() OVER (
        ORDER BY total_runs DESC
    ) AS run_rank
FROM yearly
ORDER BY run_rank, calendar_year;


-- 40. HIGHEST-SCORING INNINGS IN EACH FORMAT
-- Uses ROW_NUMBER().

WITH ranked AS (
    SELECT
        f.format_name,
        m.match_date,
        m.opponent,
        b.runs,
        ROW_NUMBER() OVER (
            PARTITION BY f.format_name
            ORDER BY b.runs DESC, m.match_date
        ) AS row_num
    FROM batting_performance b
    JOIN matches m USING (match_id)
    JOIN formats f USING (format_id)
)
SELECT
    format_name,
    match_date,
    opponent,
    runs
FROM ranked
WHERE row_num = 1
ORDER BY format_name;


-- ================================================================
-- SECTION 9: BOWLING PERFORMANCE ANALYSIS
-- ================================================================


-- 41. VIEW FORMAT-WISE BOWLING RECORDS
SELECT
    f.format_name,
    bp.*
FROM bowling_performance bp
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
ORDER BY f.format_name, m.match_date;


-- 42. BOWLING PERFORMANCE BY FORMAT
-- Assumes wickets represents bowler-credited wickets.

SELECT
    f.format_name,
    SUM(bp.wickets) AS total_wickets,
    SUM(bp.runs_conceded) AS total_runs_conceded,
    ROUND(
        SUM(bp.runs_conceded)::numeric /
        NULLIF(SUM(bp.wickets), 0),
        2
    ) AS bowling_average
FROM bowling_performance bp
JOIN matches m USING (match_id)
JOIN formats f USING (format_id)
GROUP BY f.format_name
ORDER BY f.format_name;


-- ================================================================
-- SECTION 10: DATA SOURCE COMPARISON
-- ================================================================


-- 43. COMPARE API CAREER RUNS WITH CRICSHEET OBSERVED RUNS
-- Different coverage levels; do not treat these as equivalent totals.

WITH observed AS (
    SELECT
        f.format_name,
        SUM(b.runs) AS observed_runs
    FROM batting_performance b
    JOIN matches m USING (match_id)
    JOIN formats f USING (format_id)
    GROUP BY f.format_name
)
SELECT
    f.format_name,
    cs.runs AS career_aggregate_runs,
    o.observed_runs AS cricsheet_observed_runs
FROM formats f
LEFT JOIN career_statistics cs USING (format_id)
LEFT JOIN observed o USING (format_name)
ORDER BY f.format_name;


-- ================================================================
-- END OF MS DHONI CRICKET CAREER SQL ANALYSIS
-- ================================================================
