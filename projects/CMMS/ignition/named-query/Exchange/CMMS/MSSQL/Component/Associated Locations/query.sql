SELECT 
	loc.id
	, loc.name 
	, loc.method_type
	, loc.min_quantity
	, loc.max_quantity
FROM excmms_location AS loc
WHERE component_id = :id
	AND loc.active = 1