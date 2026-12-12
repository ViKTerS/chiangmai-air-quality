SELECT
    a.time::date AS day,
    a.time,
    a.pm2_5
FROM air_quality AS a
WHERE a.time::date < (NOW() AT TIME ZONE 'Asia/Bangkok')::date
  AND a.pm2_5 = (
      SELECT MAX(b.pm2_5)
      FROM air_quality AS b
      WHERE b.time::date = a.time::date
  )
ORDER BY day;