SELECT COUNT(*) AS days_over
FROM (
    SELECT substr(time, 1, 10) AS day
    FROM air_quality
    GROUP BY day
    HAVING AVG(pm2_5) > (
        SELECT AVG(pm2_5)
        FROM air_quality
    )
);