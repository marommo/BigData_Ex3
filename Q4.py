## Question 4: Seasons by average IMDb rating
spark.sql("""
SELECT 
  season,
  COUNT(*) AS num_episodes,
  AVG(TRY_CAST(imdb_rating AS DOUBLE)) AS avg_rating
FROM episodes_table
WHERE TRY_CAST(imdb_rating AS DOUBLE) IS NOT NULL
GROUP BY season
ORDER BY avg_rating DESC
""").show(50, False)
