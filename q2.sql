SELECT
    substr(a.time, 1, 10) AS day,
    a.time,
    a.pm2_5
FROM air_quality AS a
WHERE a.pm2_5 = (
    SELECT MAX(b.pm2_5)
    FROM air_quality AS b
    WHERE substr(b.time, 1, 10) = substr(a.time, 1, 10)
)
ORDER BY day;