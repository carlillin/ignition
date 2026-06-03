SELECT 
	JSON_ARRAY(lat, lng) AS item
FROM excmms_site
WHERE active = 1
	AND (lat IS NOT NULL AND lng IS NOT NULL)