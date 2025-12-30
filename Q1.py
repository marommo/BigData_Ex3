## Question 1: 50 locations that contain Springfield
spark.sql("""
SELECT id, name
FROM locations_table
WHERE lower(name) LIKE '%springfield%'
LIMIT 50
""").show(50, False)
