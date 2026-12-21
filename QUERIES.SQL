-- Check the loaded data
SELECT * FROM daily_weather ORDER BY date DESC LIMIT 10;

-- Hottest 5 days
SELECT date, temp_max_c FROM daily_weather ORDER BY temp_max_c DESC LIMIT 5;

-- Total rainfall and average temperature
SELECT ROUND(SUM(rainfall_mm), 1) AS total_rain_mm,
       ROUND(AVG(temp_avg_c), 1) AS avg_temp_c
FROM daily_weather;

-- Rainy days count
SELECT COUNT(*) AS rainy_days FROM daily_weather WHERE rainfall_mm > 0;