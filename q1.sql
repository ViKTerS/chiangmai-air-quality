SELECT
    substr(time, 1, 10) AS day,
    ROUND(AVG(pm2_5), 1) AS avg_pm25
FROM air_quality
WHERE substr(time, 1, 10) < date('now', 'localtime')
GROUP BY day
ORDER BY day;