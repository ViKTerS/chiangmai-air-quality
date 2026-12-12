SELECT
    time::date AS day,
    ROUND(AVG(pm2_5)::numeric, 1) AS avg_pm25
FROM air_quality
WHERE time::date < (NOW() AT TIME ZONE 'Asia/Bangkok')::date
GROUP BY day
ORDER BY day;