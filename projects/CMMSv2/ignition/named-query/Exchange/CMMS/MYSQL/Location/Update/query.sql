UPDATE excmms_location
SET
	name = :name
	, component_id = :component_id
	, method_type = :method_type
	, min_quantity = :min_quantity
	, max_quantity = :max_quantity
	, active = :active
WHERE id = :id