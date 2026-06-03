SELECT 
	(SELECT COALESCE(method_type, 'NA') FROM excmms_location WHERE id = :id) AS method
	, COALESCE(component.name, 'NA') AS component
	, COALESCE(CONCAT(location.min_quantity, '/', location.max_quantity), 'NA') AS min_max
	, COALESCE(CAST(COUNT(inventory.id) AS TEXT), 'None') AS total
	, COALESCE(CAST(SUM(inventory.active) AS TEXT), 'None') AS in_use
	, COALESCE(CAST(COUNT(inventory.id) - SUM(inventory.active) AS TEXT), 'None') AS in_inventory
FROM excmms_location AS location
	LEFT JOIN excmms_component AS component
		ON location.component_id = component.id
	LEFT JOIN excmms_inventory AS inventory
		ON location.id = inventory.location_id
WHERE location.id = :id
GROUP BY component.name, location.min_quantity, location.max_quantity