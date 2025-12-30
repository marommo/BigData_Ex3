##Extra Question: Which 10 characters have spoken the most lines in the entire series?
spark.sql("""
SELECT c.name AS character_name, COUNT(*) AS lines_spoken
FROM lines_table l
JOIN characters_table c
ON l.character_id = c.id
WHERE c.name IS NOT NULL
GROUP BY c.name
ORDER BY lines_spoken DESC
LIMIT 10
""").show(10, False)
