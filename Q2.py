## Question 2: 20 quotes said in locations that contain Jerusalem
spark.sql("""
SELECT l.raw_text, loc.name AS location_name
FROM lines_table l
JOIN locations_table loc
ON l.location_id = loc.id
WHERE lower(loc.name) LIKE '%jerusalem%'
  AND l.raw_text IS NOT NULL
LIMIT 20
""").show(20, False)
