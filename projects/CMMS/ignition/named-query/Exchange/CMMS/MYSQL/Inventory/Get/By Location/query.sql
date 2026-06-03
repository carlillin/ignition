SELECT 
	id
	, identifier
	, active
	, entered_time
FROM excmms_inventory
WHERE location_id = :location_id
	AND used = 0