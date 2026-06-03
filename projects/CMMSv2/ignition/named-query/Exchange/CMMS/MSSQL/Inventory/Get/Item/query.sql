SELECT 
	inv.id
FROM 
(
	SELECT 
		inventory.id
		, location.method_type
		, inventory.entered_time
	FROM excmms_inventory AS inventory
		LEFT JOIN excmms_location AS location
			ON inventory.location_id = location.id
	WHERE location.id = :location_id
		AND inventory.active != 1
		AND inventory.used != 1
) AS inv
ORDER BY 
	(CASE WHEN inv.method_type = 'fifo' THEN entered_time END) ASC
	, (CASE WHEN inv.method_type = 'fifo' THEN id END) ASC
	, (CASE WHEN inv.method_type = 'lifo' THEN entered_time END) DESC
	, (CASE WHEN inv.method_type = 'lifo' THEN id END) DESC
LIMIT {quantity}