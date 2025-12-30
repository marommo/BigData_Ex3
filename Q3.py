## Question 3: Top 20 most common locations
spark.sql("""
SELECT loc.name AS location_name, COUNT(*) AS lines_count
FROM lines_table l
JOIN locations_table loc
ON l.location_id = loc.id
WHERE loc.name IS NOT NULL
GROUP BY loc.name
ORDER BY lines_count DESC
LIMIT 20
""").show(20, False)
