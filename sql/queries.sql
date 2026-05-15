
use ride_sharing;

#1. Total rides per city
SELECT city, COUNT(*) AS total_rides
FROM cleaned_rides
GROUP BY city
ORDER BY total_rides DESC;

#2 Top 5 busiest routes
SELECT pickup_lat,pickup_lng, drop_lat,drop_lng, COUNT(*) AS ride_count
FROM cleaned_rides
GROUP BY pickup_lat,pickup_lng, drop_lat,drop_lng
ORDER BY ride_count DESC
LIMIT 5;

# 3. Monthly Revenue
SELECT month, SUM(fare_amount) AS total_revenue
FROM cleaned_rides
GROUP BY MONTH
ORDER BY MONTH;

# 4 Frequent riders
SELECT rider_id, COUNT(*) AS total_rides
FROM cleaned_rides
GROUP BY rider_id
HAVING COUNT(*)>5
ORDER BY total_rides DESC;

#5. Average Ride fare
SELECT AVG(fare_amount) AS average_fare
FROM cleaned_rides;

#6. Peak riding hour
SELECT hour, COUNT(*) AS total_rides
FROM cleaned_rides
GROUP BY HOUR
ORDER BY total_rides DESC;

#7. driver ranking by performance
SELECT driver_id , COUNT(*) AS total_rides, AVG(fare_amount) AS avg_fare,
RANK() OVER(
    ORDER BY COUNT(*) DESC, AVG(fare_amount) DESC
) AS driver_rank
FROM cleaned_rides
GROUP BY driver_id;