SELECT
	id
	, name
	, component_id
	, method_type
	, min_quantity
	, max_quantity
	, active
FROM excmms_location
WHERE id = :id