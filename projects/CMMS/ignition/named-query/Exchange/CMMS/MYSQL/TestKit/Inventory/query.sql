INSERT INTO excmms_inventory (location_id, identifier)
SELECT 
	id
	, :identifier
FROM excmms_location
WHERE name = :location