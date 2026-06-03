INSERT INTO excmms_location (name, component_id, method_type, min_quantity, max_quantity)
SELECT
	:name
	, id
	, :method_type
	, :min_quantity
	, :max_quantity
FROM excmms_component
WHERE name = :component