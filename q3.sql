SELECT COUNT(*) AS days_over
FROM (
    SELECT time::date AS day
    FROM air_quality
    WHERE time::date < (NOW() AT TIME ZONE 'Asia/Bangkok')::date
    GROUP BY day
    HAVING AVG(pm2_5) > (
        SELECT AVG(pm2_5)
        FROM air_quality
        WHERE time::date < (NOW() AT TIME ZONE 'Asia/Bangkok')::date
    )
) AS t;